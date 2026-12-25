import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.Map;

public class AutoTest {
    private static final String[] WHEELS = {"frontLeft", "frontRight", "rearLeft", "rearRight"};

    private static Rig played(int n) throws Exception {
        return Robots.autoRig(n).start();
    }

    private static Rig ran(int n) throws Exception {
        Rig r = played(n);
        Robots.finish(r);
        return r;
    }

    private static List<String> expected(int n) {
        List<String> e = new ArrayList<>(Arrays.asList("LEAVE", "RAISE", "IN", "DROP", "OUT"));
        for (int i = 0; i < n; i++) e.addAll(Arrays.asList("FETCH", "GRAB", "CLOSE", "BACK", "RAISE", "IN", "DROP", "OUT"));
        e.addAll(Arrays.asList("LOWER_END", "CROSS", "APPROACH", "TOUCH", "DONE"));
        return e;
    }

    private static void scoresAll(int n) throws Exception {
        Rig r = ran(n);
        r.check(r.steps.equals(expected(n)), "steps were " + r.steps + ", should be " + expected(n));
        r.check(r.s.time < 29.5, "not finished before 29.5 s");
        r.check(r.pickups == n, "picked up " + r.pickups + " SAMPLEs, should be " + n);
        r.check(r.basket == n + 1 && r.drops.isEmpty(), r.basket + " in the basket, should be " + (n + 1) + "; " + r.drops);
        for (String s : r.opens) r.check(s.equals("DROP") || s.equals("FETCH"), "claw opened during " + s);
        r.check(r.warn().isEmpty(), "warned");
    }

    public void auto10ScoresThePreloadAndReachesTheRung() throws Exception {
        scoresAll(0);
    }

    public void auto11ScoresTwo() throws Exception {
        scoresAll(1);
    }

    public void auto12ScoresThree() throws Exception {
        scoresAll(2);
    }

    /** The floor may give more slip than STRAFE_SCALE says: here 0.85 where the program counts on 0.9. */
    public void auto12StillPicksUpBothWhenStrafeSlipIsALittleOffTheConstant() throws Exception {
        Rig r = Robots.autoRig(2);
        r.strafe = 0.85;
        r.start();
        Robots.finish(r);
        StringBuilder miss = new StringBuilder();
        for (double mm : r.grabMissMm) miss.append(Math.round(mm)).append(" mm ");
        System.out.println("      with 0.85 slip the claw closed this far from the SAMPLE: " + miss + "(grab allows " + Rig.GRAB_MM + ")");
        r.check(r.pickups == 2, "picked up " + r.pickups + " of 2; claw closed " + miss + "from the SAMPLE, grab allows " + Rig.GRAB_MM
                + " mm; steps " + r.steps);
    }

    private static void point(Rig r, String key, double x, double y, double heading) {
        double[] p = r.endOfStep.get(key);
        r.check(p != null, "step " + key + " never ended");
        r.check(Math.hypot(p[0] - x, p[1] - y) <= 3, String.format("%s ended at (%.1f, %.1f), should be (%.1f, %.1f)", key, p[0], p[1], x, y));
        if (!Double.isNaN(heading))
            r.check(Math.abs(Math.IEEEremainder(p[2] - heading, 360)) <= 8, key + " ended heading " + p[2] + ", should be " + heading);
    }

    public void auto12DrivesToEveryPointOfThePlan() throws Exception {
        Rig r = ran(2);
        point(r, "LEAVE#1", -56, 42, 90);
        for (int i = 1; i <= 3; i++) {
            point(r, "RAISE#" + i, -52.8, 52.8, 135);
            point(r, "IN#" + i, -58.4, 58.4, 135);
            point(r, "OUT#" + i, -52.8, 52.8, 135);
        }
        for (int i = 1; i <= 2; i++) {
            double m = i == 1 ? 48 : 58;
            point(r, "FETCH#" + i, -40.4, m, 0);
            point(r, "GRAB#" + i, -32.4, m, 0);
            point(r, "BACK#" + i, -40.4, m, 0);
        }
        point(r, "LOWER_END#1", -45, 32, Double.NaN);
        point(r, "CROSS#1", -8, 32, 270);
        point(r, "TOUCH#1", -8, 24.75, 270);
    }

    public void blueAndRedRunTheSameMovesWhateverTheCompassSays() throws Exception {
        Rig blue = ran(2);
        for (double yaw : new double[] {180, -90}) {
            Rig red = Robots.autoRig(2);
            red.s.yawDegrees = yaw;
            red.start();
            Robots.finish(red);
            red.check(red.steps.equals(blue.steps) && red.basket == 3, "with yaw " + yaw + " at INIT: " + red.steps + " basket " + red.basket);
            for (Map.Entry<String, double[]> e : blue.endOfStep.entrySet())
                point(red, e.getKey(), e.getValue()[0], e.getValue()[1], e.getValue()[2]);
        }
    }

    public void endsRestingOnTheRungWithTheLiftUnpowered() throws Exception {
        for (int n = 0; n < 3; n++) {
            Rig r = ran(n);
            r.run(0.3);
            r.check(r.step().equals("DONE"), "should end DONE");
            r.check(Math.abs(r.arm) <= 3 && r.wristB() && r.clawClosed(), "should end with arm 0, wrist B, claw closed");
            r.check(Math.abs(r.lift - 277) <= 3, "lift should rest on the rung near 277, is " + r.lift);
            r.check(r.power("liftA") == 0 && r.power("liftB") == 0 && !r.s.motor("liftA").brake && !r.s.motor("liftB").brake,
                    "lift should be at power 0 and FLOAT");
            r.check(r.lowestRestPower >= -0.001, "the lift was driven down onto the rung with power " + r.lowestRestPower);
            r.check(Boolean.TRUE.equals(com.qualcomm.robotcore.eventloop.opmode.OpMode.blackboard.get("onRung")), "onRung should be TRUE");
            for (String w : WHEELS) r.check(r.s.motor(w).asked() == 0, w + " should be still at the end");
        }
    }

    public void liftHeldByFrictionGetsOneGentlePushThenIsLetGo() throws Exception {
        Rig r = Robots.autoRig(0);
        r.rungStop = r.gravity = false;
        r.start();
        double[] worst = {0};
        r.until(() -> {
            if (r.step().equals("TOUCH")) worst[0] = Math.min(worst[0], r.power("liftA"));
            return r.step().equals("DONE") || r.step().equals("STUCK");
        }, 31);
        r.run(0.3);
        r.check(worst[0] <= -0.14 && worst[0] >= -0.16, "the push should be 0.15 down, was " + worst[0]);
        r.check(r.lift <= 267 && r.lift >= 245, "push should end at 265, lift is " + r.lift);
        r.check(r.power("liftA") == 0 && !r.s.motor("liftA").brake, "lift should be let go after the push");
    }

    public void finishesWithBothTouchSensorsStuckEitherWay() throws Exception {
        for (int v : new int[] {1, -1}) {
            Rig r = Robots.autoRig(2);
            r.liftSensor = r.armSensor = v;
            r.start();
            Robots.finish(r);
            r.check(r.step().equals("DONE") && r.basket == 3, "AUTO does not use the sensors; with them stuck " + v + " it ended " + r.steps);
        }
    }

    public void shortOfTimeSkipsTheSecondMarkAndStillReachesTheRung() throws Exception {
        Rig r = played(2);
        r.until(() -> r.steps.stream().filter("DROP"::equals).count() == 2, 29);
        r.check(r.step().equals("DROP"), "never got to the second DROP: " + r.steps);
        r.s.time = 19.3;                     // as if everything so far had been slow
        Robots.finish(r);
        r.check(r.steps.equals(expected(1)), "with about 9.5 s left it should skip the second mark: " + r.steps);
        r.check(r.s.time < 29.5 && Math.abs(r.lift - 277) <= 3, "should still be on the rung in time");
    }

    private static void block(Rig r) {
        for (String w : WHEELS) r.s.motor(w).load = 1;
    }

    private static void staysPut(Rig r) {
        r.run(0.6);
        double l = r.lift, a = r.arm, c = r.servo("claw"), f = r.fwdMm;
        r.run(Math.max(0, Math.min(8, 29.3 - r.s.time)));     // at AUTO_END the lift is let go
        r.check(r.step().equals("STUCK"), "should stay STUCK");
        r.check(Math.abs(r.lift - l) < 8 && Math.abs(r.arm - a) < 3 && r.servo("claw") == c && Math.abs(r.fwdMm - f) < 3, "something moved after STUCK");
        for (String w : WHEELS) r.check(r.s.motor(w).asked() == 0, w + " is driven while STUCK");
    }

    public void blockedOnTheFirstLegStopsAsStuck() throws Exception {
        Rig r = Robots.autoRig(2);
        block(r);
        r.start();
        r.until(() -> r.step().equals("STUCK"), 4);
        r.run(0.02);
        r.check(r.steps.equals(Arrays.asList("LEAVE", "STUCK")), "steps " + r.steps);
        staysPut(r);
        r.check(r.clawClosed() && Math.abs(r.lift - 30.5) < 8, "claw opened or lift moved");
    }

    public void deadWheelsStopAsStuck() throws Exception {
        Rig r = Robots.autoRig(2);
        for (String w : WHEELS) r.s.motor(w).dead = true;
        r.start();
        r.until(() -> r.step().equals("STUCK"), 4);
        r.check(r.step().equals("STUCK"), "steps " + r.steps);
    }

    private static void blockedDuring(String step) throws Exception {
        Rig r = played(2);
        r.gravity = false;
        r.until(() -> r.step().equals(step), 29);
        r.check(r.step().equals(step), "never reached " + step);
        block(r);
        r.until(() -> r.step().equals("STUCK"), 6);
        r.check(r.step().equals("STUCK"), "blocked during " + step + ": " + r.steps);
        staysPut(r);
    }

    public void blockedWhileBackingAwayFromTheBasketStopsAsStuck() throws Exception {
        blockedDuring("OUT");
    }

    public void blockedWhileBringingASampleBackStopsAsStuck() throws Exception {
        blockedDuring("BACK");
    }

    public void blockedCrossingToTheRungStopsAsStuckAtItsFourSecondLimit() throws Exception {
        Rig r = played(2);
        r.gravity = false;
        r.until(() -> r.step().equals("CROSS"), 29);
        r.check(r.step().equals("CROSS"), "never reached CROSS: " + r.steps);
        double from = r.s.time;
        block(r);
        r.until(() -> r.step().equals("STUCK"), 6);
        r.check(r.step().equals("STUCK") && Math.abs(r.s.time - from - 4.0) <= 0.2,
                "a blocked CROSS should give up after 4.0 s, took " + (r.s.time - from));
        staysPut(r);
    }

    public void armThatWillNotRiseGoesToTheRungWithoutDroppingThePreload() throws Exception {
        Rig r = Robots.autoRig(2);
        r.s.motor("arm").load = 1;
        r.start();
        Robots.finish(r);
        r.check(r.steps.size() > 3 && r.steps.subList(0, 3).equals(Arrays.asList("LEAVE", "RAISE", "LOWER_END")), "steps " + r.steps);
        r.check(r.opens.isEmpty() && r.clawClosed(), "claw opened");
        r.check(r.power("arm") == 0, "stalled arm still powered");
    }

    public void liftThatWillNotRiseNeverDropsThePreloadAndGivesUpSafely() throws Exception {
        Rig r = Robots.autoRig(2);
        r.s.motor("liftA").load = r.s.motor("liftB").load = 1;
        r.start();
        Robots.finish(r);
        r.check(!r.steps.contains("IN") && r.steps.contains("LOWER_END") && r.opens.isEmpty(), "steps " + r.steps + " opens " + r.opens);
        r.run(1);
        r.check(r.power("liftA") == 0, "stalled lift still powered");
    }

    public void missingSamplesDoNotStopTheRun() throws Exception {
        Rig r = Robots.autoRig(2);
        r.samples.clear();
        r.start();
        Robots.finish(r);
        r.check(r.step().equals("DONE") && r.s.time < 29.5 && r.basket == 1, "steps " + r.steps);
    }

    public void deadDriveEncoderStillStopsInTime() throws Exception {
        Rig r = Robots.autoRig(2);
        r.s.motor("frontLeft").encoderUnplugged = true;
        r.field = r.rungStop = false;        // the path is no longer known
        r.gravity = false;
        r.watchAccel = false;
        r.start();
        r.run(31);
        r.everythingOff("after 31 s with a dead encoder");
    }

    private static void allOffFrom(Rig r) {
        r.run(0.3);
        double claw = r.servo("claw"), wrist = r.servo("wrist"), latch = r.servo("latch");
        for (int i = 0; i < 100; i++) {
            r.run(0.02);
            r.everythingOff("after AUTO's time ran out");
        }
        r.check(claw == r.servo("claw") && wrist == r.servo("wrist") && latch == r.servo("latch"), "a servo moved after AUTO's time ran out");
    }

    private static void timeRunsOutDuring(String step) throws Exception {
        Rig r = Robots.autoRig(2);
        r.gravity = false;
        r.start();
        r.until(() -> r.step().equals(step), 29);
        r.check(r.step().equals(step), "never reached " + step);
        r.run(0.2);
        r.s.time = 29.5;
        r.watchAccel = false;
        allOffFrom(r);
        boolean touching = step.equals("APPROACH") || step.equals("TOUCH");
        for (String m : new String[] {"liftA", "liftB"})
            r.check(r.s.motor(m).brake != touching, "after running out during " + step + ", " + m + " should " + (touching ? "FLOAT" : "BRAKE"));
        boolean onRung = Boolean.TRUE.equals(com.qualcomm.robotcore.eventloop.opmode.OpMode.blackboard.get("onRung"));
        r.check(onRung == (step.equals("APPROACH") || step.equals("TOUCH")), "onRung is " + onRung + " after running out during " + step);
    }

    public void timeRunningOutWhileRaisingCutsEverything() throws Exception {
        timeRunsOutDuring("RAISE");
    }

    public void timeRunningOutWhileFetchingCutsEverything() throws Exception {
        timeRunsOutDuring("FETCH");
    }

    public void timeRunningOutOnTheApproachCutsEverythingAndRemembersTheRung() throws Exception {
        timeRunsOutDuring("APPROACH");
    }

    public void slowRobotIsStillByThirtySeconds() throws Exception {
        Rig r = Robots.autoRig(2);
        r.gravity = false;
        for (String w : WHEELS) r.s.motor(w).top = 1100;
        r.start();
        r.run(29.6);
        allOffFrom(r);
    }

    // ---- into TeleOp ----
    private static void teleOpReadsTruly(Rig r, String when) {
        double liftTicks = r.s.motor("liftA").ticks, armTicks = r.s.motor("arm").ticks;
        r.next(new org.firstinspires.ftc.teamcode.TeleOpMode()).init();
        r.check(Math.abs(r.s.motor("liftA").ticks - liftTicks) < 40 && Math.abs(r.s.motor("arm").ticks - armTicks) < 40, when + ": TeleOp reset the encoders");
        r.play();
        r.run(0.04);
        r.check(Math.abs(Integer.parseInt(r.screen("arm")) - r.arm) <= 2, when + ": screen arm " + r.screen("arm") + " is not real");
        r.check(Math.abs(Integer.parseInt(r.screen("lift")) - r.lift) <= 9, when + ": screen lift " + r.screen("lift") + " is not real");
    }

    public void teleOpAfterAutoKeepsZerosAndLiftsOffTheRungByItself() throws Exception {
        Rig r = ran(0);
        r.run(1);
        r.check(r.step().equals("DONE"), "AUTO never got onto the rung, so this cannot be judged: " + r.steps);
        r.field = false;
        double was = r.lift;
        teleOpReadsTruly(r, "after AUTO");
        r.run(1.5);
        r.check(Math.abs(r.lift - (was + 40)) <= 8, "at PLAY the lift should rise 40 from " + was + ", is " + r.lift);
        r.check(Math.abs(Integer.parseInt(r.screen("lift")) - r.lift) <= 3, "screen lift is not real");
        r.check(!com.qualcomm.robotcore.eventloop.opmode.OpMode.blackboard.containsKey("onRung"), "onRung should be removed at PLAY");
        r.rungStop = false;                  // driven away from the barrier
        r.a();
        r.run(3);
        r.atPose(8, -41, true, "FLOOR in TeleOp after AUTO");
    }

    public void stopHalfWayThroughAutoThenTeleOpStillKnowsWhereItIs() throws Exception {
        for (double at : new double[] {0.1, 2.2, 6}) {
            Rig r = Robots.autoRig(2);
            r.gravity = false;
            r.start();
            r.run(at);
            r.stop();
            r.field = false;
            double was = r.lift;
            teleOpReadsTruly(r, "after Stop at " + at + " s");
            r.run(1);
            r.check(Math.abs(r.lift - was) < 12, "TeleOp moved the lift by itself after a stopped AUTO");
        }
    }
}
