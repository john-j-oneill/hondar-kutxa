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
    private final double offset;
    private final double servoPerTurn;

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

    public void set(SwerveKinematics.ModuleState state) {
        if (state.speed < HOLD_HEADING_BELOW_SPEED) {
            setPower(0);
            return;
        }
        SteeringMath.Target target =
                SteeringMath.choose(servoPosition, state.angleRad, offset, servoPerTurn);
        servoPosition = target.servoPosition;
        steer.setPosition(servoPosition);
        setPower(state.speed * target.wheelDirection);
    }

    /** Only talk to the hub when the power changes: each write takes loop time. */
    private void setPower(double power) {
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
