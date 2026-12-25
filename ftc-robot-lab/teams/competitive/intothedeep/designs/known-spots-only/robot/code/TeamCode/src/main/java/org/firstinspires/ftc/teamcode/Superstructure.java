package org.firstinspires.ftc.teamcode;

/** Poses and button sequences for lift, arm, claw and latch, and the rules that need two of them. */
final class Superstructure {
    enum Pose { START, FLOOR, WALL, CHAMBER, BASKET, HANG_UP, HANGING, HUNG, HOMING }

    private enum Step {
        NONE, CLOSING, LIFTING, OPENING, RELEASING, SNAPPED, BACKING,
        HOME_LIFT, HOME_ARM, HOME_PARK, HOME_DOWN, LEAVING_RUNG, LATCHING
    }

    private final Drive drive;
    private final Lift lift;
    private final Arm arm;
    private final Hand hand;
    private final Latch latch;
    Pose pose = Pose.START;
    String warn = "";
    boolean holding;                 // the claw has a game piece: do not open it unasked
    private Step step = Step.NONE;
    private double stepStart;
    private boolean armPending;
    private double armNext, armAt;
    private boolean armStallDone;
    private double armBadSince = -1;
    private boolean backPressed;

    Superstructure(Drive drive, Lift lift, Arm arm, Hand hand, Latch latch) {
        this.drive = drive;
        this.lift = lift;
        this.arm = arm;
        this.hand = hand;
        this.latch = latch;
    }

    boolean busy() { return step != Step.NONE; }

    /** While true the drivers' sticks must be ignored. */
    boolean leavingRung() { return step == Step.LEAVING_RUNG; }

    void start(boolean preload, boolean onRung, double time) {
        holding = preload;
        hand.start(time);
        // On the rung the wrist stays where AUTO left it: turning it there would catch the rung.
        hand.wristB = onRung;
        latch.release();
        lift.goTo(onRung ? lift.pos + Tuning.RUNG_RAISE : lift.pos, time);
        arm.goTo(arm.pos, time);
        if (onRung) begin(Step.LEAVING_RUNG, time);
    }

    private void begin(Step s, double time) {
        step = s;
        stepStart = time;
    }

    private void cancelSequence(double time) {
        if (step == Step.BACKING) drive.stopMove();
        if (step == Step.HOME_ARM) arm.holdHere(time);
        if (step == Step.HOME_DOWN) lift.holdHere(time);
        step = Step.NONE;
    }

    private boolean hanging() { return pose == Pose.HANGING || pose == Pose.HUNG; }

    /** Lift starts now, the arm ARM_DELAY_S later. */
    private void setPose(Pose p, double liftMm, double armDeg, boolean wristB, double time) {
        cancelSequence(time);
        pose = p;
        warn = "";
        armStallDone = false;
        armBadSince = -1;
        move(liftMm, armDeg, wristB, time);
    }

    /** Also used by AUTO for the rung, which is not one of the drivers' poses. */
    void move(double liftMm, double armDeg, boolean wristB, double time) {
        lift.goTo(liftMm, time);
        armNext = armDeg;
        armAt = time + Tuning.ARM_DELAY_S;
        armPending = true;
        hand.wristB = wristB;
    }

    void floor(double time) {
        if (hanging()) return;
        if (!holding) hand.setClosed(false, time);
        setPose(Pose.FLOOR, Tuning.FLOOR_LIFT, Tuning.FLOOR_ARM, false, time);
    }

    void wall(double time) {
        if (!hanging()) setPose(Pose.WALL, Tuning.WALL_LIFT, Tuning.WALL_ARM, true, time);
    }

    void chamber(double time) {
        if (!hanging()) setPose(Pose.CHAMBER, Tuning.CHAMBER_LIFT, Tuning.CHAMBER_ARM, true, time);
    }

    void basket(double time) {
        if (!hanging()) setPose(Pose.BASKET, Tuning.BASKET_LIFT, Tuning.BASKET_ARM, false, time);
    }

    void hangUp(double time) {
        if (!hanging()) setPose(Pose.HANG_UP, Tuning.HANG_LIFT, Tuning.HANG_ARM, false, time);
    }

    void toggleClaw(double time) {
        if (hanging() || pose == Pose.HOMING) return;
        cancelSequence(time);
        if (!hand.wantClosed) {
            hand.setClosed(true, time);
            holding = true;
            begin(Step.CLOSING, time);
        } else {
            open(time);
        }
    }

    private void open(double time) {
        if (pose == Pose.FLOOR && lift.pos > Tuning.FLOOR_LIFT + Tuning.LIFT_TOL) {
            // Open jaws hit the decks, so go down first.
            lift.goTo(Tuning.FLOOR_LIFT, time);
            begin(Step.OPENING, time);
        } else {
            hand.setClosed(false, time);
            holding = false;
        }
    }

    void score(double time) {
        if (hanging()) return;
        if (pose == Pose.CHAMBER) {
            if (step == Step.SNAPPED) {
                release(time);
            } else if (step == Step.NONE) {
                lift.goTo(Tuning.CHAMBER_SNAP, time);
                begin(Step.SNAPPED, time);
            }
        } else if (pose == Pose.BASKET && step == Step.NONE) {
            release(time);
        } else if (pose == Pose.FLOOR) {
            cancelSequence(time);
            open(time);
        }
    }

    private void release(double time) {
        hand.setClosed(false, time);
        holding = false;
        begin(Step.RELEASING, time);
    }

    void nudge(double mm, double time) {
        if (hanging() || pose == Pose.HOMING) return;
        boolean stopped = lift.state == Lift.State.STALLED;
        lift.goTo((stopped ? lift.pos : lift.target) + mm, time);
    }

    void rezero(double time) {
        if (hanging()) return;
        setPose(Pose.HOMING, Tuning.HOME_LIFT, arm.pos, hand.wristB, time);
        armPending = false;
        arm.holdHere(time);
        begin(Step.HOME_LIFT, time);
    }

    /** Lift and latch for the hang. Only from HANG UP with both joints there. */
    void hang(double time) {
        if (pose != Pose.HANG_UP || armPending || !lift.arrived() || !arm.arrived()) return;
        cancelSequence(time);
        pose = Pose.HANGING;
        warn = "";
        drive.floatWheels();
        lift.hang(time);
        begin(Step.LATCHING, time);
    }

    /** Back button. A second press, with nothing else pressed between, pulls the latch. */
    void cancel(double time) {
        if (backPressed) latch.release();
        backPressed = true;
        stop(time);
    }

    void otherButton() { backPressed = false; }

    /** Every sequence and move ends; lift and arm hold where they are. */
    void stop(double time) {
        step = Step.NONE;
        armPending = false;
        drive.halt();
        lift.holdHere(time);
        arm.holdHere(time);
    }

    private void fail(String why) {
        warn = why;
        step = Step.NONE;
    }

    private void advance(double time) {
        switch (step) {
            case CLOSING:
                if (time - stepStart < Tuning.CLAW_S) break;
                step = Step.NONE;
                if (pose == Pose.FLOOR) {
                    lift.goTo(Tuning.FLOOR_LIFTED, time);
                } else if (pose == Pose.WALL) {
                    lift.goTo(Tuning.WALL_LIFTED, time);
                    begin(Step.LIFTING, time);
                }
                break;
            case LIFTING:
                if (lift.arrived()) {
                    drive.back(Tuning.WALL_BACK, time);
                    begin(Step.BACKING, time);
                } else if (lift.state == Lift.State.STALLED || time - stepStart > Tuning.LIFT_MOVE_S) {
                    step = Step.NONE;
                }
                break;
            case OPENING:
                if (lift.arrived()) {
                    hand.setClosed(false, time);
                    holding = false;
                    step = Step.NONE;
                } else if (lift.state == Lift.State.STALLED || time - stepStart > Tuning.LIFT_MOVE_S) {
                    step = Step.NONE;
                }
                break;
            case RELEASING:
                if (time - stepStart < Tuning.CLAW_S) break;
                if (pose == Pose.CHAMBER) {
                    lift.goTo(Tuning.CHAMBER_LIFT, time);
                    drive.back(Tuning.CHAMBER_BACK, time);
                } else {
                    drive.back(Tuning.BASKET_BACK, time);
                }
                begin(Step.BACKING, time);
                break;
            case BACKING:
                if (drive.state == Drive.State.MOVING) break;
                step = Step.NONE;
                // Only lower from the basket if the robot really got clear of it.
                if (pose == Pose.BASKET && drive.arrived) floor(time);
                break;
            case HOME_LIFT:
                if (lift.arrived()) {
                    arm.home(time);
                    begin(Step.HOME_ARM, time);
                } else if (lift.state == Lift.State.STALLED) {
                    fail("HOME FAILED");
                }
                break;
            case HOME_ARM:
                if (arm.state == Arm.State.HOLD) {
                    arm.goTo(Tuning.ARM_HOME_PARK, time);
                    begin(Step.HOME_PARK, time);
                } else if (arm.state == Arm.State.STALLED) {
                    fail("HOME FAILED");
                }
                break;
            case HOME_PARK:
                if (arm.arrived()) {
                    lift.home(time);
                    begin(Step.HOME_DOWN, time);
                } else if (arm.state == Arm.State.STALLED) {
                    fail("HOME FAILED");
                }
                break;
            case HOME_DOWN:
                if (lift.state == Lift.State.HOLD) {
                    step = Step.NONE;
                    floor(time);
                } else if (lift.state == Lift.State.STALLED) {
                    fail("HOME FAILED");
                }
                break;
            case LEAVING_RUNG:
                if (lift.arrived() || lift.state == Lift.State.STALLED || time - stepStart > Tuning.RUNG_RAISE_S) step = Step.NONE;
                break;
            case LATCHING:
                if (lift.state == Lift.State.STALLED) {
                    step = Step.NONE;
                } else if (lift.state == Lift.State.HOLD_HANG) {
                    if (!latch.in) {
                        latch.close(lift.pressed, lift.pos);
                        stepStart = time;
                        // Sensor or height disagrees: keep holding the robot, and say so.
                        if (!latch.in) warn = "LIFT TIMEOUT";
                    } else if (time - stepStart >= Tuning.LATCH_S) {
                        lift.off();
                        pose = Pose.HUNG;
                        step = Step.NONE;
                    }
                }
                break;
            default:
                break;
        }
    }

    /** Once a loop, after the sensors are read and the buttons handled. */
    void update(double time) {
        if (armPending && time >= armAt) {
            armPending = false;
            arm.goTo(armNext, time);
        }
        advance(time);

        // An arm that cannot finish its swing at the CHAMBER is caught on the pipe: stop, and lift off it.
        if (pose == Pose.CHAMBER && !armPending && !armStallDone) {
            boolean off = Math.abs(arm.pos - arm.aim) > Tuning.ARM_CHAMBER_ERR_DEG && arm.still();
            if (!off) armBadSince = -1;
            else if (armBadSince < 0) armBadSince = time;
            if (arm.state == Arm.State.STALLED || (armBadSince >= 0 && time - armBadSince >= Tuning.ARM_STALL_S)) {
                armStallDone = true;
                step = Step.NONE;
                arm.stall("ARM STALL", time);
                drive.halt();
                lift.goTo(Tuning.CHAMBER_LIFT, time);
            }
        }

        double lo = Tuning.LIFT_MIN, hi = Tuning.LIFT_MAX;
        // Jaw guard: closed wherever the lift is, or will pass, level with the decks.
        double goal = lift.goal();
        boolean crosses = Math.min(lift.pos, goal) <= Tuning.JAW_HIGH && Math.max(lift.pos, goal) >= Tuning.JAW_LOW;
        hand.guard(crosses, time);
        if (crosses && !hand.closedFor(Tuning.CLAW_S, time)) {
            if (lift.pos > Tuning.JAW_HIGH) lo = Tuning.JAW_HIGH + Tuning.JAW_WAIT_ABOVE;
            else if (lift.pos < Tuning.JAW_LOW) hi = Tuning.JAW_LOW - Tuning.JAW_WAIT_BELOW;
            else { lo = lift.pos; hi = lift.pos; }
        }
        // Floor interlock: with the arm low the lift waits, and with the lift low the arm comes up.
        if (arm.pos < Tuning.ARM_SAFE_LOW - Tuning.ARM_TOL / 2) lo = Math.max(lo, Tuning.ARM_LOW_MIN_LIFT + Tuning.ARM_FLOOR_MARGIN);
        boolean liftLow = lift.pos < Tuning.ARM_LOW_MIN_LIFT || (lift.goal() < Tuning.ARM_LOW_MIN_LIFT && !armPending);

        lift.update(time, lo, hi);
        arm.update(time, liftLow ? Tuning.ARM_SAFE_LOW : -360, pose == Pose.CHAMBER ? 1 : Tuning.ARM_POWER);
        hand.update();
        latch.update();

        if (lift.fault != null) warn = lift.fault;
        if (arm.fault != null) warn = arm.fault;
        lift.fault = null;
        arm.fault = null;
    }
}
