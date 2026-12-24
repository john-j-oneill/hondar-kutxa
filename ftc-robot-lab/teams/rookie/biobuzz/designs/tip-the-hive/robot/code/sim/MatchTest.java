import static ftcsim.Sim.*;

import org.firstinspires.ftc.teamcode.TipTeleOp;

public class MatchTest {
    private static RobotSim start() throws Exception { return new RobotSim(new TipTeleOp()).limitServo().play().loop(0.1); }

    public void screenStartsWithEveryLine() throws Exception {
        RobotSim r = start().loop(0.5);
        check(r.word("flywheel").equals("OFF") && r.word("shooter").equals("IDLE") && r.word("intake").equals("OFF"), "start states: " + r.s.screen);
        check(r.word("gate").equals("CLOSED") && r.word("drive").equals("NORMAL"), "gate CLOSED, drive NORMAL: " + r.s.screen);
        check(r.line("flywheel").matches(".*rpm=.*target=2200.*at=.*"), "flywheel line: " + r.line("flywheel"));
        check(r.line("shooter").contains("feeds=0") && r.line("shooter").contains("at="), "shooter line: " + r.line("shooter"));
        check(r.line("intake").contains("at="), "intake line: " + r.line("intake"));
        check(r.line("match").matches("\\d+ s left"), "match line should be like '119 s left': " + r.line("match"));
    }

    public void parkNowFrom105s() throws Exception {
        RobotSim r = start();
        r.loop(104.3);
        check(!r.line("match").contains("PARK"), "no PARK NOW before 105 s: " + r.line("match"));
        r.loop(1.2);
        check(r.line("match").matches("PARK NOW 1[45] s left"), "at 105.6 s: PARK NOW 15 s left, got: " + r.line("match"));
    }

    public void everythingStopsAt120sAndButtonsAreDead() throws Exception {
        RobotSim r = start();
        r.spinUp();
        r.loop(117 - r.s.time);
        r.s.pad1.left_stick_y = -1;
        r.shootHeld(true);
        r.loop(2.8);
        check(r.right.asked() > 0 && r.fly.asked() > 0, "still running at 119.9 s. " + r.state());
        r.loop(0.3);
        r.checkAllOff("120 s after PLAY (G404)");
        check(r.word("match").equals("ENDED"), "match should say ENDED: " + r.s.screen);
        r.shootHeld(false);
        r.tap(r.a());
        r.tap(r.b());
        r.shootHeld(true);
        r.s.pad1.right_trigger = 1;
        r.during(6, () -> r.still(r.left, r.right, r.intake, r.fly) && r.gateClosed(), "after the end, buttons must be dead");
    }

    public void timeIsCountedFromPlayNotInit() throws Exception {
        RobotSim r = new RobotSim(new TipTeleOp());
        r.s.initLoop(60);
        r.play().loop(70);
        r.s.pad1.left_stick_y = -1;
        r.loop(1);
        check(r.right.asked() > 0, "70 s after PLAY (60 s in INIT) the robot should still drive. " + r.state());
    }

    private static void stopDuring(java.util.function.Consumer<RobotSim> setup, String when) throws Exception {
        RobotSim r = start();
        setup.accept(r);
        r.s.op.stop();                               // not Sim.stop(): see what the program itself leaves behind
        check(r.gateClosed(), when + ": Stop should close the gate. " + r.state());
        check(r.still(r.left, r.right, r.intake, r.fly), when + ": Stop should switch the motors off. " + r.state());
    }

    public void stopWhileFeedingClosesTheGate() throws Exception {
        stopDuring(r -> {
            r.spinUp();
            r.shootHeld(true);
            r.until(() -> r.intake.asked() < 0 && r.gateOpen(), 2, "a feed");
        }, "Stop mid-feed");
    }

    public void stopWhileTheGateOpensClosesIt() throws Exception {
        stopDuring(r -> {
            r.spinUp();
            r.shootHeld(true);
            r.until(r::gateOpen, 2, "the gate to open");
        }, "Stop as the gate opens");
    }

    public void stopWhileDrivingAndCollecting() throws Exception {
        stopDuring(r -> {
            r.s.pad1.left_stick_y = -1;
            r.s.pad1.right_trigger = 1;
            r.loop(1);
        }, "Stop while driving");
    }
}
