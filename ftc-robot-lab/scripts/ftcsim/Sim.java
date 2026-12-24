package ftcsim;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.hardware.*;
import java.io.File;
import java.lang.reflect.*;
import java.util.*;
import org.firstinspires.ftc.robotcore.external.Telemetry;
import org.firstinspires.ftc.robotcore.external.navigation.*;

/** A pretend robot that runs real OpModes on a desk. Devices come from the robot's configuration file.
 *  It has its own clock, so 30 s of match takes well under a second, and it only knows the physics a test adds. */
public class Sim {
    public static File config;                       // set by Run
    public double time, dt = 0.02;                   // seconds since INIT or PLAY, and one loop
    public double yawDegrees, volts = 12.5;
    public final Gamepad pad1 = new Gamepad(), pad2 = new Gamepad();     // what the drivers hold; copied to the OpMode each loop
    public final Map<String, String> screen = new LinkedHashMap<>();     // the last telemetry
    public final Map<String, Object> devices = new LinkedHashMap<>();
    public final Map<String, Motor> motors = new LinkedHashMap<>();
    public final Map<String, ServoSim> servos = new LinkedHashMap<>();
    public final Map<String, Digital> digitals = new LinkedHashMap<>();
    public final Map<String, Color> colors = new LinkedHashMap<>();
    public final Set<String> cameras = new LinkedHashSet<>();            // unplugged: asking for one throws, as on the robot
    public final List<Runnable> physics = new ArrayList<>();             // run every loop, after the motors move
    public OpMode op;
    private double yawZero;
    private Map<String, String> writing = new LinkedHashMap<>();

    /** One motor. ticks and speed are as the motor turns; the OpMode sees them through its own direction setting. */
    public class Motor {
        public final String name;
        public double ticks, speed;                  // encoder counts, counts per second
        public double top = 2800, lag = 0.1;         // free speed, and seconds to get 63% of the way to a new speed
        public double load = 0;                      // 0 free to 1 stalled
        public double amps;                          // set by the test
        public boolean encoderUnplugged, dead;
        public boolean reverse, brake, usesVelocity;
        public DcMotor.RunMode mode = DcMotor.RunMode.RUN_WITHOUT_ENCODER;
        public double power, target;                 // as the OpMode asked, in its own direction
        public int goal;
        Motor(String n) { name = n; }
        double sign() { return reverse ? -1 : 1; }
        /** The speed the OpMode is asking for, as the motor turns. */
        public double asked() {
            if (mode == DcMotor.RunMode.STOP_AND_RESET_ENCODER) return 0;
            double v = usesVelocity ? target : power * top;
            if (mode == DcMotor.RunMode.RUN_TO_POSITION)
                v = Math.max(-1, Math.min(1, (goal - sign() * ticks) / 50)) * Math.abs(v);
            return Math.max(-top, Math.min(top, v)) * sign();
        }
        void step() {
            double want = dead ? 0 : asked() * (1 - load);
            speed += (want - speed) * Math.min(1, dt / (load >= 1 ? 1e-6 : lag));
            ticks += speed * dt;
        }
        Object call(Method m, Object[] a) {
            switch (m.getName()) {
                case "setPower": power = ((Number) a[0]).doubleValue(); usesVelocity = false; return null;
                case "getPower": return usesVelocity ? target / top : power;
                case "setVelocity":
                    if (a.length > 1) throw new UnsupportedOperationException("ftcsim: use setVelocity in counts per second");
                    target = ((Number) a[0]).doubleValue(); usesVelocity = true;
                    if (mode == DcMotor.RunMode.RUN_WITHOUT_ENCODER) mode = DcMotor.RunMode.RUN_USING_ENCODER;
                    return null;
                case "getVelocity":
                    if (a != null) throw new UnsupportedOperationException("ftcsim: use getVelocity in counts per second");
                    return encoderUnplugged ? 0.0 : sign() * speed;
                case "getCurrentPosition": return encoderUnplugged ? 0 : (int) Math.round(sign() * ticks);
                case "setTargetPosition": goal = (Integer) a[0]; return null;
                case "getTargetPosition": return goal;
                case "isBusy": return mode == DcMotor.RunMode.RUN_TO_POSITION && Math.abs(goal - sign() * ticks) > 10;
                case "setMode":
                    mode = (DcMotor.RunMode) a[0];
                    if (mode == DcMotor.RunMode.STOP_AND_RESET_ENCODER) ticks = 0;
                    return null;
                case "getMode": return mode;
                case "setDirection": reverse = a[0] == DcMotorSimple.Direction.REVERSE; return null;
                case "getDirection": return reverse ? DcMotorSimple.Direction.REVERSE : DcMotorSimple.Direction.FORWARD;
                case "setZeroPowerBehavior": brake = a[0] == DcMotor.ZeroPowerBehavior.BRAKE; return null;
                case "getZeroPowerBehavior": return brake ? DcMotor.ZeroPowerBehavior.BRAKE : DcMotor.ZeroPowerBehavior.FLOAT;
                case "getCurrent": return a[0] == CurrentUnit.AMPS ? amps : amps * 1000;
                default: return plain(name, m);
            }
        }
    }

    public class ServoSim {
        public double position = Double.NaN;         // NaN until the OpMode sends one
        public double min = 0, max = 1;              // a command outside these fails the test
        public boolean reverse;
        final String name;
        ServoSim(String n) { name = n; }
        Object call(Method m, Object[] a) {
            switch (m.getName()) {
                case "setPosition":
                    double p = ((Number) a[0]).doubleValue();
                    if (reverse) p = 1 - p;
                    if (p < min - 1e-9 || p > max + 1e-9) throw new AssertionError("servo " + name + " sent to " + p + ", allowed " + min + " to " + max);
                    position = p;
                    return null;
                case "getPosition": return Double.isNaN(position) ? 0.0 : reverse ? 1 - position : position;
                case "setDirection": reverse = a[0] == Servo.Direction.REVERSE; return null;
                default: return plain(name, m);
            }
        }
    }

    public static class Digital { public boolean high = true; }

    public static class Color { public float red, green, blue, alpha; public double distanceMm = 1000; public boolean unplugged; }

    public Sim() throws Exception {
        org.w3c.dom.NodeList all = javax.xml.parsers.DocumentBuilderFactory.newInstance().newDocumentBuilder().parse(config).getElementsByTagName("*");
        for (int i = 0; i < all.getLength(); i++) {
            org.w3c.dom.Element e = (org.w3c.dom.Element) all.item(i);
            String kind = e.getTagName().toLowerCase(), name = e.getAttribute("name");
            if (name.isEmpty() || kind.equals("robot") || kind.contains("module") || kind.contains("usbdevice")) continue;
            if (kind.contains("motor")) {
                Motor m = new Motor(name);
                motors.put(name, m);
                devices.put(name, proxy((p, f, a) -> m.call(f, a), DcMotorEx.class));
            } else if (kind.contains("servo")) {
                ServoSim s = new ServoSim(name);
                servos.put(name, s);
                devices.put(name, proxy((p, f, a) -> s.call(f, a), Servo.class));
            } else if (kind.contains("digital")) {
                Digital d = new Digital();
                digitals.put(name, d);
                devices.put(name, proxy((p, f, a) -> f.getName().equals("getState") ? (Object) d.high : plain(name, f), DigitalChannel.class));
            } else if (kind.contains("color")) {
                Color c = new Color();
                colors.put(name, c);
                devices.put(name, proxy((p, f, a) -> color(name, c, f, a), NormalizedColorSensor.class, DistanceSensor.class));
            } else if (kind.contains("imu")) {
                devices.put(name, proxy((p, f, a) -> imu(name, f), IMU.class));
            } else if (kind.contains("webcam")) {
                cameras.add(name);
            } else throw new IllegalStateException("ftcsim has no pretend " + e.getTagName() + " (" + name + "). Add one to Sim.java");
        }
        devices.put("Control Hub", proxy((p, f, a) -> f.getName().equals("getVoltage") ? (Object) volts : plain("voltage", f), VoltageSensor.class));
    }

    private Object color(String n, Color c, Method m, Object[] a) {
        switch (m.getName()) {
            case "getNormalizedColors":
                NormalizedRGBA v = new NormalizedRGBA();
                if (!c.unplugged) { v.red = c.red; v.green = c.green; v.blue = c.blue; v.alpha = c.alpha; }
                return v;
            case "getDistance": return c.unplugged ? DistanceSensor.distanceOutOfRange : ((DistanceUnit) a[0]).fromMm(c.distanceMm);
            default: return plain(n, m);
        }
    }

    private Object imu(String n, Method m) {
        switch (m.getName()) {
            case "initialize": return true;
            case "resetYaw": yawZero = yawDegrees; return null;
            case "getRobotYawPitchRollAngles":
                return new YawPitchRollAngles(AngleUnit.DEGREES, AngleUnit.normalizeDegrees(yawDegrees - yawZero), 0, 0, (long) (time * 1e9));
            case "getRobotOrientation": case "getRobotOrientationAsQuaternion": case "getRobotAngularVelocity":
                throw new UnsupportedOperationException("ftcsim: use getRobotYawPitchRollAngles");
            default: return plain(n, m);
        }
    }

    static Object proxy(InvocationHandler h, Class<?>... types) {
        return Proxy.newProxyInstance(Sim.class.getClassLoader(), types, (p, m, a) -> {
            if (m.getName().equals("equals")) return p == a[0];
            if (m.getName().equals("hashCode")) return System.identityHashCode(p);
            return h.invoke(p, m, a);
        });
    }

    static Object plain(String name, Method m) {
        Class<?> r = m.getReturnType();
        if (r == String.class) return name;
        if (r == boolean.class) return false;
        if (r == int.class) return 0;
        if (r == double.class) return 0.0;
        if (r == float.class) return 0f;
        if (r == long.class) return 0L;
        return null;
    }

    private final HardwareMap map = new HardwareMap(null, null) {
        @Override public <T> T get(Class<? extends T> type, String name) {
            T d = tryGet(type, name);
            if (d == null) throw new IllegalArgumentException("Unable to find a hardware device with name \"" + name + "\" and type " + type.getSimpleName()
                    + (cameras.contains(name) ? " (the camera is unplugged here)" : ""));
            return d;
        }
        @Override public <T> T tryGet(Class<? extends T> type, String name) {
            Object d = devices.get(name);
            return type.isInstance(d) ? type.cast(d) : null;
        }
        @Override public HardwareDevice get(String name) { return get(HardwareDevice.class, name); }
        @Override public <T> List<T> getAll(Class<? extends T> type) {
            List<T> r = new ArrayList<>();
            for (Object d : devices.values()) if (type.isInstance(d)) r.add(type.cast(d));
            return r;
        }
    };

    private Object telemetry(Object me, Method m, Object[] a) {
        switch (m.getName()) {
            case "addData":
                Object v = a[1];
                if (a.length > 2 && a[2] instanceof Object[]) v = String.format(String.valueOf(a[1]), (Object[]) a[2]);
                writing.put(String.valueOf(a[0]), String.valueOf(v));
                return null;
            case "addLine": if (a != null) writing.put(String.valueOf(a[0]), ""); return null;
            case "update": screen.clear(); screen.putAll(writing); writing.clear(); return true;
            case "clear": case "clearAll": writing.clear(); return null;
            default: return plain("telemetry", m);
        }
    }

    /** Press INIT. */
    public Sim init(OpMode o) {
        op = o;
        op.hardwareMap = map;
        op.gamepad1 = new Gamepad();
        op.gamepad2 = new Gamepad();
        op.telemetry = (Telemetry) proxy(this::telemetry, Telemetry.class);
        clock(0);
        op.init();
        return this;
    }

    public void initLoop(double seconds) { run(seconds, false); }

    /** Press PLAY. The clock goes back to 0, as on the robot. */
    public void play() { clock(0); pads(); op.start(); }

    public void loop(double seconds) { run(seconds, true); }

    /** Press STOP. Like the SDK, it cuts every motor afterwards. */
    public void stop() {
        op.stop();
        for (Motor m : motors.values()) { m.power = m.target = 0; m.usesVelocity = false; }
    }

    private void run(double seconds, boolean playing) {
        for (int n = (int) Math.round(seconds / dt); n > 0; n--) {
            clock(time + dt);
            for (Motor m : motors.values()) m.step();
            for (Runnable r : physics) r.run();
            pads();
            if (playing) op.loop(); else op.init_loop();
        }
    }

    private void clock(double t) { time = t; op.time = t; }

    private void pads() { op.gamepad1.copy(pad1); op.gamepad2.copy(pad2); }

    public Motor motor(String n) { return need(motors, n); }
    public ServoSim servo(String n) { return need(servos, n); }
    public Digital digital(String n) { return need(digitals, n); }
    public Color color(String n) { return need(colors, n); }
    private static <T> T need(Map<String, T> m, String n) {
        if (!m.containsKey(n)) throw new IllegalArgumentException("not in the configuration file: " + n);
        return m.get(n);
    }

    public static void check(boolean ok, String what) { if (!ok) throw new AssertionError(what); }
    public static void near(double got, double want, double within, String what) {
        check(Math.abs(got - want) <= within, what + ": got " + got + ", wanted " + want + " within " + within);
    }
}
