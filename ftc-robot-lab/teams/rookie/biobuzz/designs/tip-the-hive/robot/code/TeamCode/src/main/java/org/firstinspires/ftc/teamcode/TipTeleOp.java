package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.eventloop.opmode.TeleOp;

/** Driver control. This only reads buttons and tells the mechanisms what is wanted. */
@TeleOp(name = "Hive TeleOp")
public class TipTeleOp extends OpMode {
    private Robot robot;
    private double startTime;

    @Override
    public void init() {
        robot = new Robot(hardwareMap);
        robot.stopAll(time);            // motors off, gate closed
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
        showScreen(elapsed);
    }

    private void readDriver() {
        // Stick up reads negative, so flip it.
        robot.drive.arcade(-gamepad1.left_stick_y, gamepad1.right_stick_x, gamepad1.left_bumper);

        if (gamepad1.aWasPressed()) {
            robot.flywheel.toggle(time);
        }
        if (gamepad1.dpadUpWasPressed()) {
            robot.flywheel.setTarget(robot.flywheel.target() + Tuning.RPM_STEP, time);
        }
        if (gamepad1.dpadDownWasPressed()) {
            robot.flywheel.setTarget(robot.flywheel.target() - Tuning.RPM_STEP, time);
        }
        if (gamepad1.bWasPressed()) {
            robot.intake.requestReverse();
        }
        robot.intake.setButtons(gamepad1.right_trigger > 0.5, gamepad1.right_bumper);
        robot.shooter.setHeld(gamepad1.right_bumper);
    }

    /** Presses made while X is held must not happen later. */
    private void forgetPresses() {
        gamepad1.aWasPressed();
        gamepad1.bWasPressed();
        gamepad1.dpadUpWasPressed();
        gamepad1.dpadDownWasPressed();
    }

    private void showScreen(double elapsed) {
        telemetry.addData("match", matchText(elapsed));
        robot.showScreen(telemetry);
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
