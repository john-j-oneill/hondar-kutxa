package org.firstinspires.ftc.teamcode.swerve;

import com.qualcomm.robotcore.eventloop.opmode.LinearOpMode;
import com.qualcomm.robotcore.eventloop.opmode.TeleOp;
import com.qualcomm.robotcore.hardware.Gamepad;
import com.qualcomm.robotcore.hardware.IMU;
import com.qualcomm.robotcore.util.ElapsedTime;

import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/**
 * Java port of the DanceSwerve blocks OpMode, for outreach: visitors drive
 * with a USB dance mat as gamepad 1, while a team member on gamepad 2 sets
 * the speed and can take over.
 *
 * <p>Dance mat (gamepad 1). The mat's arrows show up as buttons; on our mat:
 * <ul>
 *   <li>B: forward, A: back, X: left, Y: right (pressing two gives a diagonal)</li>
 *   <li>Bottom corners (bumpers): turn left / right</li>
 *   <li>Top-left corner, held: come home, back to where the robot started,
 *       facing the way it started</li>
 *   <li>Top-right corner, held: dance! Plays the recording in DANCE_SLOT
 *       (record one with Record Auto), or swivels the wheels on the spot if
 *       that slot is empty</li>
 * </ul>
 * Which buttons the top corners are is a guess until tried: see
 * topLeftCorner() and topRightCorner(). Telemetry lists every gamepad 1
 * button that's held, to find out.
 *
 * <p>Team member (gamepad 2):
 * <ul>
 *   <li>Left trigger: speed, from 0.1 up to 0.5 when pulled all the way</li>
 *   <li>Hold right trigger: take over. Left stick strafes, right stick turns,
 *       and the mat is ignored (LED blue; green while the mat drives)</li>
 *   <li>X: field-centric on / off for the mat. On, "forward" on the mat is
 *       always away from where the robot faced at the last reset, however the
 *       robot has turned since; easier for kids</li>
 *   <li>Y: reset. Sets "home" and "forward" to where the robot is and faces now</li>
 * </ul>
 */
@TeleOp(name = "Dance Swerve (Java)", group = "Swerve")
public class DanceSwerveTeleOp extends LinearOpMode {

    static final double MIN_SPEED = 0.1;
    static final double TRIGGER_THRESHOLD = 0.2;
    /** Record Auto slot holding the dance. */
    static final int DANCE_SLOT = 1;
    /** Come home stops this close to home. */
    static final double HOME_TOLERANCE_IN = 1.0;
    static final double HOME_TOLERANCE_DEG = 3.0;

    /*
     * Our mat's bottom corners are the bumpers, so the top corners are
     * probably the triggers; some mats use back and start instead. Change
     * these to whatever the "Mat" telemetry shows when you step on them.
     */
    static boolean topLeftCorner(Gamepad mat) {
        return mat.left_trigger > TRIGGER_THRESHOLD || mat.back;
    }

    static boolean topRightCorner(Gamepad mat) {
        return mat.right_trigger > TRIGGER_THRESHOLD || mat.start;
    }

    private enum Mode { MAT, OVERRIDE, COME_HOME, DANCE }

    private SwerveDrive swerve;

    @Override
    public void runOpMode() {
        swerve = new SwerveDrive(hardwareMap);
        IMU imu = SwerveDrive.initImu(hardwareMap);
        ElapsedTime runtime = new ElapsedTime();
        ElapsedTime danceClock = new ElapsedTime();
        Boolean ledShowsOverride = null;
        boolean fieldCentric = false;
        Mode lastMode = Mode.MAT;

        Recording dance = AutoStorage.load(DANCE_SLOT);
        double danceStartX = 0;
        double danceStartY = 0;
        double danceStartHeading = 0;

        telemetry.addData("Status", "Initialized");
        telemetry.addData("Calibration", swerve.getCalibration().source);
        telemetry.addData("Dance", dance == null
                ? "slot " + DANCE_SLOT + " is empty: the wheels will swivel instead"
                : AutoStorage.describe(DANCE_SLOT, dance));
        telemetry.addLine("Put the robot at home, facing forward, before pressing start.");
        telemetry.update();
        waitForStart();
        runtime.reset();
        imu.resetYaw();
        swerve.resetOdometry(0);

        while (opModeIsActive()) {
            if (gamepad2.y) {
                imu.resetYaw();
                swerve.resetOdometry(0);
            }
            if (gamepad2.xWasPressed()) {
                fieldCentric = !fieldCentric;
            }
            double headingDeg = imu.getRobotYawPitchRollAngles().getYaw(AngleUnit.DEGREES);
            swerve.updateOdometry(headingDeg);
            double x = swerve.getX();
            double y = swerve.getY();

            double maxSpeed = gamepad2.left_trigger > TRIGGER_THRESHOLD
                    ? gamepad2.left_trigger / 2 : MIN_SPEED;

            Mode mode;
            if (gamepad2.right_trigger > 0.5) {
                mode = Mode.OVERRIDE;
            } else if (topLeftCorner(gamepad1)) {
                mode = Mode.COME_HOME;
            } else if (topRightCorner(gamepad1)) {
                mode = Mode.DANCE;
            } else {
                mode = Mode.MAT;
            }
            if (mode == Mode.DANCE && lastMode != Mode.DANCE) {
                // Start the dance from the top, from wherever the robot is.
                danceClock.reset();
                danceStartX = x;
                danceStartY = y;
                danceStartHeading = headingDeg;
            }
            lastMode = mode;

            DriveCommand command;
            String status;
            switch (mode) {
                case OVERRIDE:
                    command = new DriveCommand(gamepad2.left_stick_x * maxSpeed,
                            -gamepad2.left_stick_y * maxSpeed,
                            -gamepad2.right_stick_x * maxSpeed / 2);
                    status = "Controller override";
                    break;
                case COME_HOME:
                    command = comeHome(x, y, headingDeg, maxSpeed);
                    status = command == null ? "Home!" : String.format(Locale.US,
                            "Coming home: %.0f in away", Math.hypot(x, y));
                    break;
                case DANCE:
                    double t = danceClock.seconds();
                    if (dance == null || dance.size() == 0) {
                        swivelWheels(t);
                        command = null;
                        status = "Dancing (wheel swivel)";
                    } else if (t > dance.duration()) {
                        command = DriveCommand.STOP;
                        status = "Dance finished: step off the corner to dance again";
                    } else {
                        double[] here = Recording.toRecordingFrame(x, y,
                                danceStartX, danceStartY, danceStartHeading);
                        command = Recording.replayCommand(dance.sampleAt(t),
                                headingDeg - danceStartHeading, here[0], here[1],
                                new Recording.Tuning());
                        status = String.format(Locale.US, "Dancing: %.1f / %.1f s", t, dance.duration());
                    }
                    break;
                default:
                    command = matCommand(gamepad1, maxSpeed, fieldCentric, headingDeg);
                    status = fieldCentric ? "Mat drives (field-centric)" : "Mat drives";
                    break;
            }
            if (command != null) {
                swerve.drive(command);
            } else if (mode == Mode.COME_HOME) {
                swerve.stop();
            }

            boolean override = mode == Mode.OVERRIDE;
            if (ledShowsOverride == null || ledShowsOverride != override) {
                if (override) {
                    gamepad2.setLedColor(0, 0, 1, Gamepad.LED_DURATION_CONTINUOUS);
                } else {
                    gamepad2.setLedColor(0, 1, 0, Gamepad.LED_DURATION_CONTINUOUS);
                }
                ledShowsOverride = override;
            }

            telemetry.addLine(status);
            telemetry.addData("Mat", heldButtons(gamepad1));
            telemetry.addData("Speed", "%4.2f   field-centric %s (gamepad 2 X)",
                    maxSpeed, fieldCentric ? "ON" : "off");
            telemetry.addData("Position", "x %.1f in, y %.1f in, heading %.1f", x, y, headingDeg);
            telemetry.addData("Status", "Driving Run Time: " + runtime);
            telemetry.update();
        }
    }

    /** The mat's arrows and bottom corners, as in the Blocks version. */
    static DriveCommand matCommand(Gamepad mat, double maxSpeed, boolean fieldCentric, double headingDeg) {
        double vx = 0;
        double vy = 0;
        double omega = 0;
        // As in Blocks, if both of a pair are held, the second wins.
        if (mat.a) vy = -maxSpeed;
        if (mat.b) vy = maxSpeed;
        if (mat.x) vx = -maxSpeed;
        if (mat.y) vx = maxSpeed;
        if (mat.left_bumper) omega = maxSpeed / 2;
        if (mat.right_bumper) omega = -maxSpeed / 2;
        if (fieldCentric) {
            double[] robot = DriveCommand.rotate(vx, vy, -Math.toRadians(headingDeg));
            vx = robot[0];
            vy = robot[1];
        }
        return new DriveCommand(vx, vy, omega);
    }

    /** Drives toward home (0, 0, heading 0), no faster than maxSpeed; null once there. */
    static DriveCommand comeHome(double x, double y, double headingDeg, double maxSpeed) {
        double headingError = Math.abs(HeadingController.wrapDegrees(headingDeg));
        if (Math.hypot(x, y) < HOME_TOLERANCE_IN && headingError < HOME_TOLERANCE_DEG) {
            return null;
        }
        Recording.Tuning k = new Recording.Tuning();
        k.positionLimit = maxSpeed;
        k.headingLimit = maxSpeed / 2;
        k.positionDeadbandIn = HOME_TOLERANCE_IN;
        k.headingDeadbandDeg = HOME_TOLERANCE_DEG;
        Recording.Sample home = new Recording.Sample(0, 0, 0, 0, 0, 0, 0);
        return Recording.replayCommand(home, headingDeg, x, y, k);
    }

    /**
     * A dance for the wheels alone, for when there's no recorded dance: the
     * robot stays put while the wheels strike poses, then sweep in a wave.
     */
    private void swivelWheels(double t) {
        int n = swerve.moduleCount();
        double[] angles = new double[n];
        double cycle = t % 11;
        for (int i = 0; i < n; i++) {
            double[] p = SwerveDrive.MODULE_POSITIONS[i];
            if (cycle < 1.25) {
                angles[i] = Math.PI / 2;                       // all forward
            } else if (cycle < 2.5) {
                angles[i] = 0;                                 // all sideways
            } else if (cycle < 3.75) {
                angles[i] = Math.atan2(p[1], p[0]);            // an X, pointing at the middle
            } else if (cycle < 5) {
                angles[i] = Math.atan2(p[0], -p[1]);           // a diamond, ready to spin
            } else {
                // A wave running round the robot.
                angles[i] = Math.PI / 2 + Math.PI / 3 * Math.sin(2 * Math.PI * (cycle - 5) / 2 + i * Math.PI / 2);
            }
        }
        for (int i = 0; i < n; i++) {
            swerve.module(i).steer(angles[i]);
            swerve.module(i).setRawPower(0);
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
