package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.util.Range;

/**
 * The two drive wheels. Ask for a power with arcade() or setPowers(), then update() sends it.
 * Forward and back ease in and out so the robot doesn't tip. Turning starts and stops at once.
 */
public class Drive {
    private final DcMotorEx left;
    private final DcMotorEx right;

    private double forwardWanted;
    private double forwardPower;        // eases towards forwardWanted
    private double turnPower;           // positive turns right
    private double leftPower;
    private double rightPower;
    private int leftCounts;
    private int rightCounts;
    private double lastTime;
    private String status = "STOP";

    public Drive(HardwareMap hardwareMap) {
        left = hardwareMap.get(DcMotorEx.class, "left");
        right = hardwareMap.get(DcMotorEx.class, "right");
        left.setDirection(Tuning.LEFT_DIR);
        right.setDirection(Tuning.RIGHT_DIR);
        // Plain power, no speed control: with a loose encoder cable the hub would think that wheel
        // had stopped and drive it flat out.
        setMode(DcMotor.RunMode.RUN_WITHOUT_ENCODER);
        setAtZero(DcMotor.ZeroPowerBehavior.BRAKE);
    }

    /** AUTO asks for this, to drive straight and even. It stops by itself if an encoder reads nothing. */
    public void useSpeedControl() {
        setMode(DcMotor.RunMode.RUN_USING_ENCODER);
    }

    /** Driver control. forward and turn are -1 to 1; a positive turn goes right. */
    public void arcade(double forward, double turn, boolean slow) {
        double t = turn * Tuning.TURN_SCALE;
        // If a side would be over full power, shrink both so the robot still curves the same way.
        double biggest = Math.max(1, Math.abs(forward) + Math.abs(t));
        double limit = slow ? Tuning.SLOW_POWER : 1;
        forwardWanted = forward / biggest * limit;
        turnPower = t / biggest * limit;
        status = slow ? "SLOW" : "NORMAL";
    }

    /** For AUTO: the power you want on each side. */
    public void setPowers(double newLeft, double newRight) {
        forwardWanted = Range.clip((newLeft + newRight) / 2, -1, 1);
        turnPower = Range.clip((newLeft - newRight) / 2, -1, 1);
        status = "NORMAL";
    }

    /** Stops at once, without easing down. */
    public void stop() {
        forwardWanted = 0;
        forwardPower = 0;
        turnPower = 0;
        leftPower = 0;
        rightPower = 0;
        left.setPower(0);
        right.setPower(0);
        status = "STOP";
    }

    private void readEncoders() {
        leftCounts = left.getCurrentPosition();
        rightCounts = right.getCurrentPosition();
    }

    public void update(double time) {
        readEncoders();

        // How much the power may change this loop. The 0.1 s cap stops one slow loop causing a jerk.
        double step = Range.clip(time - lastTime, 0, 0.1) / Tuning.ACCEL_S;
        lastTime = time;
        forwardPower += Range.clip(forwardWanted - forwardPower, -step, step);
        leftPower = Range.clip(forwardPower + turnPower, -1, 1);
        rightPower = Range.clip(forwardPower - turnPower, -1, 1);
        left.setPower(leftPower);
        right.setPower(rightPower);
    }

    public int leftCounts() {
        return leftCounts;
    }

    public int rightCounts() {
        return rightCounts;
    }

    /** The power actually being sent right now. */
    public double leftPower() {
        return leftPower;
    }

    public double rightPower() {
        return rightPower;
    }

    public String status() {
        return status;
    }

    // ---- only for the bench test ----

    /** Runs one or both motors at a small power, with no easing. */
    public void benchRun(double newLeft, double newRight) {
        setAtZero(DcMotor.ZeroPowerBehavior.BRAKE);
        left.setPower(Range.clip(newLeft, -0.2, 0.2));
        right.setPower(Range.clip(newRight, -0.2, 0.2));
        readEncoders();
    }

    /** Lets the wheels turn freely so you can push the robot by hand. */
    public void benchRoll() {
        setAtZero(DcMotor.ZeroPowerBehavior.FLOAT);
        left.setPower(0);
        right.setPower(0);
        readEncoders();
    }

    private void setMode(DcMotor.RunMode mode) {
        left.setMode(mode);
        right.setMode(mode);
    }

    private void setAtZero(DcMotor.ZeroPowerBehavior behavior) {
        left.setZeroPowerBehavior(behavior);
        right.setZeroPowerBehavior(behavior);
    }
}
