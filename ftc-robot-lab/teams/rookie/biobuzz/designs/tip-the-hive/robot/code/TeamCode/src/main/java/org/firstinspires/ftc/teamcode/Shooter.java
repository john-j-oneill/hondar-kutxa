package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.hardware.Servo;
import java.util.Locale;

/**
 * Shooting, and the gate servo. While shoot is held: wait for the flywheel, open the gate,
 * run one feed step, close the gate, push the other balls back against it, and go round again.
 */
public class Shooter {
    public enum State { IDLE, WAIT, OPENING, FEEDING, CLOSING, SEATING, BLOCKED }

    private final Servo gate;
    private final Flywheel flywheel;
    private final Intake intake;
    private State state = State.IDLE;
    private double since;               // when the current state began
    private boolean held;
    private boolean fed;                // a feed step ran on this trip round
    private boolean jammed;             // that feed step stalled
    private double shotAt = -100;       // when the last feed step ended
    private int feeds;
    private String note = "";

    public Shooter(HardwareMap hardwareMap, Flywheel flywheel, Intake intake) {
        // The servo is not moved here, so building the robot never moves anything.
        gate = hardwareMap.get(Servo.class, "gate");
        this.flywheel = flywheel;
        this.intake = intake;
    }

    public void setHeld(boolean shootHeld) {
        held = shootHeld;
    }

    public void update(double time) {
        switch (state) {
            case IDLE:
                if (held) {
                    note = "";
                    startShooting(time);
                }
                break;
            case WAIT:
                if (!held) {
                    enter(State.IDLE, time);
                } else if (!flywheel.running()) {
                    // Say so at once: waiting would only waste the driver's time.
                    note = flywheel.failed() ? "flywheel failed: check cable, Y for backup" : "press A";
                    enter(State.BLOCKED, time);
                } else if (flywheel.ready() && !tooSoon(time)) {
                    fed = false;
                    jammed = false;
                    enter(State.OPENING, time);
                } else if (time - since >= Tuning.WAIT_LIMIT_S) {
                    note = "flywheel not ready";
                    enter(State.BLOCKED, time);
                }
                break;
            case OPENING:
                if (!held || !flywheel.running()) {
                    enter(State.CLOSING, time);
                } else if (time - since >= Tuning.GATE_S) {
                    intake.startFeed(time, Tuning.FEED_COUNTS);
                    fed = intake.feeding();
                    jammed = intake.stalled();
                    enter(State.FEEDING, time);
                }
                break;
            case FEEDING:
                // Letting go of shoot does not cut a step short: half a step leaves a ball in the gate.
                if (!flywheel.running()) {
                    intake.stop(time);
                    endFeed(time);
                } else if (intake.stalled()) {
                    jammed = true;
                    note = "intake stalled while feeding";
                    endFeed(time);
                } else if (!intake.feeding()) {
                    if (intake.feedTimedOut()) {
                        note = "feed step hit its time limit";
                    }
                    endFeed(time);
                }
                break;
            case CLOSING:
                if (time - since >= Tuning.GATE_S) {
                    finishClosing(time);
                }
                break;
            case SEATING:
                if (!flywheel.running()) {
                    intake.stop(time);
                    enter(State.IDLE, time);
                } else if (!intake.seating()) {
                    goRound(time);
                }
                break;
            case BLOCKED:
                if (!held) {
                    note = "";          // the driver has seen it
                    enter(State.IDLE, time);
                }
                break;
            default:
                enter(State.IDLE, time);
                break;
        }
        moveGate();
    }

    /** After a reverse or a cut-short seat the balls sit too low, so push them up to the gate first. */
    private void startShooting(double time) {
        // Not if a ball is half way through a step: seating would push it on without counting.
        if (flywheel.running() && intake.unseated() && !intake.stepUnfinished()) {
            intake.startSeat(time);
            enter(State.SEATING, time);
        } else {
            enter(State.WAIT, time);
        }
    }

    /** With no speed sensor we can't see the wheel recover, so leave a fixed gap between shots. */
    private boolean tooSoon(double time) {
        return flywheel.inBackup() && time - shotAt < Tuning.BACKUP_GAP_S;
    }

    private void endFeed(double time) {
        shotAt = time;
        enter(State.CLOSING, time);
    }

    private void finishClosing(double time) {
        boolean stepRan = fed;
        fed = false;
        if (stepRan) {
            feeds++;
        }
        if (jammed) {
            enter(State.BLOCKED, time);
        } else if (!stepRan) {
            goRound(time);
        } else if (flywheel.running()) {
            intake.startSeat(time);
            enter(State.SEATING, time);
        } else {
            enter(State.IDLE, time);    // the flywheel was switched off: stop here
        }
    }

    /** Next ball if shoot is still held. */
    private void goRound(double time) {
        enter(held ? State.WAIT : State.IDLE, time);
    }

    /** Gives up shooting: gate closed now. The caller also stops the intake. */
    public void stop(double time) {
        held = false;
        fed = false;
        jammed = false;
        if (state != State.IDLE) {
            if (intake.feeding() || intake.seating()) {
                intake.stop(time);
            }
            enter(State.IDLE, time);
        }
        moveGate();
    }

    private void enter(State next, double time) {
        state = next;
        since = time;
    }

    private void moveGate() {
        gate.setPosition(gateOpen() ? Tuning.GATE_OPEN : Tuning.GATE_CLOSED);
    }

    public boolean gateOpen() {
        return state == State.OPENING || state == State.FEEDING;
    }

    /** True while the shooter is in charge of the intake. */
    public boolean busy() {
        return state != State.IDLE && state != State.BLOCKED;
    }

    public boolean blocked() {
        return state == State.BLOCKED;
    }

    /** Feed steps run since the OpMode started. */
    public int feeds() {
        return feeds;
    }

    /** Why the last shot went wrong, or "" if nothing did. */
    public String note() {
        return note;
    }

    public String status() {
        return String.format(Locale.US, "%s feeds=%d at=%.1f", state, feeds, since);
    }

    // ---- only for the bench test ----

    /** Sends the gate to any position, to find the open and closed values. */
    public void benchGate(double position) {
        gate.setPosition(position);
    }
}
