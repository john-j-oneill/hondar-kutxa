package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.hardware.Servo;

/** Claw and wrist. No servo is sent anywhere until update() is first called, at PLAY. */
final class Hand {
    private final Servo claw, wrist;
    boolean wantClosed = true;       // what the driver or AUTO asked for
    private boolean forced;          // the jaw guard: closed whatever was asked
    private double closedSince;
    boolean wristB;

    Hand(HardwareMap map) {
        claw = map.get(Servo.class, "claw");
        wrist = map.get(Servo.class, "wrist");
    }

    boolean closed() { return wantClosed || forced; }

    boolean closedFor(double seconds, double time) { return closed() && time - closedSince >= seconds; }

    void setClosed(boolean want, double time) {
        boolean before = closed();
        wantClosed = want;
        if (!before && closed()) closedSince = time;
    }

    void guard(boolean closeNow, double time) {
        boolean before = closed();
        forced = closeNow;
        if (!before && closed()) closedSince = time;
    }

    /** At PLAY: the jaws are sent closed, so the lift waits CLAW_S before it takes them past the decks. */
    void start(double time) {
        wantClosed = true;
        closedSince = time;
    }

    /** AUTO's INIT only: grip the preload while the robot waits. */
    void grip() { claw.setPosition(Tuning.CLAW_CLOSED); }

    void update() {
        claw.setPosition(closed() ? Tuning.CLAW_CLOSED : Tuning.CLAW_OPEN);
        wrist.setPosition(wristB ? Tuning.WRIST_B : Tuning.WRIST_A);
    }
}
