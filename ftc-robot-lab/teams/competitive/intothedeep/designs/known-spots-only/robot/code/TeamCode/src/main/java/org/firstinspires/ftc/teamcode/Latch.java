package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.hardware.Servo;

/** The pin that keeps the robot hung with the power off. */
final class Latch {
    private final Servo pin;
    boolean in;

    Latch(HardwareMap map) {
        pin = map.get(Servo.class, "latch");
    }

    /** Only goes in with the lift all the way down: anywhere else the pin would miss or jam. */
    void close(boolean liftSensorPressed, double liftMm) {
        // Both must agree, so a sensor stuck "pressed" cannot put the pin in with the lift up.
        if (liftSensorPressed && liftMm <= Tuning.LATCH_MAX_LIFT) in = true;
    }

    void release() { in = false; }

    void update() { pin.setPosition(in ? Tuning.LATCH_IN : Tuning.LATCH_OUT); }
}
