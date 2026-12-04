package org.firstinspires.ftc.teamcode.swerve;

import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.DcMotorSimple;
import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.hardware.Servo;

/** One swerve module: a drive motor plus a steering servo. */
public class SwerveModule {

    /**
     * Below this wheel speed the module keeps its current heading instead of
     * steering. The blocks version swung every module to the same heading
     * whenever the sticks were let go, because atan2(0, 0) is 0.
     */
    public static final double HOLD_HEADING_BELOW_SPEED = 0.005;

    private final DcMotorEx drive;
    private final Servo steer;
    private double offset;
    private double servoPerTurn;

    /** Last position sent to the servo; NaN until the first one. */
    private double servoPosition = Double.NaN;
    private double lastPower = 0;

    public SwerveModule(HardwareMap hardwareMap, String motorName, String servoName,
                        double offset, double servoPerTurn) {
        drive = hardwareMap.get(DcMotorEx.class, motorName);
        steer = hardwareMap.get(Servo.class, servoName);
        this.offset = offset;
        this.servoPerTurn = servoPerTurn;

        drive.setDirection(DcMotorSimple.Direction.FORWARD);
        drive.setMode(DcMotor.RunMode.RUN_USING_ENCODER);
    }

    public void setCalibration(double offset, double servoPerTurn) {
        this.offset = offset;
        this.servoPerTurn = servoPerTurn;
    }

    public void set(SwerveKinematics.ModuleState state) {
        if (state.speed < HOLD_HEADING_BELOW_SPEED) {
            setRawPower(0);
            return;
        }
        setRawPower(state.speed * steer(state.angleRad));
    }

    /**
     * Points the wheel along a heading without changing its power.
     *
     * @return +1 if the wheel faces that way, -1 if it faces the opposite way
     *         and has to run backwards
     */
    public double steer(double angleRad) {
        SteeringMath.Target target =
                SteeringMath.choose(servoPosition, angleRad, offset, servoPerTurn);
        setRawServo(target.servoPosition);
        return target.wheelDirection;
    }

    /** Sends a servo position directly, ignoring the calibration. */
    public void setRawServo(double position) {
        servoPosition = Math.max(0, Math.min(1, position));
        steer.setPosition(servoPosition);
    }

    /** Sets motor power directly. Only talks to the hub when it changes: each write takes loop time. */
    public void setRawPower(double power) {
        if (power != lastPower) {
            drive.setPower(power);
            lastPower = power;
        }
    }

    public double getServoPosition() {
        return servoPosition;
    }

    public double getPower() {
        return lastPower;
    }

    public DcMotorEx getMotor() {
        return drive;
    }
}
