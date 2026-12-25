package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.DcMotorSimple;
import com.qualcomm.robotcore.hardware.DigitalChannel;
import com.qualcomm.robotcore.hardware.HardwareMap;

/** Two motors on one shaft. Only liftA's encoder is read, and both always get the same power. */
final class Lift {
    enum State { IDLE, MOVING, HOLD, STALLED, HANGING, HOLD_HANG, UNHANGING, FLOATING, PUSHING, HOMING }

    private final DcMotorEx a, b;
    private final DigitalChannel touch;
    State state = State.IDLE;
    double pos, offset;          // mm
    double target;               // mm
    boolean pressed;             // the bottom sensor
    String fault;                // a warning for the screen, taken by the Superstructure
    private double speed;        // counts/s
    private double stateStart, stillSince = -1;
    private double tolerance = Tuning.LIFT_TOL;   // mm that counts as arrived, for this move
    private boolean zeroedAtInit;
    private boolean sawUp;       // the sensor has read "not pressed" during this hang, so it isn't stuck
    private double aimUp, lastTime;
    private DcMotor.ZeroPowerBehavior behaviour;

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
        // A sensor still "pressed" this high up is stuck, so the zero taken from it at INIT was wrong.
        if (zeroedAtInit && pos > Tuning.HANG_SENSOR_BELOW) {
            zeroedAtInit = false;
            if (pressed) {
                offset += Tuning.LIFT_START;
                pos += Tuning.LIFT_START;
            }
        }
    }

    /** At INIT: a lift that has settled onto its sensor starts from 0, not from the assumed start height. */
    void zeroAtInit() {
        read();
        if (pressed) {
            zero();
            zeroedAtInit = true;
        }
    }

    void goTo(double mm, double time) {
        tolerance = Tuning.LIFT_TOL;
        target = Math.max(Tuning.LIFT_MIN, Math.min(Tuning.LIFT_MAX, mm));
        start(State.MOVING, time);
    }

    /** The CHAMBER snap: the CLIP may go on pushing back, so near enough counts. */
    void snap(double mm, double time) {
        goTo(mm, time);
        tolerance = Tuning.SNAP_TOL;
    }

    void home(double time) { target = 0; start(State.HOMING, time); }

    void hang(double time) { target = 0; sawUp = false; start(State.HANGING, time); }

    /** Lower a partly hung robot: the carriage goes back up to HANG UP at a set slow speed. */
    void unhang(double time) {
        target = Tuning.HANG_LIFT;
        aimUp = pos;
        lastTime = time;
        start(State.UNHANGING, time);
    }

    void floatDown(double time) { start(State.FLOATING, time); }

    void push(double time) { start(State.PUSHING, time); }

    /** Stop where it is. A stalled, floating or unused lift stays unpowered. */
    void holdHere(double time) {
        if (state == State.MOVING || state == State.HOLD || state == State.HOMING || state == State.PUSHING) {
            goTo(pos, time);
        } else if (state == State.HANGING || state == State.UNHANGING) {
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

    boolean arrived() { return (state == State.HOLD || state == State.MOVING) && Math.abs(pos - target) <= tolerance; }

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
                    if (Math.abs(target - pos) <= tolerance) state = State.HOLD;
                    else if (time - stateStart > Tuning.LIFT_MOVE_S) { stall("LIFT TIMEOUT", time); power = 0; }
                }
                break;
            }
            case HANGING:
                // Full power all the way: with less the lift stalls under the hanging robot.
                power = -1;
                // The sensor counts only where the encoder roughly agrees, and above the latch height only if
                // it has worked during this hang. Stuck "pressed", it must not put the latch pin in high up.
                if (!pressed) sawUp = true;
                boolean down = pressed && pos <= (sawUp ? Tuning.HANG_SENSOR_BELOW : Tuning.LATCH_MAX_LIFT);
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
            case UNHANGING:
                // The robot's weight helps this way, so follow a slowly moving aim instead of pushing.
                aimUp = Math.min(Math.min(aimUp + Tuning.HANG_BACK_SPEED * (time - lastTime), Tuning.HANG_LIFT),
                        pos + Tuning.HANG_BACK_LEAD);
                lastTime = time;
                power = Tuning.HANG_HOLD_KP * (aimUp - pos) * Tuning.LIFT_COUNTS_PER_MM
                        - Tuning.HANG_HOLD_KD * speed - Tuning.HANG_HOLD_POWER;
                if (pos >= Tuning.HANG_LIFT - Tuning.LIFT_TOL) {
                    start(State.MOVING, time);
                } else if (time - stateStart > Tuning.HANG_S) {
                    stall("LIFT TIMEOUT", time);
                    power = 0;
                }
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
        // Down on the sensor and meant to be there: the stop carries it, and the gravity term would lift it off.
        if ((state == State.MOVING || state == State.HOLD) && target <= Tuning.LIFT_MIN && pressed
                && pos <= Tuning.LIFT_TOL) power = 0;

        if (state == State.MOVING || state == State.HOLD || state == State.HANGING || state == State.UNHANGING
                || state == State.HOMING) {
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

    /** The sensor is at 0: take the position from it. */
    private void zero() {
        offset -= pos;
        pos = 0;
    }

    /** Power off. floating lets the lift settle under its own weight; otherwise the motors brake it. */
    void off(boolean floating) {
        state = floating ? State.FLOATING : State.IDLE;
        write(0);
    }

    private void write(double power) {
        DcMotor.ZeroPowerBehavior z = state == State.FLOATING ? DcMotor.ZeroPowerBehavior.FLOAT : DcMotor.ZeroPowerBehavior.BRAKE;
        // Sent only on a change: each call takes hub time.
        if (z != behaviour) {
            behaviour = z;
            a.setZeroPowerBehavior(z);
            b.setZeroPowerBehavior(z);
        }
        a.setPower(power);
        b.setPower(power);
    }
}
