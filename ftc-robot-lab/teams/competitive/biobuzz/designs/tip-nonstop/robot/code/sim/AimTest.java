import static ftcsim.Sim.*;

/** Aim and the cell watch, on a camera that sees each cluster from where the robot really is. */
public class AimTest {
    private static Pretend playing(boolean red) throws Exception {
        Pretend p = Pretend.teleop(red);
        p.play().run(0.3);
        return p;
    }

    private static void a(Pretend p) { p.press(g -> g.a = true, g -> g.a = false); }

    private static double diff(double a, double b) { return ((a - b) % 360 + 540) % 360 - 180; }

    private static void facing(Pretend p, double want, double within, String what) {
        check(Math.abs(diff(p.psi, want)) <= within, what + ": robot heading " + Math.round(p.psi * 10) / 10.0 + ", should be " + Math.round(want * 10) / 10.0
                + " (aim " + p.say("aim") + ")");
    }

    /** The heading that puts the back of the robot, where the camera is, on the point. */
    private static double backTo(Pretend p, double tx, double ty) { return Math.toDegrees(Math.atan2(-(tx - p.x), ty - p.y)); }

    public void withNoTagsItTurnsToTheNearerLaunchHeadingAndStops() throws Exception {
        for (double start : new double[] {50, -60, 130, -120})
            for (int noCamera = 0; noCamera < 2; noCamera++) {
                Pretend p = Pretend.teleop(true);
                if (noCamera == 1) p.cameraOk = false; else p.blank = true;
                p.play().run(0.2);
                p.place(p.x, p.y, start);
                p.run(0.1);                          // the program reads the heading once a loop
                a(p);
                p.run(1.6);
                facing(p, Math.abs(start) <= 90 ? 0 : 180, 4, "A from " + start + " with no tags");
                String end = noCamera == 1 ? "DONE" : "NO TARGET";
                check(p.say("aim").equals(end), "aim should end as " + end + ", is " + p.say("aim"));
                p.allStill("aim done");
                check(p.say("cell").equals(Math.abs(start) <= 90 ? "audience" : "far"), "cell " + p.say("cell"));
            }
    }

    public void itTurnsSoTheCameraFacesItsOwnCellFromEitherSide() throws Exception {
        for (boolean red : new boolean[] {true, false})
            for (boolean far : new boolean[] {false, true})
                for (double side : new double[] {-9.75, 9.75}) {
                    Pretend p = playing(red);
                    if (red == far) p.tip(red);      // red starts up on the audience side, blue on the far side
                    double cx = red ? -12.75 : 12.75, ty = far ? 16.2 : -16.2;
                    p.run(1);
                    p.place(cx + side, far ? 58.8 : -58.8, far ? 180 : 0);
                    double want = backTo(p, cx, ty);
                    p.run(0.1);          // the code reads the heading once per loop
                    a(p);
                    p.run(1.8);
                    facing(p, want, 3.5, (red ? "red " : "blue ") + (far ? "far" : "audience") + " cell, robot " + side + " in x from it");
                    check(p.say("aim").equals("DONE"), "aim " + p.say("aim"));
                }
    }

    public void theOpponentsCellIsIgnored() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = playing(red);
            boolean far = !red;
            p.cells.remove(p.ownName(false));        // own tags hidden: only the opponent's can be seen
            p.cells.remove(p.ownName(true));
            p.tip(!red);                             // and the opponent's cell at this end comes up
            p.run(1);
            p.place(red ? -3 : 3, far ? 58.8 : -58.8, (far ? 180 : 0) + 12);
            p.run(0.1);
            a(p);
            p.run(1.8);
            facing(p, far ? 180 : 0, 3.5, "only the opponent's tags in view: turn to the IMU heading, not to them");
            check(p.say("aim").equals("NO TARGET"), "aim " + p.say("aim"));
        }
    }

    public void itDoesNotFeedWhileTurning() throws Exception {
        Pretend p = playing(true);
        p.collect("PP");
        p.press(g -> g.dpad_up = true, g -> g.dpad_up = false);
        if (p.say("idle").equals("off")) p.press(g -> g.dpad_up = true, g -> g.dpad_up = false);
        p.run(2);
        p.blank = true;
        p.place(p.x, p.y, 89);
        p.s.pad1.right_bumper = true;
        p.run(0.1);
        p.s.pad1.a = true;
        int turning = 0;
        for (int i = 0; i < 40; i++) {
            p.run(0.02);
            if (p.say("aim").equals("TURN")) {
                turning++;
                if (turning > 15) check(p.gateShut(), "gate still open while the robot is turning");   // the back-off takes 0.2 s
            }
        }
        check(turning > 25 && p.rpm() > 2200, "this test needs a long turn with the wheel at speed: " + turning + " loops, " + (int) p.rpm() + " rpm");
    }

    public void eitherStickAndXCancelAim() throws Exception {
        for (int which = 0; which < 3; which++) {
            Pretend p = playing(true);
            p.blank = true;
            p.place(p.x, p.y, 80);
            a(p);
            check(p.say("aim").equals("TURN"), "aim " + p.say("aim"));
            if (which == 0) p.s.pad1.left_stick_y = -0.5f;
            if (which == 1) p.s.pad1.right_stick_x = -0.5f;
            if (which == 2) p.s.pad1.x = true;
            p.run(0.1);
            check(p.say("aim").equals("OFF"), "control " + which + " should cancel aim, screen says " + p.say("aim"));
        }
    }

    public void aDownCellBlocksFireWhetherOrNotItsTagsCanBeSeen() throws Exception {
        for (double graze : new double[] {0, 10}) {          // 10: a camera that cannot read a tag nearly edge-on
            Pretend p = playing(true);
            p.minGraze = graze;
            p.collect("PP");
            p.tip(true);
            p.run(1);
            a(p);
            p.run(1.8);
            String aim = p.say("aim");
            check(aim.equals("NOT UP") || aim.equals("NO TARGET"), "own cell is down, aim says " + aim);
            p.s.pad1.right_bumper = true;
            p.run(4);
            check(p.thrown == 0 && p.openRpm.isEmpty(), "fired at a down CELL (tags " + (graze == 0 ? "seen" : "unseen") + ")");
        }
    }

    public void fireAloneAlsoWatchesTheCell() throws Exception {
        Pretend p = playing(true);
        p.collect("PP");
        p.tip(true);
        p.run(1);
        p.s.pad1.right_bumper = true;
        p.run(4);
        check(p.thrown == 0 && p.say("aim").equals("NOT UP"), "RB with the CELL down: fired " + p.thrown + ", aim " + p.say("aim"));
    }

    private static Pretend firingAimed() throws Exception {
        Pretend p = playing(true);
        p.collect("PPPP");
        a(p);
        p.run(1.8);
        p.s.pad1.right_bumper = true;
        check(p.until(5, () -> p.thrown == 1), "no first shot after aiming: aim " + p.say("aim"));
        return p;
    }

    public void aTipDuringFireStopsFeedingUntilFireIsReleasedAndAimOff() throws Exception {
        Pretend p = firingAimed();
        p.tip(true);
        p.run(0.5);
        check(p.say("aim").equals("HIVE MOVING"), "CELL tipping: aim says " + p.say("aim"));
        check(p.gateShut(), "gate open while the HIVE moves");
        int shots = p.thrown;
        p.run(1);
        p.tip(true);                                 // and even if it comes back up
        p.run(1.5);
        check(p.thrown == shots && p.gateShut(), "fed again while RB still held: " + p.thrown);
        p.s.pad1.right_bumper = false;
        p.run(0.2);
        p.s.pad1.right_bumper = true;
        p.run(2);
        check(p.thrown == shots, "released RB but aim still on: must stay blocked");
        p.s.pad1.right_bumper = false;
        p.s.pad1.right_stick_x = 0.2f;
        p.run(0.1);
        p.s.pad1.right_stick_x = 0;
        p.run(0.5);
        p.s.pad1.right_bumper = true;
        p.run(4);
        check(p.thrown > shots, "RB up and aim off should clear the block: aim " + p.say("aim"));
    }

    public void aDropOfFourInchesCountsAsMovingAndOneInchDoesNot() throws Exception {
        Pretend p = firingAimed();
        for (int i = 0; i < 20; i++) {
            p.droop = i % 2 == 0 ? -1 : 0;
            p.run(0.1);
        }
        check(!p.say("aim").equals("HIVE MOVING"), "a 1 in wobble blocked the feed");
        check(p.thrown == 4, "should have gone on firing through the wobble: " + p.thrown);
        p = firingAimed();
        p.droop = -4;                                // still above 52, but 4 lower than it was
        p.run(0.4);
        check(p.say("aim").equals("HIVE MOVING"), "opening 4 in lower: aim says " + p.say("aim"));
        check(p.gateShut(), "gate open");
    }

    public void oneWildFrameDoesNotBlockTheFeed() throws Exception {
        Pretend p = firingAimed();
        p.jumpH = -10;
        p.run(3);
        check(!p.say("aim").equals("HIVE MOVING") && p.thrown >= 3, "one bad frame blocked: aim " + p.say("aim") + " fired " + p.thrown);
    }

    public void aCameraThatGoesQuietDoesNotBlockFire() throws Exception {
        Pretend p = firingAimed();
        p.quiet = true;
        p.run(8);
        check(p.thrown == 4, "no new frames must not block: fired " + p.thrown + " aim " + p.say("aim"));
    }

    public void aimStillFinishesWhenTheCameraJumpsOrGoesQuiet() throws Exception {
        Pretend p = playing(true);
        p.place(-3, -58.8, 0);
        double want = backTo(p, -12.75, -16.2);
        a(p);
        p.jumpX = 20;
        p.run(1.8);
        facing(p, want, 3.5, "one wild x while turning");
        p.jumpX = 25;
        p.run(0.5);
        p.allStill("a jump after aim is DONE must not move the robot");
        p = playing(true);
        p.place(-3, -58.8, 0);
        a(p);
        p.quiet = true;
        p.run(1.8);
        facing(p, want, 3.5, "camera quiet after the first sighting");
        check(p.say("aim").equals("DONE"), "aim " + p.say("aim"));
    }


    public void theOtherOwnCellInViewIsNotAimedAt() throws Exception {
        Pretend p = playing(true);
        p.collect("PP");
        p.cells.remove("RED AUDIENCE");              // the near one unseen, the far own one up and in view
        p.tip(true);
        p.tip(true);
        p.cells.get("RED SCORING")[3] = 1;
        p.run(1);
        p.place(-3, -58.8, 0);
        p.run(0.1);
        a(p);
        p.run(1.8);
        facing(p, 0, 3.5, "only the cluster of this end's CELL counts");
        check(p.say("aim").equals("NO TARGET"), "aim " + p.say("aim"));
        p.s.pad1.right_bumper = true;
        p.run(3);
        check(p.thrown == 0, "fired with NO TARGET");
    }

    private static Pretend noTarget() throws Exception {
        Pretend p = playing(true);
        p.collect("PP");
        p.blank = true;
        a(p);
        p.run(1.8);
        check(p.say("aim").equals("NO TARGET"), "aim " + p.say("aim"));
        p.s.pad1.right_bumper = true;
        p.run(3);
        check(p.thrown == 0 && p.openRpm.isEmpty(), "fed with NO TARGET");
        p.s.pad1.right_bumper = false;
        p.run(0.2);
        return p;
    }

    public void pressingAAgainClearsNoTargetAndAimsAnew() throws Exception {
        Pretend p = noTarget();
        p.blank = false;
        a(p);
        p.run(1.8);
        check(p.say("aim").equals("DONE"), "second A with the tags back: " + p.say("aim"));
        p.s.pad1.right_bumper = true;
        p.run(6);
        check(p.thrown == 2, "should fire now, fired " + p.thrown);
    }

    public void aStickAndRbUpClearNoTarget() throws Exception {
        Pretend p = noTarget();
        p.s.pad1.right_stick_x = 0.3f;
        p.run(0.1);
        p.s.pad1.right_stick_x = 0;
        p.run(0.5);
        p.s.pad1.right_bumper = true;
        p.run(6);
        check(p.thrown == 2, "RB without A is the driver's own shot, fired " + p.thrown);
    }

    public void aClearsAHiveMovingBlock() throws Exception {
        Pretend p = firingAimed();
        p.tip(true);
        p.run(1);
        p.s.pad1.right_bumper = false;
        p.tip(true);
        p.run(1);
        int shots = p.thrown;
        a(p);
        p.run(1.8);
        p.s.pad1.right_bumper = true;
        p.run(4);
        check(p.thrown > shots, "A again should clear HIVE MOVING: aim " + p.say("aim"));
    }


    public void lockingRumblesOnceAndOnlyWithASighting() throws Exception {
        Pretend p = playing(true);
        a(p);
        p.run(4);
        check(p.buzz1.size() == 1 && p.buzz2.equals(p.buzz1) && p.say("rumble").equals("locked"),
                "aim with a sighting: rumbles " + p.buzz1.size() + " and " + p.buzz2.size() + ", last " + p.say("rumble"));
        p = playing(true);
        p.cameraOk = false;
        a(p);
        p.run(3);
        check(p.say("aim").equals("DONE") && p.buzz1.isEmpty(), "no camera: aim " + p.say("aim") + ", rumbles " + p.buzz1.size());
        p = playing(true);
        p.blank = true;
        a(p);
        p.run(2);
        p.s.pad1.right_bumper = true;
        p.run(3);
        check(p.buzz1.size() == 1 && p.say("rumble").equals("refused"), "RB with NO TARGET: " + p.buzz1.size() + " rumbles, " + p.say("rumble"));
    }
}
