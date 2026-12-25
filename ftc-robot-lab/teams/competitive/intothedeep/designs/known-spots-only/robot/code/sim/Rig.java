import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.hardware.DcMotor;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.Gamepad;
import ftcsim.Sim;
import java.util.*;
import java.util.function.BooleanSupplier;
import java.util.function.Consumer;

/** This robot's physics, and the safety rules that are watched on every loop of every test.
 *  Sizes and ratios: interfaces.md and code/plan.md. "A" marks a number assumed here or in the plan.
 *  Physical directions (A, plan 1.3): lift and arm motors turn positive for up with direction FORWARD;
 *  the drive motors face outward, so a left motor turns negative and a right motor positive to go forward. */
public class Rig {
    static final double LIFT_C = 4.405, ARM_C = 3.2, DRIVE_C = 2.244;   // counts per mm, deg, mm
    static final double TURN_RADIUS = 312.5;                            // A, mm
    /** Sideways mm travelled per mm of wheel rolling: mecanum wheels slip. The plan's STRAFE_SCALE (A: measure). */
    public double strafe = 0.9;
    static final double ARM_TOP = 600, DRIVE_TOP = 2800;                // counts/s: Core Hex 125 rpm, HD Hex 18.9:1 (A)
    static final double ARM_WEIGHT = 0.094;                             // of stall, level: 1.2 of 12.8 Nm (plan 7)
    static final double SNAP_FROM = 585, SNAPPED = 510, CLIP_GIVES = 0.5; // A: the pipe loads the arm from 585 until 0.5 s at the bottom
    static final double LIFT_STALL_N = 166, LIFT_WEIGHT_N = 20;           // plan: LIFT_KG = 20 N / 166 N
    static final double LIFT_FALL = 150;                                // A: mm/s the unpowered floating lift sinks
    static final double RUNG_STOP = 277;                                // lift where the claw base meets the LOW RUNG
    static final double GRAB_MM = 35;                                    // A: how far off the claw still picks up
    static final double CLAW_REACH = 181 / 25.4;                        // wheel centre to claw at FLOOR, in
    static final double STUB_AHEAD = 254 / 25.4, STUB_HALF = 180 / 25.4, WALL = 70.5, BARRIER = 14.75;   // field, in (A)

    public final Sim s;
    public OpMode op;
    // where the mechanisms and the robot really are, whatever the program believes
    public double lift = 30.5, arm = -41;            // mm, deg
    public double x = -62.1, y = 38, heading = 90;   // blue field inches and degrees: AUTO's start S
    public double fwdMm, rightMm;                    // travel in the robot's own directions
    private double yawAtStart;
    // the world
    public double liftMin = -3, liftMax = 720, armMin = -65, armMax = 105;    // A: hard stops
    public boolean gravity, field, rungStop;
    public double armWeight = ARM_WEIGHT;
    public double pipe;                              // push of the CHAMBER pipe on a SPECIMEN snapping on, of arm stall
    public double liftPushN;                         // steady push of the pipe up on the lift, N, from the snap until release
    public boolean liftPushed;
    public double worstDeflection;                   // deg the arm was off -46.6 while the pipe pushed
    private double atBottom;
    public int rumbles, zeroPowerCalls;
    public int liftSensor, armSensor;                // 0 works, 1 stuck pressed, -1 stuck open or unplugged (reads the same)
    // rules watched every loop; a test switches one off only when its own set-up breaks the premise
    public boolean watchFloor = true, watchJaw = true, watchTop = true, watchEnds = true, watchArmPower = true,
            watchAccel = true;
    // game pieces
    public final List<double[]> samples = new ArrayList<>(Arrays.asList(new double[] {-25.75, 48}, new double[] {-25.75, 58}));
    public boolean holding, playing;
    public int basket, pickups;
    public final List<Double> grabMissMm = new ArrayList<>();  // claw centre to the nearest SAMPLE, each time it closes on the floor
    public final List<String> drops = new ArrayList<>();
    public final List<String> opens = new ArrayList<>();      // the AUTO step at each time the claw opened
    private boolean wasOpen, wasIn;
    public final List<String> steps = new ArrayList<>();      // AUTO steps as they appear
    public final Map<String, double[]> endOfStep = new LinkedHashMap<>();  // "RAISE#1" -> {x, y, heading} when it ended
    private final Map<String, Integer> seen = new HashMap<>();
    public double lowestRestPower;                            // most downward lift power while on the rung
    private final double[] lastAsked = new double[4];
    private static final String[] WHEELS = {"frontLeft", "frontRight", "rearLeft", "rearRight"};

    public Rig(OpMode o) throws Exception {
        OpMode.blackboard.clear();
        s = new Sim();
        s.motor("arm").top = ARM_TOP;
        for (String w : WHEELS) s.motor(w).top = DRIVE_TOP;
        s.physics.add(this::physics);
        for (String name : s.motors.keySet()) countZeroPowerCalls(name);
        sensors();
        op = o;
    }

    private void countZeroPowerCalls(String name) {
        Object real = s.devices.get(name);
        s.devices.put(name, java.lang.reflect.Proxy.newProxyInstance(Rig.class.getClassLoader(), new Class<?>[] {DcMotorEx.class}, (p, m, a) -> {
            if (m.getName().equals("setZeroPowerBehavior")) zeroPowerCalls++;
            try {
                return m.invoke(real, a);
            } catch (java.lang.reflect.InvocationTargetException e) {
                throw e.getCause();
            }
        }));
    }

    public Rig init() {
        sensors();                  // where the test has put things
        s.init(op);
        s.initLoop(0.2);
        flush();
        return this;
    }

    public Rig play() {
        yawAtStart = s.yawDegrees;
        holding = true;             // the preload
        playing = true;
        s.play();
        flush();
        return this;
    }

    public Rig start() { return init().play(); }

    /** A second OpMode on the same robot, as TeleOp after AUTO. The SDK resets directions and modes, not encoders. */
    public Rig next(OpMode o) {
        stop();
        for (Sim.Motor m : s.motors.values()) {
            m.reverse = false;
            m.speed = 0;                  // at rest by the time the drivers press INIT again
            m.usesVelocity = false;
            m.brake = false;
            m.mode = DcMotor.RunMode.RUN_WITHOUT_ENCODER;
        }
        for (Sim.ServoSim v : s.servos.values()) v.reverse = false;
        s.screen.clear();
        java.util.Arrays.fill(lastAsked, 0);      // STOP cut the wheels
        playing = false;
        op = o;
        return this;
    }

    public void stop() {
        s.stop();
        playing = false;
    }

    public void run(double seconds) {
        s.loop(seconds);
        flush();
    }

    public boolean until(BooleanSupplier done, double limit) {
        for (double t = 0; t < limit; t += s.dt) {
            if (done.getAsBoolean()) return true;
            run(s.dt);
        }
        return done.getAsBoolean();
    }

    /** The SDK sends the telemetry after every loop; do it for a program that leaves that to the SDK. */
    private void flush() {
        Map<String, String> before = new LinkedHashMap<>(s.screen);
        op.telemetry.update();
        if (s.screen.isEmpty()) s.screen.putAll(before);
    }

    // ---- driver ----
    public void tap(Consumer<Gamepad> down, Consumer<Gamepad> up) {
        down.accept(s.pad1);
        run(0.1);
        up.accept(s.pad1);
        run(0.04);
    }
    public void a() { tap(g -> g.a = true, g -> g.a = false); }
    public void b() { tap(g -> g.b = true, g -> g.b = false); }
    public void x() { tap(g -> g.x = true, g -> g.x = false); }
    public void y() { tap(g -> g.y = true, g -> g.y = false); }
    public void claw() { tap(g -> g.right_bumper = true, g -> g.right_bumper = false); }
    public void score() { tap(g -> g.right_trigger = 1, g -> g.right_trigger = 0); }
    public void up() { tap(g -> g.dpad_up = true, g -> g.dpad_up = false); }
    public void down() { tap(g -> g.dpad_down = true, g -> g.dpad_down = false); }
    public void rezero() {
        s.pad1.dpad_left = true;
        run(1.1);                   // RE-ZERO wants a 1 s hold
        s.pad1.dpad_left = false;
        run(0.04);
    }
    public void hangUp() { tap(g -> g.left_bumper = true, g -> g.left_bumper = false); }
    public void hang() { tap(g -> g.start = true, g -> g.start = false); }
    public void cancel() { tap(g -> g.back = true, g -> g.back = false); }

    // ---- what the program shows and commands ----
    public String screen(String key) { return String.valueOf(s.screen.get(key)); }
    public String step() { return screen("step"); }
    public String warn() { String w = s.screen.get("warn"); return w == null ? "" : w; }
    public double power(String motor) {
        Sim.Motor m = s.motor(motor);
        return m.usesVelocity ? m.target / m.top : m.power;
    }
    public double servo(String n) { return s.servo(n).position; }
    public boolean clawClosed() { return Math.abs(servo("claw") - 0.50) < 0.01; }
    public boolean clawOpen() { return Math.abs(servo("claw") - 0.64) < 0.01; }
    public boolean wristA() { return Math.abs(servo("wrist") - 0.33) < 0.01; }
    public boolean wristB() { return Math.abs(servo("wrist") - 0.67) < 0.01; }
    public boolean latchIn() { return Math.abs(servo("latch") - 0.67) < 0.01; }
    public boolean latchOut() { return Math.abs(servo("latch") - 0.33) < 0.01; }

    public String state() {
        return String.format("[t=%.2f pose=%s step=%s lift=%.0f (power %.2f) arm=%.0f (power %.2f) claw=%.2f warn='%s' at x=%.1f y=%.1f h=%.0f]",
                s.time, screen("pose"), step(), lift, power("liftA"), arm, power("arm"), servo("claw"), warn(), x, y, heading);
    }

    public void check(boolean ok, String what) { Sim.check(ok, what + " " + state()); }

    public void atPose(double wantLift, double wantArm, boolean a, String name) {
        check(Math.abs(lift - wantLift) <= 6, name + ": lift is at " + Math.round(lift) + " mm, should be " + wantLift);
        check(Math.abs(arm - wantArm) <= 3, name + ": arm is at " + Math.round(arm) + " deg, should be " + wantArm);
        check(a ? wristA() : wristB(), name + ": wrist servo is " + servo("wrist") + ", should be stop " + (a ? "A" : "B"));
    }

    /** Commanded speed of a wheel, counts/s, positive meaning it rolls the robot forward. */
    public double wheelAsked(int i) {
        Sim.Motor m = s.motor(WHEELS[i]);
        return m.asked() * (i % 2 == 0 ? -1 : 1);
    }

    public void everythingOff(String when) {
        for (Sim.Motor m : s.motors.values())
            check(m.asked() == 0, when + ": motor " + m.name + " is still asked for " + Math.round(m.asked()) + " counts/s, should be 0");
    }

    public void everythingDriveStill() {
        for (int i = 0; i < 4; i++) check(Math.abs(wheelAsked(i)) < 40, "wheel " + i + " is still asked for " + Math.round(wheelAsked(i)) + " counts/s");
    }

    // ---- the physics ----
    private void physics() {
        if (playing && s.time > 0) flush();
        if (op.gamepad1.rumbleQueue.poll() != null) rumbles++;
        rules();                        // the outputs of the last loop, against the places the program saw
        moveLift();
        loadArm();
        moveArm();
        drive();
        sensors();
        pieces();
        track();
    }

    private void rules() {
        if (!playing) return;
        String pose = screen("pose");
        double p = power("liftA"), q = power("liftB");
        check(Math.abs(p - q) < 1e-9, "the two lift motors share a shaft but got power " + p + " and " + q);
        boolean hang = pose.equals("HANGING") || pose.equals("HUNG");
        if (watchTop) check(!(lift >= 690.5 && p > 0), "lift is at " + Math.round(lift) + " mm (top 690) and is still powered up, " + p);
        if (watchEnds && !hang)
            check(!((lift >= 642 || lift <= 48) && Math.abs(p) > 0.36), "lift within 50 of an end gets power " + p + ", should be 0.35 at most");
        if (watchArmPower && !pose.equals("CHAMBER"))
            check(Math.abs(power("arm")) <= 0.601, "arm power " + power("arm") + " outside CHAMBER, should be 0.6 at most");
        boolean gaveUp = warn().startsWith("LIFT");     // a cut lift has no target any more
        boolean high = lift > 155 || !gaveUp && (pose.equals("CHAMBER") || pose.equals("BASKET") || pose.equals("HANG_UP"));
        boolean ended = !s.screen.containsKey("step") ? false : s.time >= 29.4;      // AUTO_END cuts at once
        for (int i = 0; i < 4; i++) {
            Sim.Motor m = s.motor(WHEELS[i]);
            double v = m.usesVelocity ? m.target : m.power * m.top;
            if (watchAccel && high && !ended)
                check(Math.abs(v - lastAsked[i]) <= 4400 * s.dt * 1.05 + 0.5, "lift is high and " + WHEELS[i] + "'s commanded speed jumped from "
                        + Math.round(lastAsked[i]) + " to " + Math.round(v) + " counts/s in one loop: more than 4400 counts/s^2");
            lastAsked[i] = v;
        }
    }

    private void moveLift() {
        Sim.Motor a = s.motor("liftA"), b = s.motor("liftB");
        double shaft = (a.speed + b.speed) / 2;
        if (gravity && playing && a.power == 0 && b.power == 0 && !a.usesVelocity && !a.brake && !b.brake && a.load < 1)
            shaft = -LIFT_FALL * LIFT_C;
        if (liftPushN > 0) {           // only these tests weigh the lift: its weight is what the gravity term is for
            double push = 0;
            if (screen("pose").equals("CHAMBER") && clawClosed() && lift < SNAP_FROM) {
                push = liftPushN * Math.min(1, (SNAP_FROM - lift) / 30);
                liftPushed = true;
            }
            if (a.load < 1 && (a.power != 0 || push > 0))
                shaft += (push - LIFT_WEIGHT_N) / LIFT_STALL_N * a.top * Math.min(1, s.dt / a.lag);
        }
        double before = lift, to = lift + shaft * s.dt / LIFT_C;
        double floor = liftMin;
        if (rungStop && atBarrier() && Math.abs(arm) < 15 && before >= RUNG_STOP - 1e-6) {
            floor = RUNG_STOP;
            if (before <= RUNG_STOP + 1) lowestRestPower = Math.min(lowestRestPower, power("liftA"));
        }
        double clamped = Math.max(floor, Math.min(liftMax, to));
        // both encoders follow the one shaft
        double moved = (clamped - before) * LIFT_C;
        a.ticks += moved - a.speed * s.dt;
        b.ticks += moved - b.speed * s.dt;
        if (clamped != to) a.speed = b.speed = 0;
        else a.speed = b.speed = shaft;
        lift = clamped;
    }

    /** A DC motor under load: the weight, and the pipe, take their share of the stall torque off the speed. Gearbox
     *  friction is assumed to hold the arm while nothing drives or pushes it. */
    private void loadArm() {
        Sim.Motor m = s.motor("arm");
        double push = 0;
        if (pipe > 0 && screen("pose").equals("CHAMBER") && clawClosed() && lift < SNAP_FROM) {
            atBottom = lift <= SNAPPED ? atBottom + s.dt : 0;
            if (atBottom < CLIP_GIVES) {
                push = pipe * Math.min(1, (SNAP_FROM - lift) / 30);
                worstDeflection = Math.max(worstDeflection, Math.abs(arm + 46.6));
            }
        }
        if (m.load >= 1 || power("arm") == 0 && push == 0) return;
        double change = (armWeight * Math.cos(Math.toRadians(arm)) - push) * m.top * Math.min(1, s.dt / m.lag);
        m.speed -= change;
        m.ticks -= change * s.dt;
    }

    private void moveArm() {
        Sim.Motor m = s.motor("arm");
        double to = arm + m.speed * s.dt / ARM_C, clamped = Math.max(armMin, Math.min(armMax, to));
        if (clamped != to) {
            m.ticks += (clamped - to) * ARM_C;
            m.speed = 0;
        }
        arm = clamped;
    }

    /** Something outside pushes the arm: the encoder sees it. */
    public void bumpArm(double deg) {
        arm += deg;
        s.motor("arm").ticks += deg * ARM_C;
    }

    private void drive() {
        double fl = -s.motor("frontLeft").speed, fr = s.motor("frontRight").speed;
        double rl = -s.motor("rearLeft").speed, rr = s.motor("rearRight").speed;
        double forward = (fl + fr + rl + rr) / 4 / DRIVE_C * s.dt;
        double right = (fl - fr - rl + rr) / 4 / DRIVE_C * strafe * s.dt;
        double turn = Math.toDegrees((-fl + fr - rl + rr) / 4 / DRIVE_C / TURN_RADIUS) * s.dt;      // CCW
        fwdMm += forward;
        rightMm += right;
        s.yawDegrees += turn;
        heading = 90 + s.yawDegrees - yawAtStart;
        double h = Math.toRadians(heading);
        x += (forward * Math.cos(h) + right * Math.sin(h)) / 25.4;
        y += (forward * Math.sin(h) - right * Math.cos(h)) / 25.4;
        if (!field) return;
        h = Math.toRadians(heading);
        for (int side = -1; side <= 1; side += 2) {       // the two stub tips stop on walls and barrier
            double tx = x + STUB_AHEAD * Math.cos(h) - side * STUB_HALF * Math.sin(h);
            double ty = y + STUB_AHEAD * Math.sin(h) + side * STUB_HALF * Math.cos(h);
            if (tx < -WALL) x += -WALL - tx;
            if (ty > WALL) y -= ty - WALL;
            if (Math.abs(x) < 24 && Math.sin(h) < -0.7 && y > BARRIER && ty < BARRIER) y += BARRIER - ty;
        }
    }

    private boolean atBarrier() {
        return Math.abs(x) < 24 && Math.sin(Math.toRadians(heading)) < -0.9 && y - STUB_AHEAD < BARRIER + 2.5;
    }

    private void sensors() {
        // true = not pressed
        s.digital("liftTouch").high = liftSensor == 0 ? lift > 0.5 : liftSensor < 0;
        s.digital("armTouch").high = armSensor == 0 ? arm > -46.3 : armSensor < 0;
    }

    private void pieces() {
        double claw = servo("claw");
        if (Double.isNaN(claw)) return;
        boolean open = claw > 0.57;
        if (playing) {
            if (watchJaw) check(!(open && lift > 51 && lift < 89), "jaws are open with the lift at " + Math.round(lift) + " mm: they hit the decks");
            if (latchIn() && !wasIn) {                // interlock 8
                check(!s.digital("liftTouch").high, "latch went IN while the lift sensor is open");
                check(Integer.parseInt(screen("lift")) <= 15, "latch went IN with the lift reading " + screen("lift") + " mm, limit 15");
            }
            wasIn = latchIn();
            if (watchFloor) check(!(arm < -44.5 && lift < 55), "arm is at " + Math.round(arm) + " deg with the lift at "
                    + Math.round(lift) + " mm: the claw is in the TILES");
            if (watchTop) check(lift <= 693, "lift went to " + Math.round(lift) + " mm, top is 690");
        }
        double h = Math.toRadians(heading);
        double cx = x + CLAW_REACH * Math.cos(h), cy = y + CLAW_REACH * Math.sin(h);
        boolean floor = lift < 20 && arm > -46 && arm < -37;
        if (open && !wasOpen) {
            opens.add(step());
            if (holding) {
                if (lift >= 670 && arm >= 50 && Math.hypot(x + 58.4, y - 58.4) <= 3.5 && Math.abs(heading - 135) <= 10) basket++;
                else drops.add(String.format("dropped at x=%.1f y=%.1f lift=%.0f arm=%.0f step=%s", x, y, lift, arm, step()));
                holding = false;
            }
        }
        if (!open && wasOpen && floor) {
            double near = Double.MAX_VALUE;
            for (double[] p : samples) near = Math.min(near, Math.hypot(p[0] - cx, p[1] - cy) * 25.4);
            if (playing && !samples.isEmpty()) grabMissMm.add(near);
            for (Iterator<double[]> i = samples.iterator(); i.hasNext(); ) {
                double[] p = i.next();
                if (Math.hypot(p[0] - cx, p[1] - cy) * 25.4 <= GRAB_MM) {
                    i.remove();
                    holding = true;
                    pickups++;
                }
            }
        }
        wasOpen = open;
    }

    private void track() {
        if (!playing || !s.screen.containsKey("step")) return;
        String now = step();
        String last = steps.isEmpty() ? null : steps.get(steps.size() - 1);
        if (now.equals(last)) return;
        if (last != null) {
            int n = seen.merge(last, 1, Integer::sum);
            endOfStep.put(last + "#" + n, new double[] {x, y, heading});
        }
        steps.add(now);
    }
}
