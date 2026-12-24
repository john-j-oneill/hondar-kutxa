package ftcsim;

import com.qualcomm.robotcore.eventloop.opmode.*;
import java.io.File;
import java.lang.reflect.*;
import java.util.*;

/** Runs every public no-argument method of the classes it's given, and starts every OpMode. Used by scripts/code.py. */
public class Run {
    static int bad, done;

    public static void main(String[] a) throws Exception {
        Sim.config = new File(a[0]);
        for (int i = 1; i < a.length; i++) {
            Class<?> c = Class.forName(a[i]);
            if (OpMode.class.isAssignableFrom(c)) {
                if (Modifier.isAbstract(c.getModifiers()) || c.isAnnotationPresent(Disabled.class)) continue;
                if (!c.isAnnotationPresent(TeleOp.class) && !c.isAnnotationPresent(Autonomous.class)) continue;
                one("starts, runs 5 s and stops: " + c.getSimpleName(), () -> {
                    Sim s = new Sim().init((OpMode) c.getConstructor().newInstance());
                    s.initLoop(1);
                    for (Sim.Motor m : s.motors.values()) Sim.check(m.asked() == 0, "motor " + m.name + " moves before PLAY");
                    s.play();
                    s.loop(5);
                    s.stop();
                });
            } else if (c.getSimpleName().endsWith("Test")) {
                Method[] all = c.getDeclaredMethods();
                Arrays.sort(all, Comparator.comparing(Method::getName));
                for (Method m : all)
                    if (Modifier.isPublic(m.getModifiers()) && m.getParameterCount() == 0 && !m.isSynthetic())
                        one(c.getSimpleName() + "." + m.getName(), () -> m.invoke(c.getConstructor().newInstance()));
            }
        }
        System.out.println(done + " tests, " + bad + " failed");
        System.exit(bad > 0 ? 1 : 0);
    }

    interface Job { void run() throws Exception; }

    static void one(String name, Job job) throws Exception {
        Throwable[] why = new Throwable[1];
        Thread t = new Thread(() -> {
            try { job.run(); } catch (InvocationTargetException e) { why[0] = e.getCause(); } catch (Throwable e) { why[0] = e; }
        });
        t.setDaemon(true);
        t.start();
        t.join(20000);
        if (t.isAlive()) {
            StringBuilder s = new StringBuilder("still running after 20 s at");
            for (StackTraceElement e : t.getStackTrace()) if (s.length() < 400) s.append(' ').append(e);
            why[0] = new AssertionError(s.toString());
        }
        done++;
        System.out.println((why[0] == null ? "ok    " : "FAIL  ") + name);
        if (why[0] == null) return;
        bad++;
        System.out.println("      " + why[0]);
        int n = 0;
        for (StackTraceElement e : why[0].getStackTrace())
            if (!e.getClassName().startsWith("java.") && !e.getClassName().startsWith("ftcsim.Run") && n++ < 5) System.out.println("        at " + e);
    }
}
