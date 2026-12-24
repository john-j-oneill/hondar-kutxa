package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.util.Range;

/** The two drive wheels. Ask for a power with arcade() or setPowers(); update() eases towards it. */
public class Drive {
    private final DcMotorEx left;
    private final DcMotorEx right;

    private double leftWanted;
    private double rightWanted;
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
        for (DcMotorEx motor : new DcMotorEx[] {left, right}) {
            motor.setMode(DcMotor.RunMode.RUN_USING_ENCODER);
            motor.setZeroPowerBehavior(DcMotor.ZeroPowerBehavior.BRAKE);
        }
    }

    /** Driver control. forward and turn are -1 to 1; a positive turn goes right. */
    public void arcade(double forward, double turn, boolean slow) {
        double l = forward + turn;
        double r = forward - turn;
        // If a side would be over full power, shrink both so the robot still curves the same way.
        double biggest = Math.max(1, Math.max(Math.abs(l), Math.abs(r)));
        double limit = slow ? Tuning.SLOW_POWER : 1;
        setPowers(l / biggest * limit, r / biggest * limit);
        status = slow ? "SLOW" : "NORMAL";
    }

    public void setPowers(double newLeft, double newRight) {
        leftWanted = Range.clip(newLeft, -1, 1);
        rightWanted = Range.clip(newRight, -1, 1);
        status = "NORMAL";
    }

    /** Stops at once, without easing down. */
    public void stop() {
        leftWanted = 0;
        rightWanted = 0;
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
        leftPower += Range.clip(leftWanted - leftPower, -step, step);
        rightPower += Range.clip(rightWanted - rightPower, -step, step);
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
        setRolling(false);
        left.setPower(Range.clip(newLeft, -0.2, 0.2));
        right.setPower(Range.clip(newRight, -0.2, 0.2));
        readEncoders();
    }

    /** Lets the wheels turn freely so you can push the robot by hand. */
    public void benchRoll() {
        setRolling(true);
        left.setPower(0);
        right.setPower(0);
        readEncoders();
    }

    private void setRolling(boolean rolling) {
        // In RUN_USING_ENCODER the hub holds a stopped wheel still, so rolling needs the other mode.
        DcMotor.RunMode mode = rolling ? DcMotor.RunMode.RUN_WITHOUT_ENCODER : DcMotor.RunMode.RUN_USING_ENCODER;
        DcMotor.ZeroPowerBehavior atZero = rolling ? DcMotor.ZeroPowerBehavior.FLOAT : DcMotor.ZeroPowerBehavior.BRAKE;
        for (DcMotorEx motor : new DcMotorEx[] {left, right}) {
            if (motor.getMode() != mode) {
                motor.setMode(mode);
                motor.setZeroPowerBehavior(atZero);
            }
        }
    }
}
