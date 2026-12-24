import static ftcsim.Sim.*;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.Gamepad;
import ftcsim.Sim;
import java.util.*;
import org.firstinspires.ftc.teamcode.Tuning;

/**
 * tip-the-hive's physics, and the driver's hands. Field inches for driving, mm along the ramp for balls.
 * ASSUMED numbers are marked. None of this shows that the real robot works.
 */
public class RobotSim {
    // drive: plan.md section 6 (test physics, assumed)
    static final double COUNTS_PER_IN = 47.5;        // computed
    static final double TRACK_IN = 14.4;             // computed from CAD

    // balls: CAD review (robot/reviews/mechanism.md, computed) and software.md
    static final double SMALL = 67.3, LARGE = 74.9;  // POLLEN diameter, assumed (gaps.md)
    static final double STEP_COUNTS = 530;            // ASSUMED: what one 508-count step really moves, with the coast
    // Ball, not belt. ASSUMED: the bench has tuned a step to move a ball software.md's 60 mm, coast included.
    static final double MM_PER_COUNT = 60.0 / STEP_COUNTS;
    static final double FINGER_PINCH_MM = 3;         // ASSUMED: a ball this far past its held place is under the finger
    static final double NOSE_MM = -60;               // ASSUMED: a ball reversed past here has left the robot
    static final double SERVO_TRAVEL_S = 0.15;       // ASSUMED: time for the finger to get out of the way
    static final double DIP = 0.85;                  // plan.md: flywheel loses about 15%
    static final double COUNTS_PER_RPM = 28.0 / 60;  // flywheel, 1:1, sourced

    public final Sim s;
    public final Sim.Motor left, right, intake, fly;
    public final Sim.ServoSim gate;

    public double x, y, startHeading = 90, travelled;
    public boolean imuFrozen;

    public static class Ball {
        double at, d;
        Ball(double d) { this.d = d; }
        double held() { return d < 71 ? 221.5 : 217.4; }     // lead ball resting on the finger
        double wheel() { return d < 71 ? 267 : 251; }        // where the flywheel first touches it
    }

    public final List<Ball> balls = new ArrayList<>();
    public double mmPerCount = MM_PER_COUNT;
    public int thrown, thrownSlow, pinched, pinchedFollowers, ejected, opens, steps, openedNotReady;
    public final List<Double> stepCounts = new ArrayList<>();
    public final List<Double> pinchedAt = new ArrayList<>();     // mm each pinched ball was past the finger
    public final List<Double> openTimes = new ArrayList<>();
    private boolean wasOpen, closing;
    private double closedSince;
    private double openSince, lastIntake, openedAtTicks;

    public RobotSim(OpMode o) throws Exception {
        s = new Sim().init(o);
        left = s.motor("left");
        right = s.motor("right");
        intake = s.motor("intake");
        fly = s.motor("flywheel");
        gate = s.servo("gate");
        fly.lag = 0.2;                                        // ASSUMED: a wheel and disc take longer than a drive motor
        s.physics.add(this::looseEncoders);
        s.physics.add(this::collectBuzzes);
        s.physics.add(this::drivePhysics);
        s.physics.add(this::gatePhysics);
        s.physics.add(this::ballPhysics);
    }

    /** From now on the servo may only be sent its two bench positions (software.md: the finger hits the wall otherwise). */
    public RobotSim limitServo() {
        gate.min = Math.min(Tuning.GATE_CLOSED, Tuning.GATE_OPEN);
        gate.max = Math.max(Tuning.GATE_CLOSED, Tuning.GATE_OPEN);
        return this;
    }

    public boolean gateOpen() { return Math.abs(gate.position - Tuning.GATE_OPEN) < 1e-6; }

    public boolean gateClosed() { return Math.abs(gate.position - Tuning.GATE_CLOSED) < 1e-6; }

    /** Balls held on the ramp, lead ball against the finger, each touching the one in front. */
    public void load(double... diameters) {
        balls.clear();
        for (double d : diameters) {
            Ball b = new Ball(d);
            b.at = balls.isEmpty() ? b.held() : last().at - (last().d + d) / 2;
            balls.add(b);
        }
        // a braked motor stops far sooner than the pretend motor's usual 0.1 s (ASSUMED 0.03 s)
        intake.lag = 0.03;
    }

    private Ball last() { return balls.get(balls.size() - 1); }

    /** A drive motor holding speed with its encoder cable out sees no speed and goes flat out (ASSUMED, driving review). */
    private void looseEncoders() {
        for (Sim.Motor m : new Sim.Motor[] {left, right})
            if (m.encoderUnplugged && !m.dead && m.load < 1 && m.mode == DcMotor.RunMode.RUN_USING_ENCODER && m.asked() != 0)
                m.speed = Math.signum(m.asked()) * m.top;
    }

    private final List<String> buzzed = new ArrayList<>();

    /** Reads what was sent to gamepad 1: "count short" or "count long". A pulse of half a second or more is long (ASSUMED). */
    private void collectBuzzes() {
        if (s.op == null || s.op.gamepad1 == null) return;
        Gamepad.RumbleEffect e;
        while ((e = s.op.gamepad1.rumbleQueue.poll()) != null) {
            int pulses = 0, longest = 0;
            boolean on = false;
            for (Gamepad.RumbleEffect.Step step : e.steps) {
                boolean now = step.large > 0 || step.small > 0;
                if (now && !on) pulses++;
                if (now) longest = Math.max(longest, step.duration);
                on = now;
            }
            if (pulses > 0) buzzed.add(pulses + (longest >= 500 || longest < 0 ? " long" : " short"));
        }
    }

    /** Every buzz since the last call. */
    public List<String> buzzes() {
        collectBuzzes();
        List<String> out = new ArrayList<>(buzzed);
        buzzed.clear();
        return out;
    }

    private void drivePhysics() {
        double l = -left.speed / COUNTS_PER_IN, r = right.speed / COUNTS_PER_IN;
        double turn = Math.toDegrees((r - l) / TRACK_IN) * s.dt;
        double heading = Math.toRadians(startHeading + trueYaw + turn / 2);
        x += (l + r) / 2 * Math.cos(heading) * s.dt;
        y += (l + r) / 2 * Math.sin(heading) * s.dt;
        travelled += Math.abs((l + r) / 2) * s.dt;
        trueYaw += turn;
        if (!imuFrozen) s.yawDegrees += turn;
    }

    public double trueYaw;                                    // degrees since the start, + is left

    private void gatePhysics() {
        boolean open = !Double.isNaN(gate.position) && gateOpen();
        if (open && !wasOpen) {
            opens++;
            openSince = s.time;
            openTimes.add(s.time);
            openedAtTicks = intake.ticks;
            double want = fly.asked();
            // software.md: never open the gate with the flywheel slow or off (4% band, 1% extra for one loop of physics)
            if (!(want > 900 && Math.abs(fly.speed - want) <= 0.05 * want)) openedNotReady++;
        }
        if (!open && wasOpen) {
            double moved = openedAtTicks - intake.ticks;      // collect is negative in the motor's own sense
            if (moved > 100) {
                steps++;
                stepCounts.add(moved);
                fly.speed *= DIP;
            }
            closing = true;
            closedSince = s.time;
        }
        // judged when the finger arrives, so the balls have finished coasting
        if (closing && !open && s.time - closedSince >= SERVO_TRAVEL_S - 1e-9) {
            closing = false;
            for (Ball b : balls)
                if (b.at > b.held() + FINGER_PINCH_MM) {
                    pinched++;
                    if (b != balls.get(0)) pinchedFollowers++;     // not the ball at the front of the queue
                    pinchedAt.add(Math.round((b.at - b.held()) * 10) / 10.0);
                }
        }
        wasOpen = open;
    }

    private void ballPhysics() {
        double move = (lastIntake - intake.ticks) * mmPerCount;
        lastIntake = intake.ticks;
        if (balls.isEmpty()) return;
        // the finger stops a ball coming up behind it; the belt slips underneath
        boolean finger = wasOpen ? s.time - openSince < SERVO_TRAVEL_S : !closing;
        Ball ahead = null;
        for (Iterator<Ball> it = balls.iterator(); it.hasNext(); ) {
            Ball b = it.next();
            double to = b.at + move;
            if (move > 0 && finger && b.at <= b.held() + 0.5) to = Math.min(to, Math.max(b.at, b.held()));
            if (move > 0 && ahead != null) to = Math.min(to, Math.max(b.at, ahead.at - (ahead.d + b.d) / 2));
            b.at = to;
            if (b.at >= b.wheel()) {
                it.remove();
                thrown++;
                if (!(fly.speed >= 0.8 * 2000 * COUNTS_PER_RPM)) thrownSlow++;
                fly.speed *= DIP;
            } else if (b.at < NOSE_MM) {
                it.remove();
                ejected++;
            } else ahead = b;
        }
    }

    // ---- the driver

    public RobotSim play() { s.play(); return this; }

    public RobotSim loop(double seconds) { s.loop(seconds); return this; }

    /** Press and let go. */
    public void tap(Button b) {
        b.set(true);
        s.loop(0.06);
        b.set(false);
        s.loop(0.06);
    }

    public interface Button { void set(boolean down); }

    public Button y() { return v -> s.pad1.y = v; }
    public Button a() { return v -> s.pad1.a = v; }
    public Button b() { return v -> s.pad1.b = v; }
    public Button xButton() { return v -> s.pad1.x = v; }
    public Button up() { return v -> s.pad1.dpad_up = v; }
    public Button down() { return v -> s.pad1.dpad_down = v; }
    public Button dRight() { return v -> s.pad1.dpad_right = v; }
    public Button dLeft() { return v -> s.pad1.dpad_left = v; }

    /** Runs until the condition holds; fails after the limit. Returns the seconds it took. */
    public double until(java.util.function.BooleanSupplier c, double limit, String what) {
        double from = s.time;
        while (!c.getAsBoolean()) {
            check(s.time - from < limit, "waited " + limit + " s for " + what + ". " + state());
            s.loop(s.dt);
        }
        return s.time - from;
    }

    /** Loops, and fails as soon as the condition stops holding. */
    public void during(double seconds, java.util.function.BooleanSupplier c, String what) {
        for (int n = (int) Math.round(seconds / s.dt); n > 0; n--) {
            s.loop(s.dt);
            check(c.getAsBoolean(), what + " (at " + fmt(s.time) + " s). " + state());
        }
    }

    public String state() {
        return "Robot: t=" + fmt(s.time) + " motors as a share of free speed: left " + share(left) + ", right " + share(right)
                + ", intake " + share(intake) + ", flywheel " + share(fly) + "; gate " + gate.position + "; screen " + s.screen;
    }

    static String fmt(double v) { return String.format("%.2f", v); }

    static double share(Sim.Motor m) { double v = m.asked() / m.top; return Math.round(v * 1000) / 1000.0; }

    /** The first word of a screen line, or "" if the line isn't there. */
    public String word(String key) {
        String v = s.screen.get(key);
        return v == null ? "" : v.trim().split("\\s+")[0];
    }

    public String line(String key) {
        String v = s.screen.get(key);
        return v == null ? "" : v;
    }

    public boolean still(Sim.Motor... m) {
        for (Sim.Motor each : m) if (Math.abs(each.asked()) > 1e-6) return false;
        return true;
    }

    public void checkAllOff(String when) {
        check(still(left, right, intake, fly), when + ": every motor should be off. " + state());
        check(gateClosed(), when + ": the gate should be closed. " + state());
    }

    /** Flywheel on and up to speed. */
    public void spinUp() {
        tap(a());
        until(() -> word("flywheel").equals("READY"), 4, "the flywheel to show READY after A");
    }

    public void shootHeld(boolean down) { s.pad1.right_bumper = down; }
}
