import static ftcsim.Sim.*;

import org.firstinspires.ftc.teamcode.TipTeleOp;

public class FlywheelTest {
    static final double RPM = 28.0 / 60;                     // counts/s per rpm at 1:1

    private static RobotSim start() throws Exception { return new RobotSim(new TipTeleOp()).limitServo().play().loop(0.1); }

    public void aTurnsItOnForwardAt2200AndShowsSpinUpThenReady() throws Exception {
        RobotSim r = start();
        check(r.word("flywheel").equals("OFF"), "flywheel should show OFF at the start: " + r.s.screen);
        double pressed = r.s.time;
        r.tap(r.a());
        near(r.fly.asked(), 2200 * RPM, 3, "flywheel counts/s after A (positive = shooting). " + r.state());
        check(r.fly.usesVelocity, "flywheel should use velocity control. " + r.state());
        check(r.word("flywheel").equals("SPIN_UP"), "screen should say SPIN_UP: " + r.s.screen);
        r.until(() -> r.word("flywheel").equals("READY"), 3, "READY");
        check(r.line("flywheel").matches("READY rpm=\\d+(\\.\\d+)? target=2200(\\.0)? at=\\d+(\\.\\d+)?"), "flywheel line has the wrong form: " + r.line("flywheel"));
        double at = Double.parseDouble(r.line("flywheel").replaceAll(".*at=", ""));
        check(at > pressed && at <= r.s.time + 0.05, "at= should be when READY began, got " + at + " (A pressed at " + pressed + ")");
    }

    public void holdingAIsOnePress() throws Exception {
        RobotSim r = start();
        r.s.pad1.a = true;
        r.during(2, () -> r.fly.asked() > 0 || r.s.time < 0.2, "A held: flywheel should stay on");
        r.s.pad1.a = false;
        r.loop(0.5);
        check(r.fly.asked() > 0, "A let go: flywheel should stay on. " + r.state());
        r.tap(r.a());
        check(r.still(r.fly) && r.word("flywheel").equals("OFF"), "second A should switch it off. " + r.state());
    }

    public void dpadChangesTargetBy50() throws Exception {
        RobotSim r = start();
        r.spinUp();
        r.tap(r.up());
        near(r.fly.asked(), 2250 * RPM, 3, "after dpad up. " + r.state());
        r.tap(r.down());
        r.tap(r.down());
        near(r.fly.asked(), 2150 * RPM, 3, "after two dpad down. " + r.state());
        check(r.line("flywheel").contains("target=2150"), "screen target should be 2150: " + r.s.screen);
    }

    public void holdingDpadIsOneStep() throws Exception {
        RobotSim r = start();
        r.spinUp();
        r.s.pad1.dpad_up = true;
        r.loop(1);
        near(r.fly.asked(), 2250 * RPM, 3, "dpad up held 1 s should be one step. " + r.state());
    }

    public void targetIsClampedTo2000And3000() throws Exception {
        RobotSim r = start();
        r.spinUp();
        for (int i = 0; i < 20; i++) r.tap(r.up());
        near(r.fly.asked(), 3000 * RPM, 3, "top limit 3000 rpm (shake not checked above). " + r.state());
        for (int i = 0; i < 30; i++) r.tap(r.down());
        near(r.fly.asked(), 2000 * RPM, 3, "bottom limit 2000 rpm. " + r.state());
    }

    public void dpadWhileOffDoesNotStartIt() throws Exception {
        RobotSim r = start();
        r.tap(r.up());
        r.loop(0.5);
        check(r.still(r.fly), "dpad must not start the flywheel. " + r.state());
        r.tap(r.a());
        near(r.fly.asked(), 2250 * RPM, 3, "the new target should be kept. " + r.state());
    }

    private static void failsBy(RobotSim r, double seconds) {
        r.tap(r.a());
        r.loop(seconds - 0.12);
        check(r.word("flywheel").equals("FAILED"), "flywheel should show FAILED within " + seconds + " s of A. " + r.state());
        check(r.still(r.fly), "FAILED flywheel should have power 0. " + r.state());
        r.during(2, () -> r.still(r.fly), "FAILED flywheel should stay off");
    }

    public void tooSlowForeverIsFailedByTheSpinLimit() throws Exception {
        RobotSim r = start();
        r.fly.load = 0.3;
        r.tap(r.a());
        r.loop(3.3);
        check(r.word("flywheel").equals("SPIN_UP"), "before 4 s it should still be trying. " + r.state());
        r.loop(0.8);
        check(r.word("flywheel").equals("FAILED") && r.still(r.fly), "by 4 s it should be FAILED and off. " + r.state());
    }

    public void unpluggedEncoderIsFailedBy06s() throws Exception {
        RobotSim r = start();
        r.fly.encoderUnplugged = true;
        failsBy(r, 0.65);
    }

    public void deadMotorIsFailedBy06s() throws Exception {
        RobotSim r = start();
        r.fly.dead = true;
        failsBy(r, 0.65);
    }

    public void stalledWheelIsFailedBy06s() throws Exception {
        RobotSim r = start();
        r.fly.load = 1;
        failsBy(r, 0.65);
    }

    public void encoderUnpluggedWhileReadySwitchesItOff() throws Exception {
        RobotSim r = start();
        r.spinUp();
        r.fly.encoderUnplugged = true;
        r.loop(0.8);
        check(r.word("flywheel").equals("FAILED") && r.still(r.fly), "encoder lost while running: FAILED and off within 0.8 s. " + r.state());
    }

    public void aRestartsAFailedFlywheel() throws Exception {
        RobotSim r = start();
        r.fly.dead = true;
        r.tap(r.a());
        r.loop(1);
        r.fly.dead = false;
        r.tap(r.a());
        check(r.fly.asked() > 0, "one A on a FAILED flywheel should try again. " + r.state());
        r.until(() -> r.word("flywheel").equals("READY"), 3, "READY after the retry");
    }

    public void readyIsLostAndRegainedWhenTheTargetChanges() throws Exception {
        RobotSim r = start();
        r.spinUp();
        for (int i = 0; i < 6; i++) r.tap(r.up());
        r.fly.lag = 1.5;
        r.tap(r.up());
        check(!r.word("flywheel").equals("READY"), "just after a target change it should not show READY. " + r.state());
    }
}
