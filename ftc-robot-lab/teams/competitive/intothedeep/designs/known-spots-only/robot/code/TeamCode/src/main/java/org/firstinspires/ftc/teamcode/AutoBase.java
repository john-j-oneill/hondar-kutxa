package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;

/**
 * AUTO: the preload in the high basket, up to two more SAMPLES, then touch the LOW RUNG.
 * A list of steps, each with a time limit. Red and blue run the same numbers: the field is turned 180 degrees.
 */
abstract class AutoBase extends OpMode {
    private enum Step { LEAVE, RAISE, IN, DROP, OUT, FETCH, GRAB, CLOSE, BACK, LOWER_END, CROSS, APPROACH, TOUCH, DONE, STUCK }

    private final int marks;             // SPIKE MARK samples to fetch after the preload
    private Robot robot;
    private Step step = Step.LEAVE;
    private double stepStart, matchStart;
    private int fetched;
    private boolean entered, pushed, over, floatLift;

    AutoBase(int marks) {
        this.marks = marks;
    }

    @Override
    public void init() {
        blackboard.remove(Robot.ON_RUNG);
        robot = new Robot(hardwareMap, true);
        robot.hand.grip();
    }

    @Override
    public void start() {
        matchStart = time;
        stepStart = time;
        robot.read();
        robot.drive.start(mm(Tuning.START_X), mm(Tuning.START_Y), Tuning.START_H, time);
        robot.sup.start(true, false, time);
        robot.hand.update();
        robot.latch.update();
    }

    @Override
    public void loop() {
        robot.read();
        if (time - matchStart >= Tuning.AUTO_END) {
            end();
        } else {
            run();
            robot.update(time);
        }
        robot.show(telemetry);
        telemetry.addData("step", step);
        telemetry.update();
    }

    /** Out of time: everything unpowered, and no more steps. */
    private void end() {
        if (!over) {
            over = true;
            // The lift floats only onto the rung; anywhere else it would fall, so it brakes.
            floatLift = step == Step.APPROACH || step == Step.TOUCH || robot.lift.state == Lift.State.FLOATING;
            if (step == Step.APPROACH || step == Step.TOUCH) blackboard.put(Robot.ON_RUNG, Boolean.TRUE);
            if (step != Step.STUCK) step = Step.DONE;
        }
        robot.drive.off();
        robot.lift.off(floatLift);
        robot.arm.off();
    }

    private static double mm(double inches) { return inches * 25.4; }

    private static double corner() {
        return Tuning.FIELD_HALF - (Tuning.STUB_REACH + Tuning.STUB_OUT + Tuning.CORNER_HALF_WIDTH) / Math.sqrt(2) / 25.4;
    }

    private double markY() { return fetched == 0 ? Tuning.MARK1_Y : Tuning.MARK2_Y; }

    private void go(Step next) {
        step = next;
        stepStart = time;
        entered = false;
    }

    private void stuck() {
        robot.sup.stop(time);
        go(Step.STUCK);
    }

    private void drive(double x, double y, double heading, double speed, double limit) {
        robot.drive.moveTo(mm(x), mm(y), heading, speed, time, limit);
    }

    /** A point that only shapes the path: go on as soon as the robot is close. */
    private void pass(double x, double y, double heading, double limit) {
        robot.drive.passTo(mm(x), mm(y), heading, Tuning.AUTO_SPEED, time, limit);
    }

    /** Before each trip: is there a SAMPLE left, and time to score it and still reach the rung? */
    private void nextTrip() {
        boolean enoughTime = Tuning.AUTO_END - (time - matchStart) >= Tuning.TRIP_MIN;
        go(fetched < marks && enoughTime ? Step.FETCH : Step.LOWER_END);
    }

    private void run() {
        boolean first = !entered;
        entered = true;
        double t = time - stepStart;
        Drive d = robot.drive;
        Superstructure s = robot.sup;
        switch (step) {
            case LEAVE:
                if (first) pass(Tuning.CLEAR_X, Tuning.CLEAR_Y, Tuning.CLEAR_H, Tuning.LEAVE_S);
                else if (d.arrived) go(Step.RAISE);
                else if (t > Tuning.LEAVE_S) stuck();
                break;
            case RAISE: {
                if (first) {
                    pass(Tuning.PRE_X, Tuning.PRE_Y, Tuning.BASKET_H, Tuning.RAISE_S);
                    s.basket(time);
                    break;
                }
                boolean up = robot.lift.pos >= Tuning.RAISED_LIFT && robot.arm.pos >= Tuning.RAISED_ARM;
                if (d.arrived && up) go(Step.IN);
                else if (t > Tuning.RAISE_S) {
                    if (d.arrived) go(Step.LOWER_END);
                    else stuck();
                }
                break;
            }
            case IN:
                if (first) {
                    double past = Tuning.PUSH_IN / Math.sqrt(2);
                    drive(-corner() - past, corner() + past, Tuning.BASKET_H, Tuning.CREEP_SPEED, Tuning.IN_S);
                } else if (d.arrived || t > Tuning.IN_S) {
                    d.stopMove();
                    // Something in the way: keep the preload, and do not pretend to be somewhere else.
                    if (!d.arrived && d.distanceTo(mm(-corner()), mm(corner())) > mm(Tuning.CORNER_ACCEPT_IN)) {
                        go(Step.LOWER_END);
                        break;
                    }
                    // Both stubs are on the walls, so the position is known again.
                    d.setPosition(mm(-corner()), mm(corner()));
                    go(Step.DROP);
                }
                break;
            case DROP:
                if (first) {
                    robot.hand.setClosed(false, time);
                    s.holding = false;
                } else if (t >= Tuning.CLAW_S) {
                    go(Step.OUT);
                }
                break;
            case OUT:
                if (first) pass(Tuning.PRE_X, Tuning.PRE_Y, Tuning.BASKET_H, Tuning.OUT_S);
                else if (d.arrived) nextTrip();
                else if (t > Tuning.OUT_S) stuck();
                break;
            case FETCH:
                if (first) {
                    drive(Tuning.STANDOFF_X, markY(), Tuning.MARK_H, Tuning.AUTO_SPEED, Tuning.FETCH_S);
                    s.floor(time);
                } else if (d.arrived && robot.lift.pos <= Tuning.FETCH_LIFT && robot.arm.arrived()) {
                    go(Step.GRAB);
                } else if (t > Tuning.FETCH_S) {
                    stuck();
                }
                break;
            case GRAB:
                if (first) drive(Tuning.PICKUP_X, markY(), Tuning.MARK_H, Tuning.CREEP_SPEED, Tuning.GRAB_S);
                else if (d.arrived || t > Tuning.GRAB_S) {
                    d.stopMove();
                    go(Step.CLOSE);
                }
                break;
            case CLOSE:
                if (first) s.toggleClaw(time);     // the claw is open: this closes it, then lifts
                else if (!s.busy() && robot.lift.arrived()) go(Step.BACK);
                else if (t > Tuning.CLOSE_S) stuck();
                break;
            case BACK:
                if (first) {
                    pass(Tuning.STANDOFF_X, markY(), Tuning.MARK_H, Tuning.BRING_BACK_S);
                } else if (d.arrived) {
                    fetched++;
                    go(Step.RAISE);
                } else if (t > Tuning.BRING_BACK_S) {
                    stuck();
                }
                break;
            case LOWER_END:
                if (first) {
                    robot.hand.setClosed(true, time);
                    s.move(Tuning.TOUCH_LIFT, Tuning.TOUCH_ARM, true, time);
                    pass(Tuning.W1_X, Tuning.W1_Y, Tuning.BASKET_H, Tuning.LOWER_END_S);
                } else if (d.arrived && robot.lift.arrived()) {
                    go(Step.CROSS);
                } else if (t > Tuning.LOWER_END_S) {
                    stuck();
                }
                break;
            case CROSS:
                if (first) drive(Tuning.W2_X, Tuning.W2_Y, Tuning.RUNG_H, Tuning.AUTO_SPEED, Tuning.CROSS_S);
                else if (d.arrived) go(Step.APPROACH);
                else if (t > Tuning.CROSS_S) stuck();
                break;
            case APPROACH:
                if (first) {
                    drive(Tuning.W2_X, Tuning.TOUCH_Y + Tuning.STUB_OUT / 25.4 - Tuning.TOUCH_SQUARE,
                            Tuning.RUNG_H, Tuning.CREEP_SPEED, Tuning.APPROACH_S);
                } else if (d.arrived || t > Tuning.APPROACH_S) {
                    d.stopMove();
                    go(Step.TOUCH);
                }
                break;
            case TOUCH:
                if (first) {
                    robot.lift.floatDown(time);
                } else if (!pushed && t >= Tuning.TOUCH_SETTLE_S) {
                    if (robot.lift.pos > Tuning.TOUCH_STUCK_ABOVE) {
                        robot.lift.push(time);
                        pushed = true;
                    } else {
                        done();
                    }
                } else if (pushed && robot.lift.state == Lift.State.FLOATING) {
                    done();
                }
                break;
            default:
                break;
        }
    }

    private void done() {
        blackboard.put(Robot.ON_RUNG, Boolean.TRUE);
        go(Step.DONE);
    }
}
