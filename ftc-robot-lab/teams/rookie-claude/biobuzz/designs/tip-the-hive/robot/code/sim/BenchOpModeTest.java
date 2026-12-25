import static ftcsim.Sim.*;

import ftcsim.Sim;
import org.firstinspires.ftc.teamcode.AutoRed;
import org.firstinspires.ftc.teamcode.BenchTest;
import org.firstinspires.ftc.teamcode.TipTeleOp;
import org.firstinspires.ftc.teamcode.Tuning;

public class BenchOpModeTest {
    private static RobotSim start() throws Exception { return new RobotSim(new BenchTest()).play().loop(0.1); }

    private static RobotSim at(String item) throws Exception {
        RobotSim r = start();
        select(r, item);
        return r;
    }

    private static void select(RobotSim r, String item) {
        for (int i = 0; i < 12 && !r.line("item").equals(item); i++) r.tap(r.dRight());
        check(r.line("item").equals(item), "dpad right should reach item " + item + ": " + r.s.screen);
    }

    private static double number(RobotSim r) {
        java.util.regex.Matcher m = java.util.regex.Pattern.compile("-?\\d+(\\.\\d+)?").matcher(r.line("value"));
        check(m.find(), "screen value has no number: " + r.s.screen);
        return Double.parseDouble(m.group());
    }

    private static void holdRuns(String item, String name, int sign) throws Exception {
        RobotSim r = at(item);
        check(r.still(r.left, r.right, r.intake, r.fly), "choosing an item moves nothing. " + r.state());
        Sim.Motor m = r.s.motor(name);
        r.s.pad1.a = true;
        r.loop(1);
        near(m.asked() / m.top, 0.2 * sign, 0.02, item + " held: that motor at 0.2 forward. " + r.state());
        for (Sim.Motor other : r.s.motors.values()) if (other != m) check(r.still(other), item + " must move only its motor. " + r.state());
        check(number(r) > 100, item + " value should show counts going up (forward): " + r.s.screen);
        r.s.pad1.a = false;
        r.loop(0.06);
        check(r.still(m), item + " let go: off. " + r.state());
    }

    public void holdingLeftRunsOnlyTheLeftMotorForward() throws Exception { holdRuns("LEFT", "left", -1); }

    public void holdingRightRunsOnlyTheRightMotorForward() throws Exception { holdRuns("RIGHT", "right", 1); }

    public void holdingIntakeRunsItInTheCollectDirection() throws Exception { holdRuns("INTAKE", "intake", -1); }

    public void holdingFlywheelRunsItInTheShootDirection() throws Exception { holdRuns("FLYWHEEL", "flywheel", 1); }

    public void changingItemStopsAllMotors() throws Exception {
        RobotSim r = at("LEFT");
        r.s.pad1.a = true;
        r.loop(0.3);
        check(!r.still(r.left), "left should be running first. " + r.state());
        r.tap(r.dRight());
        check(r.still(r.left), "item changed with A held: left should stop. " + r.state());
    }

    public void dpadLeftGoesBack() throws Exception {
        RobotSim r = at("INTAKE");
        r.tap(r.dLeft());
        check(r.line("item").equals("RIGHT"), "dpad left from INTAKE should be RIGHT: " + r.s.screen);
    }

    private static void gateItem(String item, double where) throws Exception {
        RobotSim r = at(item);
        check(Double.isNaN(r.gate.position), "the servo must not move before an A press. " + r.state());
        near(number(r), where, 0.001, item + " value");
        r.tap(r.a());
        near(r.gate.position, where, 1e-6, item + " after A");
        r.tap(r.up());
        near(r.gate.position, where + 0.01, 1e-6, item + " after dpad up (live)");
        r.tap(r.down());
        r.tap(r.down());
        near(r.gate.position, where - 0.01, 1e-6, item + " after two dpad down");
        near(number(r), where - 0.01, 0.001, item + " value on screen");
        check(r.still(r.left, r.right, r.intake, r.fly), "no motor with the gate items. " + r.state());
    }

    public void gateClosedItemMovesTheServoLive() throws Exception { gateItem("GATE_CLOSED", Tuning.GATE_CLOSED); }

    public void gateOpenItemMovesTheServoLive() throws Exception { gateItem("GATE_OPEN", Tuning.GATE_OPEN); }

    public void feedRunsOneStepWithTheGateClosed() throws Exception {
        RobotSim r = at("FEED");
        r.intake.lag = 0.03;
        near(number(r), 508, 0, "FEED value in counts");
        double from = r.intake.ticks;
        r.s.pad1.a = true;
        for (int i = 0; i < 100; i++) {
            r.loop(0.02);
            check(!r.gateOpen(), "FEED must keep the gate closed. " + r.state());
        }
        check(r.still(r.intake), "one step, even with A held. " + r.state());
        near(from - r.intake.ticks, 540, 45, "counts moved by one FEED (collect direction)");
    }

    public void feedValueChangesBy20AndIsUsed() throws Exception {
        RobotSim r = at("FEED");
        r.intake.lag = 0.03;
        for (int i = 0; i < 5; i++) r.tap(r.down());
        near(number(r), 408, 0, "FEED value after five dpad down");
        double from = r.intake.ticks;
        r.tap(r.a());
        r.loop(1.5);
        near(from - r.intake.ticks, 440, 45, "counts moved with value 408");
    }

    public void xStopsAFeed() throws Exception {
        RobotSim r = at("FEED");
        r.tap(r.a());
        check(!r.still(r.intake), "the feed should be running first. " + r.state());
        r.tap(r.xButton());
        check(r.still(r.intake), "X stops. " + r.state());
    }

    public void speedTogglesTheFlywheelAt2200() throws Exception {
        RobotSim r = at("SPEED");
        near(number(r), 2200, 0, "SPEED value");
        r.tap(r.a());
        near(r.fly.asked(), 2200 * 28 / 60.0, 3, "SPEED on. " + r.state());
        check(r.s.screen.containsKey("flywheel"), "SPEED shows the flywheel line: " + r.s.screen);
        r.tap(r.up());
        r.loop(0.1);
        near(r.fly.asked(), 2250 * 28 / 60.0, 3, "SPEED after dpad up. " + r.state());
        r.tap(r.a());
        check(r.still(r.fly), "second A switches off. " + r.state());
    }

    public void speedIsClampedTo3000() throws Exception {
        RobotSim r = at("SPEED");
        r.tap(r.a());
        for (int i = 0; i < 20; i++) r.tap(r.up());
        near(r.fly.asked(), 3000 * 28 / 60.0, 3, "bench should stop at 3000 rpm. " + r.state());
    }

    public void leavingSpeedStopsTheFlywheel() throws Exception {
        RobotSim r = at("SPEED");
        r.tap(r.a());
        check(!r.still(r.fly), "flywheel should be running first. " + r.state());
        r.tap(r.dRight());
        check(r.still(r.fly), "item changed: flywheel off. " + r.state());
    }

    public void countsZeroesAndShowsBothSidesWithMotorsFloating() throws Exception {
        RobotSim r = at("COUNTS");
        r.left.ticks = 333;
        r.right.ticks = -77;
        r.loop(0.06);                 // the program reads the encoders once a loop
        r.tap(r.a());
        check(!r.left.brake && !r.right.brake, "motors should float so the robot can be pushed");
        r.left.ticks += -1900;
        r.right.ticks += 1900;
        r.loop(0.2);
        check(r.line("value").contains("left=1900") && r.line("value").contains("right=1900"), "value should be left=1900 right=1900: " + r.s.screen);
        check(r.still(r.left, r.right, r.intake, r.fly), "COUNTS moves nothing. " + r.state());
    }

    public void valuesTriedOnTheBenchDoNotReachTeleOpOrAuto() throws Exception {
        double closed = Tuning.GATE_CLOSED, open = Tuning.GATE_OPEN;
        RobotSim r = at("GATE_CLOSED");
        r.tap(r.a());
        for (int i = 0; i < 5; i++) r.tap(r.down());
        select(r, "GATE_OPEN");
        r.tap(r.a());
        for (int i = 0; i < 5; i++) r.tap(r.up());
        select(r, "FEED");
        for (int i = 0; i < 5; i++) r.tap(r.down());
        select(r, "SPEED");
        r.tap(r.a());
        for (int i = 0; i < 16; i++) r.tap(r.up());
        r.s.stop();

        RobotSim t = new RobotSim(new TipTeleOp()).play().loop(0.1);
        t.intake.lag = 0.03;
        near(t.gate.position, closed, 1e-6, "TeleOp after the bench: gate closed position");
        t.spinUp();
        near(t.fly.asked(), 2200 * 28 / 60.0, 3, "TeleOp after the bench: flywheel speed. " + t.state());
        t.shootHeld(true);
        t.until(() -> !Double.isNaN(t.gate.position) && Math.abs(t.gate.position - closed) > 0.05, 2, "the gate to open");
        near(t.gate.position, open, 1e-6, "TeleOp after the bench: gate open position");
        double from = t.intake.ticks;
        t.until(() -> t.intake.asked() < 0, 1, "a feed");
        t.until(() -> t.intake.asked() == 0, 2, "the feed to end");
        double moved = from - t.intake.ticks;
        check(moved >= 500 && moved <= 568, "TeleOp after the bench: a step should be 508 counts, was " + moved);

        RobotSim a = new RobotSim(new AutoRed()).play().loop(0.1);
        near(a.fly.asked(), 2200 * 28 / 60.0, 3, "AUTO after the bench: flywheel speed. " + a.state());
        near(a.gate.position, closed, 1e-6, "AUTO after the bench: gate closed position");
    }
}
