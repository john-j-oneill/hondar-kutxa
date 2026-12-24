package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.DcMotorSimple;
import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.util.Range;

/** Two motors geared to one wheel: one speed loop on one encoder, the same power to both. */
public class Flywheel {
    public enum State { OFF, SPIN, LOST, BACK, STUCK }

    public boolean idleOn;                  // keep spinning between shots
    public boolean wallShot;
    public double benchRpm = Double.NaN;    // Bench sets the target itself

    private final DcMotorEx left, right;
    private boolean useLeft = true;
    private State state = State.OFF;
    private double trim, target, rpmLeft, rpmRight, sum, power;
    private double slowSince = -1, stuckSince = -1;
    private boolean encoderLost;            // stays until the drivers swap encoders
    private int readyLoops;

    public Flywheel(HardwareMap map) {
        left = motor(map, "flywheelLeft", DcMotorSimple.Direction.REVERSE);
        right = motor(map, "flywheelRight", DcMotorSimple.Direction.FORWARD);
    }

    private static DcMotorEx motor(HardwareMap map, String name, DcMotorSimple.Direction direction) {
        DcMotorEx m = map.get(DcMotorEx.class, name);
        m.setDirection(direction);
        m.setMode(DcMotor.RunMode.RUN_WITHOUT_ENCODER);
        m.setZeroPowerBehavior(DcMotor.ZeroPowerBehavior.FLOAT);
        return m;
    }

    public State state() { return state; }
    public double target() { return target; }
    public double rpm() { return useLeft ? rpmLeft : rpmRight; }
    public double rpmLeft() { return rpmLeft; }
    public double rpmRight() { return rpmRight; }
    public boolean usingLeft() { return useLeft; }
    public boolean encoderLost() { return encoderLost; }
    public boolean ready() { return readyLoops >= Tuning.READY_LOOPS; }
    public int leftCounts() { return left.getCurrentPosition(); }
    public DcMotorEx[] motors() { return new DcMotorEx[] {left, right}; }

    public void swapEncoder() {
        useLeft = !useLeft;
        encoderLost = false;
        sum = 0;
        slowSince = stuckSince = -1;
        readyLoops = 0;
        if (state == State.LOST) state = State.SPIN;
    }

    /** The result of base plus trim always stays inside the allowed speeds. */
    public void trim(double base, int presses) {
        trim = Range.clip(base + trim + presses * Tuning.TRIM_RPM, Tuning.RPM_MIN, Tuning.RPM_MAX) - base;
    }

    public void resetTimers() {
        slowSince = stuckSince = -1;
        sum = 0;
        readyLoops = 0;
    }

    public void read() {
        rpmLeft = left.getVelocity() * 60 / Tuning.FLY_COUNTS_PER_REV;
        rpmRight = right.getVelocity() * 60 / Tuning.FLY_COUNTS_PER_REV;
    }

    /**
     * ballRpm is what the next ball wants. fire is RB. While shooting (a ball may be leaving) the wheel
     * keeps its target and power whatever is pressed, so the dip is still there to count.
     * unjam runs the wheel slowly backward once it has stopped.
     */
    public void update(double time, double dt, double ballRpm, boolean fire, boolean shooting,
            boolean unjam, boolean gateClosed) {
        boolean held = shooting && state == State.SPIN;
        if (!held) {
            target = Double.isNaN(benchRpm)
                    ? Range.clip((wallShot ? Tuning.WALL_RPM : ballRpm) + trim, Tuning.RPM_MIN, Tuning.RPM_MAX)
                    : Range.clip(benchRpm, 0, Tuning.RPM_MAX);
            changeState((idleOn || fire) && !unjam, unjam, fire);
        }
        power = powerFor(dt, gateClosed);
        checkEncoder();
        checkTooSlow(time);
        // Either encoder may cut the power: they share the wheel, so a dead one can't hide an overspeed.
        if (state != State.BACK && Math.max(rpmLeft, rpmRight) > Tuning.RPM_CUT) power = 0;
        // feeding a slow wheel would jam the ball in the launcher, so low Bench speeds are never "ready"
        boolean atSpeed = state == State.SPIN && target >= Tuning.RPM_MIN
                && Math.abs(rpm() - target) <= Tuning.READY_FRACTION * target;
        readyLoops = atSpeed ? readyLoops + 1 : 0;
        left.setPower(power);
        right.setPower(power);
    }

    private void changeState(boolean wanted, boolean unjam, boolean fire) {
        // both encoders, so a dead one can't make a spinning wheel look stopped
        boolean stopped = Math.max(Math.abs(rpmLeft), Math.abs(rpmRight)) < Tuning.STOPPED_RPM;
        if (state == State.STUCK) {
            // only letting everything go gets another try
            if (!fire && !idleOn) state = State.OFF;
        } else if (state == State.BACK) {
            if (!unjam) state = State.OFF;
        } else if (!wanted) {
            state = unjam && stopped ? State.BACK : State.OFF;
        } else if (state == State.OFF) {
            state = encoderLost ? State.LOST : State.SPIN;
            sum = 0;
            slowSince = stuckSince = -1;
        }
    }

    private double powerFor(double dt, boolean gateClosed) {
        if (state == State.OFF || state == State.STUCK) return 0;
        if (state == State.BACK) return -Tuning.BACK_POWER;
        if (state == State.LOST) return Range.clip(Tuning.FLY_FF * target, 0, 1);
        double error = target - rpm();
        if (gateClosed && Math.abs(error) < Tuning.FLY_I_ZONE) {
            sum = Range.clip(sum + Tuning.FLY_I * error * dt, -Tuning.FLY_I_MAX, Tuning.FLY_I_MAX);
        }
        return Range.clip(Tuning.FLY_FF * target + Tuning.FLY_P * error + sum, 0, 1);
    }

    /** The two encoders share the wheel, so if only ours reads nothing its cable is out. */
    private void checkEncoder() {
        double other = Math.abs(useLeft ? rpmRight : rpmLeft);
        if (state == State.SPIN && Math.abs(rpm()) < Tuning.LOST_RPM && other > Tuning.LOST_OTHER_RPM) loseEncoder();
    }

    /** Lots of power and no speed for a while: a jammed wheel if both encoders agree, else a dead encoder. */
    private void checkTooSlow(double time) {
        boolean pushing = (state == State.SPIN || state == State.LOST) && power > Tuning.LOST_POWER
                && Math.abs(rpm()) < Tuning.LOST_RPM;
        boolean bothSlow = pushing && Math.max(Math.abs(rpmLeft), Math.abs(rpmRight)) < Tuning.LOST_RPM;
        if (!pushing) slowSince = -1;
        else if (slowSince < 0) slowSince = time;
        if (!bothSlow) stuckSince = -1;
        else if (stuckSince < 0) stuckSince = time;

        if (stuckSince >= 0 && time - stuckSince >= Tuning.LOST_S) {
            state = State.STUCK;
            power = 0;
        } else if (!bothSlow && state == State.SPIN && slowSince >= 0 && time - slowSince >= Tuning.LOST_S) {
            loseEncoder();
        }
    }

    /** From here the power is worked out from the target alone: a speed loop would run flat out. */
    private void loseEncoder() {
        encoderLost = true;
        state = State.LOST;
        power = Range.clip(Tuning.FLY_FF * target, 0, 1);
    }

    public void off() {
        state = State.OFF;
        readyLoops = 0;
        left.setPower(0);
        right.setPower(0);
    }
}
