package org.firstinspires.ftc.teamcode.swerve;

import com.qualcomm.hardware.rev.RevHubOrientationOnRobot;
import com.qualcomm.robotcore.eventloop.opmode.LinearOpMode;
import com.qualcomm.robotcore.eventloop.opmode.TeleOp;
import com.qualcomm.robotcore.hardware.Gamepad;
import com.qualcomm.robotcore.hardware.IMU;
import com.qualcomm.robotcore.util.ElapsedTime;

import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;

/**
 * Java port of the FullSwerve_v1 blocks OpMode. Driven from gamepad 2.
 *
 * <ul>
 *   <li>Left stick: strafe. Right stick X: turn.</li>
 *   <li>Hold left trigger: fast mode (0.5 instead of 0.1).</li>
 *   <li>Hold right trigger: field-centric. The left stick strafes relative to
 *       the field and the right stick points the robot (LED blue; green
 *       otherwise).</li>
 *   <li>Y: reset the IMU heading.</li>
 * </ul>
 */
@TeleOp(name = "FullSwerve (Java)", group = "Swerve")
public class FullSwerveTeleOp extends LinearOpMode {

    static final double SLOW_SPEED = 0.1;
    static final double FAST_SPEED = 0.5;
    static final double HEADING_KP = 0.01;
    static final double STICK_DEADBAND = 0.1;

    /**
     * In field-centric mode, the robot turns so its heading matches the right
     * stick's angle. As in the blocks version, heading 0 is how the robot
     * faced when the IMU was reset, and stick angle 0 is pushing right. So
     * pushing the stick right keeps the robot facing its starting direction,
     * and pushing it up turns the robot 90 degrees left. Set this to -90 to
     * make the front of the robot point where the stick points instead.
     */
    static final double STICK_TO_HEADING_OFFSET_DEG = 0;

    @Override
    public void runOpMode() {
        SwerveDrive swerve = new SwerveDrive(hardwareMap);

        IMU imu = hardwareMap.get(IMU.class, "imu");
        imu.initialize(new IMU.Parameters(new RevHubOrientationOnRobot(
                RevHubOrientationOnRobot.LogoFacingDirection.UP,
                RevHubOrientationOnRobot.UsbFacingDirection.FORWARD)));

        ElapsedTime runtime = new ElapsedTime();
        double targetHeadingDeg = 0;
        Boolean ledShowsFieldCentric = null;

        telemetry.addData("Status", "Initialized");
        telemetry.addData("Calibration", swerve.getCalibration().source);
        telemetry.update();
        waitForStart();
        runtime.reset();

        while (opModeIsActive()) {
            if (gamepad2.y) {
                imu.resetYaw();
            }
            double headingDeg = imu.getRobotYawPitchRollAngles().getYaw(AngleUnit.DEGREES);
            double maxSpeed = gamepad2.left_trigger > 0.5 ? FAST_SPEED : SLOW_SPEED;
            boolean fieldCentric = gamepad2.right_trigger > 0.5;

            // Sticks, with up = +y.
            double leftX = gamepad2.left_stick_x;
            double leftY = -gamepad2.left_stick_y;
            double rightX = gamepad2.right_stick_x;
            double rightY = -gamepad2.right_stick_y;

            double vx;
            double vy;
            double omega;
            if (fieldCentric) {
                if (Math.hypot(rightX, rightY) >= STICK_DEADBAND) {
                    targetHeadingDeg = Math.toDegrees(Math.atan2(rightY, rightX))
                            + STICK_TO_HEADING_OFFSET_DEG;
                }
                omega = HeadingController.turnSpeed(targetHeadingDeg, headingDeg,
                        HEADING_KP, maxSpeed / 2);

                double magnitude = Math.hypot(leftX, leftY);
                if (magnitude >= STICK_DEADBAND) {
                    // Rotate the field-relative stick direction into the robot frame.
                    double angle = Math.atan2(leftY, leftX) - Math.toRadians(headingDeg);
                    vx = Math.cos(angle) * magnitude * maxSpeed;
                    vy = Math.sin(angle) * magnitude * maxSpeed;
                } else {
                    vx = 0;
                    vy = 0;
                }
            } else {
                vx = leftX * maxSpeed;
                vy = leftY * maxSpeed;
                omega = -rightX * maxSpeed / 2;
            }

            if (ledShowsFieldCentric == null || ledShowsFieldCentric != fieldCentric) {
                if (fieldCentric) {
                    gamepad2.setLedColor(0, 0, 1, Gamepad.LED_DURATION_CONTINUOUS);
                } else {
                    gamepad2.setLedColor(0, 1, 0, Gamepad.LED_DURATION_CONTINUOUS);
                }
                ledShowsFieldCentric = fieldCentric;
            }

            swerve.drive(vx, vy, omega);

            telemetry.addData("Status", "Driving Run Time: " + runtime);
            telemetry.addData("Mode", fieldCentric ? "field-centric" : "robot-centric");
            telemetry.addData("Strafe", "%4.2f, %4.2f", vx, vy);
            telemetry.addData("Turn", "%4.2f", omega);
            telemetry.addData("Yaw", "%4.2f", headingDeg);
            for (int i = 0; i < swerve.moduleCount(); i++) {
                SwerveModule m = swerve.module(i);
                telemetry.addData("Module " + i, "servo %4.2f  power %5.2f",
                        m.getServoPosition(), m.getPower());
            }
            telemetry.update();
        }
    }
}
