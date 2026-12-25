package org.firstinspires.ftc.teamcode;

import com.qualcomm.hardware.lynx.LynxModule;
import com.qualcomm.hardware.rev.RevHubOrientationOnRobot;
import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.hardware.IMU;
import org.firstinspires.ftc.robotcore.external.Telemetry;
import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;

/** The whole robot: its mechanisms and heading sensor. Every OpMode builds one in init(). */
public class Robot {
    public final Drive drive;
    public final Intake intake;
    public final Flywheel flywheel;
    public final Shooter shooter;
    private final IMU imu;

    public Robot(HardwareMap hardwareMap) {
        // Read all the hub's sensors in one go, which makes every loop faster.
        for (LynxModule hub : hardwareMap.getAll(LynxModule.class)) {
            hub.setBulkCachingMode(LynxModule.BulkCachingMode.AUTO);
        }
        drive = new Drive(hardwareMap);
        intake = new Intake(hardwareMap);
        flywheel = new Flywheel(hardwareMap);
        shooter = new Shooter(hardwareMap, flywheel, intake);

        // Which way the Control Hub is mounted (from the build guide). Wrong values give wrong turns.
        imu = hardwareMap.get(IMU.class, "imu");
        imu.initialize(new IMU.Parameters(new RevHubOrientationOnRobot(
                RevHubOrientationOnRobot.LogoFacingDirection.RIGHT,
                RevHubOrientationOnRobot.UsbFacingDirection.UP)));
    }

    /** Call at PLAY: the direction the robot faces now becomes heading 0. */
    public void resetHeading() {
        imu.resetYaw();
    }

    /** Degrees turned since PLAY. Positive is to the left (counter-clockwise seen from above). */
    public double heading() {
        return imu.getRobotYawPitchRollAngles().getYaw(AngleUnit.DEGREES);
    }

    /** Call once every loop. It never waits. */
    public void update(double time) {
        flywheel.update(time);
        shooter.update(time);                   // before the intake, because it may start a feed step
        intake.update(time, shooter.busy());
        drive.update(time);
    }

    /** Everything off and gate closed, right now. */
    public void stopAll(double time) {
        drive.stop();
        flywheel.off(time);
        shooter.stop(time);
        intake.stop(time);
    }

    public void showScreen(Telemetry telemetry) {
        telemetry.addData("flywheel", flywheel.status());
        telemetry.addData("shooter", shooter.status());
        telemetry.addData("intake", intake.status());
        telemetry.addData("gate", shooter.gateOpen() ? "OPEN" : "CLOSED");
        telemetry.addData("drive", drive.status());
    }
}
