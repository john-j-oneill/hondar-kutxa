import static ftcsim.Sim.*;

/** The Bench OpMode. */
public class BenchTest {
    private static Pretend bench() throws Exception {
        Pretend p = Pretend.bench();
        p.play().run(0.3);
        return p;
    }

    private static void up(Pretend p, int n) { for (int i = 0; i < n; i++) p.press(g -> g.dpad_up = true, g -> g.dpad_up = false); }

    private static int target(Pretend p) { return Integer.parseInt(p.say("target")); }

    public void nothingMovesUntilAButton() throws Exception {
        Pretend p = bench();
        p.run(2);
        for (ftcsim.Sim.Motor m : p.s.motors.values())
            if (!m.name.startsWith("flywheel")) near(m.asked(), 0, 0, "Bench untouched, " + m.name);
    }

    public void dpadSetsTheFlywheelSpeedUpToTheLimit() throws Exception {
        Pretend p = bench();
        up(p, 30);
        check(target(p) == 2700, "Bench upper limit: " + target(p));
        p.run(2);
        near(p.rpm(), 2700, 90, "wheel rpm at Bench target 2700");
        p.press(g -> g.dpad_down = true, g -> g.dpad_down = false);
        check(target(p) == 2600, "one step down: " + target(p));
        p.press(g -> g.x = true, g -> g.x = false);
        p.run(0.5);
        p.allStill("Bench after X");
    }

    public void dpadLeftAndRightMoveTheGateByAHundredth() throws Exception {
        Pretend p = bench();
        double was = p.s.servo("gate").position;
        p.press(g -> g.dpad_right = true, g -> g.dpad_right = false);
        near(p.s.servo("gate").position, was + 0.01, 0.001, "D-pad right");
        p.press(g -> g.dpad_left = true, g -> g.dpad_left = false);
        p.press(g -> g.dpad_left = true, g -> g.dpad_left = false);
        near(p.s.servo("gate").position, was - 0.01, 0.001, "D-pad left twice");
        for (int i = 0; i < 100; i++) p.press(g -> g.dpad_right = true, g -> g.dpad_right = false);   // Sim fails a command past the range
    }

    public void triggersCollectAndSpit() throws Exception {
        Pretend p = bench();
        p.s.pad1.right_trigger = 1;
        p.run(0.5);
        check(p.asked("intake") > 2000 && p.asked("ramp") > 500, "Bench RT: intake " + p.asked("intake"));
        p.s.pad1.right_trigger = 0;
        p.s.pad1.left_trigger = 1;
        p.run(0.5);
        check(p.asked("intake") < -2000 && p.asked("ramp") < -500, "Bench LT: intake " + p.asked("intake"));
    }

    public void holdingAFeedsOnlyAtSpeed() throws Exception {
        Pretend p = bench();
        p.s.pad1.a = true;
        p.run(1);
        check(p.openRpm.isEmpty() || p.openRpm.get(0) > 2000, "fed with the wheel slow: " + p.openRpm);
        p.s.pad1.a = false;
        up(p, 24);
        p.run(2);
        p.offer('P').s = 180;
        p.s.pad1.a = true;
        p.run(3);
        check(p.thrown == 1, "A held at " + target(p) + " rpm should feed the ball, thrown " + p.thrown);
        p.s.pad1.a = false;
        p.run(0.2);
        check(p.gateShut(), "gate open after A released");
    }
}
