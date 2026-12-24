package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.eventloop.opmode.TeleOp;

/** Driver control. This only reads buttons and tells the mechanisms what is wanted. */
@TeleOp(name = "Hive TeleOp")
public class TipTeleOp extends OpMode {
    private Robot robot;
    private double startTime;
    private String buzz = "";           // the last buzz, also shown on the screen
    private boolean readyBuzzDue;       // one "ready" buzz per switch-on or speed change
    private boolean wasBlocked;
    private boolean wasFailed;
    private boolean parkBuzzed;

    @Override
    public void init() {
        robot = new Robot(hardwareMap);
        // Nothing is sent to the servo here: the robot must be still between AUTO and TeleOp.
        // The first loop() closes the gate.
        telemetry.addData("match", "ready: press PLAY");
        telemetry.update();
    }

    @Override
    public void start() {
        startTime = time;
        robot.resetHeading();
        robot.drive.update(time);       // starts the drive's clock
        gamepad1.resetEdgeDetection();  // forget buttons pressed before PLAY
    }

    @Override
    public void loop() {
        double elapsed = time - startTime;
        if (Tuning.TELEOP_S > 0 && elapsed >= Tuning.TELEOP_S) {
            robot.stopAll(time);        // the match is over: buttons do nothing
        } else if (gamepad1.x) {
            robot.stopAll(time);
            forgetPresses();
        } else {
            readDriver();
        }
        robot.update(time);
        if (Tuning.TELEOP_S <= 0 || elapsed < Tuning.TELEOP_S) {
            buzzDriver(elapsed);
        }
        showScreen(elapsed);
    }

    private void readDriver() {
        // Stick up reads negative, so flip it.
        robot.drive.arcade(-gamepad1.left_stick_y, gamepad1.right_stick_x, gamepad1.left_bumper);

        if (gamepad1.aWasPressed()) {
            robot.flywheel.toggle(time);
            readyBuzzDue = true;
        }
        if (gamepad1.yWasPressed()) {
            robot.flywheel.backup(time);
            readyBuzzDue = true;
        }
        if (gamepad1.dpadUpWasPressed()) {
            changeSpeed(Tuning.RPM_STEP);
        }
        if (gamepad1.dpadDownWasPressed()) {
            changeSpeed(-Tuning.RPM_STEP);
        }
        if (gamepad1.bWasPressed()) {
            robot.intake.requestReverse();
        }
        robot.intake.setButtons(gamepad1.right_trigger > 0.5, gamepad1.right_bumper);
        robot.shooter.setHeld(gamepad1.right_bumper);
    }

    private void changeSpeed(int rpm) {
        double before = robot.flywheel.target();
        robot.flywheel.setTarget(before + rpm, time);
        if (robot.flywheel.target() != before) {
            readyBuzzDue = true;
        }
    }

    /** Presses made while X is held must not happen later. */
    private void forgetPresses() {
        gamepad1.aWasPressed();
        gamepad1.bWasPressed();
        gamepad1.yWasPressed();
        gamepad1.dpadUpWasPressed();
        gamepad1.dpadDownWasPressed();
    }

    /** The driver watches the field, not the screen, so tell them through the gamepad. */
    private void buzzDriver(double elapsed) {
        boolean ready = robot.flywheel.ready();
        boolean blocked = robot.shooter.blocked();
        boolean failed = robot.flywheel.failed();
        // Not after every shot: the wheel dips and recovers each time.
        if (ready && readyBuzzDue) {
            readyBuzzDue = false;
            gamepad1.rumbleBlips(1);
            buzz = "1 short";
        }
        if ((blocked && !wasBlocked) || (failed && !wasFailed)) {
            gamepad1.rumble(800);
            buzz = "1 long";
        }
        if (Tuning.TELEOP_S > 0 && elapsed >= Tuning.PARK_WARN_S && !parkBuzzed) {
            parkBuzzed = true;
            gamepad1.rumbleBlips(3);
            buzz = "3 short";
        }
        wasBlocked = blocked;
        wasFailed = failed;
    }

    private void showScreen(double elapsed) {
        telemetry.addData("match", matchText(elapsed));
        robot.showScreen(telemetry);
        if (!buzz.isEmpty()) {
            telemetry.addData("buzz", buzz);
        }
        if (!robot.shooter.note().isEmpty()) {
            telemetry.addData("note", robot.shooter.note());
        }
        telemetry.update();
    }

    private String matchText(double elapsed) {
        if (Tuning.TELEOP_S <= 0) {
            return "PRACTICE";
        }
        if (elapsed >= Tuning.TELEOP_S) {
            return "ENDED";
        }
        int left = (int) Math.ceil(Tuning.TELEOP_S - elapsed - 1e-6);
        String text = left + " s left";
        return elapsed >= Tuning.PARK_WARN_S ? "PARK NOW " + text : text;
    }

    @Override
    public void stop() {
        if (robot != null) {
            robot.stopAll(time);
        }
    }
}
