public class FailureTest {
    private static void liftLoad(Rig r, double load) {
        r.s.motor("liftA").load = load;
        r.s.motor("liftB").load = load;
    }

    private static void liftOff(Rig r, String what) {
        r.check(r.power("liftA") == 0 && r.power("liftB") == 0, what + ": lift motors should be off, power " + r.power("liftA"));
    }

    public void stalledLiftIsCutWithinAQuarterSecond() throws Exception {
        Rig r = Robots.floor();
        liftLoad(r, 1);
        r.y();
        r.run(0.18);
        liftOff(r, "0.32 s after a stall");
        r.check(r.warn().equals("LIFT STALL"), "warn should read LIFT STALL");
        r.run(3);
        liftOff(r, "3 s after a stall");
    }

    public void liftThatJamsHalfWayUpIsCut() throws Exception {
        Rig r = Robots.floor();
        r.y();
        r.run(0.4);
        liftLoad(r, 1);
        r.run(0.3);
        liftOff(r, "0.3 s after jamming half way");
        r.check(r.warn().equals("LIFT STALL"), "warn should read LIFT STALL");
        liftLoad(r, 0);
        r.a();
        r.run(3);
        r.atPose(8, -41, true, "FLOOR after the jam is cleared");
        r.check(r.warn().isEmpty(), "the next pose button should clear the warning");
    }

    public void liftThatIsTooSlowTimesOut() throws Exception {
        Rig r = Robots.floor();
        r.s.motor("liftA").top = r.s.motor("liftB").top = 420;
        r.y();
        r.run(3.6);
        liftOff(r, "after the 3 s limit");
        r.check(r.warn().equals("LIFT TIMEOUT"), "warn should read LIFT TIMEOUT");
    }

    public void stalledArmIsCut() throws Exception {
        Rig r = Robots.floor();
        r.s.motor("arm").load = 1;
        r.y();
        r.run(0.55);
        r.check(r.power("arm") == 0, "arm stalled since it started (0.2 s after Y): power should be 0");
        r.check(r.warn().equals("ARM STALL"), "warn should read ARM STALL");
    }

    public void armThatIsTooSlowTimesOut() throws Exception {
        Rig r = Robots.floor();
        r.s.motor("arm").top = 230;     // under its own weight, -41 to 55 takes over 2.5 s
        r.y();
        r.run(3.3);
        r.check(r.power("arm") == 0, "arm still powered after its 2.5 s limit");
        r.check(r.warn().equals("ARM TIMEOUT"), "warn should read ARM TIMEOUT");
    }

    public void armForcedOffTheChamberStopsTheDriveAndLiftsTo595() throws Exception {
        Rig r = Robots.floor();
        r.x();
        r.run(3);
        r.score();
        r.run(2);
        r.s.pad1.left_stick_y = 1;           // pulling back hard on the clipped pipe
        r.run(0.5);
        r.s.motor("arm").load = 1;
        r.bumpArm(9);
        r.run(1.2);
        r.check(r.warn().equals("ARM STALL"), "warn should read ARM STALL");
        r.everythingDriveStill();
        r.run(1);
        r.check(Math.abs(r.lift - 595) <= 6, "lift should go to 595 to free the arm, is " + r.lift);
        r.check(r.power("arm") > 0.2 || r.power("arm") < -0.2, "after ARM STALL at CHAMBER the arm should keep holding, power " + r.power("arm"));
        r.s.motor("arm").load = 0;
        r.run(1.5);
        r.check(Math.abs(r.arm + 46.6) <= 3, "once freed the holding arm should come back to -46.6, is " + r.arm);
    }

    public void driveThatCannotBackOffTimesOutAndGivesTheSticksBack() throws Exception {
        Rig r = Robots.floor();
        r.y();
        r.run(3);
        for (String w : new String[] {"frontLeft", "frontRight", "rearLeft", "rearRight"}) r.s.motor(w).load = 1;
        r.score();
        r.until(() -> r.warn().equals("DRIVE TIMEOUT"), 8);
        r.check(r.warn().equals("DRIVE TIMEOUT"), "a blocked back-off should end with DRIVE TIMEOUT within 8 s");
        r.run(0.1);
        r.check(r.screen("drive").equals("MANUAL"), "drive should be MANUAL again");
    }

    public void deadLiftEncoderCutsTheLift() throws Exception {
        Rig r = Robots.floor();
        r.s.motor("liftA").encoderUnplugged = true;
        r.watchEnds = r.watchJaw = false;
        r.y();
        r.run(0.25);
        liftOff(r, "0.39 s after driving with a dead encoder");
        r.check(r.lift < 280, "lift ran " + r.lift + " mm blind");
    }

    public void deadArmEncoderCutsTheArm() throws Exception {
        Rig r = Robots.floor();
        r.s.motor("arm").encoderUnplugged = true;
        r.y();
        r.run(0.7);
        r.check(r.power("arm") == 0, "arm with a dead encoder should be cut");
        r.check(r.arm < 40, "arm ran to " + r.arm + " deg blind");
    }

    // ---- sensors. Unplugged and stuck open read the same on a REV hub: "not pressed". ----
    public void sensorsStuckEitherWayDoNotDisturbOrdinaryPoses() throws Exception {
        for (int v : new int[] {1, -1}) {
            Rig r = Robots.floor();
            r.liftSensor = r.armSensor = v;
            for (String p : ButtonTest.POSES) {
                ButtonTest.press(r, p);
                r.run(3.5);
                ButtonTest.there(r, p);
            }
        }
    }

    private static void rezeroWith(Rig r, int lift, int arm) {
        r.liftSensor = lift;
        r.armSensor = arm;
        r.watchEnds = false;
        r.rezero();
    }

    public void rezeroWithDeadLiftSensorSaysHomeFailed() throws Exception {
        Rig r = Robots.floor();
        r.liftMin = -1000;                   // nothing stops it: only the time limit can
        r.watchJaw = r.watchFloor = false;
        rezeroWith(r, -1, 0);
        r.run(10);
        r.check(r.warn().equals("HOME FAILED"), "a dead lift sensor should give HOME FAILED");
        liftOff(r, "after HOME FAILED");
    }

    public void rezeroWithDeadArmSensorSaysHomeFailed() throws Exception {
        Rig r = Robots.floor();
        r.armMin = -1000;
        r.watchFloor = false;
        rezeroWith(r, 0, -1);
        r.run(8);
        r.check(r.warn().equals("HOME FAILED"), "a dead arm sensor should give HOME FAILED");
        r.check(r.power("arm") == 0, "arm still powered after HOME FAILED");
        r.check(r.lift > 100, "the lift must not run down when the arm was never found, lift " + r.lift);
    }

    public void rezeroWithDeadSensorAgainstAHardStopStopsPushing() throws Exception {
        for (int which = 0; which < 2; which++) {
            Rig r = Robots.floor();
            r.watchJaw = r.watchFloor = false;
            rezeroWith(r, which == 0 ? -1 : 0, which == 1 ? -1 : 0);
            r.run(10);
            r.check(!r.warn().isEmpty(), "a dead sensor should leave a warning");
            r.check(Math.abs(r.power(which == 0 ? "liftA" : "arm")) < 0.2, "still pushing into the hard stop");
        }
    }

    public void rezeroWithSensorsStuckPressedRunsNothingIntoAnEnd() throws Exception {
        for (int which = 0; which < 2; which++) {
            Rig r = Robots.floor();
            rezeroWith(r, which == 0 ? 1 : 0, which == 1 ? 1 : 0);
            r.run(10);
            r.check(Math.abs(r.power("liftA")) < 0.3 && Math.abs(r.power("arm")) < 0.3, "still pushing hard 10 s after RE-ZERO");
        }
    }

    // ---- re-zero ----
    private static void rezeroFrom(double lift, double arm) throws Exception {
        Rig r = new Rig(new org.firstinspires.ftc.teamcode.TeleOpMode());
        r.lift = lift;                       // where it really is; the program assumes 30.5 and -41
        r.arm = arm;
        r.watchEnds = false;
        r.start().run(0.2);
        r.rezero();
        r.run(14);
        r.check(r.screen("pose").equals("FLOOR"), "RE-ZERO should end at FLOOR");
        r.check(Math.abs(r.lift - 8) <= 6 && Math.abs(r.arm + 41) <= 2, "RE-ZERO should leave lift 8 and arm -41 for real");
        r.check(Math.abs(Integer.parseInt(r.screen("lift")) - r.lift) <= 4, "screen lift " + r.screen("lift") + " differs from real " + r.lift);
        r.check(Math.abs(Integer.parseInt(r.screen("arm")) - r.arm) <= 2, "screen arm " + r.screen("arm") + " differs from real " + r.arm);
    }

    public void rezeroCorrectsALiftAndArmThatStartedHigh() throws Exception {
        rezeroFrom(38, -36);
    }

    public void rezeroCorrectsALiftAndSaggedArm() throws Exception {
        rezeroFrom(60, -45);
    }

    public void rezeroWorksFromEveryPose() throws Exception {
        for (String p : ButtonTest.POSES) {
            Rig r = Robots.floor();
            ButtonTest.press(r, p);
            r.run(3.5);
            r.rezero();
            r.run(14);
            r.atPose(8, -41, true, "RE-ZERO from " + p);
            r.check(r.warn().isEmpty(), "RE-ZERO from " + p + " warned");
        }
    }

    public void rezeroCanBeCancelled() throws Exception {
        Rig r = Robots.floor();
        r.rezero();
        r.run(0.3);
        r.cancel();
        r.run(0.4);
        double l = r.lift, a = r.arm;
        r.run(3);
        r.check(Math.abs(r.lift - l) < 8 && Math.abs(r.arm - a) < 3, "RE-ZERO went on after Back");
    }
}
