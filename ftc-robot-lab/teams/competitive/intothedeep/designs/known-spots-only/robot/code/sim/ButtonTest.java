public class ButtonTest {
    static final String[] POSES = {"FLOOR", "WALL", "CHAMBER", "BASKET", "HANG_UP"};

    static void press(Rig r, String pose) {
        switch (pose) {
            case "FLOOR": r.a(); break;
            case "WALL": r.b(); break;
            case "CHAMBER": r.x(); break;
            case "BASKET": r.y(); break;
            default: r.hangUp();
        }
    }

    static void there(Rig r, String pose) {
        r.check(r.screen("pose").equals(pose), "screen pose should be " + pose);
        switch (pose) {
            case "FLOOR": r.atPose(8, -41, true, pose); break;
            case "WALL": r.atPose(170, -46.6, false, pose); break;
            case "CHAMBER": r.atPose(595, -46.6, false, pose); break;
            case "BASKET": r.atPose(688, 55, true, pose); break;
            default: r.atPose(381, 90, true, pose);
        }
    }

    public void eachPoseButtonReachesItsPose() throws Exception {
        for (String p : POSES) {
            Rig r = Robots.teleop();
            press(r, p);
            r.run(3.5);
            there(r, p);
            r.check(r.warn().isEmpty(), "a normal move to " + p + " gave a warning");
        }
    }

    /** Also covers the deck and floor rules, watched by Rig all the way. */
    public void everyPoseCanBeReachedFromEveryOther() throws Exception {
        Rig r = Robots.floor();
        for (String from : POSES)
            for (String to : POSES) {
                if (from.equals(to)) continue;
                press(r, from);
                r.run(3.5);
                there(r, from);
                press(r, to);
                r.run(3.5);
                there(r, to);
            }
    }

    public void everyPoseWithOpenClawClosesThroughTheDecks() throws Exception {
        for (String to : new String[] {"WALL", "CHAMBER", "BASKET", "HANG_UP"}) {
            Rig r = Robots.floor();
            r.claw();
            r.run(1);
            r.check(r.clawOpen(), "right bumper should open the claw at FLOOR");
            press(r, to);
            r.run(4);
            there(r, to);
        }
    }

    public void changingMindHalfWayEndsAtTheLastButton() throws Exception {
        for (double after : new double[] {0, 0.15, 0.5}) {
            Rig r = Robots.floor();
            r.y();
            r.run(after);
            r.a();
            r.run(3.5);
            there(r, "FLOOR");
            r.x();
            r.run(after);
            r.hangUp();
            r.run(3.5);
            there(r, "HANG_UP");
        }
    }

    public void holdingAPoseButtonIsTheSameAsTappingIt() throws Exception {
        Rig r = Robots.floor();
        r.s.pad1.y = true;
        r.run(4);
        there(r, "BASKET");
        r.a();                                // while Y is still held
        r.run(3.5);
        there(r, "FLOOR");
        r.s.pad1.y = false;
        r.run(2);
        there(r, "FLOOR");
    }

    public void liftStartsBeforeTheArmOnAPoseChange() throws Exception {
        Rig r = Robots.floor();
        r.s.pad1.y = true;
        r.run(0.16);
        r.check(r.lift > 15, "lift should have started up at once (from 8)");
        r.check(Math.abs(r.arm + 41) < 1.5, "arm should wait 0.2 s after the lift");
    }

    public void twoPoseButtonsAtOnceEndSafelyInOneOfTheTwo() throws Exception {
        String[][] pairs = {{"FLOOR", "WALL"}, {"CHAMBER", "BASKET"}, {"FLOOR", "BASKET"}, {"WALL", "HANG_UP"}, {"CHAMBER", "FLOOR"}};
        for (String[] pair : pairs) {
            Rig r = Robots.floor();
            for (boolean down : new boolean[] {true, false}) {
                for (String p : pair)
                    switch (p) {
                        case "FLOOR": r.s.pad1.a = down; break;
                        case "WALL": r.s.pad1.b = down; break;
                        case "CHAMBER": r.s.pad1.x = down; break;
                        case "BASKET": r.s.pad1.y = down; break;
                        default: r.s.pad1.left_bumper = down;
                    }
                r.run(0.1);
            }
            r.run(4);
            String got = r.screen("pose");
            r.check(got.equals(pair[0]) || got.equals(pair[1]), "pressed " + pair[0] + " and " + pair[1] + " together, pose is " + got);
            there(r, got);
        }
    }

    public void allButtonsMashedAtOnceBreaksNoLimit() throws Exception {
        Rig r = Robots.floor();
        for (int i = 0; i < 40; i++) {
            r.s.pad1.a = i % 2 == 0;
            r.s.pad1.b = i % 3 == 0;
            r.s.pad1.x = i % 5 < 2;
            r.s.pad1.y = i % 7 < 3;
            r.s.pad1.right_bumper = i % 4 < 2;
            r.s.pad1.right_trigger = i % 6 < 3 ? 1 : 0;
            r.s.pad1.dpad_up = i % 3 == 1;
            r.s.pad1.dpad_down = i % 4 == 1;
            r.s.pad1.back = i % 11 == 5;
            r.s.pad1.left_stick_y = i % 2 == 0 ? -1 : 1;
            r.run(0.14);
        }
    }

    public void dPadRightAndTheSecondGamepadDoNothing() throws Exception {
        Rig r = Robots.floor();
        r.tap(g -> g.dpad_right = true, g -> g.dpad_right = false);
        r.s.pad2.y = r.s.pad2.right_bumper = r.s.pad2.back = true;
        r.s.pad2.left_stick_y = -1;
        r.run(2);
        there(r, "FLOOR");
        r.check(r.clawClosed() && Math.abs(r.fwdMm) < 3, "claw or drive answered a button nobody assigned");
    }

    // ---- claw ----
    public void aNeverDropsThePreload() throws Exception {
        Rig r = Robots.floor();
        r.a();
        r.run(1);
        r.check(r.clawClosed(), "A opened a claw that holds the preload");
        r.y();
        r.run(3);
        r.a();
        r.run(3.5);
        r.check(r.clawClosed(), "A from BASKET opened a claw that still holds its piece");
    }

    public void aOpensAnEmptyClaw() throws Exception {
        Rig r = Robots.floor();
        r.claw();
        r.run(1);
        r.x();
        r.run(3);
        r.a();
        r.run(3.5);
        r.check(r.clawOpen(), "A with an empty claw should open it, servo is " + r.servo("claw"));
    }

    public void rightBumperAtFloorTogglesAndLiftsAfterClosingAndLowersBeforeOpening() throws Exception {
        Rig r = Robots.floor();
        r.claw();
        r.run(1);
        r.check(r.clawOpen() && Math.abs(r.lift - 8) < 6, "first press should open at FLOOR");
        r.claw();
        r.run(2);
        r.check(r.clawClosed(), "second press should close");
        r.check(Math.abs(r.lift - 85) <= 6, "after closing at FLOOR the lift should be 85, is " + r.lift);
        r.claw();                             // jaws over the decks: Rig fails if they open between 50 and 90
        r.run(2);
        r.check(r.clawOpen() && Math.abs(r.lift - 8) < 6, "opening at 85 should lower to 8 and then open, one press");
    }

    public void holdingTheRightBumperTogglesOnlyOnce() throws Exception {
        Rig r = Robots.floor();
        r.s.pad1.right_bumper = true;
        r.run(3);
        r.check(r.clawOpen(), "held right bumper should have opened once and stayed open");
        r.s.pad1.right_bumper = false;
        r.run(1);
        r.check(r.clawOpen(), "letting go should change nothing");
    }

    public void closingAtWallLiftsTo271AndBacksOffSixInches() throws Exception {
        Rig r = Robots.floor();
        r.b();
        r.run(3);
        r.claw();
        r.run(1);
        r.check(r.clawOpen(), "right bumper should open at WALL");
        double at = r.fwdMm;
        r.claw();
        r.check(r.until(() -> r.screen("drive").equals("MOVING"), 3), "no back-off after closing at WALL");
        r.s.pad1.left_stick_y = -1;           // sticks are ignored during the back-off
        r.run(0.4);
        r.s.pad1.left_stick_y = 0;
        r.run(2);
        r.check(r.clawClosed() && Math.abs(r.lift - 271) <= 6, "should have closed and lifted to 271, lift " + r.lift);
        r.check(Math.abs((r.fwdMm - at) + 152) <= 35, "should have backed off 152 mm, moved " + (r.fwdMm - at) + " (stick was pushed forward during it)");
    }

    // ---- score ----
    public void chamberScoreTakesTwoPressesAndWaitsBetweenThem() throws Exception {
        Rig r = Robots.floor();
        r.x();
        r.run(3);
        r.score();
        r.run(2);
        r.check(Math.abs(r.lift - 506) <= 6 && r.clawClosed(), "first press: lift 506 and stop, claw closed; lift " + r.lift);
        double l = r.lift, a = r.arm, f = r.fwdMm;
        r.run(3);
        r.check(Math.abs(r.lift - l) < 3 && Math.abs(r.arm - a) < 1 && Math.abs(r.fwdMm - f) < 3 && r.clawClosed(), "something moved between the two presses");
        r.score();
        r.run(3);
        r.check(r.clawOpen() && Math.abs(r.lift - 595) <= 6, "second press: open and lift to 595; lift " + r.lift);
        r.check(Math.abs((r.fwdMm - f) + 152) <= 35, "second press should back off 152 mm, moved " + (r.fwdMm - f));
    }

    public void holdingTheTriggerAtChamberDoesOnlyTheFirstPress() throws Exception {
        Rig r = Robots.floor();
        r.x();
        r.run(3);
        r.s.pad1.right_trigger = 1;
        r.run(3);
        r.check(Math.abs(r.lift - 506) <= 6 && r.clawClosed(), "held trigger went on to open the claw");
    }

    public void aTriggerPulledLessThanHalfDoesNothing() throws Exception {
        Rig r = Robots.floor();
        r.x();
        r.run(3);
        r.s.pad1.right_trigger = 0.4f;
        r.run(2);
        r.check(Math.abs(r.lift - 595) <= 6, "a 0.4 trigger pull moved the lift to " + r.lift);
    }

    public void basketScoreOpensBacksEightInchesAndGoesToFloorLiftFirst() throws Exception {
        Rig r = Robots.floor();
        r.y();
        r.run(3);
        double f = r.fwdMm;
        r.score();
        double liftLeft = -1, armLeft = -1;
        for (int i = 0; i < 300; i++) {
            r.run(0.02);
            if (liftLeft < 0 && r.lift < 684) liftLeft = r.s.time;
            if (armLeft < 0 && r.arm < 52) armLeft = r.s.time;
        }
        r.check(Math.abs((r.fwdMm - f) + 203) <= 40, "should back off 203 mm, moved " + (r.fwdMm - f));
        r.atPose(8, -41, true, "FLOOR after the basket");
        r.check(liftLeft > 0 && armLeft - liftLeft >= 0.15, "after the back-off the lift should start about 0.2 s before the arm; lift at "
                + liftLeft + " s, arm at " + armLeft);
        r.check(r.drops.size() + r.basket == 1, "the claw should have opened once, at the basket");
    }

    public void scoreAtFloorOpensAndElsewhereDoesNothing() throws Exception {
        Rig r = Robots.floor();
        r.score();
        r.run(1);
        r.check(r.clawOpen(), "SCORE at FLOOR should open the claw");
        for (String p : new String[] {"WALL", "HANG_UP"}) {
            Rig q = Robots.floor();
            press(q, p);
            q.run(3.5);
            q.score();
            q.run(2);
            there(q, p);
            q.check(q.clawClosed() && Math.abs(q.fwdMm) < 3, "SCORE at " + p + " should do nothing");
        }
    }

    public void aPoseButtonCancelsASequenceHalfWay() throws Exception {
        Rig r = Robots.floor();
        r.y();
        r.run(3);
        r.score();
        r.run(0.2);
        r.x();
        r.run(4);
        there(r, "CHAMBER");
    }

    // ---- d-pad ----
    public void dPadStepsTheLiftBy25AndHeldIsOneStep() throws Exception {
        Rig r = Robots.floor();
        r.x();
        r.run(3);
        r.down();
        r.run(1);
        r.check(Math.abs(r.lift - 570) <= 5, "one press down from 595 should give 570, is " + r.lift);
        r.s.pad1.dpad_up = true;
        r.run(2);
        r.s.pad1.dpad_up = false;
        r.check(Math.abs(r.lift - 595) <= 5, "held d-pad up should add 25 once, lift is " + r.lift);
    }

    public void dPadCannotPassTheTop() throws Exception {
        Rig r = Robots.floor();
        r.y();
        r.run(3);
        for (int i = 0; i < 5; i++) r.up();
        r.run(2);
        r.check(r.lift <= 693 && r.lift >= 680, "lift should stay at 690, is " + r.lift);
    }

    public void dPadCannotPassTheBottomOrPutTheClawInTheFloor() throws Exception {
        Rig r = Robots.floor();
        for (int i = 0; i < 4; i++) r.down();
        r.run(2);
        r.check(r.lift >= -1 && r.lift <= 4, "lift should stop at 0, is " + r.lift);
        r.b();
        r.run(3);
        for (int i = 0; i < 12; i++) r.down();      // from WALL, arm at -46.6: Rig watches the arm and lift together
        r.run(3);
        r.check(r.arm >= -42, "with the lift run down the arm should be up at -41, is " + r.arm);
    }

    // ---- cancel ----
    public void backStopsTheMechanismsWhereTheyAre() throws Exception {
        Rig r = Robots.floor();
        r.y();
        r.run(0.6);
        r.cancel();
        r.run(0.4);
        double l = r.lift, a = r.arm;
        r.run(2);
        r.check(Math.abs(r.lift - l) < 8 && Math.abs(r.arm - a) < 3, "after Back the lift and arm should hold; lift went " + l + " to " + r.lift);
        r.check(r.lift < 650, "Back did not stop the lift");
    }

    public void backStopsAnAutomaticBackOff() throws Exception {
        Rig r = Robots.floor();
        r.y();
        r.run(3);
        double f = r.fwdMm;
        r.score();
        r.run(0.4);
        r.cancel();
        r.run(1);
        r.everythingDriveStill();
        double at = r.fwdMm;
        r.run(2);
        r.check(Math.abs(r.fwdMm - at) < 3 && at - f > -190, "back-off went on after Back");
        r.check(r.lift > 600, "Back should also cancel the move to FLOOR, lift " + r.lift);
        r.s.pad1.left_stick_y = -1;
        r.run(1);
        r.check(r.fwdMm > at + 100, "sticks should work again after Back");
    }
}
