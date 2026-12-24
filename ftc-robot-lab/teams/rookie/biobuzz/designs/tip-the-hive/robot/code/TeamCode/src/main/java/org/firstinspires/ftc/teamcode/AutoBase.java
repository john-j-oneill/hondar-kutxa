package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.util.Range;
import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;

/**
 * AUTO: a list of steps, run one after another.
 *
 * Blue is red turned half way round the field, and headings are measured from where the robot starts,
 * so both alliances run exactly the same list. Only the name on the screen differs.
 *
 * During INIT, dpad down picks SHOOT ONLY (stop after shooting); dpad up picks SHOOT + PARK.
 *
 * Start: back of the robot against your wall (red: X -12.75, blue: X +12.75), 4 balls loaded, gate closed.
 */
public abstract class AutoBase extends OpMode {
    private enum Kind { DRIVE, SHOOT, TURN, STOP }

    private static final class Step {
        final Kind kind;
        final double inches;    // how far, for DRIVE
        final double heading;   // degrees from the start direction, positive is left
        final double limit;     // seconds

        Step(Kind kind, double inches, double heading, double limit) {
            this.kind = kind;
            this.inches = inches;
            this.heading = heading;
            this.limit = limit;
        }
    }

    private static final Step[] STEPS = {
        new Step(Kind.DRIVE, 19, 0, 3.5),       // out from the wall
        new Step(Kind.SHOOT, 0, 0, 12),
        new Step(Kind.TURN, 0, 47, 3),
        new Step(Kind.DRIVE, 37, 47, 5.5),      // round the side of the HIVE
        new Step(Kind.TURN, 0, 0, 3),
        new Step(Kind.DRIVE, 52, 0, 7),
        new Step(Kind.TURN, 0, 69, 3),
        new Step(Kind.DRIVE, 11, 69, 3),        // into the LOADING ZONE
        new Step(Kind.STOP, 0, 0, 1),
    };

    private Robot robot;
    private boolean shootOnly;
    private double startTime;
    private int step;
    private double stepStart;
    private double settleUntil;         // above 0 while pausing after a move
    private boolean finished;
    private String result = "";

    // For the DRIVE and TURN steps.
    private int leftStart;
    private int rightStart;
    private int leftSeen;
    private int rightSeen;
    private double leftSeenAt;
    private double rightSeenAt;

    /** "RED" or "BLUE". */
    protected abstract String alliance();

    @Override
    public void init() {
        robot = new Robot(hardwareMap);
        robot.drive.useSpeedControl();
        robot.stopAll(time);            // motors off, gate closed to hold the loaded balls
        showScreen();
    }

    @Override
    public void init_loop() {
        if (gamepad1.dpad_up) {
            shootOnly = false;
        } else if (gamepad1.dpad_down) {
            shootOnly = true;
        }
        showScreen();
    }

    @Override
    public void start() {
        startTime = time;
        robot.resetHeading();
        robot.drive.update(time);       // reads the encoders and starts the drive's clock
        robot.flywheel.on(time);        // spin up while driving to the shooting spot
        begin(0);
    }

    @Override
    public void loop() {
        if (!finished) {
            if (time - startTime >= Tuning.AUTO_STOP_S) {
                finish("ABORTED TIMEOUT");
            } else if (settleUntil > 0) {
                if (time >= settleUntil) {
                    begin(step + 1);
                }
            } else {
                runStep();
            }
        }
        robot.update(time);
        showScreen();
    }

    private void begin(int number) {
        step = number;
        stepStart = time;
        settleUntil = 0;
        leftStart = robot.drive.leftCounts();
        rightStart = robot.drive.rightCounts();
        leftSeen = leftStart;
        rightSeen = rightStart;
        leftSeenAt = time;
        rightSeenAt = time;
        if (STEPS[step].kind == Kind.STOP) {
            finish("DONE");
        }
    }

    private void runStep() {
        Step now = STEPS[step];
        if (now.kind == Kind.SHOOT) {
            shoot(now);
        } else if (time - stepStart >= now.limit) {
            finish("ABORTED TIMEOUT");  // we no longer know where we are, so don't drive on
        } else if (stuck() || offCourse(now)) {
            finish("ABORTED STUCK");
        } else if (now.kind == Kind.DRIVE) {
            driveStraight(now);
        } else {
            turn(now);
        }
    }

    /** A failed shot is not a reason to stay put: give up on it and drive the route. */
    private void shoot(Step now) {
        boolean enough = robot.shooter.feeds() >= Tuning.AUTO_FEEDS;
        boolean done = enough && !robot.shooter.busy();     // let the last step finish tidily
        boolean failed = robot.flywheel.failed() || robot.shooter.blocked() || time - stepStart >= now.limit;
        if (done || failed) {
            robot.shooter.stop(time);
            // A FAILED flywheel already has no power. Leave it, so the screen still says what happened.
            if (!robot.flywheel.failed()) {
                robot.flywheel.off(time);
            }
            if (shootOnly) {
                finish("DONE");         // we left the wall on the way here, so just stay
            } else {
                begin(step + 1);
            }
        } else {
            robot.shooter.setHeld(!enough);
        }
    }

    private void driveStraight(Step now) {
        double leftMoved = robot.drive.leftCounts() - leftStart;
        double rightMoved = robot.drive.rightCounts() - rightStart;
        double remaining = now.inches - (leftMoved + rightMoved) / 2 / Tuning.COUNTS_PER_INCH;
        if (remaining <= 0) {
            settle();
            return;
        }
        double fraction = Math.min(1, remaining / Tuning.SLOWDOWN_IN);
        double power = Tuning.AUTO_MIN_POWER + (Tuning.AUTO_POWER - Tuning.AUTO_MIN_POWER) * fraction;
        // Steer back to the heading. Neither side is ever pushed backwards or over AUTO_POWER.
        double steer = Range.clip(Tuning.HEADING_KP * headingError(now.heading), -power, power);
        robot.drive.setPowers(Math.min(power - steer, Tuning.AUTO_POWER), Math.min(power + steer, Tuning.AUTO_POWER));
    }

    private void turn(Step now) {
        double error = headingError(now.heading);
        if (Math.abs(error) <= Tuning.TURN_TOL_DEG) {
            settle();
            return;
        }
        double size = Range.clip(Tuning.TURN_KP * Math.abs(error), Tuning.TURN_MIN, Tuning.TURN_MAX);
        double power = error > 0 ? size : -size;    // positive turns left
        robot.drive.setPowers(-power, power);
    }

    /** Degrees we still need to turn left, from -180 to 180. */
    private double headingError(double wanted) {
        return AngleUnit.normalizeDegrees(wanted - robot.heading());
    }

    /** True if a powered wheel hasn't moved for STALL_S seconds (blocked, or its encoder is unplugged). */
    private boolean stuck() {
        int left = robot.drive.leftCounts();
        int right = robot.drive.rightCounts();
        // A side with almost no power is allowed to stand still.
        if (Math.abs(left - leftSeen) >= Tuning.STALL_COUNTS || Math.abs(robot.drive.leftPower()) < 0.05) {
            leftSeen = left;
            leftSeenAt = time;
        }
        if (Math.abs(right - rightSeen) >= Tuning.STALL_COUNTS || Math.abs(robot.drive.rightPower()) < 0.05) {
            rightSeen = right;
            rightSeenAt = time;
        }
        return time - leftSeenAt >= Tuning.STALL_S || time - rightSeenAt >= Tuning.STALL_S;
    }

    /**
     * A drive encoder that comes unplugged makes its wheel run flat out, and steering then takes that side's
     * power away, so stuck() can't see it. The robot swinging off its heading gives it away.
     */
    private boolean offCourse(Step now) {
        return now.kind == Kind.DRIVE && Math.abs(headingError(now.heading)) > Tuning.OFF_COURSE_DEG;
    }

    private void settle() {
        robot.drive.stop();
        settleUntil = time + Tuning.SETTLE_S;
    }

    private void finish(String how) {
        finished = true;
        result = how;
        robot.stopAll(time);
    }

    private void showScreen() {
        telemetry.addData("alliance", alliance());
        telemetry.addData("plan", shootOnly ? "SHOOT ONLY" : "SHOOT + PARK");
        String doing = (step + 1) + "/" + STEPS.length + " " + STEPS[step].kind;
        telemetry.addData("auto", finished ? result : doing);
        robot.showScreen(telemetry);
        if (!robot.shooter.note().isEmpty()) {
            telemetry.addData("note", robot.shooter.note());
        }
        telemetry.update();
    }

    @Override
    public void stop() {
        if (robot != null) {
            robot.stopAll(time);
        }
    }
}
