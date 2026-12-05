package org.firstinspires.ftc.teamcode.swerve;

import com.acmerobotics.dashboard.config.Config;
import com.qualcomm.robotcore.eventloop.opmode.Autonomous;
import com.qualcomm.robotcore.eventloop.opmode.LinearOpMode;
import com.qualcomm.robotcore.hardware.IMU;
import com.qualcomm.robotcore.util.ElapsedTime;

import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;

import java.util.Locale;

/**
 * Runs through the drivetrain's moves on its own, with no gamepad, saying on
 * the Driver Station (and FTC Dashboard) what you should see at each step.
 * Meant for a robot on a box, wheels off the ground; on the floor it drives a
 * little way in each direction at low speed.
 *
 * <p>An Autonomous, as it needs no gamepad. It takes about 25 seconds, so it
 * finishes inside the Driver Station's 30-second autonomous timer.
 */
@Config("Swerve Self Test")
@Autonomous(name = "Swerve Self Test", group = "Swerve")
public class SwerveSelfTest extends LinearOpMode {

    public static double TEST_SPEED = 0.15;

    private static final class Step {
        final String name;
        final String expect;
        final double seconds;

        Step(String name, String expect, double seconds) {
            this.name = name;
            this.expect = expect;
            this.seconds = seconds;
        }
    }

    private static final Step[] STEPS = {
            new Step("Point forward", "All four wheels point straight ahead. Wheels don't spin.", 2.5),
            new Step("Point sideways", "All four wheels point straight left-right.", 2.5),
            new Step("Point for turning", "The wheels make a diamond, each at 45 degrees, "
                    + "ready to spin the robot on the spot.", 2.5),
            new Step("Drive forward", "All wheels point ahead and spin with their TOPS moving toward "
                    + "the FRONT of the robot.", 3),
            new Step("Drive right", "All wheels point sideways, tops moving toward the robot's RIGHT.", 3),
            new Step("Turn left on the spot", "Diamond pattern; seen from above, every wheel's top "
                    + "moves counter-clockwise round the robot.", 3),
            new Step("Arc left (dance mat corner)", "Starts like driving forward, then all wheels sweep "
                    + "round to the LEFT together at 45 degrees a second, still spinning.", 4),
            new Step("Arc right (dance mat corner)", "The same, sweeping to the RIGHT.", 4),
    };

    @Override
    public void runOpMode() {
        telemetry = Dashboard.wrap(telemetry);
        SwerveDrive swerve = new SwerveDrive(hardwareMap);
        DashboardMap map = new DashboardMap(swerve);
        IMU imu = SwerveDrive.initImu(hardwareMap);

        telemetry.addLine("SWERVE SELF TEST");
        telemetry.addLine();
        telemetry.addLine("Put the robot on a box so the wheels are off the ground. "
                + "No gamepad needed: press START and watch.");
        telemetry.addLine();
        telemetry.addData("Calibration", swerve.getCalibration().source);
        telemetry.update();
        waitForStart();
        imu.resetYaw();
        swerve.resetOdometry(0);

        ElapsedTime clock = new ElapsedTime();
        for (int i = 0; i < STEPS.length && opModeIsActive(); i++) {
            Step step = STEPS[i];
            clock.reset();
            double startHeading = imu.getRobotYawPitchRollAngles().getYaw(AngleUnit.DEGREES);
            while (opModeIsActive() && clock.seconds() < step.seconds) {
                double t = clock.seconds();
                double headingDeg = imu.getRobotYawPitchRollAngles().getYaw(AngleUnit.DEGREES);
                swerve.updateOdometry(headingDeg);
                switch (i) {
                    case 0: pointAll(swerve, Math.PI / 2); break;
                    case 1: pointAll(swerve, 0); break;
                    case 2: pointForTurning(swerve); break;
                    case 3: swerve.drive(0, TEST_SPEED, 0); break;
                    case 4: swerve.drive(TEST_SPEED, 0, 0); break;
                    case 5: swerve.drive(0, 0, TEST_SPEED); break;
                    case 6:
                        swerve.drive(DanceSwerveTeleOp.arcCommand(t, 1, startHeading, headingDeg, TEST_SPEED));
                        break;
                    default:
                        swerve.drive(DanceSwerveTeleOp.arcCommand(t, -1, startHeading, headingDeg, TEST_SPEED));
                        break;
                }

                telemetry.addLine(String.format(Locale.US, "STEP %d OF %d: %s  (%.1f s)",
                        i + 1, STEPS.length, step.name, step.seconds - t));
                telemetry.addLine();
                telemetry.addLine("You should see: " + step.expect);
                telemetry.addLine();
                for (int m = 0; m < swerve.moduleCount(); m++) {
                    SwerveModule module = swerve.module(m);
                    telemetry.addData(SwerveDrive.describe(m), "servo %.3f  power %5.2f",
                            module.getServoPosition(), module.getPower());
                }
                telemetry.addData("Heading", "%.1f", headingDeg);
                telemetry.update();
                map.update(headingDeg);
            }
            swerve.stop();
        }

        swerve.stop();
        while (opModeIsActive()) {
            telemetry.addLine("SELF TEST DONE");
            telemetry.addLine();
            telemetry.addLine("If a wheel pointed or spun the wrong way, run Calibrate Swerve. "
                    + "If the turning diamond looked wrong, check the motors and servos are in "
                    + "the right ports. Press stop, then init again to repeat.");
            telemetry.update();
        }
    }

    private static void pointAll(SwerveDrive swerve, double angleRad) {
        for (int i = 0; i < swerve.moduleCount(); i++) {
            swerve.module(i).steer(angleRad);
            swerve.module(i).setRawPower(0);
        }
    }

    private static void pointForTurning(SwerveDrive swerve) {
        for (int i = 0; i < swerve.moduleCount(); i++) {
            double[] p = SwerveDrive.MODULE_POSITIONS[i];
            swerve.module(i).steer(Math.atan2(p[0], -p[1]));
            swerve.module(i).setRawPower(0);
        }
    }
}
