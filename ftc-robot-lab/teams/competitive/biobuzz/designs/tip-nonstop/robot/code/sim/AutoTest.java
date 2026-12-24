import static ftcsim.Sim.*;

import ftcsim.Sim;
import java.util.*;
import org.firstinspires.ftc.teamcode.Drive;

/** AUTO from the wall to PARK on a field with the HIVE frame, FLOWERS, walls, GARDENS and LOADING ZONES.
 *  All positions are turned into the red frame (blue turned 180 degrees). */
public class AutoTest {
    /** What happened in one AUTO. */
    static class Log {
        final Map<String, Double> at = new LinkedHashMap<>();    // step -> when first seen
        final Map<String, Integer> shotsBefore = new HashMap<>();
        double leftWallAt = -1, minX = 99, maxSweepX = -99;
        String crossed;
    }

    interface Each { void at(Pretend p, String step, Log log); }

    private static double rx(Pretend p) { return p.red ? p.x : -p.x; }
    private static double ry(Pretend p) { return p.red ? p.y : -p.y; }

    static Log run(Pretend p, double seconds, Each each) {
        Log log = new Log();
        p.play();
        while (p.s.time < seconds) {
            p.run(0.02);
            String step = p.say("step");
            log.at.putIfAbsent(step, p.s.time);
            log.shotsBefore.putIfAbsent(step, p.thrown);
            log.minX = Math.min(log.minX, rx(p));
            if (log.leftWallAt < 0 && ry(p) >= -59.8) log.leftWallAt = p.s.time;
            for (double[] q : p.outline())
                if (log.crossed == null && (p.red ? q[0] : -q[0]) > 0) log.crossed = "t=" + p.s.time + " robot at x " + p.x + " y " + p.y;
            if (each != null) each.at(p, step, log);
        }
        return log;
    }

    private static Log run(Pretend p) { return run(p, 30.5, null); }

    private static void safe(Pretend p, Log log) {
        check(p.hits.isEmpty(), "AUTO ran into the field: " + p.hits);
        check(log.crossed == null, "crossed into the other half of the field: " + log.crossed);
        check(p.openWhileSlow.isEmpty(), "gate open below speed: " + p.openWhileSlow);
    }

    private static void off(Pretend p) {
        p.allStill("after AUTO ended");
        check(p.gateShut(), "gate open after AUTO ended");
    }

    private static void parked(Pretend p) {
        double min = 99, lo = 99, hi = -99;
        for (double[] q : p.outline()) {
            double x = p.red ? q[0] : -q[0], y = p.red ? q[1] : -q[1];
            min = Math.min(min, x);
            lo = Math.min(lo, y);
            hi = Math.max(hi, y);
        }
        near(rx(p), -56, 3, "end x, red frame (" + p.say("step") + ")");
        near(ry(p), 36, 3, "end y, red frame");
        check(min < -61 && hi > 24.5 && lo < 47.5, "not even partly in its LOADING ZONE: left edge " + min + ", y " + lo + " to " + hi);
    }

    private static void full(boolean red) throws Exception {
        Pretend p = Pretend.auto(red);
        final double[] sweep = {99, 99};
        final double[] shotsFirst = {-1};
        Log log = run(p, 29.3, (q, step, l) -> {
            if (step.equals("SWEEP") || step.equals("DWELL")) {
                sweep[0] = Math.min(sweep[0], rx(q));
                sweep[1] = Math.min(sweep[1], ry(q));
            }
            if (step.equals("SETTLE")) shotsFirst[0] = q.thrown;
        });
        safe(p, log);
        check(log.leftWallAt > 0 && log.leftWallAt < 2, "did not leave the wall by 4 in at the start");
        check(shotsFirst[0] == 4, "first volley: fired " + shotsFirst[0] + " of 4 loaded; steps " + log.at);
        check(log.at.containsKey("SWEEP"), "never swept the GARDEN, steps " + log.at);
        near(sweep[0], -61, 2, "sweep x");
        near(sweep[1], -61.5, 2, "sweep y, against the wall");
        int left = 0;
        for (double[] g : p.garden) if ((red ? g[1] : -g[1]) < 0) left++;
        check(left <= 2, "collected only " + (4 - left) + " from its GARDEN, should get 2 or 3");
        check(left < 4 && p.garden.size() - left == 4, "took balls from the wrong GARDEN");
        check(log.at.containsKey("FIRE2") && p.thrown >= 4 + (4 - left), "second volley: fired " + p.thrown + " in all, steps " + log.at);
        for (double v : p.throwRpm) near(v, 2370, 110, "rpm as a ball left");
        check(log.at.containsKey("PARK1") && log.at.get("PARK1") <= 22, "PARK1 should start by 22 s: " + log.at);
        parked(p);
        near(Math.cos(Math.toRadians(p.psi - (red ? 0 : 180))), 1, 0.01, "heading held at the alliance's 0");
        p.run(1);
        off(p);
    }

    public void redAutoFiresSweepsFiresAndParks() throws Exception { full(true); }

    public void blueAutoFiresSweepsFiresAndParks() throws Exception { full(false); }

    private static void shortOne(boolean red) throws Exception {
        Pretend p = Pretend.autoShort(red);
        Log log = run(p);
        safe(p, log);
        check(p.thrown == 4, "short AUTO fired " + p.thrown);
        check(p.garden.size() == 8 && !log.at.containsKey("TO_GARDEN") && !log.at.containsKey("SWEEP"), "short AUTO visited the GARDEN: " + log.at);
        parked(p);
        off(p);
    }

    public void shortRedFiresAndParks() throws Exception { shortOne(true); }

    public void shortBlueFiresAndParks() throws Exception { shortOne(false); }

    private static void noGarden(Pretend p, Log log, String why) {
        safe(p, log);
        check(!log.at.containsKey("TO_GARDEN") && !log.at.containsKey("FIRE2") && p.garden.size() == 8, why + ": still went to the GARDEN, " + log.at);
        parked(p);
        off(p);
    }

    public void aTipInTheFirstVolleySkipsTheGardenOnBothSides() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = Pretend.auto(red);
            final boolean[] done = {false};
            Log log = run(p, 30.5, (q, step, l) -> {
                if (!done[0] && q.thrown == 2) { done[0] = true; q.tip(q.red); }
            });
            check(p.thrown == 2 || p.thrown == 3, "should stop firing when the HIVE moves, fired " + p.thrown);
            noGarden(p, log, "tip in FIRE1");
        }
    }

    public void noCameraFiresOnceAndParks() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = Pretend.auto(red);
            p.cameraOk = false;
            Log log = run(p);
            check(p.thrown == 4, "no camera: fired " + p.thrown);
            noGarden(p, log, "no camera");
        }
    }

    public void aCameraThatGoesQuietBeforeSettleSkipsTheGarden() throws Exception {
        Pretend p = Pretend.auto(true);
        Log log = run(p, 30.5, (q, step, l) -> { if (step.equals("FIRE1")) q.quiet = true; });
        noGarden(p, log, "camera quiet for over 0.5 s at the check");
    }

    public void aCameraThatJumpsDuringAutoStillKeepsClearOfTheField() throws Exception {
        Pretend p = Pretend.auto(true);
        final int[] n = {0};
        Log log = run(p, 30.5, (q, step, l) -> { if (++n[0] % 25 == 0) q.jumpX = n[0] % 50 == 0 ? 15 : -15; });
        safe(p, log);
        check(p.thrown >= 4, "fired " + p.thrown);
        parked(p);
        off(p);
    }

    public void cellDownAtTheSecondAimMeansNoSecondVolley() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = Pretend.auto(red);
            final boolean[] done = {false};
            Log log = run(p, 30.5, (q, step, l) -> {
                if (!done[0] && step.equals("SWEEP")) { done[0] = true; q.tip(q.red); }
            });
            safe(p, log);
            check(done[0], "never reached the SWEEP: " + log.at);
            check(p.thrown == 4, "CELL down at AIM2 but fired " + p.thrown + " in all; steps " + log.at);
            parked(p);
            off(p);
        }
    }

    /** A failure: AUTO must still end with everything off, and have started to PARK by 22 s. */
    private static Log endsOff(Pretend p, String what) {
        Log log = run(p);
        check(log.at.containsKey("PARK1") && log.at.get("PARK1") <= 22.1, what + ": PARK1 should start by 22 s, steps " + log.at);
        off(p);
        check(p.openWhileSlow.isEmpty(), what + ": " + p.openWhileSlow);
        return log;
    }

    public void oneBlockedWheelStillEndsAllOff() throws Exception {
        Pretend p = Pretend.auto(true);
        p.s.motor("driveFL").load = 1;
        run(p);
        off(p);
    }

    public void pushingOnSomethingEndsAutoWithEverythingOff() throws Exception {
        for (String at : new String[] {"BACK", "TO_GARDEN", "TO_LAUNCH", "PARK1", "PARK2"})
            for (double load : new double[] {1, 0.85}) {     // held, and creeping at 15 percent
                Pretend p = Pretend.auto(true);
                p.play();
                if (!at.equals("BACK")) check(p.until(25, () -> p.say("step").equals(at)), "never reached " + at);
                for (String n : Pretend.DRIVE) p.s.motor(n).load = load;
                p.run(1.6);
                p.allStill("pushing in " + at + " at load " + load + " for 1.6 s, step " + p.say("step"));
                for (int i = 0; i < 100; i++) {
                    p.run(0.1);
                    p.allStill("after giving up in " + at);
                }
            }
    }

    public void aDriveThatIsOnlySomewhatSlowDoesNotEndAuto() throws Exception {
        Pretend p = Pretend.auto(true);
        for (String n : Pretend.DRIVE) p.s.motor(n).load = 0.4;
        Log log = run(p);
        check(log.at.containsKey("PARK1") && log.at.containsKey("PARK2"), "60 percent speed is not pushing: " + log.at);
        off(p);
    }

    public void parkFirstLegCutShortNeverStartsTheSecond() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = Pretend.autoShort(red);
            Log log = run(p, 30.5, (q, step, l) -> {
                if (step.equals("PARK1")) for (String n : Pretend.DRIVE) q.s.motor(n).load = 1;
            });
            safe(p, log);
            check(log.at.containsKey("PARK1") && !log.at.containsKey("PARK2"), "stuck in PARK1: PARK2 must not start, " + log.at);
            off(p);
        }
    }

    /** The clock is pushed to just short of 30 s while the robot is busy. */
    public void whenTimeRunsOutEverythingStopsWhateverTheStep() throws Exception {
        for (String busy : new String[] {"FIRE1", "SWEEP", "TO_LAUNCH", "PARK2"}) {
            Pretend p = Pretend.auto(true);
            p.play();
            check(p.until(25, () -> p.say("step").equals(busy)), "never reached " + busy);
            p.run(0.3);
            check(p.s.motors.values().stream().anyMatch(m -> m.asked() != 0), "nothing was running in " + busy);
            p.s.time = 29.1;
            p.run(0.1);
            off(p);
            p.run(2);
            off(p);
        }
    }

    public void deadDriveEncoderStillEndsAllOff() throws Exception {
        Pretend p = Pretend.auto(true);
        p.s.motor("driveRR").encoderUnplugged = true;
        // A dead encoder looks like a wheel that won't turn, so the pushing rule ends AUTO. That is safe: it no longer knows where it is.
        p.run(6);
        check(p.say("step").equals("DONE"), "driveRR encoder dead: AUTO should have ended, step " + p.say("step"));
        p.allStill("driveRR encoder dead");
        p.run(24);
        p.allStill("driveRR encoder dead, 30 s");
    }

    public void flywheelNeverReadyLetsTheFireStepTimeOut() throws Exception {
        Pretend p = Pretend.auto(true);
        p.s.motor("flywheelLeft").encoderUnplugged = p.s.motor("flywheelRight").encoderUnplugged = true;
        Log log = endsOff(p, "both flywheel encoders dead");
        check(p.openRpm.isEmpty(), "gate opened with no encoder");
        check(log.at.containsKey("SETTLE") && log.at.get("SETTLE") - log.at.get("FIRE1") <= 7.2, "FIRE1 should give up after 7 s: " + log.at);
        parked(p);
    }

    public void jammedBallsStayCountedAndTheGardenIsSkipped() throws Exception {
        Pretend p = Pretend.auto(true);
        p.jammed = true;
        Log log = run(p);
        check(log.at.containsKey("SETTLE") && log.at.get("SETTLE") - log.at.get("FIRE1") < 4.5, "two misses in a row should end FIRE1: " + log.at);
        check(!log.at.containsKey("TO_GARDEN"), "4 still aboard: no GARDEN, " + log.at);
        check(p.count() == 4 && p.balls.size() == 4, "count " + p.say("balls") + ", aboard " + p.balls.size());
        parked(p);
        off(p);
    }

    public void ballsLeftAfterTheFirstVolleyStayCountedAndThereIsNeverAFifth() throws Exception {
        for (int fired = 1; fired <= 3; fired++) {
            Pretend p = Pretend.auto(true);
            final int n = fired;
            final int[] most = {4};
            Log log = run(p, 29.3, (q, step, l) -> {
                if (step.equals("FIRE1") && q.thrown == n) q.jammed = true;
                if (step.equals("SETTLE") || step.equals("TO_GARDEN")) q.jammed = false;
                if (step.equals("TO_GARDEN")) check(q.count() == 4 - n, "count on the way to the GARDEN " + q.say("balls") + ", aboard " + (4 - n));
                most[0] = Math.max(most[0], q.balls.size());
            });
            check(log.at.containsKey("SWEEP"), "never swept with " + (4 - n) + " aboard: " + log.at);
            check(most[0] <= 4, "had " + most[0] + " balls aboard");
            check(p.count() == p.balls.size(), "end: screen " + p.say("balls") + ", aboard " + p.balls.size());
        }
    }

    public void aTipIsRememberedEvenIfTheCellComesBack() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = Pretend.auto(red);
            final double[] at = {-1};
            final boolean[] back = {false};
            Log log = run(p, 30.5, (q, step, l) -> {
                if (at[0] < 0 && q.thrown == 2) { at[0] = q.s.time; q.tip(q.red); }
                if (!back[0] && at[0] >= 0 && q.s.time > at[0] + 0.3) { back[0] = true; q.tip(q.red); }
            });
            noGarden(p, log, "tipped and came back");
        }
    }

    public void noTargetDoesNotStopTheFirstVolleyButNotUpDoes() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = Pretend.auto(red);
            p.blank = true;
            Log log = run(p);
            check(p.thrown == 4, "camera sees no tags: FIRE1 should still fire, fired " + p.thrown);
            noGarden(p, log, "no tags");
            p = Pretend.auto(red);
            p.tip(red);
            p.run(0);
            log = run(p);
            check(p.thrown == 0, "own CELL down at the start: fired " + p.thrown);
            check(p.count() == 4, "count " + p.say("balls"));
            noGarden(p, log, "CELL down");
        }
    }

    public void stopInTheMiddleHandsTheHeadingToTeleOp() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = Pretend.auto(red);
            run(p, 6, null);
            p.s.stop();
            double want = red ? 0 : 180;
            check(Math.abs(Math.cos(Math.toRadians(Drive.carriedHeadingDeg - want)) - 1) < 0.01,
                    "carried heading " + Drive.carriedHeadingDeg + ", should be " + want);
            check(p.closed >= 1, "camera not closed");
            Pretend.carry = Drive.carriedHeadingDeg;
            Pretend t = Pretend.teleop(red);         // the robot as AUTO left it
            t.play().run(0.2);
            near(Math.cos(Math.toRadians(Double.parseDouble(t.say("heading")) - want)), 1, 0.01, "TeleOp heading after AUTO");
        }
    }
}
