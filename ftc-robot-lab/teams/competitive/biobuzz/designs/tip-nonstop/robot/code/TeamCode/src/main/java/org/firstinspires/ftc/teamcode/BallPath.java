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
    public enum State { IDLE, COLLECT, COAST, FULL_EJECT, FULL, WRONG, SPIT, UNJAM, FEED_WAIT, OPEN }

    private static final char POLLEN = 'P', NECTAR = 'N';

    // what the driver or AUTO is asking for now; when two are asked, the first of these wins
    public boolean wantSpit, wantUnjam, wantFire, wantCollect;
    public boolean ignoreSensors;
    public double benchGate = Double.NaN;   // Bench moves the servo by hand while not feeding

    private final boolean red;
    private final DcMotorEx intake, ramp;
    private final Servo gate;
    private final DigitalChannel gateBeam, fullBeam;
    private final NormalizedColorSensor colour;
    private final DistanceSensor distance;

    private final List<Character> balls = new ArrayList<>();   // front (next to shoot) first
    private boolean beamFull;               // the full beam said full; kept until a ball leaves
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
        gate.setPosition(Tuning.GATE_CLOSED);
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
    public int wrongBalls() { return wrongBalls; }
    public boolean gateBlocked() { return gateBlocked; }
    public boolean fullBlocked() { return fullBlocked; }
    public DcMotorEx[] motors() { return new DcMotorEx[] {ramp, intake}; }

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
    }

    public void clearBalls() {
        balls.clear();
        beamFull = false;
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
        if (!bringingIn || ignoreSensors) return;
        NormalizedRGBA c = colour.getNormalizedColors();
        boolean blue = c.blue >= c.red && c.blue >= c.green;
        boolean redBall = !blue && c.red > Tuning.RED_OVER_GREEN * c.green;
        if (red ? blue : redBall) {
            wrongBalls++;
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
        if (time - fullBeamSince <= Tuning.FULL_BEAM_S || full()) return;
        if (balls.size() < 3) fullWarnUntil = time + Tuning.WARN_S;
        beamFull = true;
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

    private void chooseState(double time, Flywheel flywheel, boolean feedBlocked) {
        if (ignoreSensors) beamFull = false;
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
            feed(time, flywheel, feedBlocked);
        } else if (state == State.FEED_WAIT || state == State.OPEN) {
            enter(State.IDLE, time);
        } else {
            collect(time);
        }
    }

    private void collect(double time) {
        if (state == State.FULL) {
            if (!wantCollect || ignoreSensors) enter(State.IDLE, time);
        } else if (state == State.COLLECT) {
            if (full()) enter(State.FULL_EJECT, time);
            else if (!wantCollect) enter(State.COAST, time);
        } else if (wantCollect) {
            enter(full() ? State.FULL : State.COLLECT, time);
        } else if (state == State.COAST && time - since >= Tuning.COAST_S) {
            enter(State.IDLE, time);
        }
    }

    /** The only way the gate opens: from FEED_WAIT with the flywheel ready. No button gets past this. */
    private void feed(double time, Flywheel flywheel, boolean feedBlocked) {
        if (state != State.OPEN) {
            enter(State.FEED_WAIT, time);
            if (flywheel.ready() && !feedBlocked && time - gateClosedAt >= Tuning.GATE_SETTLE_S) {
                rpmAtOpen = flywheel.rpm();
                targetAtOpen = flywheel.target();
                enter(State.OPEN, time);
            }
            return;
        }
        double fall = rpmAtOpen - flywheel.rpm();
        // close if anything changed under us; an rpm near zero is a lost encoder, not a shot
        boolean abort = feedBlocked || flywheel.state() != Flywheel.State.SPIN
                || flywheel.target() != targetAtOpen
                || flywheel.rpm() < Tuning.DIP_FAILED_FRACTION * targetAtOpen;
        if (abort) {
            enter(State.FEED_WAIT, time);
        } else if (fall >= Tuning.DIP_FRACTION * targetAtOpen) {
            shoot();
            enter(State.FEED_WAIT, time);
        } else if (time - since >= Tuning.FEED_LIMIT_S) {
            misses++;
            missesInARow++;
            noDipUntil = time + Tuning.WARN_S;
            // the ramp never turned in all that time: it is jammed, so leave it off until RB is let go
            if (Math.abs(rampSpeed) < Tuning.STALL_CPS) rampStalled = true;
            enter(State.FEED_WAIT, time);
        }
    }

    private void shoot() {
        shots++;
        missesInARow = 0;
        beamFull = false;
        if (!balls.isEmpty()) balls.remove(0);
    }

    private void enter(State next, double time) {
        if (next == state) return;
        if (state == State.OPEN) gateClosedAt = time;
        // a new state gets a new try, but going round between the two firing states is not new
        boolean stillFiring = (state == State.OPEN || state == State.FEED_WAIT)
                && (next == State.OPEN || next == State.FEED_WAIT);
        if (!stillFiring) intakeStalled = rampStalled = false;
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
                // the last ball can be resting on the intake
                in = fullBlocked && !ignoreSensors ? Tuning.FEED_INTAKE : 0;
                break;
            default: break;
        }
        in = Range.clip(in * intakeScale, -1, 1);

        intakeSlowSince = slowSince(intakeSlowSince, time, in, intakeSpeed);
        rampSlowSince = slowSince(rampSlowSince, time, up, rampSpeed);
        if (intakeSlowSince >= 0 && time - intakeSlowSince >= Tuning.STALL_S) intakeStalled = true;
        if (rampSlowSince >= 0 && time - rampSlowSince >= Tuning.STALL_S) rampStalled = true;
        intake.setPower(intakeStalled ? 0 : in);
        ramp.setPower(rampStalled ? 0 : up);

        double position = state == State.OPEN ? Tuning.GATE_OPEN : Tuning.GATE_CLOSED;
        if (state != State.OPEN && !Double.isNaN(benchGate)) position = benchGate;
        gate.setPosition(position);
    }

    private static double slowSince(double since, double time, double power, double speed) {
        if (Math.abs(power) < Tuning.STALL_POWER || Math.abs(speed) >= Tuning.STALL_CPS) return -1;
        return since < 0 ? time : since;
    }

    public void addWarnings(List<String> warnings, double time) {
        if (intakeStalled) warnings.add("INTAKE STALL");
        if (rampStalled) warnings.add("RAMP STALL");
        if (time < noDipUntil) warnings.add("NO DIP");
        if (time < wrongUntil) warnings.add("WRONG COLOUR");
        if (time < gateWarnUntil) warnings.add("GATE BEAM");
        if (time < fullWarnUntil) warnings.add("FULL BEAM");
    }

    /** Everything off and the gate closed. */
    public void stop(double time) {
        wantSpit = wantUnjam = wantFire = wantCollect = false;
        benchGate = Double.NaN;
        enter(State.IDLE, time);
        intake.setPower(0);
        ramp.setPower(0);
        gate.setPosition(Tuning.GATE_CLOSED);
    }
}
