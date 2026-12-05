package org.firstinspires.ftc.teamcode.swerve;

import com.qualcomm.robotcore.eventloop.opmode.LinearOpMode;
import com.qualcomm.robotcore.eventloop.opmode.TeleOp;
import com.qualcomm.robotcore.hardware.Gamepad;
import com.qualcomm.robotcore.hardware.IMU;
import com.qualcomm.robotcore.util.ElapsedTime;

import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;

import java.util.ArrayList;
import java.util.List;

/**
 * Java port of the DanceSwerve blocks OpMode, for outreach: visitors drive
 * with a USB dance mat as gamepad 1, while a team member on gamepad 2 sets
 * the speed and can take over.
 *
 * <p>Dance mat (gamepad 1). The mat's arrows show up as buttons; on our mat:
 * <ul>
 *   <li>B: forward, A: back, X: left, Y: right (pressing two gives a diagonal)</li>
 *   <li>Left bumper: turn left, right bumper: turn right</li>
 * </ul>
 * Telemetry lists every gamepad 1 button that's held, so you can work out
 * how a different mat is wired.
 *
 * <p>Team member (gamepad 2):
 * <ul>
 *   <li>Left trigger: speed, from 0.1 up to 0.5 when pulled all the way</li>
 *   <li>Hold right trigger: take over. Left stick strafes, right stick turns,
 *       and the mat is ignored (LED blue; green while the mat drives)</li>
 *   <li>Y: reset the IMU heading</li>
 * </ul>
 */
@TeleOp(name = "Dance Swerve (Java)", group = "Swerve")
public class DanceSwerveTeleOp extends LinearOpMode {

    static final double MIN_SPEED = 0.1;
    static final double TRIGGER_THRESHOLD = 0.2;

    @Override
    public void runOpMode() {
        SwerveDrive swerve = new SwerveDrive(hardwareMap);
        IMU imu = SwerveDrive.initImu(hardwareMap);
        ElapsedTime runtime = new ElapsedTime();
        Boolean ledShowsOverride = null;

        telemetry.addData("Status", "Initialized");
        telemetry.addData("Calibration", swerve.getCalibration().source);
        telemetry.update();
        waitForStart();
        runtime.reset();

        while (opModeIsActive()) {
            if (gamepad2.y) {
                imu.resetYaw();
            }
            double maxSpeed = gamepad2.left_trigger > TRIGGER_THRESHOLD
                    ? gamepad2.left_trigger / 2 : MIN_SPEED;
            boolean override = gamepad2.right_trigger > 0.5;

            double vx = 0;
            double vy = 0;
            double omega = 0;
            if (override) {
                vx = gamepad2.left_stick_x * maxSpeed;
                vy = -gamepad2.left_stick_y * maxSpeed;
                omega = -gamepad2.right_stick_x * maxSpeed / 2;
                telemetry.addLine("Controller override");
            } else {
                // As in Blocks, if both of a pair are held, the second wins.
                if (gamepad1.a) vy = -maxSpeed;
                if (gamepad1.b) vy = maxSpeed;
                if (gamepad1.x) vx = -maxSpeed;
                if (gamepad1.y) vx = maxSpeed;
                if (gamepad1.left_bumper) omega = maxSpeed / 2;
                if (gamepad1.right_bumper) omega = -maxSpeed / 2;
                telemetry.addData("Mat", heldButtons(gamepad1));
            }

            if (ledShowsOverride == null || ledShowsOverride != override) {
                if (override) {
                    gamepad2.setLedColor(0, 0, 1, Gamepad.LED_DURATION_CONTINUOUS);
                } else {
                    gamepad2.setLedColor(0, 1, 0, Gamepad.LED_DURATION_CONTINUOUS);
                }
                ledShowsOverride = override;
            }

            swerve.drive(vx, vy, omega);

            telemetry.addData("Status", "Driving Run Time: " + runtime);
            telemetry.addData("Speed", "%4.2f", maxSpeed);
            telemetry.addData("Strafe", "%4.2f, %4.2f", vx, vy);
            telemetry.addData("Turn", "%4.2f", omega);
            telemetry.addData("Yaw", "%4.2f",
                    imu.getRobotYawPitchRollAngles().getYaw(AngleUnit.DEGREES));
            telemetry.update();
        }
    }

    /**
     * Every button held on a gamepad, by its Xbox-style name. (The SDK's
     * PlayStation names are the same buttons: cross is A, circle is B,
     * square is X, triangle is Y, share is back, options is start.)
     */
    static String heldButtons(Gamepad g) {
        List<String> held = new ArrayList<>();
        if (g.a) held.add("A");
        if (g.b) held.add("B");
        if (g.x) held.add("X");
        if (g.y) held.add("Y");
        if (g.dpad_up) held.add("dpad up");
        if (g.dpad_down) held.add("dpad down");
        if (g.dpad_left) held.add("dpad left");
        if (g.dpad_right) held.add("dpad right");
        if (g.left_bumper) held.add("left bumper");
        if (g.right_bumper) held.add("right bumper");
        if (g.left_trigger > TRIGGER_THRESHOLD) held.add("left trigger");
        if (g.right_trigger > TRIGGER_THRESHOLD) held.add("right trigger");
        if (g.back) held.add("back");
        if (g.start) held.add("start");
        if (g.guide) held.add("guide");
        if (g.left_stick_button) held.add("left stick button");
        if (g.right_stick_button) held.add("right stick button");
        if (g.touchpad) held.add("touchpad");
        if (Math.hypot(g.left_stick_x, g.left_stick_y) > TRIGGER_THRESHOLD) held.add("left stick");
        if (Math.hypot(g.right_stick_x, g.right_stick_y) > TRIGGER_THRESHOLD) held.add("right stick");
        if (held.isEmpty()) {
            return "(nothing)";
        }
        // Not String.join: Control Hubs run Android 7, which doesn't have it.
        StringBuilder sb = new StringBuilder();
        for (String name : held) {
            if (sb.length() > 0) sb.append(", ");
            sb.append(name);
        }
        return sb.toString();
    }
}
