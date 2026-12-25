import static ftcsim.Sim.*;

import org.firstinspires.ftc.teamcode.TipTeleOp;
import org.firstinspires.ftc.teamcode.Tuning;

/** Collect is NEGATIVE for the intake motor in its own sense. */
public class IntakeTest {
    private static RobotSim start() throws Exception { return new RobotSim(new TipTeleOp()).limitServo().play().loop(0.1); }

    private static void collecting(RobotSim r, String what) {
        near(r.intake.asked() / r.intake.top, -Tuning.INTAKE_POWER, 0.02, what + " (should collect). " + r.state());
    }

    public void triggerCollectsOnlyWhileHeld() throws Exception {
        RobotSim r = start();
        r.s.pad1.right_trigger = 1;
        r.loop(0.1);
        collecting(r, "trigger held");
        check(Tuning.INTAKE_POWER > 0.2 && Tuning.INTAKE_POWER <= 0.7, "INTAKE_POWER should be about 0.5, is " + Tuning.INTAKE_POWER);
        check(r.word("intake").equals("COLLECT") && !r.gateOpen(), "screen COLLECT, gate closed. " + r.state());
        r.s.pad1.right_trigger = 0;
        r.loop(0.06);
        check(r.still(r.intake) && r.word("intake").equals("OFF"), "trigger let go: off. " + r.state());
    }

    public void triggerUnderHalfDoesNothing() throws Exception {
        RobotSim r = start();
        r.s.pad1.right_trigger = 0.4f;
        r.during(0.5, () -> r.still(r.intake), "trigger 0.4 should not collect");
        r.s.pad1.right_trigger = 0.6f;
        r.loop(0.1);
        collecting(r, "trigger 0.6");
        r.s.pad1.right_trigger = 0.4f;
        r.loop(0.06);
        check(r.still(r.intake), "trigger eased to 0.4: stop. " + r.state());
    }

    public void collectIsCutAfter10sAndRestartsAfterRelease() throws Exception {
        RobotSim r = start();
        r.s.pad1.right_trigger = 1;
        r.loop(9.8);
        collecting(r, "9.8 s held");
        r.loop(0.4);
        check(r.still(r.intake) && r.word("intake").equals("CUT"), "after 10 s the belt must stop (closed gate). " + r.state());
        r.during(3, () -> r.still(r.intake), "CUT stays while held");
        r.s.pad1.right_trigger = 0;
        r.loop(0.1);
        r.s.pad1.right_trigger = 1;
        r.loop(0.1);
        collecting(r, "pressed again after CUT");
    }

    private static void pulse(RobotSim r) {
        r.s.pad1.b = true;
        double total = 0, from = r.s.time;
        for (int i = 0; i < 60; i++) {
            r.loop(0.02);
            if (r.intake.asked() > 0) total += 0.02;
        }
        near(total, 0.2, 0.05, "one B press should reverse for 0.2 s, even held (longer empties the robot). " + r.state());
        r.s.pad1.b = false;
        r.loop(0.1);
    }

    public void bReversesOnePulseEvenIfHeld() throws Exception {
        RobotSim r = start();
        pulse(r);
        check(r.still(r.intake), "then off. " + r.state());
        pulse(r);
    }

    public void bDuringCollectPulsesThenCollectsAgain() throws Exception {
        RobotSim r = start();
        r.s.pad1.right_trigger = 1;
        r.loop(0.2);
        r.tap(r.b());
        check(r.intake.asked() > 0 && r.word("intake").equals("REVERSE"), "B with trigger held should reverse. " + r.state());
        r.loop(0.3);
        collecting(r, "0.3 s after B, trigger still held");
    }

    public void bWorksFromCut() throws Exception {
        RobotSim r = start();
        r.s.pad1.right_trigger = 1;
        r.loop(10.3);
        r.tap(r.b());
        check(r.intake.asked() > 0, "B should reverse from CUT. " + r.state());
    }

    private static void stallStops(RobotSim r) {
        r.s.pad1.right_trigger = 1;
        r.loop(0.8);
        check(r.intake.asked() < 0, "0.8 s: not yet judged stalled. " + r.state());
        r.loop(0.5);
        check(r.still(r.intake) && r.word("intake").equals("STALLED"), "stalled intake should stop after 1 s. " + r.state());
        r.during(3, () -> r.still(r.intake), "STALLED stays off while the trigger is held");
        r.tap(r.b());
        check(r.intake.asked() > 0, "B pulse must still work when stalled. " + r.state());
    }

    public void stalledIntakeStopsAfter1sAndBStillWorks() throws Exception {
        RobotSim r = start();
        r.intake.load = 1;
        stallStops(r);
    }

    public void unpluggedIntakeEncoderStopsAfter1sAndBStillWorks() throws Exception {
        RobotSim r = start();
        r.intake.encoderUnplugged = true;
        stallStops(r);
    }

    public void deadIntakeStopsAfter1s() throws Exception {
        RobotSim r = start();
        r.intake.dead = true;
        stallStops(r);
    }

    public void stalledIntakeRecoversAfterRelease() throws Exception {
        RobotSim r = start();
        r.intake.load = 1;
        r.s.pad1.right_trigger = 1;
        r.loop(1.5);
        r.intake.load = 0;
        r.s.pad1.right_trigger = 0;
        r.loop(0.2);
        r.s.pad1.right_trigger = 1;
        r.loop(2);
        collecting(r, "jam cleared, pressed again");
    }

    public void xStopsTheCollector() throws Exception {
        RobotSim r = start();
        r.s.pad1.right_trigger = 1;
        r.loop(0.2);
        collecting(r, "before X");
        r.s.pad1.x = true;
        r.loop(0.04);
        r.during(1, () -> r.still(r.intake), "X held with trigger: intake off");
    }
}
