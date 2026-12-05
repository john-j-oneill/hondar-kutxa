package org.firstinspires.ftc.teamcode.swerve;

import com.qualcomm.robotcore.eventloop.opmode.Autonomous;
import com.qualcomm.robotcore.eventloop.opmode.LinearOpMode;
import com.qualcomm.robotcore.hardware.IMU;
import com.qualcomm.robotcore.util.ElapsedTime;

import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;

import java.util.Locale;

/**
 * Plays back a drive recorded with Record Auto. Choose the slot with the
 * D-pad during init, on either gamepad.
 */
@Autonomous(name = "Replay Auto", group = "Swerve", preselectTeleOp = "FullSwerve (Java)")
public class ReplayAuto extends LinearOpMode {

    /** Extra turn per degree the robot is off the recorded heading. */
    static final double HEADING_KP = 0.01;
    static final double HEADING_CORRECTION_LIMIT = 0.3;

    @Override
    public void runOpMode() {
        SwerveDrive swerve = new SwerveDrive(hardwareMap);
        IMU imu = SwerveDrive.initImu(hardwareMap);

        int slot = 1;
        Recording recording = AutoStorage.load(slot);
        String slotInfo = AutoStorage.describe(slot, recording);
        while (opModeInInit()) {
            boolean up = gamepad1.dpadUpWasPressed() | gamepad2.dpadUpWasPressed();
            boolean down = gamepad1.dpadDownWasPressed() | gamepad2.dpadDownWasPressed();
            if (up || down) {
                slot = AutoStorage.step(slot, up ? 1 : -1);
                recording = AutoStorage.load(slot);
                slotInfo = AutoStorage.describe(slot, recording);
            }
            telemetry.addLine("REPLAY AUTO");
            telemetry.addLine();
            telemetry.addLine("D-pad up / down: choose a slot");
            telemetry.addLine(">> " + slotInfo);
            telemetry.addLine();
            telemetry.addLine("Put the robot exactly where the recording started, "
                    + "facing the same way, then press START.");
            telemetry.update();
        }

        if (recording == null || recording.size() == 0) {
            while (opModeIsActive()) {
                telemetry.addLine("Nothing to replay in slot " + slot + ". Record one with Record Auto.");
                telemetry.update();
            }
            return;
        }

        imu.resetYaw();
        ElapsedTime clock = new ElapsedTime();
        while (opModeIsActive()) {
            double t = clock.seconds();
            if (t > recording.duration()) {
                break;
            }
            double headingDeg = imu.getRobotYawPitchRollAngles().getYaw(AngleUnit.DEGREES);
            Recording.Sample sample = recording.sampleAt(t);
            if (sample == null) {
                continue;
            }
            DriveCommand command = Recording.replayCommand(sample, headingDeg,
                    HEADING_KP, HEADING_CORRECTION_LIMIT);
            swerve.drive(command);

            telemetry.addLine(String.format(Locale.US, "REPLAYING slot %d:  %.1f / %.1f s",
                    slot, t, recording.duration()));
            telemetry.addData("Heading", "%.1f (recorded %.1f)", headingDeg, sample.headingDeg);
            telemetry.update();
        }
        swerve.stop();

        while (opModeIsActive()) {
            telemetry.addLine("Replay of slot " + slot + " finished.");
            telemetry.update();
        }
    }
}
