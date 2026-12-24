package org.firstinspires.ftc.teamcode;

import com.qualcomm.hardware.rev.RevHubOrientationOnRobot;
import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.DcMotorSimple;
import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.hardware.IMU;
import com.qualcomm.robotcore.util.Range;
import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;

/**
 * Mecanum drive, heading and odometry.
 * Heading is the field's, in degrees, counter-clockwise: 0 = intake toward the audience wall.
 * The position is in the alliance's own frame, which for blue is the field turned 180 degrees.
 */
public class Drive {
    /** AUTO leaves its last heading here for TeleOp. NaN: nothing to take over. */
    public static double carriedHeadingDeg = Double.NaN;

    private enum Mode { STOPPED, MANUAL, TURN, GOTO }

    public boolean fieldRelative = true;

    private final boolean red;
    private final double frameDeg;          // heading that counts as 0 in the alliance frame
    private final DcMotorEx[] wheels;       // FL, FR, RL, RR
    private final int[] lastCounts = new int[4];
    private final double[] asked = new double[4];     // counts per second, last sent to the wheels
    private final double[] speed = new double[4];     // counts per second, measured
    private final IMU imu;
    private double headingOffset, heading;
    private double x, y;                    // inches, alliance frame
    private Mode mode = Mode.STOPPED;
    private double wantForward, wantRight, wantTurn;
    private double targetX, targetY, targetSpeed;
    private double forward, right, turn;    // what is being driven now, after the slew limit

    public Drive(HardwareMap map, boolean red) {
        this.red = red;
        frameDeg = red ? 0 : 180;
        wheels = new DcMotorEx[] {
            wheel(map, "driveFL", DcMotorSimple.Direction.REVERSE),
            wheel(map, "driveFR", DcMotorSimple.Direction.FORWARD),
            wheel(map, "driveRL", DcMotorSimple.Direction.REVERSE),
            wheel(map, "driveRR", DcMotorSimple.Direction.FORWARD),
        };
        for (int i = 0; i < 4; i++) lastCounts[i] = wheels[i].getCurrentPosition();
        imu = map.get(IMU.class, "imu");
        imu.initialize(new IMU.Parameters(new RevHubOrientationOnRobot(
                RevHubOrientationOnRobot.LogoFacingDirection.RIGHT,
                RevHubOrientationOnRobot.UsbFacingDirection.UP)));
        imu.resetYaw();
    }

    private static DcMotorEx wheel(HardwareMap map, String name, DcMotorSimple.Direction direction) {
        DcMotorEx m = map.get(DcMotorEx.class, name);
        m.setDirection(direction);
        m.setMode(DcMotor.RunMode.RUN_USING_ENCODER);
        m.setZeroPowerBehavior(DcMotor.ZeroPowerBehavior.BRAKE);
        return m;
    }

    public static double wrap(double degrees) {
        return AngleUnit.normalizeDegrees(degrees);
    }

    public double heading() { return heading; }
    public double x() { return x; }
    public double y() { return y; }
    public DcMotorEx[] motors() { return wheels; }

    public void setHeading(double degrees) {
        headingOffset = wrap(degrees - yaw());
        heading = wrap(degrees);
    }

    public void setPosition(double newX, double newY) {
        x = newX;
        y = newY;
    }

    /** Sticks, each -1 to 1. Turn is clockwise positive. */
    public void manual(double f, double s, double t) {
        mode = Mode.MANUAL;
        wantForward = f;
        wantRight = s;
        wantTurn = t;
    }

    /** Turn on the spot, clockwise positive. */
    public void turn(double t) {
        mode = Mode.TURN;
        wantTurn = t;
    }

    public void goTo(double newX, double newY, double speed) {
        mode = Mode.GOTO;
        targetX = newX;
        targetY = newY;
        targetSpeed = speed;
    }

    public boolean arrived() {
        return Math.hypot(targetX - x, targetY - y) <= Tuning.ARRIVED_IN
                && Math.abs(wrap(frameDeg - heading)) <= Tuning.AIM_TOL_DEG;
    }

    /** Stop at once, with no slew. For the end of a period. */
    public void halt() {
        mode = Mode.STOPPED;
        forward = right = turn = 0;
        for (int i = 0; i < 4; i++) {
            asked[i] = 0;
            wheels[i].setVelocity(0);
        }
    }

    /** A wheel told to move and hardly turning: we are against something. */
    public boolean pushing() {
        for (int i = 0; i < 4; i++) {
            double want = Math.abs(asked[i]);
            if (want > Tuning.PUSH_ASKED_IPS * Tuning.COUNTS_PER_IN
                    && speed[i] * Math.signum(asked[i]) < Tuning.PUSH_MOVING_FRACTION * want) return true;
        }
        return false;
    }

    private double yaw() {
        return imu.getRobotYawPitchRollAngles().getYaw(AngleUnit.DEGREES);
    }

    public void read() {
        heading = wrap(yaw() + headingOffset);
        double[] moved = new double[4];
        for (int i = 0; i < 4; i++) {
            int now = wheels[i].getCurrentPosition();
            moved[i] = (now - lastCounts[i]) / Tuning.COUNTS_PER_IN;
            lastCounts[i] = now;
            speed[i] = wheels[i].getVelocity();
        }
        double f = (moved[0] + moved[1] + moved[2] + moved[3]) / 4;
        double r = (moved[0] - moved[1] - moved[2] + moved[3]) / 4 / Tuning.STRAFE_SLIP;
        double h = Math.toRadians(heading - frameDeg);
        x += f * Math.sin(h) - r * Math.cos(h);
        y += -f * Math.cos(h) - r * Math.sin(h);
    }

    public void update(double dt, double scale) {
        double f = 0, r = 0, t = 0;
        if (mode == Mode.MANUAL) {
            // the driver stands on their own side, facing +x for red and -x for blue
            double rel = fieldRelative ? Math.toRadians(heading - (red ? 90 : -90)) : 0;
            f = wantForward * Math.cos(rel) - wantRight * Math.sin(rel);
            r = wantForward * Math.sin(rel) + wantRight * Math.cos(rel);
            t = wantTurn;
        } else if (mode == Mode.TURN) {
            t = wantTurn;
        } else if (mode == Mode.GOTO) {
            double ex = targetX - x, ey = targetY - y, distance = Math.hypot(ex, ey);
            if (distance > Tuning.ARRIVED_IN) {
                double speed = Math.min(targetSpeed, Tuning.GOTO_PER_IN * distance);
                double h = Math.toRadians(heading - frameDeg);
                double perInch = speed / distance * Tuning.COUNTS_PER_IN / Tuning.DRIVE_MAX_CPS;
                f = (ex * Math.sin(h) - ey * Math.cos(h)) * perInch;
                r = (-ex * Math.cos(h) - ey * Math.sin(h)) * perInch * Tuning.STRAFE_SLIP;
            }
            t = Range.clip(-Tuning.AIM_P * wrap(frameDeg - heading), -Tuning.AIM_MAX, Tuning.AIM_MAX);
        }
        slew(f, r, t, Tuning.SLEW_PER_S * dt);
        drive(scale);
    }

    /** Limits how fast the command changes, stopping included, so the robot can't tip. */
    private void slew(double f, double r, double t, double most) {
        double df = f - forward, dr = r - right, step = Math.hypot(df, dr);
        double share = step > most ? most / step : 1;
        forward += df * share;
        right += dr * share;
        turn += Range.clip(t - turn, -most, most);
    }

    private void drive(double scale) {
        double[] power = {
            forward + right + turn, forward - right - turn,
            forward - right + turn, forward + right - turn,
        };
        double biggest = 1;
        for (double p : power) biggest = Math.max(biggest, Math.abs(p));
        for (int i = 0; i < 4; i++) {
            asked[i] = power[i] / biggest * scale * Tuning.DRIVE_MAX_CPS;
            wheels[i].setVelocity(asked[i]);
        }
    }
}
