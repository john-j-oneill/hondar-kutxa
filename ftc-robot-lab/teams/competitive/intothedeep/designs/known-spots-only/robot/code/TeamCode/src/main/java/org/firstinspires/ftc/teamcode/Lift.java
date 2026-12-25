package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.DcMotorSimple;
import com.qualcomm.robotcore.hardware.DigitalChannel;
import com.qualcomm.robotcore.hardware.HardwareMap;

/** Two motors on one shaft. Only liftA's encoder is read, and both always get the same power. */
final class Lift {
    enum State { IDLE, MOVING, HOLD, STALLED, HANGING, HOLD_HANG, FLOATING, PUSHING, HOMING }

    private final DcMotorEx a, b;
    private final DigitalChannel touch;
    State state = State.IDLE;
    double pos, offset;          // mm
    double target;               // mm
    boolean pressed;             // the bottom sensor
    String fault;                // a warning for the screen, taken by the Superstructure
    private double speed;        // counts/s
    private double stateStart, stillSince = -1;

    Lift(HardwareMap map, boolean reset) {
        a = map.get(DcMotorEx.class, "liftA");
        b = map.get(DcMotorEx.class, "liftB");
        touch = map.get(DigitalChannel.class, "liftTouch");
        if (reset) a.setMode(DcMotor.RunMode.STOP_AND_RESET_ENCODER);
        for (DcMotorEx m : new DcMotorEx[] {a, b}) {
            m.setDirection(DcMotorSimple.Direction.FORWARD);
            m.setMode(DcMotor.RunMode.RUN_WITHOUT_ENCODER);
        }
    }

    void read() {
        pos = a.getCurrentPosition() / Tuning.LIFT_COUNTS_PER_MM + offset;
        speed = a.getVelocity();
        pressed = !touch.getState();
    }

    void goTo(double mm, double time) {
        target = Math.max(Tuning.LIFT_MIN, Math.min(Tuning.LIFT_MAX, mm));
        start(State.MOVING, time);
    }

    void home(double time) { target = 0; start(State.HOMING, time); }

    void hang(double time) { target = 0; start(State.HANGING, time); }

    void floatDown(double time) { start(State.FLOATING, time); }

    void push(double time) { start(State.PUSHING, time); }

    /** Stop where it is. A stalled, floating or unused lift stays unpowered. */
    void holdHere(double time) {
        if (state == State.MOVING || state == State.HOLD || state == State.HOMING || state == State.PUSHING) {
            goTo(pos, time);
        } else if (state == State.HANGING) {
            target = pos;
            start(State.HOLD_HANG, time);
        }
    }

    /** Where the lift is heading, so the Superstructure can see what it will pass on the way. */
    double goal() {
        if (state == State.IDLE || state == State.STALLED || state == State.FLOATING) return pos;
        if (state == State.PUSHING) return Tuning.TOUCH_PUSH_TO;
        return target;
    }

    boolean arrived() { return (state == State.HOLD || state == State.MOVING) && Math.abs(pos - target) <= Tuning.LIFT_TOL; }

    private void start(State s, double time) {
        state = s;
        stateStart = time;
        stillSince = -1;
    }

    private void stall(String why, double time) {
        fault = why;
        start(State.STALLED, time);
    }

    /** lo and hi are the Superstructure's interlocks: the lift may not move past them for now. */
    void update(double time, double lo, double hi) {
        double power = 0;
        boolean still = Math.abs(speed) < Tuning.STALL_SPEED;
        switch (state) {
            case MOVING:
            case HOLD: {
                double aim = Math.max(target, Math.min(lo, pos));
                aim = Math.min(aim, Math.max(hi, pos));
                power = Tuning.LIFT_KP * (aim - pos) * Tuning.LIFT_COUNTS_PER_MM - Tuning.LIFT_KD * speed + Tuning.LIFT_KG;
                if (state == State.MOVING) {
                    if (Math.abs(target - pos) <= Tuning.LIFT_TOL) state = State.HOLD;
                    else if (time - stateStart > Tuning.LIFT_MOVE_S) { stall("LIFT TIMEOUT", time); power = 0; }
                }
                break;
            }
            case HANGING:
                // Full power all the way: with less the lift stalls under the hanging robot.
                power = -1;
                // The sensor counts only where the encoder agrees. Zeroing on a sensor stuck "pressed" high up
                // would stop the hang there and put the latch pin in.
                boolean down = pressed && pos <= Tuning.LATCH_MAX_LIFT;
                if (down || pos <= Tuning.HANG_END) {
                    if (down) zero();
                    target = Tuning.HANG_HOLD_AT;
                    start(State.HOLD_HANG, time);
                } else if (time - stateStart > Tuning.HANG_S) {
                    stall("LIFT TIMEOUT", time);
                    power = 0;
                }
                break;
            case HOLD_HANG:
                power = Tuning.HANG_HOLD_KP * (target - pos) * Tuning.LIFT_COUNTS_PER_MM
                        - Tuning.HANG_HOLD_KD * speed - Tuning.HANG_HOLD_POWER;
                break;
            case PUSHING:
                // Weak push to get the claw onto the rung. Its own stall test: this power is below the usual one.
                power = -Tuning.TOUCH_PUSH;
                if (!still) stillSince = -1;
                else if (stillSince < 0) stillSince = time;
                if (pos <= Tuning.TOUCH_PUSH_TO || time - stateStart >= Tuning.TOUCH_PUSH_S
                        || (stillSince >= 0 && time - stillSince >= Tuning.STALL_S)) {
                    start(State.FLOATING, time);
                    power = 0;
                }
                break;
            case HOMING:
                power = -Tuning.HOME_POWER;
                if (pressed) {
                    zero();
                    start(State.HOLD, time);
                    power = 0;
                } else if (time - stateStart > Tuning.HOME_S) {
                    stall("HOME FAILED", time);
                    power = 0;
                }
                break;
            default:
                break;
        }

        power = Math.max(-1, Math.min(1, power));
        if (state == State.MOVING || state == State.HOLD) {
            if (pos < Tuning.LIFT_MIN + Tuning.LIFT_SLOW || pos > Tuning.LIFT_MAX - Tuning.LIFT_SLOW) {
                power = Math.max(-Tuning.LIFT_SLOW_POWER, Math.min(Tuning.LIFT_SLOW_POWER, power));
            }
            if (pos <= Tuning.LIFT_MIN && power < 0) power = 0;
        }
        if (pos >= Tuning.LIFT_MAX && power > 0) power = 0;

        if (state == State.MOVING || state == State.HOLD || state == State.HANGING || state == State.HOMING) {
            if (Math.abs(power) < Tuning.STALL_POWER || !still) {
                stillSince = -1;
            } else if (stillSince < 0) {
                stillSince = time;
            } else if (time - stillSince >= Tuning.STALL_S) {
                stall(state == State.HOMING ? "HOME FAILED" : "LIFT STALL", time);
                power = 0;
            }
        }
        write(power);
    }

    private void zero() {
        offset -= pos;
        pos = 0;
    }

    /** Power off and floating, for the end of AUTO. */
    void off() {
        state = State.FLOATING;
        write(0);
    }

    private void write(double power) {
        DcMotor.ZeroPowerBehavior z = state == State.FLOATING ? DcMotor.ZeroPowerBehavior.FLOAT : DcMotor.ZeroPowerBehavior.BRAKE;
        a.setZeroPowerBehavior(z);
        b.setZeroPowerBehavior(z);
        a.setPower(power);
        b.setPower(power);
    }
}
