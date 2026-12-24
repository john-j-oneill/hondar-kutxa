import static ftcsim.Sim.*;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.hardware.Gamepad;
import ftcsim.Sim;
import java.util.*;
import java.util.function.Consumer;
import org.firstinspires.ftc.teamcode.*;

/** tip-nonstop's pretend physics: drive on the field, balls on the ramp, the flywheel, the gate and a fake camera.
 *
 *  Field inches as in games/biobuzz/field.md: origin mid field, +x audience's right, +y away from the audience.
 *  psi = field heading, counter-clockwise degrees, 0 = intake toward the audience wall (-y).
 *  Every motor and ball number below is "physical positive": drive forward, collect, up the ramp, launch.
 *
 *  Sources: M CAD, S sourced, C computed, A assumed. */
public class Pretend {
    // ---- ball path: millimetres up the ramp from the channel entrance (cad/model.py)
    static final double COLOUR_S = 36, COLOUR_H = 15;       // M colour sensor window
    static final double GATE_BEAM_S = 160, GATE_BEAM_H = 30;// M
    static final double FULL_BEAM_S = -16, FULL_BEAM_H = 12;// M
    static final double PADDLE_S = 222;                     // M closed paddle's face (S_GATE 226 - 4)
    // C travel from resting on the gate to touching the wheel (cad/model.py geometry): small pollen, small nectar
    static final double POLLEN_TO_WHEEL = 45, NECTAR_TO_WHEEL = 30;
    static final double POLLEN_R = 33.65, NECTAR_R = 43.8;  // M small pollen, small nectar (cad/model.py BALLS)
    static final double BIG_POLLEN_R = 37.45, BIG_NECTAR_R = 47.65;   // M
    static final double CLOSE_TAKES = 0.1;                  // A seconds the flag takes to come up (a real 95 degrees: nearer 0.2)
    static final double MOUTH_S = -90, OUT_S = -95;         // A where a ball enters, and where it has left the robot
    // A the reversing intake slips on a ball for this long before it drags it. Chosen so the plan's 0.25 s
    //   full-eject leaves the 4th POLLEN on the full beam; nothing measured says it will
    static final double SLIP_S = 0.25, SLIP = 0.3;
    static final double INTAKE_MM = 0.125, RAMP_MM = 0.25;  // A ball travel per motor count (700 mm/s on the ramp at full)
    // ---- flywheel
    static final double COUNTS_PER_WHEEL_REV = 40.55;       // C
    static final double SPIN_LAG = 0.3, COAST_LAG = 0.6;    // A seconds
    static final double THROW_KEEPS = 0.90;                 // A speed left after a throw (plan section 6)
    // ---- drive
    static final double COUNTS_PER_IN = 44.66;              // C
    static final double STRAFE_SLIP = 1.15;                 // A
    static final double TURN_ARM = 14.55;                   // M half track + half wheelbase, in
    static final double HALF_W = 8.74, AHEAD = 9.21, BEHIND = 8.50;   // M robot outline about its centre
    // ---- camera
    static final double CAM_BACK = 7.13, CAM_UP = 7.40, PITCH = Math.toRadians(48);   // M
    static final double VIEW_HALF_X = 24, VIEW_HALF_Z = 19; // A C270 at 640x480, degrees
    static final double CELL_X = 12.75;                     // S field.md: HIVE centres
    static final double UP_Y = 16.2, UP_H = 58.4;           // C opening centre of an up CELL (plan; field.md gives 15.5, 59.6)
    static final double DOWN_Y = 20.0, DOWN_H = 35.5;       // C down CELL
    static final double TIP_TAKES = 0.6;                    // A seconds
    // C tag cluster: under the CELL floor, {|y|, z} from field.md, its face tilted 30 degrees with the arm
    static final double TAG_UP_Y = 12.8, TAG_UP_Z = 49.9, TAG_DOWN_Y = 10.3, TAG_DOWN_Z = 34.2;
    // ---- field fixed parts (field.md)
    static final double WALL = 72, FRAME_X = 24.7, FRAME_Y = 19.5;
    static final double[][] FLOWERS = {{-24, 69}, {69, 24}, {24, -69}, {-69, -24}};
    static final double FLOWER_R = 4.0;                     // A: field.md gives only the 4.0 opening and ~3 from the wall
    static final double MOUTH_HALF = 5.7;                   // A intake mouth half width (plan section 1)

    static final String[] DRIVE = {"driveFL", "driveFR", "driveRL", "driveRR"};

    public static class Ball {
        public double s, r;
        public final char kind;                              // P pollen, R red nectar, B blue nectar
        Ball(char k, double s) { this(k, s, false); }
        Ball(char k, double s, boolean big) { kind = k; this.s = s; r = k == 'P' ? (big ? BIG_POLLEN_R : POLLEN_R) : (big ? BIG_NECTAR_R : NECTAR_R); }
    }

    public final Sim s;
    public final OpMode op;
    public final boolean red;
    public double x, y, psi;

    // balls and faults
    public final List<Ball> balls = new ArrayList<>();       // on board, any order
    public int thrown, ejected;
    public boolean big;                                      // balls offered from now on are the biggest size
    public final List<String> buzz1 = new ArrayList<>(), buzz2 = new ArrayList<>();   // rumbles sent to each gamepad
    private double closing = -1;
    public final List<Double> throwRpm = new ArrayList<>(), openRpm = new ArrayList<>();
    public final List<String> openWhileSlow = new ArrayList<>();
    public final List<String> pinched = new ArrayList<>();  // the flag closed onto a ball standing part way through
    public boolean jammed;                                   // balls do not move
    public Boolean gateBeamStuck, fullBeamStuck;             // null works, true stuck blocked, false stuck clear
    public String colourStuck;                               // null works, "near", "far"
    public boolean leftFlyDead, rightFlyDead;
    public double wheel;                                     // flywheel: motor counts per second, launch positive
    private boolean gateWasOpen;
    private double reversing;

    // camera
    public boolean cameraOk = true, quiet, blank;
    public int closed;
    public final Map<String, double[]> cells = new LinkedHashMap<>();   // name -> {x, y, H, up 1/0, moved since}
    public double jumpX, jumpH;                              // added to the next frame only
    /** A degrees between the line of sight and the tag's face for a detection. 0 is generous to the camera. */
    public double minGraze = 0;
    public double droop;                                     // added to every opening's height, as long as it is set
    private long lastFrame = -1;

    // field
    public final List<String> hits = new ArrayList<>();
    public final List<double[]> garden = new ArrayList<>();  // balls still in the two GARDENS

    /** Set before teleop() to hand it a heading, as an AUTO would. */
    public static double carry = Double.NaN;

    private Pretend(String mode, boolean red) throws Exception {
        this.red = red;
        s = new Sim();
        for (boolean far : new boolean[] {false, true}) {
            cell("RED " + (far ? "SCORING" : "AUDIENCE"), -CELL_X, far, !far);    // start: red up on the audience side
            cell("BLUE " + (far ? "SCORING" : "AUDIENCE"), CELL_X, far, far);     //        blue up on the far side
        }
        for (int i = 0; i < 4; i++) {
            garden.add(new double[] {-70.6 + 2.8 * i, -70.6});
            garden.add(new double[] {70.6 - 2.8 * i, 70.6});
        }
        for (String n : new String[] {"flywheelLeft", "flywheelRight"}) s.motor(n).lag = 1e30;   // wheel() sets them
        double a = Tuning.GATE_CLOSED, b = Tuning.GATE_OPEN;                       // guesses to be found on Bench
        s.servo("gate").min = Math.max(0, mode.equals("bench") ? a - 0.45 : Math.min(a, b));
        s.servo("gate").max = Math.min(1, mode.equals("bench") ? a + 0.45 : Math.max(a, b));
        x = red ? -13 : 13;
        boolean auto = mode.startsWith("auto");
        y = (red ? -1 : 1) * (auto ? 62.8 : 58.8);           // AUTO touches the wall; TeleOp starts at the launch spot
        psi = red ? 0 : 180;
        s.motor("ramp").lag = 0.03;                          // A a geared ramp stops within about 10 mm
        s.physics.add(this::step);
        op = make(mode, red);
        boolean handed = !Double.isNaN(carry);
        Drive.carriedHeadingDeg = carry;
        carry = Double.NaN;
        s.init(op);
        if (!auto && !red && !handed) { s.initLoop(0.04); s.yawDegrees += 180; }   // turned by hand: TeleOp zeroed at psi 0
    }

    private void cell(String name, double cx, boolean far, boolean up) {
        cells.put(name, new double[] {cx, (far ? 1 : -1) * (up ? UP_Y : DOWN_Y), up ? UP_H : DOWN_H, up ? 1 : 0});
    }

    private OpMode make(String mode, boolean red) {
        final TagCamera cam = new Cam();
        switch (mode + (red ? " red" : " blue")) {
            case "teleop red": return new TeleOpRed() { @Override protected TagCamera makeCamera() { return cam; } };
            case "teleop blue": return new TeleOpBlue() { @Override protected TagCamera makeCamera() { return cam; } };
            case "auto red": return new AutoRed() { @Override protected TagCamera makeCamera() { return cam; } };
            case "auto blue": return new AutoBlue() { @Override protected TagCamera makeCamera() { return cam; } };
            case "autoshort red": return new AutoRedShort() { @Override protected TagCamera makeCamera() { return cam; } };
            case "autoshort blue": return new AutoBlueShort() { @Override protected TagCamera makeCamera() { return cam; } };
            default: return new Bench() { @Override protected TagCamera makeCamera() { return cam; } };
        }
    }

    public static Pretend teleop(boolean red) throws Exception { return new Pretend("teleop", red); }
    public static Pretend auto(boolean red) throws Exception { return new Pretend("auto", red).loadStart(); }
    public static Pretend autoShort(boolean red) throws Exception { return new Pretend("autoshort", red).loadStart(); }
    public static Pretend bench() throws Exception { return new Pretend("bench", true); }

    private Pretend loadStart() {                            // 4 POLLEN against the closed gate
        double at = gateRest(POLLEN_R);
        for (int i = 0; i < 4; i++) balls.add(new Ball('P', at - 2 * POLLEN_R * i));
        return this;
    }

    public Pretend play() { s.play(); return this; }
    public Pretend run(double seconds) { s.loop(seconds); return this; }
    /** Runs until the test is true or the time is up; returns whether it became true. */
    public boolean until(double seconds, java.util.function.BooleanSupplier ok) {
        for (double t = 0; t < seconds; t += s.dt) { if (ok.getAsBoolean()) return true; s.loop(s.dt); }
        return ok.getAsBoolean();
    }
    public void press(Consumer<Gamepad> set, Consumer<Gamepad> clear) { set.accept(s.pad1); run(0.1); clear.accept(s.pad1); run(0.1); }

    /** Turns or carries the robot by hand. The IMU feels the turn. */
    public void place(double nx, double ny, double npsi) { s.yawDegrees += npsi - psi; x = nx; y = ny; psi = npsi; }

    /** A ball held in the mouth: it goes nowhere until a roller takes it. */
    public Ball offer(char kind) { Ball b = new Ball(kind, MOUTH_S, big); balls.add(b); return b; }

    /** The driver collects these one by one with RT, as at the start of a TeleOp. */
    public void collect(String kinds) {
        s.pad1.right_trigger = 1;
        for (char k : kinds.toCharArray()) { offer(k); run(0.8); }
        s.pad1.right_trigger = 0;
        run(1.5);
    }

    // ---- what the screen says
    public String say(String key) { String v = s.screen.get(key); return v == null ? "" : v.trim(); }
    public int count() {
        String v = say("balls");
        check(!v.isEmpty(), "no 'balls' line on the screen: " + s.screen);
        return Integer.parseInt(v.split(" ")[0]);
    }
    public String queue() { String[] v = say("balls").split(" "); return v.length > 1 ? v[1] : ""; }

    // ---- motors, physical positive
    public double phys(String n) { double v = s.motor(n).speed; return reversed(n) ? -v : v; }
    public double asked(String n) { double v = s.motor(n).asked(); return reversed(n) ? -v : v; }
    public static boolean reversed(String n) { return n.equals("driveFL") || n.equals("driveRL") || n.equals("flywheelLeft") || n.equals("intake"); }
    public double rpm() { return wheel * 60 / COUNTS_PER_WHEEL_REV; }
    public boolean gateOpen() {
        double p = s.servo("gate").position;
        return Math.abs(p - Tuning.GATE_OPEN) < Math.abs(p - Tuning.GATE_CLOSED);
    }
    public boolean gateShut() { return Math.abs(s.servo("gate").position - Tuning.GATE_CLOSED) < 0.02; }
    public void allStill(String when) {
        for (Sim.Motor m : s.motors.values()) check(m.asked() == 0, when + ": motor " + m.name + " is driven (" + m.asked() + " counts/s), should be off");
    }

    // ---- HIVE
    /** The red or blue HIVE goes over, taking TIP_TAKES seconds. */
    public void tip(boolean redHive) {
        for (Map.Entry<String, double[]> e : cells.entrySet())
            if (e.getKey().startsWith(redHive ? "RED" : "BLUE")) e.getValue()[3] = 1 - e.getValue()[3];
    }
    public String ownName(boolean far) { return (red ? "RED " : "BLUE ") + (far ? "SCORING" : "AUDIENCE"); }

    /** Angle of the camera above the tag face of a cluster, degrees; negative: it sees the back. */
    public double graze(double[] c) {
        double up = Math.max(0, Math.min(1, (c[2] - DOWN_H) / (UP_H - DOWN_H))), side = Math.signum(c[1]);
        double tilt = Math.toRadians(-30 + 60 * up);
        double ty = side * (TAG_DOWN_Y + (TAG_UP_Y - TAG_DOWN_Y) * up), tz = TAG_DOWN_Z + (TAG_UP_Z - TAG_DOWN_Z) * up;
        double r = Math.toRadians(psi);
        double vx = x - CAM_BACK * Math.sin(r) - c[0], vy = y + CAM_BACK * Math.cos(r) - ty, vz = CAM_UP - tz;
        double dot = vy * side * Math.sin(tilt) - vz * Math.cos(tilt);      // face points down, and outward when up
        return Math.toDegrees(Math.asin(dot / Math.sqrt(vx * vx + vy * vy + vz * vz)));
    }

    private class Cam implements TagCamera {
        @Override public List<TagCamera.Sight> fresh() {
            if (!cameraOk || quiet) return null;
            long frame = (long) Math.floor(s.time / 0.039);  // A about 25 frames a second
            if (frame == lastFrame) return null;
            lastFrame = frame;
            List<TagCamera.Sight> out = new ArrayList<>();
            if (blank) return out;
            double r = Math.toRadians(psi);
            for (Map.Entry<String, double[]> e : cells.entrySet()) {
                double[] c = e.getValue();
                double dx = c[0] - x, dy = c[1] - y;
                double left = dx * Math.cos(r) + dy * Math.sin(r);
                double behind = -(dx * Math.sin(r) - dy * Math.cos(r));
                double a = behind - CAM_BACK, u = c[2] + droop - CAM_UP;
                double cy = a * Math.cos(PITCH) + u * Math.sin(PITCH), cz = -a * Math.sin(PITCH) + u * Math.cos(PITCH);
                if (cy <= 0 || Math.abs(Math.toDegrees(Math.atan2(left, cy))) > VIEW_HALF_X
                        || Math.abs(Math.toDegrees(Math.atan2(cz, cy))) > VIEW_HALF_Z) continue;
                if (graze(c) < minGraze) continue;
                double h = jumpH * Math.cos(PITCH), hy = jumpH * Math.sin(PITCH);   // a height jump, in camera axes
                out.add(new TagCamera.Sight(e.getKey(), left + jumpX, cy + hy, cz + h));
            }
            jumpX = jumpH = 0;
            return out;
        }
        @Override public boolean ok() { return cameraOk; }
        @Override public void close() { closed++; }
    }

    // ---- every loop, after the motors have moved
    private void step() {
        double dt = s.dt;
        com.qualcomm.robotcore.hardware.Gamepad.RumbleEffect e;
        if ((e = op.gamepad1.rumbleQueue.poll()) != null) buzz1.add(String.valueOf(e.steps.size()));
        if ((e = op.gamepad2.rumbleQueue.poll()) != null) buzz2.add(String.valueOf(e.steps.size()));
        wheelStep(dt);
        ballStep(dt);
        sensors();
        driveStep(dt);
        for (double[] c : cells.values()) {
            double wantH = c[3] == 1 ? UP_H : DOWN_H, wantY = Math.signum(c[1]) * (c[3] == 1 ? UP_Y : DOWN_Y);
            double f = dt / TIP_TAKES;
            c[2] += Math.max(-f * (UP_H - DOWN_H), Math.min(f * (UP_H - DOWN_H), wantH - c[2]));
            c[1] += Math.max(-f * (DOWN_Y - UP_Y), Math.min(f * (DOWN_Y - UP_Y), wantY - c[1]));
        }
    }

    private void wheelStep(double dt) {
        Sim.Motor l = s.motor("flywheelLeft"), r = s.motor("flywheelRight");
        double sum = 0; int n = 0; boolean driven = false;
        if (!leftFlyDead) { double a = -l.asked(); sum += a; n++; driven |= a != 0; }
        if (!rightFlyDead) { double a = r.asked(); sum += a; n++; driven |= a != 0; }
        double want = driven ? sum / n * (1 - Math.max(l.load, r.load)) : 0;
        wheel += (want - wheel) * Math.min(1, dt / (driven ? SPIN_LAG : COAST_LAG));
        l.speed = -wheel;
        r.speed = wheel;                                     // geared together: both encoders turn
    }

    private static double gateRest(double r) {
        return PADDLE_S - (r <= 30 ? r : Math.sqrt(r * r - (r - 30) * (r - 30)));   // M flag 30 above the floor
    }

    private void ballStep(double dt) {
        double in = phys("intake"), up = phys("ramp");
        if (in < 0 && asked("intake") == 0) in = 0;           // A a roller running down does not drag a ball out
        boolean open = gateOpen();
        if (open && !gateWasOpen) {
            openRpm.add(rpm());
            String t = say("target");
            if (!t.isEmpty() && Math.abs(rpm() - Double.parseDouble(t)) > 0.045 * Double.parseDouble(t))
                openWhileSlow.add("t=" + s.time + " gate opened at " + (int) rpm() + " rpm, target " + t);
        }
        if (open && rpm() < 1800) openWhileSlow.add("t=" + s.time + " gate open with the wheel at " + (int) rpm() + " rpm");
        if (open) closing = -1;
        if (!open && gateWasOpen) {                          // the flag starts up through whatever is past its face
            closing = s.time + CLOSE_TAKES;
            meets("as the gate was told to close");
        }
        if (closing >= 0 && s.time >= closing - 1e-6) {
            closing = -1;
            meets("while the flag came up");
        }
        boolean flagDown = open || closing >= 0;
        gateWasOpen = open;
        if (jammed) return;
        reversing = in < -100 ? reversing + dt : 0;
        double drag = in < 0 && reversing <= SLIP_S ? SLIP : 1;
        balls.sort((a, b) -> Double.compare(b.s, a.s));
        Ball ahead = null;
        for (Iterator<Ball> it = balls.iterator(); it.hasNext();) {
            Ball b = it.next();
            double v = b.s < 0 ? in * INTAKE_MM * drag : up * RAMP_MM;
            double was = b.s, to = b.s + v * dt;
            double stop = gateRest(b.r);
            if (!flagDown && was <= stop + 3 && to > stop) to = stop;
            if (ahead != null && to > ahead.s - ahead.r - b.r) to = Math.max(Math.min(was, ahead.s - ahead.r - b.r), ahead.s - ahead.r - b.r);
            b.s = to;
            if (b.s < OUT_S) {
                if (in < 0) { it.remove(); ejected++; continue; }   // only a roller running out throws a ball out
                b.s = Math.max(b.s, OUT_S);                  // pushed back by the column, it stays in the mouth
            }
            if (b.s > gateRest(b.r) + (b.kind == 'P' ? POLLEN_TO_WHEEL : NECTAR_TO_WHEEL)) {
                it.remove();
                thrown++;
                throwRpm.add(rpm());
                wheel *= THROW_KEEPS;
                s.motor("flywheelLeft").speed = -wheel;
                s.motor("flywheelRight").speed = wheel;
                continue;
            }
            ahead = b;
        }
    }

    private void meets(String when) {
        for (Ball b : balls)
            if (b.s > gateRest(b.r) + 1 && pinched.size() < 6)
                pinched.add(String.format("t=%.2f the flag met a %c ball %.0f mm past its face, %s", s.time, b.kind, b.s - gateRest(b.r), when));
    }

    /** The wheel takes the front ball now. */
    public void fling() {
        balls.sort((a, b) -> Double.compare(b.s, a.s));
        balls.remove(0);
        thrown++;
        wheel *= THROW_KEEPS;
        s.motor("flywheelLeft").speed = -wheel;
        s.motor("flywheelRight").speed = wheel;
    }

    private boolean blocks(double at, double h) {
        for (Ball b : balls) {
            double half = b.r * b.r - (h - b.r) * (h - b.r);
            if (half > 0 && Math.abs(b.s - at) < Math.sqrt(half)) return true;
        }
        return false;
    }

    private void sensors() {
        // getState() false = blocked (plan)
        s.digital("gateBeam").high = gateBeamStuck != null ? !gateBeamStuck : !blocks(GATE_BEAM_S, GATE_BEAM_H);
        s.digital("fullBeam").high = fullBeamStuck != null ? !fullBeamStuck : !blocks(FULL_BEAM_S, FULL_BEAM_H);
        Sim.Color c = s.color("colour");
        Ball seen = null;
        for (Ball b : balls) if (Math.abs(b.s - COLOUR_S) < 0.8 * b.r) seen = b;
        char kind = seen == null ? ' ' : seen.kind;
        if ("near".equals(colourStuck)) kind = 'P';
        if ("far".equals(colourStuck)) kind = ' ';
        c.distanceMm = kind == ' ' ? 110 : 30;               // A
        // A normalised readings of the three ball colours
        float[] rgb = kind == 'P' ? new float[] {.30f, .40f, .10f} : kind == 'R' ? new float[] {.35f, .15f, .10f}
                : kind == 'B' ? new float[] {.07f, .15f, .30f} : new float[] {.03f, .03f, .03f};
        c.red = rgb[0]; c.green = rgb[1]; c.blue = rgb[2]; c.alpha = 1;
    }

    private void driveStep(double dt) {
        double[] w = new double[4];
        for (int i = 0; i < 4; i++) w[i] = phys(DRIVE[i]) / COUNTS_PER_IN;   // FL FR RL RR, in/s
        double fwd = (w[0] + w[1] + w[2] + w[3]) / 4;
        double right = (w[0] - w[1] - w[2] + w[3]) / 4 / STRAFE_SLIP;
        double ccw = -(w[0] - w[1] + w[2] - w[3]) / 4 / TURN_ARM;           // rad/s
        double r = Math.toRadians(psi);
        x += (fwd * Math.sin(r) - right * Math.cos(r)) * dt;
        y += (-fwd * Math.cos(r) - right * Math.sin(r)) * dt;
        psi += Math.toDegrees(ccw * dt);
        s.yawDegrees += Math.toDegrees(ccw * dt);
        field();
        if (phys("intake") > 500) takeFromGarden();
    }

    /** Robot outline, a point about every inch. */
    public List<double[]> outline() {
        double r = Math.toRadians(psi), fx = Math.sin(r), fy = -Math.cos(r), lx = Math.cos(r), ly = Math.sin(r);
        List<double[]> p = new ArrayList<>();
        for (int i = 0; i <= 18; i++) {
            double along = -BEHIND + (AHEAD + BEHIND) * i / 18, across = -HALF_W + 2 * HALF_W * i / 18;
            for (double[] q : new double[][] {{along, HALF_W}, {along, -HALF_W}, {AHEAD, across}, {-BEHIND, across}})
                p.add(new double[] {x + q[0] * fx + q[1] * lx, y + q[0] * fy + q[1] * ly});
        }
        return p;
    }

    private void hit(String what) { if (hits.size() < 8) hits.add(String.format("t=%.2f %s at x %.1f y %.1f psi %.0f", s.time, what, x, y, psi)); }

    private void field() {
        double px = 0, py = 0;
        for (double[] q : outline()) {
            if (Math.abs(q[0]) < FRAME_X && Math.abs(q[1]) < FRAME_Y) hit("touched the HIVE frame");
            if (Math.abs(q[0]) > Math.abs(px) && Math.abs(q[0]) > WALL) px = q[0] - Math.signum(q[0]) * WALL;
            if (Math.abs(q[1]) > Math.abs(py) && Math.abs(q[1]) > WALL) py = q[1] - Math.signum(q[1]) * WALL;
        }
        if (Math.abs(px) > 0.5 || Math.abs(py) > 0.5) hit("drove into a wall");
        x -= px;                                             // the wall holds the robot
        y -= py;
        double r = Math.toRadians(psi);
        for (double[] f : FLOWERS) {
            double dx = f[0] - x, dy = f[1] - y;
            double along = dx * Math.sin(r) - dy * Math.cos(r), across = dx * Math.cos(r) + dy * Math.sin(r);
            double a = along - Math.max(-BEHIND, Math.min(AHEAD, along)), c = across - Math.max(-HALF_W, Math.min(HALF_W, across));
            if (Math.hypot(a, c) < FLOWER_R) hit("touched a FLOWER");
        }
    }

    private void takeFromGarden() {
        for (Ball b : balls) if (b.s < MOUTH_S + 80) return;  // one at a time
        double r = Math.toRadians(psi);
        for (Iterator<double[]> it = garden.iterator(); it.hasNext();) {
            double[] g = it.next();
            double dx = g[0] - x, dy = g[1] - y;
            double along = dx * Math.sin(r) - dy * Math.cos(r), across = dx * Math.cos(r) + dy * Math.sin(r);
            if (along > 7 && along < AHEAD + 1.5 && Math.abs(across) <= MOUTH_HALF) { it.remove(); offer('P'); return; }
        }
    }
}
