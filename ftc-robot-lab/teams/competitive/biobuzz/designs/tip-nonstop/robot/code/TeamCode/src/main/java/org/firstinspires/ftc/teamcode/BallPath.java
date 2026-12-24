package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.DcMotorSimple;
import com.qualcomm.robotcore.hardware.DigitalChannel;
import com.qualcomm.robotcore.hardware.DistanceSensor;
import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.hardware.NormalizedColorSensor;
import com.qualcomm.robotcore.hardware.NormalizedRGBA;
import com.qualcomm.robotcore.hardware.Servo;
import com.qualcomm.robotcore.util.Range;
import java.util.ArrayList;
import java.util.List;
import org.firstinspires.ftc.robotcore.external.navigation.DistanceUnit;

/** Intake, ramp, gate, the two break beams, the colour sensor and the queue of balls aboard. */
public class BallPath {
    public enum State { IDLE, COLLECT, COAST, FULL_EJECT, FULL, WRONG, SPIT, UNJAM, FEED_WAIT, OPEN, BACK_OFF }

    private static final char POLLEN = 'P', NECTAR = 'N';

    // what the driver or AUTO is asking for now; when two are asked, the first of these wins
    public boolean wantSpit, wantUnjam, wantFire, wantCollect;
    public boolean ignoreSensors;
    public double benchGate = Double.NaN;   // Bench moves the servo by hand while not feeding
    public boolean servoOn = true;          // false: send the servo nothing (TeleOp INIT, G403)

    private final boolean red;
    private final DcMotorEx intake, ramp;
    private final Servo gate;
    private final DigitalChannel gateBeam, fullBeam;
    private final NormalizedColorSensor colour;
    private final DistanceSensor distance;

    private final List<Character> balls = new ArrayList<>();   // front (next to shoot) first
    private boolean beamFull;               // the full beam said full; kept until a ball leaves
    private boolean lastByBeam;             // the 4th ball was found by the beam, so it may need the intake
    private boolean unseen;                 // one aboard has never passed the colour sensor
    private boolean releaseCollect;         // after a wrong colour, until RT is let go
    private boolean rampJammed;             // the ramp never turned in a feed, until RB is let go
    private boolean awaitingDip;            // the gate opened and that ball isn't counted yet
    private boolean countedMiss;            // this opening was already called a miss
    private State state = State.IDLE;
    private double since;                   // when this state began
    private int shots, misses, missesInARow, wrongBalls;

    private double ballMm, intakeSpeed, rampSpeed;
    private boolean gateBlocked, fullBlocked;
    private boolean sensorClear = true;     // the colour sensor has seen a gap since the last ball
    private boolean intakeStalled, rampStalled;
    private double intakeSlowSince = -1, rampSlowSince = -1;
    private double fullBeamSince = -1, gateBeamSince = -1;
    private double gateClosedAt = -10, noCountUntil, rpmAtOpen, targetAtOpen;
    private double noDipUntil, wrongUntil, gateWarnUntil, fullWarnUntil;

    public BallPath(HardwareMap map, boolean red) {
        this.red = red;
        intake = motor(map, "intake", DcMotorSimple.Direction.REVERSE);
        ramp = motor(map, "ramp", DcMotorSimple.Direction.FORWARD);
        gate = map.get(Servo.class, "gate");
        gateBeam = beam(map, "gateBeam");
        fullBeam = beam(map, "fullBeam");
        colour = map.get(NormalizedColorSensor.class, "colour");
        colour.setGain(Tuning.COLOUR_GAIN);
        distance = (DistanceSensor) colour;
    }

    private static DcMotorEx motor(HardwareMap map, String name, DcMotorSimple.Direction direction) {
        DcMotorEx m = map.get(DcMotorEx.class, name);
        m.setDirection(direction);
        m.setMode(DcMotor.RunMode.RUN_WITHOUT_ENCODER);
        m.setZeroPowerBehavior(DcMotor.ZeroPowerBehavior.BRAKE);
        return m;
    }

    private static DigitalChannel beam(HardwareMap map, String name) {
        DigitalChannel c = map.get(DigitalChannel.class, name);
        c.setMode(DigitalChannel.Mode.INPUT);
        return c;
    }

    public State state() { return state; }
    public int count() { return balls.size(); }
    public int shots() { return shots; }
    public int misses() { return misses; }
    public int missesInARow() { return missesInARow; }
    public boolean rampJammed() { return rampJammed; }
    public int wrongBalls() { return wrongBalls; }
    public boolean gateBlocked() { return gateBlocked; }
    public boolean fullBlocked() { return fullBlocked; }
    public DcMotorEx[] motors() { return new DcMotorEx[] {ramp, intake}; }

    /** From the gate opening until just after it closes, when the flywheel must not be touched. */
    public boolean holding(double time) {
        return state == State.OPEN || state == State.BACK_OFF || time - gateClosedAt <= Tuning.LATE_DIP_S;
    }

    public String letters() {
        StringBuilder s = new StringBuilder();
        for (char c : balls) s.append(c);
        return s.toString();
    }

    public boolean full() {
        // a NECTAR takes the room of two POLLEN
        int room = 0;
        for (char c : balls) room += c == NECTAR ? 2 : 1;
        return !ignoreSensors && (room >= 4 || beamFull);
    }

    public double nextRpm() {
        return !balls.isEmpty() && balls.get(0) == NECTAR ? Tuning.NECTAR_RPM : Tuning.POLLEN_RPM;
    }

    /** AUTO starts with 4 POLLEN loaded. */
    public void preload(int pollen) {
        clearBalls();
        for (int i = 0; i < pollen; i++) balls.add(POLLEN);
        unseen = pollen >= 4;               // the 4th stops short of the colour sensor
        sensorClear = false;                // the 3rd rests in front of it: that is not a ball going past
    }

    public void clearBalls() {
        balls.clear();
        beamFull = lastByBeam = unseen = false;
    }

    public void startMissCount() {
        missesInARow = 0;
    }

    /** The clock restarts at PLAY, so forget every time taken before it. */
    public void resetTimers() {
        since = 0;
        gateClosedAt = -10;
        noCountUntil = noDipUntil = wrongUntil = gateWarnUntil = fullWarnUntil = 0;
        intakeSlowSince = rampSlowSince = fullBeamSince = gateBeamSince = -1;
    }

    public void read() {
        ballMm = distance.getDistance(DistanceUnit.MM);
        gateBlocked = !gateBeam.getState();
        fullBlocked = !fullBeam.getState();
        intakeSpeed = intake.getVelocity();
        rampSpeed = ramp.getVelocity();
    }

    public void update(double time, Flywheel flywheel, boolean feedBlocked, double intakeScale) {
        watchShot(time, flywheel);
        watchColour(time);
        watchFullBeam(time);
        watchGateBeam(time);
        chooseState(time, flywheel, feedBlocked);
        drive(time, intakeScale);
    }

    private void watchColour(double time) {
        if (ballMm > Tuning.BALL_GONE_MM) sensorClear = true;
        if (ballMm >= Tuning.BALL_NEAR_MM || !sensorClear) return;
        sensorClear = false;
        // Only while balls are being brought in: during firing, balls already counted pass the sensor again.
        boolean bringingIn = state == State.COLLECT || state == State.COAST
                || state == State.FULL_EJECT || state == State.FULL;
        boolean counting = bringingIn && !ignoreSensors;
        if (!counting && !unseen) return;
        NormalizedRGBA c = colour.getNormalizedColors();
        boolean blue = c.blue >= c.red && c.blue >= c.green;
        boolean redBall = !blue && c.red > Tuning.RED_OVER_GREEN * c.green;
        boolean goingUp = state != State.SPIT && state != State.UNJAM && state != State.WRONG
                && state != State.BACK_OFF;
        if (unseen && goingUp && !blue && !redBall) {
            unseen = false;                 // the POLLEN we already counted, passing for the first time
        } else if (!counting) {
            return;
        } else if (red ? blue : redBall) {
            wrongBalls++;
            releaseCollect = true;
            wrongUntil = time + Tuning.WARN_S;
            enter(State.WRONG, time);
        } else if (time >= noCountUntil && balls.size() < 4) {
            balls.add(blue || redBall ? NECTAR : POLLEN);
        }
    }

    /** The 4th POLLEN stops before the colour sensor, so only this beam can see it. */
    private void watchFullBeam(double time) {
        boolean watching = !ignoreSensors && fullBlocked && (state == State.COLLECT || state == State.COAST);
        if (!watching) {
            fullBeamSince = -1;
            return;
        }
        if (fullBeamSince < 0) fullBeamSince = time;
        // a ball still to be seen may be the very one on the beam, and it is in the count already
        if (time - fullBeamSince <= Tuning.FULL_BEAM_S || full() || unseen) return;
        if (balls.size() < 3) fullWarnUntil = time + Tuning.WARN_S;
        beamFull = lastByBeam = unseen = true;
        while (balls.size() < 4) balls.add(POLLEN);
    }

    private void watchGateBeam(double time) {
        if (ignoreSensors || !gateBlocked || !balls.isEmpty()) {
            gateBeamSince = -1;
            return;
        }
        if (gateBeamSince < 0) gateBeamSince = time;
        if (time - gateBeamSince >= Tuning.BEAM_STUCK_S) gateWarnUntil = time + Tuning.WARN_S;
    }

    /** The wheel slowing down is how we know a ball left, even just after the gate has closed. */
    private void watchShot(double time, Flywheel flywheel) {
        if (!awaitingDip) return;
        boolean gateOpen = state == State.OPEN || state == State.BACK_OFF;
        if (!gateOpen && time - gateClosedAt > Tuning.LATE_DIP_S) {
            awaitingDip = false;
            return;
        }
        // an rpm near zero is a lost encoder or a jam, not a shot
        if (flywheel.state() != Flywheel.State.SPIN
                || flywheel.rpm() < Tuning.DIP_FAILED_FRACTION * targetAtOpen
                || rpmAtOpen - flywheel.rpm() < Tuning.DIP_FRACTION * targetAtOpen) return;
        if (countedMiss) misses--;
        shoot();
        if (state == State.OPEN) enter(State.FEED_WAIT, time);
    }

    private void chooseState(double time, Flywheel flywheel, boolean feedBlocked) {
        if (ignoreSensors) beamFull = false;
        if (!wantFire && state != State.OPEN) rampJammed = false;
        if (!wantCollect) releaseCollect = false;
        if (state == State.BACK_OFF) {
            if (time - since < Tuning.BACK_OFF_S) return;
            enter(State.IDLE, time);
        } else if (state == State.OPEN) {
            keepFeeding(time, flywheel, feedBlocked);
            return;
        }
        if (wantSpit) {
            enter(State.SPIT, time);
            if (time - since >= Tuning.SPIT_EMPTY_S) clearBalls();
        } else if (wantUnjam) {
            enter(State.UNJAM, time);
        } else if (state == State.SPIT || state == State.UNJAM) {
            enter(State.IDLE, time);
        } else if (state == State.WRONG) {
            if (time - since >= Tuning.WRONG_S || ignoreSensors) {
                noCountUntil = time + Tuning.WRONG_S;
                enter(State.IDLE, time);
            }
        } else if (state == State.FULL_EJECT) {
            boolean twoNectar = letters().indexOf("NN") >= 0;
            double length = twoNectar ? Tuning.FULL_EJECT_NECTAR_S : Tuning.FULL_EJECT_S;
            if (ignoreSensors) enter(State.IDLE, time);
            else if (time - since >= length) enter(State.FULL, time);
        } else if (wantFire) {
            startFeed(time, flywheel, feedBlocked);
        } else if (state == State.FEED_WAIT) {
            enter(State.IDLE, time);
        } else {
            collect(time);
        }
    }

    private void collect(double time) {
        boolean wanted = wantCollect && !releaseCollect;
        if (state == State.FULL) {
            // the ramp finishes its run even if RT is let go, or a second NECTAR stays at the entrance
            boolean settled = time - since >= Tuning.FULL_SETTLE_S;
            if (ignoreSensors || (!wanted && settled)) enter(State.IDLE, time);
        } else if (state == State.COLLECT) {
            if (full()) enter(State.FULL_EJECT, time);
            else if (!wanted) enter(State.COAST, time);
        } else if (wanted) {
            enter(full() ? State.FULL : State.COLLECT, time);
        } else if (state == State.COAST && time - since >= Tuning.COAST_S) {
            enter(State.IDLE, time);
        }
    }

    /** The only way the gate opens: from FEED_WAIT with the flywheel ready. No button gets past this. */
    private void startFeed(double time, Flywheel flywheel, boolean feedBlocked) {
        enter(State.FEED_WAIT, time);
        if (rampJammed || !flywheel.ready() || feedBlocked || time - gateClosedAt < Tuning.GATE_SETTLE_S) return;
        rpmAtOpen = flywheel.rpm();
        targetAtOpen = flywheel.target();
        awaitingDip = true;
        countedMiss = false;
        enter(State.OPEN, time);
    }

    /** Letting go of RB doesn't come here: a shot in progress is finished. */
    private void keepFeeding(double time, Flywheel flywheel, boolean feedBlocked) {
        boolean stopNow = wantSpit || wantUnjam || feedBlocked || flywheel.state() != Flywheel.State.SPIN
                || flywheel.rpm() < Tuning.DIP_FAILED_FRACTION * targetAtOpen;
        if (stopNow) {
            // the flag would come down on a ball half way through, so roll it back first
            enter(State.BACK_OFF, time);
        } else if (time - since >= Tuning.FEED_LIMIT_S) {
            misses++;
            missesInARow++;
            countedMiss = true;
            if (Math.abs(rampSpeed) < Tuning.STALL_CPS) rampJammed = true;
            else noDipUntil = time + Tuning.WARN_S;
            enter(State.FEED_WAIT, time);
        }
    }

    private void shoot() {
        awaitingDip = false;
        shots++;
        missesInARow = 0;
        beamFull = false;
        if (!balls.isEmpty()) balls.remove(0);
        if (balls.isEmpty()) lastByBeam = unseen = false;
    }

    private void enter(State next, double time) {
        if (next == state) return;
        boolean gateWasOpen = state == State.OPEN || state == State.BACK_OFF;
        if (gateWasOpen && next != State.OPEN && next != State.BACK_OFF) gateClosedAt = time;
        // a new state gets a new try
        intakeStalled = rampStalled = false;
        state = next;
        since = time;
        intakeSlowSince = rampSlowSince = -1;
    }

    /** Sets both motors and the servo from the state, every loop, so nothing keeps running by accident. */
    private void drive(double time, double intakeScale) {
        double in = 0, up = 0;
        switch (state) {
            case COLLECT: in = Tuning.COLLECT_INTAKE; up = Tuning.COLLECT_RAMP; break;
            case COAST: up = Tuning.COLLECT_RAMP; break;
            case FULL_EJECT: in = -1; up = Tuning.COLLECT_RAMP; break;
            case FULL: up = time - since < Tuning.FULL_SETTLE_S ? Tuning.COLLECT_RAMP : 0; break;
            case WRONG:
            case SPIT: in = -1; up = -Tuning.REVERSE_RAMP; break;
            case UNJAM: up = -Tuning.UNJAM_RAMP; break;
            case OPEN:
                up = Tuning.FEED_RAMP;
                // the last ball can be resting on the intake, and the eject may have moved it off the beam
                in = lastByBeam || (fullBlocked && !ignoreSensors) ? Tuning.FEED_INTAKE : 0;
                break;
            case BACK_OFF: up = -Tuning.REVERSE_RAMP; break;
            default: break;
        }
        in = Range.clip(in * intakeScale, -1, 1);

        intakeSlowSince = slowSince(intakeSlowSince, time, in, intakeSpeed);
        rampSlowSince = slowSince(rampSlowSince, time, up, rampSpeed);
        if (intakeSlowSince >= 0 && time - intakeSlowSince >= Tuning.STALL_S) intakeStalled = true;
        if (rampSlowSince >= 0 && time - rampSlowSince >= Tuning.STALL_S) rampStalled = true;
        intake.setPower(intakeStalled ? 0 : in);
        ramp.setPower(rampStalled ? 0 : up);

        boolean open = state == State.OPEN || state == State.BACK_OFF;
        double position = open ? Tuning.GATE_OPEN : Tuning.GATE_CLOSED;
        if (!open && !Double.isNaN(benchGate)) position = benchGate;
        setGate(position);
    }

    private void setGate(double position) {
        if (servoOn) gate.setPosition(position);
    }

    public void closeGate() {
        setGate(Tuning.GATE_CLOSED);
    }

    private static double slowSince(double since, double time, double power, double speed) {
        if (Math.abs(power) < Tuning.STALL_POWER || Math.abs(speed) >= Tuning.STALL_CPS) return -1;
        return since < 0 ? time : since;
    }

    public void addWarnings(List<String> warnings, double time) {
        if (intakeStalled) warnings.add("INTAKE STALL");
        if (rampStalled || rampJammed) warnings.add("RAMP STALL");
        if (time < noDipUntil) warnings.add("NO DIP");
        if (time < wrongUntil) warnings.add("WRONG COLOUR");
        if (time < gateWarnUntil) warnings.add("GATE BEAM");
        if (time < fullWarnUntil) warnings.add("FULL BEAM");
    }

    /** The X button: stop, but a ball under the flag is rolled back first. */
    public void cancel(double time) {
        wantSpit = wantUnjam = wantFire = wantCollect = false;
        benchGate = Double.NaN;
        rampJammed = false;
        if (state == State.OPEN) enter(State.BACK_OFF, time);
        else if (state != State.BACK_OFF) enter(State.IDLE, time);
    }

    /** Everything off and the gate closed at once. For STOP and the end of a period. */
    public void stop(double time) {
        cancel(time);
        enter(State.IDLE, time);
        awaitingDip = false;
        gateClosedAt = -10;                 // nothing holds the flywheel on
        intake.setPower(0);
        ramp.setPower(0);
        closeGate();
    }
}
