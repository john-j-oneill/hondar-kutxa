import static ftcsim.Sim.*;

import org.firstinspires.ftc.teamcode.TipTeleOp;
import org.firstinspires.ftc.teamcode.Tuning;

/** Collect and feed are NEGATIVE for the intake motor in its own sense. A feed step is 508 counts (computed, software.md). */
public class ShooterTest {
    private static RobotSim start() throws Exception { return new RobotSim(new TipTeleOp()).limitServo().play().loop(0.1); }

    private static RobotSim ready() throws Exception {
        RobotSim r = start();
        r.spinUp();
        return r;
    }

    private static void feeding(RobotSim r) {
        r.shootHeld(true);
        r.until(() -> r.intake.asked() < 0 && r.gateOpen(), 2, "the intake to feed with the gate open");
        r.loop(0.1);
    }

    public void oneStepOpensWaitsFeeds508AndCloses() throws Exception {
        RobotSim r = ready();
        r.intake.lag = 0.03;
        r.shootHeld(true);
        r.until(r::gateOpen, 0.5, "the gate to open");
        double opened = r.s.time, from = r.intake.ticks;
        r.until(() -> r.intake.asked() < 0, 0.5, "the intake to run");
        double wait = r.s.time - opened;
        check(wait > 0.15 && wait < 0.3, "intake should start about 0.2 s after the gate opens, was " + wait);
        near(r.intake.asked() / r.intake.top, -Tuning.INTAKE_POWER, 0.02, "feed power. " + r.state());
        check(r.word("shooter").equals("FEEDING"), "screen should say FEEDING: " + r.s.screen);
        check(r.word("intake").equals("FEED"), "screen intake should say FEED: " + r.s.screen);
        check(r.word("gate").equals("OPEN"), "screen gate should say OPEN: " + r.s.screen);
        r.until(() -> r.intake.asked() == 0, 1.2, "the feed to stop");
        double cut = from - r.intake.ticks;
        check(cut >= 500 && cut <= 508 + 60, "intake power should drop at 508 counts (+60), dropped at " + cut);
        r.shootHeld(false);
        r.until(r::gateClosed, 0.2, "the gate to close");
        r.loop(1);
        check(r.opens == 1 && r.steps == 1, "released during the step: one step only, got " + r.opens);
        check(r.line("shooter").matches("IDLE feeds=1 at=\\d+(\\.\\d+)?"), "shooter line should be IDLE feeds=1 at=: " + r.line("shooter"));
    }

    public void holdingRepeatsAndWaitsForSpeedEveryTime() throws Exception {
        RobotSim r = ready();
        r.fly.lag = 0.6;
        r.shootHeld(true);
        r.loop(8);
        check(r.opens >= 3, "held 8 s: steps should repeat, got " + r.opens);
        check(r.openedNotReady == 0, "the gate opened " + r.openedNotReady + " times with the flywheel out of speed");
    }

    public void gateOpensOnlyOnceTheFlywheelIsUpToSpeed() throws Exception {
        RobotSim r = start();
        r.tap(r.a());
        r.shootHeld(true);
        r.until(r::gateOpen, 4, "the gate to open");
        check(r.openedNotReady == 0, "the gate opened before the flywheel was at speed. " + r.state());
    }

    public void flywheelOffHeld5sBlocksWithGateClosed() throws Exception {
        RobotSim r = start();
        r.shootHeld(true);
        r.loop(1);
        check(r.word("shooter").equals("WAIT"), "shoot with flywheel off should WAIT: " + r.s.screen);
        check(r.still(r.fly), "shoot must not switch the flywheel on. " + r.state());
        r.during(4.3, () -> !r.gateOpen() && r.still(r.intake), "flywheel off: gate closed and intake still");
        check(r.word("shooter").equals("BLOCKED"), "after 5 s of waiting it should be BLOCKED: " + r.s.screen);
        r.tap(r.a());
        r.during(2, () -> !r.gateOpen() && r.still(r.intake), "BLOCKED until shoot is let go");
        r.shootHeld(false);
        r.loop(0.2);
        r.shootHeld(true);
        r.until(r::gateOpen, 3, "shooting after releasing and pressing again");
    }

    public void flywheelSlowNeverOpensTheGate() throws Exception {
        RobotSim r = start();
        r.fly.load = 0.1;
        r.tap(r.a());
        r.shootHeld(true);
        r.during(6, () -> !r.gateOpen() && r.still(r.intake), "flywheel 10% slow: gate closed, intake still");
    }

    public void flywheelFailedNeverOpensTheGate() throws Exception {
        RobotSim r = start();
        r.fly.encoderUnplugged = true;
        r.tap(r.a());
        r.shootHeld(true);
        r.during(6, () -> !r.gateOpen() && r.still(r.intake), "flywheel FAILED: gate closed, intake still");
    }

    public void releaseWhileTheGateIsOpeningFeedsNothing() throws Exception {
        RobotSim r = ready();
        r.shootHeld(true);
        r.until(r::gateOpen, 0.5, "the gate to open");
        r.shootHeld(false);
        r.during(1, () -> r.still(r.intake), "released in OPENING: no feed");
        check(r.gateClosed() && r.word("shooter").equals("IDLE"), "gate closed and IDLE. " + r.state());
    }

    public void releaseDuringAFeedFinishesTheStep() throws Exception {
        RobotSim r = ready();
        r.intake.lag = 0.03;
        double from = r.intake.ticks;
        feeding(r);
        r.shootHeld(false);
        r.loop(0.1);
        check(r.intake.asked() < 0, "release must not cut the step. " + r.state());
        r.until(r::gateClosed, 1.5, "the step to end");
        check(from - r.intake.ticks >= 500, "the step should complete, moved " + (from - r.intake.ticks));
        r.loop(2);
        check(r.gateClosed() && r.still(r.intake) && r.opens == 1, "then gate closed, no more. " + r.state());
    }

    public void aDuringAFeedStopsTheIntakeAndClosesTheGate() throws Exception {
        RobotSim r = ready();
        feeding(r);
        r.s.pad1.a = true;
        r.loop(0.06);
        check(r.still(r.intake) && r.gateClosed(), "flywheel switched off mid-feed: intake stopped, gate closed. " + r.state());
        r.during(2, () -> r.still(r.intake, r.fly) && r.gateClosed(), "and stay so with shoot still held");
    }

    public void xDuringAFeedStopsEverything() throws Exception {
        RobotSim r = ready();
        feeding(r);
        r.s.pad1.x = true;
        r.loop(0.06);
        r.checkAllOff("X during a feed");
        r.during(2, () -> r.still(r.left, r.right, r.intake, r.fly) && r.gateClosed(), "X held with shoot held: all off");
    }

    public void xWithShootHeldDoesNotRestartShootingWhenXIsLetGo() throws Exception {
        RobotSim r = ready();
        feeding(r);
        r.tap(r.xButton());
        r.during(3, () -> r.still(r.intake, r.fly) && r.gateClosed(), "after X the flywheel is off, so shoot (still held) feeds nothing");
    }

    public void intakeStuckFromTheStartOfAFeedClosesTheGateAndBlocks() throws Exception {
        RobotSim r = ready();
        r.intake.load = 1;
        r.shootHeld(true);
        r.until(r::gateOpen, 0.5, "the gate to open");
        r.until(() -> r.intake.asked() < 0, 0.5, "the intake to be asked");
        double from = r.s.time;
        r.until(r::gateClosed, 1.3, "the gate to close on a stuck intake");
        check(r.s.time - from <= 1.2, "gate should close within 1.2 s, took " + (r.s.time - from));
        r.loop(0.5);
        check(r.word("shooter").equals("BLOCKED"), "a stalled feed should end BLOCKED: " + r.s.screen);
        r.during(3, () -> !r.gateOpen() && r.still(r.intake), "BLOCKED while shoot is held: no more tries");
    }

    public void intakeStuckPartWayThroughAFeedClosesTheGate() throws Exception {
        RobotSim r = ready();
        feeding(r);
        r.intake.load = 1;
        double from = r.s.time;
        r.until(r::gateClosed, 1.3, "the gate to close on a feed that jams");
        check(r.s.time - from <= 1.2, "gate should close within 1.2 s of the jam, took " + (r.s.time - from));
        r.loop(0.5);
        check(r.word("shooter").equals("BLOCKED"), "a jam halfway through a step should end BLOCKED: " + r.s.screen);
        r.during(3, () -> !r.gateOpen() && r.still(r.intake), "BLOCKED while shoot is held: no seating and no more tries");
    }

    public void unpluggedIntakeEncoderCannotHoldTheGateOpen() throws Exception {
        RobotSim r = ready();
        r.intake.encoderUnplugged = true;
        r.shootHeld(true);
        r.until(r::gateOpen, 0.5, "the gate to open");
        r.until(r::gateClosed, 1.6, "the gate to close with no intake encoder");
        check(r.still(r.intake), "intake should be off. " + r.state());
    }

    public void triggerAndBAreIgnoredWhileShooting() throws Exception {
        RobotSim r = ready();
        r.s.pad1.right_trigger = 1;
        r.loop(0.3);
        r.shootHeld(true);
        r.loop(0.06);
        check(r.still(r.intake), "shoot pressed while collecting: intake still until the feed. " + r.state());
        for (int i = 0; i < 150; i++) {
            r.s.pad1.b = i % 20 < 5;
            r.loop(0.02);
            check(r.intake.asked() <= 0, "B must not reverse while shooting. " + r.state());
            check(r.still(r.intake) || r.gateOpen() || r.word("intake").equals("SEAT"), "intake may only run to feed or to seat. " + r.state());
        }
    }

    public void shootAndDriveTogether() throws Exception {
        RobotSim r = ready();
        r.s.pad1.left_stick_y = -1;
        r.shootHeld(true);
        r.loop(3);
        check(r.opens >= 1 && r.right.asked() > 0, "should shoot and drive at once. " + r.state());
    }

    public void collectWorksAgainAfterShooting() throws Exception {
        RobotSim r = ready();
        feeding(r);
        r.shootHeld(false);
        r.loop(2);
        r.s.pad1.right_trigger = 1;
        r.loop(0.1);
        check(r.intake.asked() < 0, "collect should work after shooting. " + r.state());
    }

    // ---- balls (model in RobotSim; assumed until the bench: a step is tuned to move a ball 55 to 67 mm, and a
    // pretend 508-count step with its coast is about 530 counts. A wrong FEED_COUNTS changes the mm per step.)

    /** Every mix of the two sizes, four balls each: all four thrown in four steps, and the gate never on a ball. */
    private static void fourSteps(double mmPerStep) throws Exception {
        String bad = "";
        for (int mix = 0; mix < 16; mix++) {
            double[] sizes = new double[4];
            for (int i = 0; i < 4; i++) sizes[i] = (mix >> i & 1) == 0 ? 67.3 : 74.9;
            RobotSim r = ready();
            r.load(sizes);
            r.mmPerCount = mmPerStep / 530;
            r.shootHeld(true);
            r.until(() -> r.opens == 4 && r.gateOpen() && r.intake.asked() < 0, 25, "the fourth feed");
            r.shootHeld(false);
            r.loop(2);
            if (r.thrown != 4 || r.pinched != 0 || r.thrownSlow != 0)
                bad += "\n  " + java.util.Arrays.toString(sizes) + ": thrown " + r.thrown + " of 4, gate closed on a ball "
                        + r.pinched + " times (mm past the finger " + r.pinchedAt + "), slow throws " + r.thrownSlow + ", step counts " + r.stepCounts;
        }
        check(bad.isEmpty(), "at " + mmPerStep + " mm per step:" + bad);
    }

    public void fourStepsDeliverEveryQueueAt55mm() throws Exception { fourSteps(55); }

    public void fourStepsDeliverEveryQueueAt60mm() throws Exception { fourSteps(60); }

    public void fourStepsDeliverEveryQueueAt67mm() throws Exception { fourSteps(67); }

    // ---- seating: after each step, gate closed, about 170 counts to push the queue back to the finger

    private static RobotSim seating() throws Exception {
        RobotSim r = ready();
        r.intake.lag = 0.03;
        r.shootHeld(true);
        r.until(() -> r.word("shooter").equals("SEATING") && r.intake.asked() < 0, 3, "SEATING with the intake running");
        return r;
    }

    public void afterAStepTheQueueIsSeatedWithTheGateClosed() throws Exception {
        RobotSim r = ready();
        r.intake.lag = 0.03;
        r.shootHeld(true);
        r.until(() -> r.gateOpen() && r.intake.asked() < 0, 2, "a feed");
        r.until(r::gateClosed, 1.5, "the gate to close");
        double closed = r.s.time;
        r.until(() -> r.intake.asked() < 0, 0.5, "the seating run");
        check(r.s.time - closed >= 0.15, "seating must wait for the finger to be across, started after " + (r.s.time - closed) + " s");
        double from = r.intake.ticks, began = r.s.time;
        near(r.intake.asked() / r.intake.top, -Tuning.INTAKE_POWER, 0.02, "seating collects. " + r.state());
        check(r.word("shooter").equals("SEATING") && r.word("intake").equals("SEAT"), "screen SEATING and SEAT: " + r.s.screen);
        while (r.intake.asked() < 0) {
            check(r.gateClosed(), "gate must stay closed while seating. " + r.state());
            check(r.s.time - began < 0.5, "seating should end within 0.4 s. " + r.state());
            r.loop(0.02);
        }
        double cut = from - r.intake.ticks;
        check(cut >= 162 && cut <= 170 + 60, "seating power should drop at 170 counts (+60), dropped at " + cut);
    }

    public void anIntakeStandingStillWhileSeatingIsNotAStall() throws Exception {
        RobotSim r = seating();
        r.intake.load = 1;
        r.shootHeld(false);
        r.loop(0.5);
        check(r.still(r.intake), "seating must end after 0.4 s at most. " + r.state());
        check(r.word("shooter").equals("IDLE") && !r.word("intake").equals("STALLED"), "not a stall: IDLE, not BLOCKED or STALLED. " + r.state());
    }

    public void releaseWhileSeatingLeavesItIdle() throws Exception {
        RobotSim r = seating();
        r.shootHeld(false);
        r.during(1.5, () -> r.gateClosed(), "released while seating: gate stays closed");
        check(r.still(r.intake) && r.word("shooter").equals("IDLE") && r.opens == 1, "then IDLE. " + r.state());
    }

    public void triggerIsIgnoredWhileSeating() throws Exception {
        RobotSim r = seating();
        r.intake.load = 1;
        r.s.pad1.b = true;
        r.s.pad1.right_trigger = 1;
        r.loop(0.06);
        check(r.intake.asked() <= 0 && r.word("intake").equals("SEAT"), "B and trigger wait while seating. " + r.state());
    }

    public void flywheelOffWhileSeatingStopsTheIntake() throws Exception {
        RobotSim r = seating();
        r.s.pad1.a = true;
        r.loop(0.04);
        check(r.still(r.intake) && r.gateClosed(), "flywheel off while seating: intake stopped, gate closed. " + r.state());
        r.during(1, () -> r.still(r.intake) && r.gateClosed(), "and stay so");
    }

    public void xWhileSeatingStopsEverything() throws Exception {
        RobotSim r = seating();
        r.s.pad1.x = true;
        r.loop(0.04);
        r.checkAllOff("X while seating");
    }

    public void stopWhileSeatingSwitchesOff() throws Exception {
        RobotSim r = seating();
        r.s.op.stop();
        r.checkAllOff("Stop while seating");
    }

    public void collectingIntoTheClosedGateKeepsBallsBehindIt() throws Exception {
        RobotSim r = start();
        r.load(67.3, 67.3, 67.3, 67.3);
        r.s.pad1.right_trigger = 1;
        r.loop(3);
        check(r.thrown == 0 && !r.gateOpen(), "collecting must not pass a ball through the gate. " + r.state());
    }
}
