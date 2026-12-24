package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.util.Range;
import java.util.Locale;

/**
 * The launching wheel. The hub holds its speed; this class watches that it really gets there.
 * BACKUP is for a failed speed sensor: a fixed power, and we just give it time.
 */
public class Flywheel {
    public enum State { OFF, SPIN_UP, READY, FAILED, BACKUP }

    private final DcMotorEx motor;
    private State state = State.OFF;
    private double since;               // when the current state began
    private double target = Tuning.RPM_START;
    private double rpm;
    private double inBandSince = -1;    // -1 while not near the target speed
    private boolean backupReady;

    public Flywheel(HardwareMap hardwareMap) {
        motor = hardwareMap.get(DcMotorEx.class, "flywheel");
        motor.setDirection(Tuning.FLYWHEEL_DIR);
        motor.setMode(DcMotor.RunMode.RUN_WITHOUT_ENCODER);
        // Float: let the heavy wheel coast down instead of braking it hard.
        motor.setZeroPowerBehavior(DcMotor.ZeroPowerBehavior.FLOAT);
        motor.setVelocityPIDFCoefficients(Tuning.FLY_P, Tuning.FLY_I, Tuning.FLY_D, Tuning.FLY_F);
    }

    /** The A button: on if it was off or had failed, otherwise off. */
    public void toggle(double time) {
        if (state == State.OFF || state == State.FAILED) {
            on(time);
        } else {
            off(time);
        }
    }

    public void on(double time) {
        if (state == State.OFF || state == State.FAILED) {
            enter(State.SPIN_UP, time);
        }
    }

    public void off(double time) {
        if (state != State.OFF) {
            enter(State.OFF, time);
        }
        drive();
    }

    /** The Y button. Only after a failure, so nobody skips the speed check by habit. */
    public void backup(double time) {
        if (state == State.FAILED) {
            enter(State.BACKUP, time);
        }
    }

    public void setTarget(double newRpm, double time) {
        double clipped = Range.clip(newRpm, Tuning.RPM_MIN, Tuning.RPM_MAX);
        if (clipped != target && state == State.READY) {
            enter(State.SPIN_UP, time);
        }
        target = clipped;
    }

    public void update(double time) {
        rpm = motor.getVelocity() * 60 / Tuning.FLY_COUNTS_PER_REV;
        boolean inBand = Math.abs(rpm - target) <= target * Tuning.READY_BAND;

        if (state == State.SPIN_UP) {
            if (!inBand) {
                inBandSince = -1;
            } else if (inBandSince < 0) {
                inBandSince = time;
            }
            if (inBandSince >= 0 && time - inBandSince >= Tuning.READY_HOLD_S) {
                enter(State.READY, time);
            } else if (time - since >= Tuning.DEAD_S && rpm < Tuning.DEAD_RPM) {
                enter(State.FAILED, time);
            } else if (time - since >= Tuning.SPIN_LIMIT_S) {
                enter(State.FAILED, time);
            }
        } else if (state == State.READY && !inBand) {
            enter(State.SPIN_UP, time);
        } else if (state == State.BACKUP) {
            backupReady = time - since >= Tuning.BACKUP_S;
        }
        drive();
    }

    private void enter(State next, double time) {
        state = next;
        since = time;
        inBandSince = -1;
        backupReady = false;
    }

    private void drive() {
        if (state == State.SPIN_UP || state == State.READY) {
            setMode(DcMotor.RunMode.RUN_USING_ENCODER);
            motor.setVelocity(target * Tuning.FLY_COUNTS_PER_REV / 60);
        } else if (state == State.BACKUP) {
            setMode(DcMotor.RunMode.RUN_WITHOUT_ENCODER);
            motor.setPower(Range.clip(target / Tuning.BACKUP_FULL_RPM, 0, 1));
        } else {
            // Plain zero power. In encoder mode the hub would fight to hold the wheel still.
            setMode(DcMotor.RunMode.RUN_WITHOUT_ENCODER);
            motor.setPower(0);
        }
    }

    private void setMode(DcMotor.RunMode mode) {
        if (motor.getMode() != mode) {
            motor.setMode(mode);
        }
    }

    public boolean ready() {
        return state == State.READY || (state == State.BACKUP && backupReady);
    }

    /** True while the motor is meant to be turning, at speed or not. */
    public boolean running() {
        return state == State.SPIN_UP || state == State.READY || state == State.BACKUP;
    }

    public boolean inBackup() {
        return state == State.BACKUP;
    }

    public boolean failed() {
        return state == State.FAILED;
    }

    public double target() {
        return target;
    }

    public String status() {
        return String.format(Locale.US, "%s rpm=%.0f target=%.0f at=%.1f", state, rpm, target, since);
    }

    // ---- only for the bench test ----

    /** Turns gently, without speed control, to check the direction and the encoder. */
    public int benchRun(double power) {
        state = State.OFF;
        setMode(DcMotor.RunMode.RUN_WITHOUT_ENCODER);
        motor.setPower(Range.clip(power, -0.2, 0.2));
        return motor.getCurrentPosition();
    }
}
