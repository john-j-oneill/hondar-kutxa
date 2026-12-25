import com.qualcomm.robotcore.hardware.DcMotor;
import java.util.Arrays;
import org.firstinspires.ftc.teamcode.TeleOpMode;

/** One or more tests for each row of plan.md section 7, set up with the fault the review describes. */
public class ReviewTest {
    private static final String[] WHEELS = {"frontLeft", "frontRight", "rearLeft", "rearRight"};

    private static Rig at(String pose) throws Exception {
        Rig r = Robots.floor();
        ButtonTest.press(r, pose);
        r.run(3.5);
        return r;
    }

    private static void liftLoad(Rig r, double load) {
        r.s.motor("liftA").load = r.s.motor("liftB").load = load;
    }

    // ---- row 1: the CLIP's push ----
    private static void snapAgainst(double push) throws Exception {
        Rig r = at("CHAMBER");
        r.pipe = push;
        r.score();
        r.run(2);
        r.check(r.warn().isEmpty(), "row 1: the pipe pushed with " + push + " of stall while snapping and the robot gave up");
        r.check(Math.abs(r.lift - 506) <= 6 && r.clawClosed(), "row 1: the snap should finish at 506 with the claw closed");
        r.check(r.worstDeflection > 0.5 && r.worstDeflection < 5, "row 1: push " + push + " bent the arm "
                + r.worstDeflection + " deg, should be under 5");
        r.score();
        r.run(3);
        r.check(r.clawOpen(), "row 1: second press should open");
    }

    public void snappingAgainstThePipeAt30PercentOfStallWorks() throws Exception {
        snapAgainst(0.30);
    }

    public void snappingAgainstThePipeAt45PercentOfStallWorks() throws Exception {
        snapAgainst(0.45);
    }

    public void snappingAgainstThePipeAt65PercentOfStallWorks() throws Exception {
        snapAgainst(0.65);
    }

    // ---- row 2: the arm's weight ----
    public void aWeightedArmStillReachesFloorAfterWall() throws Exception {
        for (double weight : new double[] {1, 1.4}) {
            Rig r = Robots.floor();
            r.armWeight *= weight;
            r.b();
            r.run(3);
            r.a();
            r.run(3.5);
            r.atPose(8, -41, true, "row 2: B then A with the arm " + weight + " times its computed weight");
            r.check(r.warn().isEmpty(), "row 2: warned");
        }
    }

    public void aWeightedArmHoldsWithinADegreeOfFloorAndBasket() throws Exception {
        for (String p : new String[] {"FLOOR", "BASKET"}) {
            Rig r = at(p);
            r.run(1);
            double want = p.equals("FLOOR") ? -41 : 55;
            r.check(Math.abs(r.arm - want) <= 0.8, "row 2: under its weight the arm rests at " + r.arm + " in " + p + ", want " + want
                    + " (the gravity term should carry it)");
        }
    }

    private static Rig armCappedAt(double deg) throws Exception {
        Rig r = at("WALL");
        r.armMax = deg;                // sags or catches: cannot get higher than this
        r.a();
        r.run(5);
        return r;
    }

    public void floorInterlockLetsGoAtMinus44() throws Exception {
        Rig r = armCappedAt(-43.3);
        r.check(r.lift <= 14, "row 2: arm at -43.3 is above -44, so the lift should reach FLOOR; it waits at " + r.lift);
    }

    public void floorInterlockStillHoldsBelowMinus44() throws Exception {
        Rig r = armCappedAt(-45);
        r.check(r.lift >= 55, "row 2: arm at -45 should keep the lift up, it went to " + r.lift);
    }

    // ---- row 3: the lift sensor at INIT and in HANG ----
    private static Rig startedAt(double lift) throws Exception {
        Rig r = new Rig(new TeleOpMode());
        r.lift = lift;                 // where it settled; the program assumes 30.5
        r.watchEnds = false;
        r.start().run(0.2);
        return r;
    }

    private static void hangsFrom(double start) throws Exception {
        Rig r = startedAt(start);
        r.hangUp();
        r.run(3.5);
        r.hang();
        r.run(5);
        r.check(r.screen("pose").equals("HUNG") && r.latchIn() && r.lift <= 3, "row 3: lift really at " + start
                + " mm at INIT: HANG should end latched at 0");
        r.check(r.power("liftA") == 0, "row 3: lift still powered after latching");
    }

    public void liftDownOnItsSensorAtInitIsZeroedThere() throws Exception {
        Rig r = startedAt(0);
        r.check(Math.abs(Integer.parseInt(r.screen("lift"))) <= 2, "row 3: sensor pressed at INIT, screen lift should read 0, reads " + r.screen("lift"));
        r.hangUp();
        r.run(3.5);
        r.atPose(381, 90, true, "row 3: HANG UP after zeroing at INIT");
    }

    public void hangWorksWithTheLiftSettledAllTheWayDown() throws Exception {
        hangsFrom(0);
    }

    public void hangWorksWithTheLiftSettledTo8() throws Exception {
        hangsFrom(8);
    }

    public void hangWorksWithTheLiftSettledTo20() throws Exception {
        hangsFrom(20);
    }

    // ---- row 4: a hang that stopped half way ----
    private static Rig stoppedHang(String how) throws Exception {
        Rig r = at("HANG_UP");
        if (how.equals("timeout")) r.s.motor("liftA").top = r.s.motor("liftB").top = 200;
        r.hang();
        if (how.equals("back")) {
            r.run(0.1);
            r.cancel();
            r.run(0.5);
        } else if (how.equals("stall")) {
            r.run(0.1);
            liftLoad(r, 1);
            r.run(0.6);
            liftLoad(r, 0);
        } else {
            r.run(6.5);
            r.s.motor("liftA").top = r.s.motor("liftB").top = 2800;
        }
        r.run(0.3);
        r.check(r.lift > 20 && r.lift < 370 && r.latchOut(), "row 4: the climb should have stopped part way after " + how);
        return r;
    }

    private static void resumes(String how) throws Exception {
        Rig r = stoppedHang(how);
        r.s.pad1.left_stick_y = -1;
        r.run(0.3);
        for (int i = 0; i < 4; i++) r.check(Math.abs(r.wheelAsked(i)) < 1, "row 4: the sticks drive the robot half way up a hang (" + how + ")");
        r.hang();
        r.run(5);
        r.check(r.screen("pose").equals("HUNG") && r.latchIn() && r.lift <= 3, "row 4: Start after " + how + " should finish the hang");
    }

    private static void goesBackUp(String how) throws Exception {
        Rig r = stoppedHang(how);
        double from = r.lift, began = r.s.time;
        r.hangUp();
        r.s.pad1.left_stick_y = -1;
        boolean floating = true;
        for (int i = 0; i < 300 && r.lift < 374; i++) {
            r.run(0.02);
            if (r.lift < 360) for (int w = 0; w < 4; w++) floating &= Math.abs(r.wheelAsked(w)) < 1;
        }
        double took = r.s.time - began;
        r.check(r.lift >= 374, "row 4: left bumper after " + how + " should take the lift back to HANG UP");
        r.check(floating, "row 4: the drive should stay floating until HANG UP is reached");
        double speed = (r.lift - from) / took;
        r.check(speed < 400, "row 4: should go back up slowly, went " + Math.round(speed) + " mm/s (free is 635)");
        r.run(1.5);
        r.check(r.screen("pose").equals("HANG_UP") && r.screen("drive").equals("MANUAL") && r.fwdMm > 100 && r.latchOut(),
                "row 4: at HANG UP the drive should work again");
    }

    public void startResumesAHangStoppedByBack() throws Exception {
        resumes("back");
    }

    public void startResumesAHangStoppedByAStall() throws Exception {
        resumes("stall");
    }

    public void startResumesAHangThatTimedOut() throws Exception {
        resumes("timeout");
    }

    public void leftBumperGoesBackUpAfterBack() throws Exception {
        goesBackUp("back");
    }

    public void leftBumperGoesBackUpAfterAStall() throws Exception {
        goesBackUp("stall");
    }

    public void leftBumperGoesBackUpAfterATimeout() throws Exception {
        goesBackUp("timeout");
    }

    // ---- row 5: AUTO_END with the lift up ----
    public void autoEndDoesNotDropARaisedLift() throws Exception {
        Rig r = Robots.autoRig(2).start();
        r.until(() -> r.step().equals("DROP"), 29);
        for (String w : WHEELS) r.s.motor(w).load = 1;
        r.until(() -> r.step().equals("STUCK"), 6);
        r.check(r.step().equals("STUCK") && r.lift > 650, "row 5: should be STUCK with the lift up");
        r.s.time = 29.5;
        double was = r.lift;
        r.run(2);
        r.everythingOff("row 5: after AUTO_END");
        r.check(Math.abs(r.lift - was) < 10 && r.s.motor("liftA").brake && r.s.motor("liftB").brake, "row 5: the lift should be held "
                + "by BRAKE, it fell from " + was);
    }

    // ---- row 6: the corner drive blocked ----
    public void cornerBlockedWellShortKeepsThePreloadAndTheMapRight() throws Exception {
        Rig r = Robots.autoRig(2).start();
        r.until(() -> r.step().equals("IN"), 29);
        for (String w : WHEELS) r.s.motor(w).load = 1;
        r.until(() -> !r.step().equals("IN"), 4);
        for (String w : WHEELS) r.s.motor(w).load = 0;
        r.run(0.04);
        r.check(r.step().equals("LOWER_END"), "row 6: about 8 in short of the corner it should go to LOWER_END");
        Robots.finish(r);
        r.check(r.opens.isEmpty() && r.holding && r.clawClosed(), "row 6: the claw opened short of the basket: " + r.drops);
        double[] p = r.endOfStep.get("CROSS#1");
        r.check(r.step().equals("DONE") && p != null && Math.hypot(p[0] + 8, p[1] - 32) <= 3, "row 6: later points are off; CROSS ended "
                + (p == null ? "never" : Arrays.toString(p)) + ", want (-8, 32)");
    }

    public void cornerBlockedWithinThreeInchesStillScores() throws Exception {
        Rig r = Robots.autoRig(0).start();
        r.until(() -> r.step().equals("IN") && Math.hypot(r.x + 58.4, r.y - 58.4) < 2, 29);
        r.check(r.step().equals("IN"), "never got near the corner");
        for (String w : WHEELS) r.s.motor(w).load = 1;
        r.until(() -> !r.step().equals("IN"), 4);
        r.run(0.5);
        for (String w : WHEELS) r.s.motor(w).load = 0;
        Robots.finish(r);
        r.check(r.steps.contains("DROP") && r.basket == 1, "row 6: 2 in short is close enough to drop: " + r.steps + " " + r.drops);
    }

    // ---- row 7: SCORE only when arrived ----
    public void scoreBeforeTheBasketIsReachedIsIgnoredAndForgotten() throws Exception {
        Rig r = Robots.floor();
        r.y();
        r.run(0.3);
        r.score();
        r.run(4);
        r.check(r.clawClosed() && r.drops.isEmpty() && r.basket == 0, "row 7: SCORE on the way up opened the claw: " + r.drops);
        r.atPose(688, 55, true, "row 7: and should stay at BASKET");
        r.check(Math.abs(r.fwdMm) < 5, "row 7: backed off without a score");
    }

    public void scoreBeforeTheChamberIsReachedIsIgnored() throws Exception {
        Rig r = Robots.floor();
        r.x();
        r.run(0.3);
        r.score();
        r.run(4);
        r.check(Math.abs(r.lift - 595) <= 6 && r.clawClosed(), "row 7: early SCORE was acted on or stored, lift " + r.lift);
    }

    public void doubleTapAtTheChamberDoesNotOpenMidSnap() throws Exception {
        Rig r = at("CHAMBER");
        liftLoad(r, 0.6);        // a slow snap under the CLIP
        r.score();
        r.score();
        r.run(3);
        r.check(r.clawClosed() && Math.abs(r.lift - 506) <= 6, "row 7: a double tap opened the claw before the snap finished, lift " + r.lift);
    }

    private static void snapsAgainThenOpens(Rig r, String after) {
        r.score();
        r.run(2);
        r.check(r.clawClosed() && Math.abs(r.lift - 506) <= 6, "row 7: after " + after + " SCORE should snap again before it opens, lift " + r.lift);
        r.score();
        r.run(3);
        r.check(r.clawOpen(), "row 7: and the press after that should open");
    }

    public void afterAStalledSnapScoreSnapsAgain() throws Exception {
        Rig r = at("CHAMBER");
        r.score();
        liftLoad(r, 1);
        r.run(0.8);
        r.check(r.warn().equals("LIFT STALL"), "snap should have stalled");
        liftLoad(r, 0);
        snapsAgainThenOpens(r, "a stalled snap");
    }

    public void afterADPadMoveScoreSnapsAgain() throws Exception {
        Rig r = at("CHAMBER");
        r.score();
        r.run(2);
        r.up();
        r.run(1);
        snapsAgainThenOpens(r, "a D-pad move");
    }

    /** From one pose to another with a slow arm, SCORE pressed once the lift is there and the arm is not. */
    private static Rig scoreWithTheArmStillMoving(String from, String to, double lift, double arm) throws Exception {
        Rig r = at(from);
        r.s.motor("arm").top = from.equals("HANG_UP") ? 320 : 300;     // slow, but inside its time limit
        ButtonTest.press(r, to);
        r.check(r.until(() -> Math.abs(r.lift - lift) <= 4, 3), "row 7: the lift never reached " + lift);
        r.run(0.1);
        r.check(Math.abs(r.arm - arm) > 8 && r.warn().isEmpty(), "row 7: set-up: the arm should still be on its way to " + arm);
        double travelled = r.fwdMm;
        r.score();
        r.check(r.until(() -> Math.abs(r.arm - arm) <= 2, 3), "row 7: the arm never reached " + arm);
        r.run(1.5);
        r.check(r.clawClosed() && Math.abs(r.lift - lift) <= 6 && Math.abs(r.fwdMm - travelled) < 5 && r.warn().isEmpty(),
                "row 7: SCORE at " + to + " before the arm arrived should do nothing, then or later");
        return r;
    }

    public void scoreAtBasketWaitsForTheArm() throws Exception {
        Rig r = scoreWithTheArmStillMoving("FLOOR", "BASKET", 688, 55);
        r.score();
        r.check(r.until(r::clawOpen, 1), "row 7: a new press once the arm is there should open at BASKET");
    }

    public void scoreAtChamberWaitsForTheArm() throws Exception {
        Rig r = scoreWithTheArmStillMoving("BASKET", "CHAMBER", 595, -46.6);
        r.score();
        r.run(2);
        r.check(Math.abs(r.lift - 506) <= 10 && r.clawClosed(), "row 7: a new press once the arm is there should snap at CHAMBER");
    }

    public void scoreAtFloorWaitsForTheArm() throws Exception {
        Rig r = scoreWithTheArmStillMoving("HANG_UP", "FLOOR", 8, -41);   // arm has 131 deg to go
        r.score();
        r.run(1);
        r.check(r.clawOpen(), "row 7: a new press once the arm is there should open at FLOOR");
    }

    // ---- row 8: slower with the lift up ----
    public void withTheLiftUpTheSticksReachAThirdOfDriveMax() throws Exception {
        for (String p : new String[] {"CHAMBER", "BASKET", "HANG_UP", "WALL"}) {
            Rig r = at(p);
            for (float[] k : new float[][] {{1, 0}, {-1, 0}, {0, 1}}) {
                r.s.pad1.left_stick_y = -k[0];
                r.s.pad1.left_stick_x = k[1];
                r.run(1.5);
                double most = 0;
                for (int i = 0; i < 4; i++) most = Math.max(most, Math.abs(r.wheelAsked(i)));
                r.check(most > 700 && most < (k[1] == 0 ? 900 : 1000), "row 8: full stick at " + p + " asks " + most
                        + " counts/s, a third of DRIVE_MAX is 867");
            }
        }
        Rig r = Robots.floor();
        r.s.pad1.left_stick_y = -1;
        r.run(1.5);
        r.check(r.wheelAsked(0) > 2400, "row 8: with the lift low full stick should still be full speed, is " + r.wheelAsked(0));
    }

    // ---- row 9: no heading hold while squaring up ----
    public void noHeadingHoldAtWallChamberAndBasket() throws Exception {
        for (String p : new String[] {"WALL", "CHAMBER", "BASKET"}) {
            Rig r = at(p);
            r.s.yawDegrees += 10;           // a wall squares the robot up
            r.run(1.5);
            r.check(Math.abs(r.heading - 100) < 2, "row 9: at " + p + " the robot turned back to " + r.heading + " after being squared to 100");
            r.a();
            r.run(3.5);
            r.check(Math.abs(r.heading - 100) < 4, "row 9: leaving " + p + " it swung back to an old heading: " + r.heading);
        }
    }

    // ---- row 10: RE-ZERO is a 1 s hold ----
    public void aTapOrShortHoldOfDPadLeftDoesNothing() throws Exception {
        for (double held : new double[] {0.1, 0.8}) {
            Rig r = at("CHAMBER");
            r.s.pad1.dpad_left = true;
            r.run(held);
            r.s.pad1.dpad_left = false;
            r.run(2);
            r.atPose(595, -46.6, false, "row 10: D-pad left held " + held + " s");
        }
        Rig r = at("CHAMBER");
        r.s.pad1.dpad_left = true;
        r.run(1.2);
        r.s.pad1.dpad_left = false;
        r.run(14);
        r.atPose(8, -41, true, "row 10: held 1.2 s should RE-ZERO");
    }

    // ---- row 11: sticks come back, and a rumble ----
    private static void sticksComeBack(Rig r, String after) {
        r.run(1.5);
        r.everythingDriveStill();
        r.s.pad1.left_stick_y = -0.1f;      // let go, with a worn stick's drift
        r.run(0.1);
        r.s.pad1.left_stick_y = -1;
        r.run(0.6);
        r.check(r.wheelAsked(0) > 500, "row 11: after " + after + " the sticks should work again once let go below 0.15");
    }

    private static void sticksComeBackHalfHeld(Rig r, String after) {
        r.run(0.5);
        r.s.pad1.left_stick_y = -0.4f;
        r.run(1.2);
        r.check(r.wheelAsked(0) > 100, "row 11: after " + after + " half a second below half stick should give the sticks back");
    }

    private static Rig cancelledWithStickHeld() throws Exception {
        Rig r = Robots.floor();
        r.s.pad1.left_stick_y = -1;
        r.run(0.5);
        r.cancel();
        return r;
    }

    private static Rig armStalledWithStickHeld() throws Exception {
        Rig r = at("CHAMBER");
        r.s.pad1.left_stick_y = 1;
        r.run(0.3);
        r.s.motor("arm").load = 1;
        r.bumpArm(9);
        r.run(0.6);
        r.check(r.warn().equals("ARM STALL"), "no ARM STALL");
        r.s.motor("arm").load = 0;
        return r;
    }

    public void sticksWorkAgainAfterBackOnceLetGo() throws Exception {
        sticksComeBack(cancelledWithStickHeld(), "Back");
    }

    public void sticksWorkAgainAfterBackWhenHeldBelowHalf() throws Exception {
        sticksComeBackHalfHeld(cancelledWithStickHeld(), "Back");
    }

    public void sticksWorkAgainAfterArmStallOnceLetGo() throws Exception {
        Rig r = armStalledWithStickHeld();
        r.run(1);
        r.everythingDriveStill();
        r.s.pad1.left_stick_y = 0.1f;
        r.run(0.1);
        r.s.pad1.left_stick_y = 1;
        r.run(0.6);
        r.check(r.wheelAsked(0) < -500, "row 11: after ARM STALL the sticks should work again once let go");
    }

    public void gamepadRumblesOnceForEachNewWarning() throws Exception {
        Rig r = Robots.floor();
        r.y();
        r.run(3);
        r.a();
        r.run(3);
        r.check(r.rumbles == 0, "row 11: rumbled " + r.rumbles + " times with no warning");
        liftLoad(r, 1);
        r.y();
        r.run(3);
        r.check(r.warn().equals("LIFT STALL") && r.rumbles == 1, "row 11: one new warning should rumble once, rumbled " + r.rumbles);
        r.x();
        r.run(3);
        r.check(r.rumbles == 2, "row 11: the same warning again after a new button is new: rumbles " + r.rumbles);
    }

    // ---- row 12: FLOAT really floats ----
    public void floatingDriveRunsWithoutEncodersAndGoesBack() throws Exception {
        Rig r = at("HANG_UP");
        r.hang();
        r.run(0.2);
        for (String w : WHEELS) r.check(r.s.motor(w).mode == DcMotor.RunMode.RUN_WITHOUT_ENCODER, "row 12: " + w + " floats in mode " + r.s.motor(w).mode);
        r.cancel();
        r.run(0.3);
        r.hangUp();
        r.run(4);
        for (String w : WHEELS) r.check(r.s.motor(w).mode == DcMotor.RunMode.RUN_USING_ENCODER, "row 12: " + w + " back at HANG UP in mode " + r.s.motor(w).mode);
        r.s.pad1.left_stick_y = -1;
        r.run(1);
        r.check(r.fwdMm > 100, "row 12: should drive again");
    }

    // ---- row 13: zero-power behaviour only on change ----
    public void zeroPowerBehaviourIsNotResentEveryLoop() throws Exception {
        Rig r = Robots.floor();
        r.run(1);
        int n = r.zeroPowerCalls;
        r.run(2);
        r.check(r.zeroPowerCalls == n, "row 13: " + (r.zeroPowerCalls - n) + " zero-power calls in 100 idle loops, should be 0");
    }

    // ---- row 17: a push that stays on the lift ----
    private static void snapWithTheLiftPushed(double newtons, double armPush) throws Exception {
        Rig r = at("CHAMBER");
        r.liftPushN = newtons;
        r.pipe = armPush;
        r.score();
        r.run(4.5);                    // well past LIFT_MOVE_S
        r.check(r.liftPushed, "the push was never applied");
        r.check(r.warn().isEmpty(), "row 17: " + newtons + " N staying on the lift after the snap gave a warning");
        r.check(Math.abs(r.lift - 506) <= 10 && r.clawClosed(), "row 17: should rest within 10 mm of 506 with the claw closed");
        r.score();
        r.run(3);
        r.check(r.clawOpen() && Math.abs(r.lift - 595) <= 8, "row 17: the second SCORE should open and lift to 595 with "
                + newtons + " N on the lift");
        r.check(r.warn().isEmpty(), "row 17: warned after release");
    }

    public void secondScoreOpensWith20NStillPushingOnTheLift() throws Exception {
        snapWithTheLiftPushed(20, 0);
    }

    public void secondScoreOpensWith30NStillPushingOnTheLift() throws Exception {
        snapWithTheLiftPushed(30, 0);
    }

    public void secondScoreOpensWith30NPushingOnLiftAndArmTogether() throws Exception {
        snapWithTheLiftPushed(30, 0.65);
    }

    // ---- row 16: TRIP_MIN stays 10.5 ----
    public void withTwelveSecondsLeftTheSecondSampleIsStillFetched() throws Exception {
        Rig r = Robots.autoRig(2).start();
        r.until(() -> r.steps.stream().filter("DROP"::equals).count() == 2, 29);
        r.s.time = 16.5;
        r.until(() -> r.steps.stream().filter("FETCH"::equals).count() == 2 || r.steps.contains("LOWER_END"), 3);
        r.check(r.steps.stream().filter("FETCH"::equals).count() == 2, "row 16: with over 10.5 s left it should go for the second mark: " + r.steps);
    }
}
