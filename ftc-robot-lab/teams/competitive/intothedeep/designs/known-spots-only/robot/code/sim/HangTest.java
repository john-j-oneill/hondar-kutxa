public class HangTest {
    private static Rig hangUp() throws Exception {
        Rig r = Robots.floor();
        r.hangUp();
        r.run(3.5);
        return r;
    }

    private static void hangAndCheck(double load) throws Exception {
        Rig r = hangUp();
        r.s.motor("liftA").load = r.s.motor("liftB").load = load;
        r.hang();
        r.s.pad1.left_stick_y = -1;
        double weakest = -1;
        for (int i = 0; i < 300 && r.lift > 0.5; i++) {
            r.run(0.02);
            if (r.lift > 3) weakest = Math.max(weakest, r.power("liftA"));
            r.check(!r.latchIn() || r.lift <= 3, "latch went in with the lift still up");
            r.everythingDriveStill();
        }
        r.check(r.lift <= 2, "HANG should bring the lift to 0");
        r.check(weakest <= -0.95, "lift should pull at full power all the way, weakest was " + weakest);
        r.run(2);
        r.check(r.latchIn(), "latch should be IN at lift 0");
        r.check(r.power("liftA") == 0 && r.power("liftB") == 0, "lift should be unpowered once latched");
        r.check(r.screen("pose").equals("HUNG"), "pose should read HUNG");
        r.check(r.screen("drive").equals("FLOAT"), "drive should read FLOAT");
        for (String w : new String[] {"frontLeft", "frontRight", "rearLeft", "rearRight"})
            r.check(!r.s.motor(w).brake && r.power(w) == 0 && r.s.motor(w).asked() == 0, w + " should float at power 0");
    }

    public void hangPullsToZeroThenLatchesThenCutsTheLift() throws Exception {
        hangAndCheck(0);
    }

    public void hangStillPullsThroughUnderTheRobotsWeight() throws Exception {
        hangAndCheck(0.6);
    }

    public void hungRobotIgnoresEverythingButBackAndTheSecondBackReleasesTheLatch() throws Exception {
        Rig r = hangUp();
        r.hang();
        r.run(3);
        r.a(); r.b(); r.x(); r.y(); r.claw(); r.score(); r.up(); r.down(); r.rezero(); r.hangUp(); r.hang();
        r.s.pad1.left_stick_y = -1;
        r.run(2);
        r.check(r.screen("pose").equals("HUNG") && r.lift <= 3 && Math.abs(r.arm - 90) <= 3 && r.latchIn() && r.clawClosed(),
                "a button moved the hung robot");
        r.everythingDriveStill();
        r.check(r.power("liftA") == 0, "hung: lift should be unpowered");
        r.cancel();
        r.run(0.5);
        r.cancel();
        r.run(0.5);
        r.check(r.latchOut(), "pressing Back again should release the latch");
    }

    public void oneBackDoesNotReleaseTheLatch() throws Exception {
        Rig r = hangUp();
        r.hang();
        r.run(3);
        r.cancel();
        r.run(1);
        r.check(r.latchIn(), "the latch came out on the first Back");
    }

    public void backDuringTheClimbStopsAndHoldsTheLift() throws Exception {
        Rig r = hangUp();
        r.s.motor("liftA").load = r.s.motor("liftB").load = 0.6;
        r.hang();
        r.run(0.1);
        r.cancel();
        r.run(0.4);
        double l = r.lift;
        r.check(l > 100, "Back should stop the climb");
        r.run(2);
        r.check(Math.abs(r.lift - l) < 8 && r.latchOut(), "lift should hold and latch stay out, lift " + l + " to " + r.lift);
    }

    public void jammedLiftDuringTheClimbIsCut() throws Exception {
        Rig r = hangUp();
        r.hang();
        r.run(0.2);
        r.s.motor("liftA").load = r.s.motor("liftB").load = 1;
        r.run(0.35);
        r.check(r.power("liftA") == 0, "a jammed climb should cut the lift");
        r.check(r.latchOut(), "latch must stay out");
    }

    private static void stillUp(Rig r, String when) {
        r.run(2);
        r.check(r.lift > 370 && r.latchOut() && !r.screen("pose").equals("HANGING") && !r.screen("pose").equals("HUNG"), when + " started a climb");
    }

    public void startDoesNothingOutsideHangUp() throws Exception {
        for (String p : new String[] {"FLOOR", "WALL", "CHAMBER", "BASKET"}) {
            Rig r = Robots.floor();
            ButtonTest.press(r, p);
            r.run(3.5);
            r.hang();
            r.run(2);
            ButtonTest.there(r, p);
        }
    }

    public void startDoesNothingWhileTheLiftIsStillOnItsWayToHangUp() throws Exception {
        Rig r = Robots.floor();
        r.hangUp();
        r.hang();
        r.run(3.5);
        ButtonTest.there(r, "HANG_UP");
    }

    public void startWithAOrBHeldIsIgnoredAndSoAreAAndB() throws Exception {
        for (int which = 0; which < 2; which++) {
            Rig r = hangUp();
            if (which == 0) r.s.pad1.a = true; else r.s.pad1.b = true;
            r.s.pad1.start = true;           // as when a gamepad is registered
            r.run(0.2);
            r.s.pad1.a = r.s.pad1.b = r.s.pad1.start = false;
            stillUp(r, "Start with " + (which == 0 ? "A" : "B"));
            ButtonTest.there(r, "HANG_UP");
        }
    }

    public void rezeroDuringTheClimbIsIgnored() throws Exception {
        Rig r = hangUp();
        r.hang();
        r.rezero();
        r.run(4);
        r.check(r.screen("pose").equals("HUNG") && r.lift <= 3, "D-pad left interrupted the climb");
    }

    public void liftSensorStuckOpenNeverLatchesAndStopsPushing() throws Exception {
        Rig r = hangUp();
        r.liftSensor = -1;
        r.hang();
        r.run(8);
        r.check(r.latchOut(), "latch went in without the sensor");
        r.check(Math.abs(r.power("liftA")) < 0.6, "lift still pulling hard 8 s later");
    }

    /** Interlock 8: a sensor stuck pressed must not latch the pin early. */
    public void liftSensorStuckPressedDoesNotLatchWithTheLiftStillUp() throws Exception {
        Rig r = hangUp();
        r.liftSensor = 1;
        r.hang();
        r.run(4);
        r.check(!r.latchIn() || r.lift <= 16, "latch pin went in with the lift still at " + Math.round(r.lift) + " mm");
    }
}
