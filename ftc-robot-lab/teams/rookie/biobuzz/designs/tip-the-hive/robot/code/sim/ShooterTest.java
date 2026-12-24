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

    public void flywheelOffBlocksAtOnceWithANoteAndOneBuzz() throws Exception {
        RobotSim r = start();
        r.buzzes();
        r.shootHeld(true);
        r.loop(0.1);
        check(r.word("shooter").equals("BLOCKED"), "shoot with the flywheel OFF should be BLOCKED at once: " + r.s.screen);
        check(r.line("note").contains("press A"), "note should say press A: " + r.s.screen);
        check(r.still(r.fly), "shoot must not switch the flywheel on. " + r.state());
        r.during(6, () -> !r.gateOpen() && r.still(r.intake), "BLOCKED: gate closed and intake still");
        java.util.List<String> b = r.buzzes();
        check(b.equals(java.util.Arrays.asList("1 long")), "BLOCKED should buzz 1 long once, got " + b);
        r.tap(r.a());
        r.during(2, () -> !r.gateOpen() && r.still(r.intake), "BLOCKED until shoot is let go");
        r.shootHeld(false);
        r.loop(0.2);
        r.shootHeld(true);
        r.until(r::gateOpen, 3, "shooting after releasing and pressing again");
    }

    public void flywheelFailedBlocksAtOnceWithItsOwnNote() throws Exception {
        RobotSim r = start();
        r.fly.encoderUnplugged = true;
        r.tap(r.a());
        r.loop(1);
        r.buzzes();
        r.shootHeld(true);
        r.loop(0.1);
        check(r.word("shooter").equals("BLOCKED"), "shoot with the flywheel FAILED should be BLOCKED at once: " + r.s.screen);
        String note = r.line("note");
        check(note.contains("flywheel failed") && note.contains("Y"), "note should say flywheel failed and Y for backup: " + r.s.screen);
        r.loop(3);
        java.util.List<String> b = r.buzzes();
        check(b.equals(java.util.Arrays.asList("1 long")), "one long buzz for this block, got " + b);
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
        check(r.opens >= 1, "shooting should have happened meanwhile. " + r.state());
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
        check(!r.still(r.intake), "the intake should be running for this to mean anything. " + r.state());
        check(r.thrown == 0 && !r.gateOpen(), "collecting must not pass a ball through the gate. " + r.state());
    }

    // ---- buzzes

    public void readyBuzzesOneShortOnce() throws Exception {
        RobotSim r = start();
        r.buzzes();
        r.tap(r.a());
        r.loop(5);
        java.util.List<String> b = r.buzzes();
        check(b.equals(java.util.Arrays.asList("1 short")), "READY should buzz 1 short once, got " + b);
        check(r.line("buzz").contains("1 short"), "screen buzz: " + r.s.screen);
    }

    public void noReadyBuzzWhileRecoveringFromShots() throws Exception {
        RobotSim r = ready();
        r.buzzes();
        r.shootHeld(true);
        int recoveries = 0;
        boolean was = false;
        for (int i = 0; i < 500; i++) {
            r.loop(0.02);
            boolean spinning = r.word("flywheel").equals("SPIN_UP");
            if (was && !spinning) recoveries++;
            was = spinning;
        }
        check(r.opens >= 3 && recoveries >= 2, "test setup: several shots and recoveries, got " + r.opens + " and " + recoveries);
        java.util.List<String> b = r.buzzes();
        check(b.isEmpty(), "no buzz as the flywheel recovers between shots, got " + b);
    }

    public void aChangedTargetOrASwitchOnBuzzesReadyOnceMore() throws Exception {
        RobotSim r = ready();
        r.loop(0.5);
        r.buzzes();
        r.tap(r.up());
        r.loop(3);
        java.util.List<String> b = r.buzzes();
        check(b.equals(java.util.Arrays.asList("1 short")), "after a changed target: 1 short, once, got " + b);
        r.tap(r.a());
        r.loop(1);
        r.tap(r.a());
        r.loop(3);
        b = r.buzzes();
        check(b.equals(java.util.Arrays.asList("1 short")), "after switching off and on: 1 short, once, got " + b);
    }

    public void failedBuzzesOneLongOnce() throws Exception {
        RobotSim r = start();
        r.buzzes();
        r.fly.encoderUnplugged = true;
        r.tap(r.a());
        r.loop(5);
        java.util.List<String> b = r.buzzes();
        check(b.equals(java.util.Arrays.asList("1 long")), "FAILED should buzz 1 long once, got " + b);
        check(r.line("buzz").contains("1 long"), "screen buzz: " + r.s.screen);
    }

    public void aJammedShotBuzzesOneLongOnce() throws Exception {
        RobotSim r = ready();
        r.buzzes();
        r.intake.load = 1;
        r.shootHeld(true);
        r.loop(5);
        java.util.List<String> b = r.buzzes();
        check(b.equals(java.util.Arrays.asList("1 long")), "BLOCKED by a jam should buzz 1 long once, got " + b);
    }

    // ---- a step cut short

    interface Cut { void now(RobotSim r); }

    /** Cuts the first step after `after` seconds, then shoots again. Only the lead ball, only at the cut, may be touched. */
    private static void cutThenShoot(Cut cut, double after, double mmPerStep, double... sizes) throws Exception {
        RobotSim r = ready();
        r.load(sizes);
        r.mmPerCount = mmPerStep / 530;
        r.shootHeld(true);
        r.until(() -> r.gateOpen() && r.intake.asked() < 0, 3, "the first feed");
        r.loop(after);
        cut.now(r);
        String what = " (cut " + after + " s in, " + mmPerStep + " mm per step, balls " + java.util.Arrays.toString(sizes) + ")";
        check(r.pinchedFollowers == 0, "a following ball was under the gate at the cut" + what);
        check(r.pinched <= 1, "more than the lead ball's one touch at the cut: " + r.pinched + what);
        int atCut = r.pinched;
        r.shootHeld(false);
        r.loop(0.3);
        if (r.word("flywheel").equals("OFF")) r.spinUp();
        r.shootHeld(true);
        for (int i = 0; i < 750 && r.thrown < 4; i++) r.loop(0.02);
        r.shootHeld(false);
        r.loop(2);
        check(r.thrown == 4, "all balls should still go after a cut step, got " + r.thrown + what + ". " + r.state());
        check(r.pinched == atCut, "after the cut the gate came down on a ball " + (r.pinched - atCut) + " times, mm past "
                + r.pinchedAt + what);
    }

    private static void cutAll(Cut cut) throws Exception {
        for (double after : new double[] {0.1, 0.2}) {
            cutThenShoot(cut, after, 60, 67.3, 67.3, 67.3, 67.3);
            cutThenShoot(cut, after, 60, 74.9, 74.9, 74.9, 74.9);
            cutThenShoot(cut, after, 60, 67.3, 74.9, 67.3, 74.9);
            cutThenShoot(cut, after, 55, 67.3, 67.3, 67.3, 67.3);
            cutThenShoot(cut, after, 67, 74.9, 74.9, 74.9, 74.9);
        }
    }

    private static final Cut BY_A = r -> {
        r.s.pad1.a = true;
        r.loop(0.06);
        r.s.pad1.a = false;
        r.loop(0.4);
    };

    private static final Cut BY_X = r -> {
        r.s.pad1.x = true;
        r.loop(0.06);
        r.s.pad1.x = false;
        r.loop(0.4);
    };

    private static final Cut BY_JAM = r -> {
        r.intake.load = 1;
        r.until(() -> r.word("shooter").equals("BLOCKED"), 2.5, "BLOCKED by the jam");
        r.loop(0.3);
        r.intake.load = 0;
    };

    public void aStepCutByALeavesLaterStepsClearOfTheBalls() throws Exception { cutAll(BY_A); }

    public void aStepCutByXLeavesLaterStepsClearOfTheBalls() throws Exception { cutAll(BY_X); }

    public void aStepCutByAJamLeavesLaterStepsClearOfTheBalls() throws Exception { cutAll(BY_JAM); }

    /** Counts moved by the next feed, from the gate opening to it closing. */
    private static double nextFeed(RobotSim r) {
        if (r.word("flywheel").equals("OFF")) r.spinUp();
        r.shootHeld(true);
        r.until(r::gateOpen, 4, "the gate to open");
        double from = r.intake.ticks;
        r.until(r::gateClosed, 3, "the gate to close");
        r.shootHeld(false);
        return from - r.intake.ticks;
    }

    private static RobotSim cutByA() throws Exception {
        RobotSim r = ready();
        r.intake.lag = 0.03;
        feeding(r);
        BY_A.now(r);
        r.shootHeld(false);
        r.loop(0.3);
        return r;
    }

    public void afterACutOnlyTheMissingCountsAreRun() throws Exception {
        RobotSim r = ready();
        r.intake.lag = 0.03;
        double from = r.intake.ticks;
        feeding(r);
        BY_A.now(r);
        double done = from - r.intake.ticks;
        r.shootHeld(false);
        r.loop(0.3);
        double rest = nextFeed(r);
        check(done > 50 && done + rest >= 500 && done + rest <= 620, "cut after " + done + " counts, the next step ran " + rest + ": together should be about 508");
        r.loop(1);
        double full = nextFeed(r);
        check(full >= 500 && full <= 600, "the step after that should be whole again, ran " + full);
    }

    public void collectingForgetsTheMissingCounts() throws Exception {
        RobotSim r = cutByA();
        r.s.pad1.right_trigger = 1;
        r.loop(0.5);
        r.s.pad1.right_trigger = 0;
        r.loop(0.2);
        double next = nextFeed(r);
        check(next >= 500, "after collecting, the next step should be a whole one, ran " + next);
    }

    public void reversingForgetsTheMissingCounts() throws Exception {
        RobotSim r = cutByA();
        r.tap(r.b());
        r.loop(0.5);
        double next = nextFeed(r);
        check(next >= 500, "after a B pulse, the next step should be a whole one, ran " + next);
    }

    // ---- an unseated queue

    private static void seatsBeforeOpening(RobotSim r, String when) {
        if (r.word("flywheel").equals("OFF")) r.spinUp();
        int opens = r.opens;
        r.shootHeld(true);
        r.until(() -> r.word("shooter").equals("SEATING") || r.gateOpen(), 3, "SEATING");
        check(!r.gateOpen() && r.opens == opens, when + ": should seat, gate closed, before opening. " + r.state());
        r.until(r::gateOpen, 3, "the gate to open after seating");
    }

    private static void bPulseThenShoot(double mmPerStep) throws Exception {
        String bad = "";
        for (int mix = 0; mix < 16; mix++) {
            double[] sizes = new double[4];
            for (int i = 0; i < 4; i++) sizes[i] = (mix >> i & 1) == 0 ? 67.3 : 74.9;
            RobotSim r = ready();
            r.load(sizes);
            r.mmPerCount = mmPerStep / 530;
            r.tap(r.b());
            r.loop(0.5);
            seatsBeforeOpening(r, "after a B pulse");
            for (int i = 0; i < 750 && r.thrown < 4; i++) r.loop(0.02);
            r.shootHeld(false);
            r.loop(2);
            if (r.thrown != 4 || r.pinched != 0)
                bad += "\n  " + java.util.Arrays.toString(sizes) + ": thrown " + r.thrown + ", gate on a ball " + r.pinched + " times " + r.pinchedAt;
        }
        check(bad.isEmpty(), "B pulse, then shoot, at " + mmPerStep + " mm per step:" + bad);
    }

    public void afterABPulseTheQueueIsSeatedAndAllBallsGoAt60mm() throws Exception { bPulseThenShoot(60); }

    public void afterABPulseTheQueueIsSeatedAndAllBallsGoAt55mm() throws Exception { bPulseThenShoot(55); }

    public void afterABPulseTheQueueIsSeatedAndAllBallsGoAt67mm() throws Exception { bPulseThenShoot(67); }

    public void aSeatCutShortIsDoneAgainBeforeOpening() throws Exception {
        RobotSim r = seating();
        r.s.pad1.x = true;
        r.loop(0.06);
        r.s.pad1.x = false;
        r.shootHeld(false);
        r.loop(0.3);
        seatsBeforeOpening(r, "after a seat cut by X");
    }

    public void aPressedAsTheGateClosesStillSeatsBeforeTheNextShot() throws Exception {
        RobotSim r = ready();
        r.intake.lag = 0.03;
        r.shootHeld(true);
        r.until(() -> r.word("shooter").equals("CLOSING"), 3, "CLOSING after a whole step");
        r.s.pad1.a = true;                 // flywheel off before the queue could be seated
        r.loop(0.06);
        r.s.pad1.a = false;
        r.shootHeld(false);
        r.loop(0.5);
        seatsBeforeOpening(r, "after a step that was never seated");
    }

    // ---- backup flywheel (Y)

    private static RobotSim failed() throws Exception {
        RobotSim r = start();
        r.fly.encoderUnplugged = true;
        r.tap(r.a());
        r.loop(1);
        check(r.word("flywheel").equals("FAILED"), "setup: FAILED. " + r.state());
        return r;
    }

    public void yDoesNothingUnlessFailed() throws Exception {
        RobotSim r = start();
        r.tap(r.y());
        r.loop(0.5);
        check(r.still(r.fly) && r.word("flywheel").equals("OFF"), "Y while OFF: nothing. " + r.state());
        r.tap(r.a());
        r.tap(r.y());
        check(r.word("flywheel").equals("SPIN_UP") && r.fly.usesVelocity, "Y while spinning up: nothing. " + r.state());
        r.loop(2);
        r.tap(r.y());
        check(r.word("flywheel").equals("READY") && r.fly.usesVelocity, "Y while READY: nothing. " + r.state());
    }

    public void backupRunsOnPowerAndFeedsAfter3s() throws Exception {
        RobotSim r = failed();
        r.load(67.3, 74.9, 67.3, 74.9);
        r.tap(r.y());
        check(r.word("flywheel").equals("BACKUP"), "Y on a FAILED flywheel: BACKUP. " + r.state());
        near(r.fly.asked() / r.fly.top, 2200 / 6000.0, 0.005, "backup power is target / 6000. " + r.state());
        check(!r.fly.usesVelocity, "backup must not use the encoder. " + r.state());
        double began = r.s.time;
        r.shootHeld(true);
        r.until(r::gateOpen, 4, "the gate to open in BACKUP");
        check(r.s.time - began >= 2.7, "BACKUP counts as ready after 3 s, the gate opened after " + (r.s.time - began));
        for (int shot = 0; shot < 3; shot++) {
            r.until(r::gateClosed, 2, "the gate to close");
            double closed = r.s.time;
            r.until(r::gateOpen, 3, "the next shot");
            check(r.s.time - closed >= 0.75, "about 0.8 s between shots in BACKUP, the gate reopened after " + (r.s.time - closed));
        }
        for (int i = 0; i < 100; i++) r.loop(0.02);
        check(r.thrown == 4 && r.pinched == 0, "BACKUP: thrown " + r.thrown + ", gate on a ball " + r.pinched);
    }

    public void backupTargetFollowsTheDpad() throws Exception {
        RobotSim r = failed();
        r.tap(r.y());
        r.tap(r.up());
        near(r.fly.asked() / r.fly.top, 2250 / 6000.0, 0.005, "backup after dpad up. " + r.state());
    }

    private static void endsBackup(java.util.function.Function<RobotSim, RobotSim.Button> button, String name) throws Exception {
        RobotSim r = failed();
        r.tap(r.y());
        r.shootHeld(true);
        r.until(() -> r.gateOpen() && r.intake.asked() < 0, 6, "a feed in BACKUP");
        r.tap(button.apply(r));
        check(r.still(r.fly, r.intake) && r.gateClosed() && r.word("flywheel").equals("OFF"), name + " should end BACKUP. " + r.state());
        r.during(2, () -> r.still(r.fly, r.intake) && r.gateClosed(), "after " + name);
    }

    public void aEndsBackup() throws Exception { endsBackup(r -> r.a(), "A"); }

    public void xEndsBackup() throws Exception { endsBackup(r -> r.xButton(), "X"); }
}
