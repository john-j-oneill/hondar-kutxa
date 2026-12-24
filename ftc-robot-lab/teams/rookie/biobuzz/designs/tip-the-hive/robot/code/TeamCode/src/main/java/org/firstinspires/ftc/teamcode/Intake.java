package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.HardwareMap;
import java.util.Locale;

/** The one motor that drives the collecting flaps and the ramp belt. */
public class Intake {
    public enum State { OFF, COLLECT, REVERSE, FEED, SEAT, CUT, STALLED }

    private final DcMotorEx motor;
    private State state = State.OFF;
    private double since;               // when the current state began
    private boolean collectHeld;
    private boolean shootHeld;
    private boolean reverseAsked;
    private double power = Tuning.INTAKE_POWER;
    private int counts;
    private int feedGoal;               // where the belt should be when the current feed step ends
    private int seatGoal;               // the same for a seat step
    private boolean stepUnfinished;     // a feed step was cut short, so a ball is half way
    private boolean unseated;           // the waiting balls are not resting against the gate
    private int stallCounts;            // position the last time the motor was seen moving
    private double stallSince;
    private boolean feedTimedOut;

    public Intake(HardwareMap hardwareMap) {
        motor = hardwareMap.get(DcMotorEx.class, "intake");
        motor.setDirection(Tuning.INTAKE_DIR);
        motor.setMode(DcMotor.RunMode.RUN_WITHOUT_ENCODER);
        // Brake, so a feed step stops close to where we asked.
        motor.setZeroPowerBehavior(DcMotor.ZeroPowerBehavior.BRAKE);
    }

    /** What the driver is holding this loop. */
    public void setButtons(boolean collect, boolean shoot) {
        collectHeld = collect;
        shootHeld = shoot;
    }

    /** One short reverse to clear a jam. Call once per button press. */
    public void requestReverse() {
        reverseAsked = true;
    }

    /**
     * Starts one feed step. Only the Shooter and the bench test call this. Refused while stalled.
     * If the last step was cut short, this only finishes it: a whole step would push the ball too far.
     */
    public void startFeed(double time, int stepCounts) {
        if (state == State.STALLED) {
            return;
        }
        if (!stepUnfinished()) {
            feedGoal = counts + stepCounts;
        }
        stepUnfinished = true;          // until the belt gets there
        unseated = true;                // until a seat step has run
        power = Tuning.INTAKE_POWER;
        feedTimedOut = false;
        enter(State.FEED, time);
    }

    /** Pushes the waiting balls back against the closed gate. Only the Shooter calls this. */
    public void startSeat(double time) {
        if (state == State.STALLED) {
            return;
        }
        power = Tuning.INTAKE_POWER;
        seatGoal = counts + Tuning.SEAT_COUNTS;
        enter(State.SEAT, time);
    }

    /** True if a feed step was cut short with a real distance still to go. */
    public boolean stepUnfinished() {
        return stepUnfinished && feedGoal - counts >= Tuning.STALL_COUNTS;
    }

    public boolean unseated() {
        return unseated;
    }

    /** Makes the next feed step a whole one. */
    public void forgetStep() {
        stepUnfinished = false;
    }

    public void update(double time, boolean shooterBusy) {
        counts = motor.getCurrentPosition();
        boolean reverse = reverseAsked;
        reverseAsked = false;           // a press that can't be used now is forgotten, not saved up

        if (shooterBusy) {
            // While shooting, the trigger and B do nothing: the belt only moves for feed steps.
            reverse = false;
            if (state == State.COLLECT || state == State.REVERSE) {
                enter(State.OFF, time);
            }
        }

        switch (state) {
            case OFF:
                if (reverse) {
                    enter(State.REVERSE, time);
                } else if (collectHeld && !shooterBusy) {
                    power = Tuning.INTAKE_POWER;
                    enter(State.COLLECT, time);
                }
                break;
            case COLLECT:
                if (reverse) {
                    enter(State.REVERSE, time);
                } else if (!collectHeld) {
                    enter(State.OFF, time);
                } else if (stuck(time)) {
                    enter(State.STALLED, time);
                } else if (time - since >= Tuning.COLLECT_LIMIT_S) {
                    enter(State.CUT, time);
                }
                break;
            case REVERSE:
                if (time - since >= Tuning.REVERSE_S) {
                    enter(State.OFF, time);
                } else if (stuck(time)) {
                    enter(State.STALLED, time);
                }
                break;
            case FEED:
                // Check for a stall before the time limit, so a jam is reported as a jam.
                if (counts >= feedGoal) {
                    stepUnfinished = false;
                    enter(State.OFF, time);
                } else if (stuck(time)) {
                    enter(State.STALLED, time);
                } else if (time - since >= Tuning.FEED_LIMIT_S) {
                    feedTimedOut = true;
                    enter(State.OFF, time);
                }
                break;
            case SEAT:
                // No stall check: the balls stopping against the gate is what we want here.
                if (counts >= seatGoal || time - since >= Tuning.SEAT_LIMIT_S) {
                    unseated = false;
                    enter(State.OFF, time);
                }
                break;
            case CUT:
                if (reverse) {
                    enter(State.REVERSE, time);
                } else if (!collectHeld) {
                    enter(State.OFF, time);
                }
                break;
            case STALLED:
                // Stay off until the driver lets go, so we don't push against the jam again by ourselves.
                if (reverse) {
                    enter(State.REVERSE, time);
                } else if (!collectHeld && !shootHeld) {
                    enter(State.OFF, time);
                }
                break;
            default:
                enter(State.OFF, time);
                break;
        }
        drive();
    }

    /** Stops now and forgets any button that was held. */
    public void stop(double time) {
        collectHeld = false;
        shootHeld = false;
        reverseAsked = false;
        if (state != State.OFF) {
            enter(State.OFF, time);
        }
        drive();
    }

    private void enter(State next, double time) {
        state = next;
        since = time;
        stallCounts = counts;
        stallSince = time;
        // Collecting or reversing moves the balls, so what was left of a step means nothing now.
        if (next == State.COLLECT || next == State.REVERSE) {
            stepUnfinished = false;
        }
        if (next == State.REVERSE) {
            unseated = true;
        }
    }

    /** True if the motor has been asked to move for STALL_S seconds and hasn't. */
    private boolean stuck(double time) {
        if (Math.abs(counts - stallCounts) >= Tuning.STALL_COUNTS) {
            stallCounts = counts;
            stallSince = time;
        }
        return time - stallSince >= Tuning.STALL_S;
    }

    private void drive() {
        if (state == State.COLLECT || state == State.FEED || state == State.SEAT) {
            motor.setPower(power);
        } else if (state == State.REVERSE) {
            motor.setPower(-Tuning.INTAKE_POWER);
        } else {
            motor.setPower(0);
        }
    }

    public boolean feeding() {
        return state == State.FEED;
    }

    public boolean seating() {
        return state == State.SEAT;
    }

    public boolean stalled() {
        return state == State.STALLED;
    }

    /** True if the last feed step ran out of time before moving far enough. */
    public boolean feedTimedOut() {
        return feedTimedOut;
    }

    public int counts() {
        return counts;
    }

    public String status() {
        return String.format(Locale.US, "%s at=%.1f", state, since);
    }

    // ---- only for the bench test ----

    /** Runs gently while held. update() still stops it if it is stuck or held too long. */
    public void benchHold(boolean held, double time) {
        collectHeld = held;
        if (held && state == State.OFF) {
            power = 0.2;
            enter(State.COLLECT, time);
        }
    }
}
