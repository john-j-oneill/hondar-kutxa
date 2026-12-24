import static ftcsim.Sim.*;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import java.util.*;
import org.firstinspires.ftc.teamcode.AutoBlue;
import org.firstinspires.ftc.teamcode.AutoBlueShoot;
import org.firstinspires.ftc.teamcode.AutoRedShoot;
import org.firstinspires.ftc.teamcode.AutoRed;

/** plan.md section 5. Steps: 1 drive 19, 2 shoot, 3 turn to 47, 4 drive 37, 5 turn 0, 6 drive 52, 7 turn 69, 8 drive 11,
 *  and the ninth, stop, which the screen shows as DONE. */
public class AutoTest {
    static class Trace {
        RobotSim r;
        final Map<Integer, double[]> at = new HashMap<>();   // step number -> {x, y, yaw, time} when that step began
        final List<double[]> motors = new ArrayList<>();
        int step = 0;
        double minHive = 1e9, maxX = -1e9, minX = 1e9, maxWall = 0;

        Trace(OpMode o) throws Exception {
            r = new RobotSim(o).limitServo();
            if (o.getClass().getSimpleName().startsWith("AutoBlue")) { r.x = 12.75; r.y = 70.2; r.startHeading = 270; }
            else { r.x = -12.75; r.y = -70.2; r.startHeading = 90; }
            r.load(67.3, 74.9, 67.3, 74.9);
        }

        void run(double seconds) {
            for (int n = (int) Math.round(seconds / 0.02); n > 0; n--) {
                r.loop(0.02);
                motors.add(new double[] {r.left.asked(), r.right.asked(), r.intake.asked(), r.fly.asked()});
                String w = r.word("auto");
                if (w.matches("\\d+/9") || w.equals("DONE")) {
                    int now = w.equals("DONE") ? 9 : Integer.parseInt(w.split("/")[0]);
                    if (now != step) { step = now; at.put(now, new double[] {r.x, r.y, r.trueYaw, r.s.time}); }
                }
                footprint();
            }
        }

        /** Corners and edges of the robot: 15.5 ahead of the rear axle, 1.8 behind, 7.7 left, 8.0 right (measured from CAD). */
        private void footprint() {
            double h = Math.toRadians(r.startHeading + r.trueYaw), c = Math.cos(h), sn = Math.sin(h);
            for (int i = 0; i <= 10; i++)
                for (int j = 0; j <= 10; j++) {
                    double f = -1.8 + 17.3 * i / 10, side = -8.0 + 15.7 * j / 10;     // + is left
                    double px = r.x + f * c - side * sn, py = r.y + f * sn + side * c;
                    double dx = Math.max(Math.abs(px) - 24.7, 0), dy = Math.max(Math.abs(py) - 19.5, 0);
                    minHive = Math.min(minHive, Math.hypot(dx, dy));
                    maxX = Math.max(maxX, px);
                    minX = Math.min(minX, px);
                    maxWall = Math.max(maxWall, Math.max(Math.abs(px), Math.abs(py)));
                }
        }

        double[] began(int n) {
            check(at.containsKey(n), "AUTO never reached step " + n + " (steps seen " + new TreeSet<>(at.keySet()) + "). " + r.state());
            return at.get(n);
        }
    }

    private static Trace played(OpMode o) throws Exception {
        Trace t = new Trace(o);
        t.r.play();
        return t;
    }

    private static void route(Trace t, int side) {
        double[][] want = {{2, -12.75, -51, 0}, {4, -12.75, -51, 47}, {5, -40, -26, 47}, {6, -40, -26, 0},
                {7, -40, 26, 0}, {8, -40, 26, 69}, {9, -50, 30, 69}};
        double[] dist = {19, 0, 0, 37, 0, 52, 0, 11};
        for (double[] w : want) {
            int n = (int) w[0] == 2 ? 2 : (int) w[0];
            double[] p = t.began(n);
            String when = "when step " + (n - 1) + " ended";
            near(p[2], w[3], 4, "heading " + when);
            // errors add up along a dead-reckoned route, so position is looser than one step's +/-2 in
            near(p[0], side * w[1], 4, "x " + when);
            near(p[1], side * w[2], 4, "y " + when);
        }
        for (int n : new int[] {1, 4, 6, 8}) {
            double[] from = t.began(n), to = t.began(n + 1);
            near(Math.hypot(to[0] - from[0], to[1] - from[1]), dist[n - 1], 2, "inches driven in step " + n);
        }
    }

    private static void fullRun(OpMode o, int side) throws Exception {
        Trace t = played(o);
        t.run(0.1);
        near(t.r.fly.asked(), 2200 * 28 / 60.0, 3, "flywheel should start at PLAY. " + t.r.state());
        check(t.r.word("alliance").equals(side == 1 ? "RED" : "BLUE"), "alliance line: " + t.r.s.screen);
        t.run(29);
        RobotSim r = t.r;
        check(r.word("auto").equals("DONE"), "AUTO should show DONE before 30 s. " + r.state());
        r.checkAllOff("end of AUTO (G403)");
        route(t, side);
        check(r.opens == 5 && r.steps == 5, "AUTO should run 5 feed steps, ran " + r.opens + " (" + r.steps + " moved the belt)");
        check(r.openedNotReady == 0, "the gate opened with the flywheel out of speed " + r.openedNotReady + " times");
        check(r.thrown == 4, "all 4 pre-loaded balls should reach the wheel, got " + r.thrown + ", step counts " + r.stepCounts);
        check(r.thrownSlow == 0, "balls reached a slow flywheel " + r.thrownSlow + " times");
        check(r.pinched == 0, "the gate closed on a ball " + r.pinched + " times, mm past the finger " + r.pinchedAt);
        check(r.openTimes.get(0) > t.began(2)[3], "shooting should happen after the first drive");
        check(t.minHive > 4, "came within " + t.minHive + " in of the HIVE frame (planned 7.1)");
        check(side == 1 ? t.maxX < 0 : t.minX > 0, "crossed the field's middle line (G402)");
        check(t.maxWall < 72.3, "hit a wall: reached " + t.maxWall);
    }

    public void redShootsAllFourAndReachesTheLoadingZone() throws Exception { fullRun(new AutoRed(), 1); }

    public void blueIsRedTurned180Degrees() throws Exception { fullRun(new AutoBlue(), -1); }

    private static void shootsFour(double size, double mmPerStep) throws Exception {
        Trace t = played(new AutoRed());
        t.r.load(size, size, size, size);
        t.r.mmPerCount = mmPerStep / 530;
        t.run(29.5);
        check(t.r.thrown == 4 && t.r.pinched == 0, "AUTO with " + size + " mm balls at " + mmPerStep + " mm per step: thrown " + t.r.thrown
                + ", gate closed on a ball " + t.r.pinched + " times " + t.r.pinchedAt);
    }

    public void autoShootsFourSmallBallsAtTheShortestStep() throws Exception { shootsFour(67.3, 55); }

    public void autoShootsFourLargeBallsAtTheLongestStep() throws Exception { shootsFour(74.9, 67); }

    public void redAndBlueCommandTheMotorsIdentically() throws Exception {
        Trace red = played(new AutoRed()), blue = played(new AutoBlue());
        red.run(29.5);
        blue.run(29.5);
        for (int i = 0; i < red.motors.size(); i++)
            for (int m = 0; m < 4; m++)
                near(blue.motors.get(i)[m], red.motors.get(i)[m], 1e-6, "motor " + m + " at loop " + i + ", blue against red");
    }

    public void stepsAreShownWithNumberAndName() throws Exception {
        Trace t = played(new AutoRed());
        List<String> seen = new ArrayList<>();
        for (int i = 0; i < 1450; i++) {
            t.run(0.02);
            String v = t.r.line("auto");
            if (!v.isEmpty() && (seen.isEmpty() || !seen.get(seen.size() - 1).equals(v))) seen.add(v);
        }
        String all = String.join(", ", seen);
        check(!all.contains("9/9"), "DONE replaces 9/9: " + all);
        check(all.startsWith("1/9 DRIVE, 2/9 SHOOT, 3/9 TURN, 4/9 DRIVE, 5/9 TURN, 6/9 DRIVE, 7/9 TURN, 8/9 DRIVE") && all.endsWith("DONE"),
                "auto line should step through the table: " + all);
    }

    private static void aborted(Trace t, String word, String when) {
        RobotSim r = t.r;
        check(r.line("auto").startsWith("ABORTED " + word), when + ": should show ABORTED " + word + ". " + r.state());
        r.checkAllOff(when);
        double x = r.x, y = r.y;
        r.during(10, () -> r.still(r.left, r.right, r.intake, r.fly) && r.gateClosed(), when + ": nothing may start again");
        near(Math.hypot(r.x - x, r.y - y), 0, 0.5, when + ": the robot kept moving");
    }

    private static void firstDriveFails(java.util.function.Consumer<RobotSim> fault, double within, String word, String when) throws Exception {
        Trace t = played(new AutoRed());
        fault.accept(t.r);
        t.run(within);
        aborted(t, word, when);
        check(t.r.opens == 0, when + ": no shooting after an abort");
    }

    public void stalledLeftDriveAborts() throws Exception { firstDriveFails(r -> r.left.load = 1, 2, "STUCK", "left motor stalled"); }

    public void stalledRightDriveAborts() throws Exception { firstDriveFails(r -> r.right.load = 1, 2, "STUCK", "right motor stalled"); }

    public void unpluggedLeftEncoderAborts() throws Exception { firstDriveFails(r -> r.left.encoderUnplugged = true, 2, "STUCK", "left encoder unplugged"); }

    public void unpluggedRightEncoderAborts() throws Exception { firstDriveFails(r -> r.right.encoderUnplugged = true, 2, "STUCK", "right encoder unplugged"); }

    public void driveTooSlowRunsOutOfTimeAndAborts() throws Exception {
        firstDriveFails(r -> r.left.load = r.right.load = 0.85, 4, "TIMEOUT", "drive dragging");
    }

    public void stallInALaterDriveAborts() throws Exception {
        Trace t = played(new AutoRed());
        while (t.step != 6 && t.r.s.time < 28) t.run(0.02);
        t.began(6);
        t.run(0.5);
        t.r.right.load = 1;
        t.run(1.6);
        aborted(t, "STUCK", "stall in step 6");
    }

    public void frozenImuTimesOutTheTurnAndAborts() throws Exception {
        Trace t = played(new AutoRed());
        t.r.imuFrozen = true;
        while (t.step != 3 && t.r.s.time < 28) t.run(0.02);
        t.began(3);
        t.run(3.3);
        aborted(t, "TIMEOUT", "IMU frozen in the first turn");
    }

    public void jumpingImuStillEndsWithEverythingOff() throws Exception {
        Trace t = played(new AutoRed());
        Random random = new Random(1);
        t.r.s.physics.add(() -> { if (random.nextInt(25) == 0) t.r.s.yawDegrees += random.nextInt(180) - 90; });
        t.run(29.3);
        check(t.r.travelled > 10, "test setup: it should have driven. " + t.r.state());
        t.r.checkAllOff("29.3 s with a jumping IMU");
    }

    private static void shootFailsButDrives(Trace t, int side) {
        t.run(29);
        check(t.r.word("auto").equals("DONE"), "a failed shot should not stop the route: " + t.r.state());
        t.r.checkAllOff("end of AUTO");
        route(t, side);
    }

    public void deadFlywheelDrivesTheRouteWithoutOpeningTheGate() throws Exception {
        Trace t = played(new AutoRed());
        t.r.fly.dead = true;
        shootFailsButDrives(t, 1);
        check(t.r.opens == 0, "the gate must not open with a dead flywheel");
    }

    public void unpluggedFlywheelEncoderDrivesTheRoute() throws Exception {
        Trace t = played(new AutoBlue());
        t.r.fly.encoderUnplugged = true;
        shootFailsButDrives(t, -1);
        check(t.r.opens == 0, "the gate must not open with no flywheel encoder");
    }

    public void stuckIntakeDrivesTheRoute() throws Exception {
        Trace t = played(new AutoRed());
        t.r.intake.load = 1;
        shootFailsButDrives(t, 1);
    }

    public void slowFlywheelRecoveryCutsShootingAt12sAndGoesOn() throws Exception {
        Trace t = played(new AutoRed());
        t.r.fly.lag = 1.1;
        t.run(29);
        double took = t.began(3)[3] - t.began(2)[3];
        check(took <= 12.6, "the shoot step's limit is 12 s, it took " + took);
        check(t.r.openedNotReady == 0, "gate opened with the flywheel slow");
        check(t.r.opens < 5 && took > 11.5, "test setup: the limit should be what ends shooting here; " + t.r.opens + " steps in " + took + " s");
        check(t.r.word("auto").equals("DONE"), "should still finish the route. " + t.r.state());
        t.r.checkAllOff("end");
    }

    /** Driving, with at least half a second left before the step's own limit (step 6: 7 s, step 8: 3 s). */
    private static boolean inLastDrive(Trace t) {
        boolean six = t.at.containsKey(6) && !t.at.containsKey(7) && t.at.get(6)[3] > 22.5;
        boolean eight = t.at.containsKey(8) && t.at.get(8)[3] > 26.5;
        return (six || eight) && !t.r.still(t.r.left, t.r.right);
    }

    public void everythingIsOffAt29sEvenIfStillDriving() throws Exception {
        // Slow shooting, and drives slowed until one is still going at 28.96 s without passing its own limit.
        Trace t = null;
        for (double load = 0.45; load < 0.70; load += 0.01) {
            t = played(new AutoRed());
            t.r.fly.lag = 0.9;
            t.r.left.load = t.r.right.load = load;
            t.run(28.96);
            if (inLastDrive(t)) break;
        }
        check(inLastDrive(t), "test setup: no load keeps the robot driving at 28.96 s. " + t.r.state());
        t.run(0.14);
        // DONE would mean the robot got there by itself, and its step's own limit is still far off
        check(t.r.s.screen.get("auto").startsWith("ABORTED"), "the 29 s cut-off should have ended AUTO. " + t.r.state());
        t.r.checkAllOff("29 s into AUTO");
        RobotSim r = t.r;
        r.during(3, () -> r.still(r.left, r.right, r.intake, r.fly), "after 29 s nothing may start");
    }

    public void stopWhileAutoFeedsClosesTheGate() throws Exception {
        Trace t = played(new AutoRed());
        t.r.until(() -> t.r.gateOpen() && t.r.intake.asked() < 0, 10, "AUTO to feed");
        t.r.s.op.stop();
        t.r.checkAllOff("Stop during an AUTO feed");
    }

    public void stopWhileAutoDrivesSwitchesOff() throws Exception {
        Trace t = played(new AutoBlue());
        t.run(0.6);
        check(!t.r.still(t.r.left, t.r.right), "should be driving at 0.6 s. " + t.r.state());
        t.r.s.op.stop();
        t.r.checkAllOff("Stop during an AUTO drive");
    }

    // ---- the four programs: the choice is which one is picked on the Driver Station

    private static void shootOnly(OpMode o, int side) throws Exception {
        Trace t = played(o);
        t.run(29.5);
        RobotSim r = t.r;
        check(r.line("plan").contains("SHOOT ONLY"), "plan should say SHOOT ONLY: " + r.s.screen);
        check(r.word("alliance").equals(side == 1 ? "RED" : "BLUE"), "alliance line: " + r.s.screen);
        check(r.word("auto").equals("DONE"), "shoot only ends DONE. " + r.state());
        check(!t.at.containsKey(3) && !t.at.containsKey(4), "shoot only must not go on after step 2, saw steps " + t.at.keySet());
        near(r.travelled, 19, 2, "shoot only drives just the 19 in (LEAVE)");
        near(r.x, side * -12.75, 2, "x at the end");
        near(r.y, side * -51, 3, "y at the end");
        check(r.opens == 5 && r.thrown == 4 && r.pinched == 0 && r.openedNotReady == 0, "shooting: " + r.opens + " steps, "
                + r.thrown + " thrown, gate on a ball " + r.pinched + ", opened not ready " + r.openedNotReady);
        check(t.minHive > 4 && (side == 1 ? t.maxX < 0 : t.minX > 0), "HIVE clearance " + t.minHive + ", or crossed the middle line");
        r.checkAllOff("end of shoot only");
    }

    public void redShootOnlyStaysAfterShooting() throws Exception { shootOnly(new AutoRedShoot(), 1); }

    public void blueShootOnlyStaysAfterShooting() throws Exception { shootOnly(new AutoBlueShoot(), -1); }

    public void theParkProgramsSayShootAndPark() throws Exception {
        for (OpMode o : new OpMode[] {new AutoRed(), new AutoBlue()}) {
            Trace t = played(o);
            t.run(0.2);
            check(t.r.line("plan").contains("SHOOT + PARK"), o.getClass().getSimpleName() + " plan line: " + t.r.s.screen);
        }
    }

    /** Presses every dpad direction during INIT, then plays. */
    private static Trace afterDpadInInit(OpMode o) throws Exception {
        Trace t = new Trace(o);
        for (RobotSim.Button b : new RobotSim.Button[] {t.r.down(), t.r.up(), t.r.dLeft(), t.r.dRight(), t.r.down()}) {
            b.set(true);
            t.r.s.initLoop(0.1);
            b.set(false);
            t.r.s.initLoop(0.1);
        }
        t.r.play();
        t.run(29.5);
        check(t.r.word("auto").equals("DONE"), "should finish. " + t.r.state());
        return t;
    }

    private static void parksAnyway(OpMode o, int side) throws Exception {
        Trace t = afterDpadInInit(o);
        check(t.r.line("plan").contains("SHOOT + PARK"), "dpad in INIT must change nothing: " + t.r.s.screen);
        route(t, side);
    }

    private static void staysAnyway(OpMode o) throws Exception {
        Trace t = afterDpadInInit(o);
        check(t.r.line("plan").contains("SHOOT ONLY"), "dpad in INIT must change nothing: " + t.r.s.screen);
        near(t.r.travelled, 19, 2, "shoot only after dpad presses in INIT");
    }

    public void dpadInInitChangesNothingRed() throws Exception { parksAnyway(new AutoRed(), 1); }

    public void dpadInInitChangesNothingBlue() throws Exception { parksAnyway(new AutoBlue(), -1); }

    public void dpadInInitChangesNothingRedShootOnly() throws Exception { staysAnyway(new AutoRedShoot()); }

    public void dpadInInitChangesNothingBlueShootOnly() throws Exception { staysAnyway(new AutoBlueShoot()); }
}
