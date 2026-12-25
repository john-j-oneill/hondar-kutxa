package org.firstinspires.ftc.teamcode;

import com.qualcomm.hardware.rev.RevHubOrientationOnRobot;
import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.DcMotorSimple;
import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.hardware.IMU;
import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;

/**
 * Mecanum drive. Robot directions: x right, y forward, w counter-clockwise, all in wheel counts/s.
 * Wheels are in the order front left, front right, rear left, rear right.
 * Positions are field millimetres and degrees (0 = +X, counter-clockwise +).
 */
final class Drive {
    enum State { MANUAL, MOVING, FLOAT }

    private final DcMotorEx[] wheel = new DcMotorEx[4];
    private final IMU imu;
    State state = State.MANUAL;
    boolean arrived;                 // the last move got there
    boolean holdHeading;             // TeleOp only: AUTO's wheels must be still when it has no move
    String fault;
    private final double[] speed = new double[4];   // what is commanded now
    private final int[] counts = new int[4];
    private double x, y;
    private double headingZero, yaw;
    private double heldYaw;
    private double stickX, stickY, stickW;
    private boolean via;             // a point to pass: "arrived" early, so the next move can blend in
    private boolean halted;          // stopping, and staying stopped until the sticks are let go
    private double toX, toY, toH, maxSpeed, deadline, lastTime;

    Drive(HardwareMap map) {
        String[] names = {"frontLeft", "frontRight", "rearLeft", "rearRight"};
        for (int i = 0; i < 4; i++) {
            wheel[i] = map.get(DcMotorEx.class, names[i]);
            // The motors face outward, so the left side runs backwards (assumed: check with the wheels off the ground).
            wheel[i].setDirection(i % 2 == 0 ? DcMotorSimple.Direction.REVERSE : DcMotorSimple.Direction.FORWARD);
            wheel[i].setMode(DcMotor.RunMode.STOP_AND_RESET_ENCODER);
            wheel[i].setMode(DcMotor.RunMode.RUN_USING_ENCODER);
            wheel[i].setZeroPowerBehavior(DcMotor.ZeroPowerBehavior.BRAKE);
        }
        imu = map.get(IMU.class, "imu");
        imu.initialize(new IMU.Parameters(new RevHubOrientationOnRobot(
                RevHubOrientationOnRobot.LogoFacingDirection.UP, RevHubOrientationOnRobot.UsbFacingDirection.RIGHT)));
    }

    /** At PLAY: the way the robot points now is fieldHeading. */
    void start(double fieldX, double fieldY, double fieldHeading, double time) {
        imu.resetYaw();
        x = fieldX;
        y = fieldY;
        headingZero = fieldHeading;
        yaw = 0;
        heldYaw = 0;
        lastTime = time;
        for (int i = 0; i < 4; i++) counts[i] = wheel[i].getCurrentPosition();
    }

    void setPosition(double fieldX, double fieldY) {
        x = fieldX;
        y = fieldY;
    }

    void read() {
        yaw = imu.getRobotYawPitchRollAngles().getYaw(AngleUnit.DEGREES);
        double[] d = new double[4];
        for (int i = 0; i < 4; i++) {
            int now = wheel[i].getCurrentPosition();
            d[i] = (now - counts[i]) / Tuning.DRIVE_COUNTS_PER_MM;
            counts[i] = now;
        }
        double forward = (d[0] + d[1] + d[2] + d[3]) / 4;
        double right = (d[0] - d[1] - d[2] + d[3]) / 4 * Tuning.STRAFE_SCALE;
        double h = Math.toRadians(headingZero + yaw);
        x += forward * Math.cos(h) + right * Math.sin(h);
        y += forward * Math.sin(h) - right * Math.cos(h);
    }

    /** Sticks, each -1 to 1: right, forward, and turn clockwise. */
    void sticks(double right, double forward, double turnRight) {
        stickX = dead(right);
        stickY = dead(forward);
        stickW = dead(turnRight);
    }

    private static double dead(double v) {
        return Math.abs(v) < Tuning.STICK_DEADBAND ? 0 : Math.max(-1, Math.min(1, v));
    }

    void moveTo(double fieldX, double fieldY, double fieldHeading, double max, double time, double limit) {
        toX = fieldX;
        toY = fieldY;
        toH = fieldHeading;
        maxSpeed = max;
        deadline = time + limit;
        via = false;
        arrived = false;
        halted = false;
        state = State.MOVING;
    }

    /**
     * As moveTo, but arrived turns true when the robot is close, and it keeps going until the next move
     * takes over. Saves a stop at points that only shape the path.
     */
    void passTo(double fieldX, double fieldY, double fieldHeading, double max, double time, double limit) {
        moveTo(fieldX, fieldY, fieldHeading, max, time, limit);
        via = true;
    }

    /** Straight back, keeping the heading. */
    void back(double mm, double time) {
        double heading = headingZero + yaw;
        double h = Math.toRadians(heading);
        moveTo(x - mm * Math.cos(h), y - mm * Math.sin(h), heading, Tuning.AUTO_SPEED, time, Tuning.BACK_S);
    }

    void stopMove() {
        if (state == State.MOVING) {
            state = State.MANUAL;
            heldYaw = yaw;
        }
    }

    /** Ramp to a stop, leave any move or float, and ignore the sticks until they are let go. */
    void halt() {
        state = State.MANUAL;
        halted = true;
    }

    void floatWheels() { state = State.FLOAT; }

    /** Everything off at once, for the end of AUTO. */
    void off() {
        state = State.MANUAL;
        for (int i = 0; i < 4; i++) {
            speed[i] = 0;
            wheel[i].setVelocity(0);
        }
    }

    private double fastest() {
        double f = 0;
        for (double v : speed) f = Math.max(f, Math.abs(v));
        return f;
    }

    private static double turnMax() {
        return Math.toRadians(Tuning.TURN_MAX) * Tuning.TURN_RADIUS * Tuning.DRIVE_COUNTS_PER_MM;
    }

    private static double limit(double v, double max) { return Math.max(-max, Math.min(max, v)); }

    /** Turn speed for a move: quick, but slow enough in time to stop on the heading. */
    private static double turnTo(double errorDeg) {
        double counts = Math.toRadians(Math.abs(errorDeg)) * Tuning.TURN_RADIUS * Tuning.DRIVE_COUNTS_PER_MM;
        double canStop = Math.sqrt(2 * Tuning.TURN_BRAKE_SHARE * Tuning.ACCEL * counts);
        return limit(Tuning.TURN_KP * errorDeg, Math.min(turnMax(), canStop));
    }

    /** liftHigh: the robot tips easily, so wheel speeds change slowly. */
    void update(double time, boolean liftHigh) {
        double dt = time - lastTime;
        lastTime = time;
        if (state == State.FLOAT) {
            for (int i = 0; i < 4; i++) {
                speed[i] = 0;
                wheel[i].setZeroPowerBehavior(DcMotor.ZeroPowerBehavior.FLOAT);
                wheel[i].setPower(0);
            }
            return;
        }

        double vx = 0, vy = 0, w = 0;
        if (state == State.MOVING) {
            double h = Math.toRadians(headingZero + yaw);
            double dx = toX - x, dy = toY - y;
            double forward = dx * Math.cos(h) + dy * Math.sin(h);
            double right = dx * Math.sin(h) - dy * Math.cos(h);
            double dist = Math.hypot(forward, right);
            double turn = AngleUnit.normalizeDegrees(toH - headingZero - yaw);
            if (dist <= Tuning.ARRIVE_MM && Math.abs(turn) <= Tuning.ARRIVE_DEG && fastest() <= Tuning.ARRIVE_SPEED) {
                arrived = true;
                stopMove();
            } else if (time > deadline) {
                fault = "DRIVE TIMEOUT";
                stopMove();
            } else {
                if (via && dist <= Tuning.PASS_MM && Math.abs(turn) <= Tuning.PASS_DEG) arrived = true;
                double left = dist * Tuning.DRIVE_COUNTS_PER_MM;
                // A diagonal move changes some wheels faster than a straight one, and turning uses up part of
                // the limit too. Plan to brake gently enough for both, or the robot runs past the point.
                double diagonal = (Math.abs(forward) + Math.abs(right) / Tuning.STRAFE_SCALE) / Math.max(dist, 1);
                double brake = (Math.abs(turn) > Tuning.TURNING_DEG ? Tuning.BRAKE_SHARE_TURNING : Tuning.BRAKE_SHARE)
                        / Math.max(1, diagonal);
                double s = Math.min(maxSpeed, Math.min(Tuning.POS_KP * left,
                        Math.sqrt(2 * brake * Tuning.ACCEL * left)));
                w = turnTo(turn);
                // Turning while moving changes every wheel's speed too. With the lift up, go slower so the
                // acceleration limit can keep up, or the robot swings wide and overshoots.
                double turnRate = Math.abs(w) / (Tuning.TURN_RADIUS * Tuning.DRIVE_COUNTS_PER_MM);   // rad/s
                if (liftHigh && turnRate * s > Tuning.TURN_SHARE * Tuning.ACCEL) s = Tuning.TURN_SHARE * Tuning.ACCEL / turnRate;
                if (dist > 1) {
                    vx = s * right / dist;
                    vy = s * forward / dist;
                }
            }
        } else if (halted) {
            boolean stopped = speed[0] == 0 && speed[1] == 0 && speed[2] == 0 && speed[3] == 0;
            if (stopped && stickX == 0 && stickY == 0 && stickW == 0) {
                halted = false;
                heldYaw = yaw;
            }
        } else {
            vx = stickX * Tuning.DRIVE_MAX;
            vy = stickY * Tuning.DRIVE_MAX;
            if (stickW != 0) {
                w = -stickW * turnMax();     // stick right turns clockwise
                heldYaw = yaw;
            } else if (holdHeading) {
                w = limit(Tuning.HEADING_KP * AngleUnit.normalizeDegrees(heldYaw - yaw), turnMax());
            }
        }

        vx /= Tuning.STRAFE_SCALE;       // mecanum wheels slip sideways: ask for more than the robot should move
        double[] want = {vy + vx - w, vy - vx + w, vy - vx - w, vy + vx + w};
        double biggest = Tuning.DRIVE_MAX;
        for (double v : want) biggest = Math.max(biggest, Math.abs(v));
        double change = 0;
        for (int i = 0; i < 4; i++) {
            want[i] *= Tuning.DRIVE_MAX / biggest;
            change = Math.max(change, Math.abs(want[i] - speed[i]));
        }
        // One factor for all four wheels, so slowing the change does not bend the path.
        double share = 1;
        if ((liftHigh || halted) && change > Tuning.ACCEL * dt) share = Tuning.ACCEL * dt / change;
        for (int i = 0; i < 4; i++) {
            speed[i] = share == 1 ? want[i] : speed[i] + share * (want[i] - speed[i]);
            wheel[i].setZeroPowerBehavior(DcMotor.ZeroPowerBehavior.BRAKE);
            wheel[i].setVelocity(speed[i]);
        }
    }
}
