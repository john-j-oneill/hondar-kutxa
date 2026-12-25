package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.DcMotorSimple;
import com.qualcomm.robotcore.hardware.DigitalChannel;
import com.qualcomm.robotcore.hardware.HardwareMap;

/** The arm on the lift carriage. Degrees, 0 level, + up. */
final class Arm {
    enum State { IDLE, MOVING, HOLD, STALLED, HOMING }

    private final DcMotorEx motor;
    private final DigitalChannel touch;
    State state = State.IDLE;
    double pos, offset;      // deg
    double target;           // deg
    double aim;              // target after the floor interlock
    String fault;            // a warning for the screen, taken by the Superstructure
    private double speed;    // counts/s
    private boolean pressed;
    private double stateStart, stillSince = -1;

    Arm(HardwareMap map, boolean reset) {
        motor = map.get(DcMotorEx.class, "arm");
        touch = map.get(DigitalChannel.class, "armTouch");
        if (reset) motor.setMode(DcMotor.RunMode.STOP_AND_RESET_ENCODER);
        motor.setDirection(DcMotorSimple.Direction.FORWARD);
        motor.setMode(DcMotor.RunMode.RUN_WITHOUT_ENCODER);
        motor.setZeroPowerBehavior(DcMotor.ZeroPowerBehavior.BRAKE);
    }

    void read() {
        pos = motor.getCurrentPosition() / Tuning.ARM_COUNTS_PER_DEG + offset;
        speed = motor.getVelocity();
        pressed = !touch.getState();
    }

    void goTo(double deg, double time) {
        target = deg;
        aim = deg;
        start(State.MOVING, time);
    }

    void home(double time) { target = Tuning.ARM_SENSOR; aim = target; start(State.HOMING, time); }

    void holdHere(double time) {
        if (state == State.MOVING || state == State.HOLD || state == State.HOMING) goTo(pos, time);
    }

    void stall(String why, double time) {
        fault = why;
        start(State.STALLED, time);
    }

    boolean arrived() { return (state == State.HOLD || state == State.MOVING) && Math.abs(pos - target) <= Tuning.ARM_TOL; }

    boolean still() { return Math.abs(speed) < Tuning.STALL_SPEED; }

    private void start(State s, double time) {
        state = s;
        stateStart = time;
        stillSince = -1;
    }

    /** Hold toward the target with no time limit. */
    void keepHolding() {
        if (state == State.MOVING) state = State.HOLD;
    }

    /**
     * floor is the lowest angle allowed for now (the lift is low), maxPower the cap for this pose.
     * At the CHAMBER the pipe pushes back: the arm holds much harder, and the Superstructure judges stalls.
     */
    void update(double time, double floor, double maxPower, boolean chamber) {
        double power = 0;
        aim = Math.max(target, floor);
        if (state == State.MOVING || state == State.HOLD) {
            boolean stiff = chamber && state == State.HOLD;
            power = (stiff ? Tuning.ARM_CHAMBER_KP : Tuning.ARM_KP) * (aim - pos) * Tuning.ARM_COUNTS_PER_DEG
                    - (stiff ? Tuning.ARM_CHAMBER_KD : Tuning.ARM_KD) * speed
                    + Tuning.ARM_KG * Math.cos(Math.toRadians(pos));     // carries the arm's weight
            if (state == State.MOVING) {
                // Waiting where the floor interlock put it, for the lift: that is not the arm being slow.
                if (aim != target && Math.abs(aim - pos) <= Tuning.ARM_TOL) stateStart = time;
                if (Math.abs(target - pos) <= Tuning.ARM_TOL) state = State.HOLD;
                else if (time - stateStart > Tuning.ARM_MOVE_S) { stall("ARM TIMEOUT", time); power = 0; }
            }
        } else if (state == State.HOMING) {
            power = -Tuning.HOME_POWER;
            if (pressed) {
                offset += Tuning.ARM_SENSOR - pos;
                pos = Tuning.ARM_SENSOR;
                start(State.HOLD, time);
                power = 0;
            } else if (time - stateStart > Tuning.HOME_S) {
                stall("HOME FAILED", time);
                power = 0;
            }
        }
        power = Math.max(-maxPower, Math.min(maxPower, power));

        if (state == State.HOMING || (!chamber && (state == State.MOVING || state == State.HOLD))) {
            if (Math.abs(power) < Tuning.STALL_POWER || !still()) {
                stillSince = -1;
            } else if (stillSince < 0) {
                stillSince = time;
            } else if (time - stillSince >= Tuning.STALL_S) {
                stall(state == State.HOMING ? "HOME FAILED" : "ARM STALL", time);
                power = 0;
            }
        }
        motor.setPower(power);
    }

    void off() {
        state = State.IDLE;
        motor.setPower(0);
    }
}
