import static ftcsim.Sim.*;

/** Collecting, counting, full, wrong colour, spit, unjam, X, and the ball sensors failing. */
public class IntakeTest {
    private static Pretend playing(boolean red) throws Exception {
        Pretend p = Pretend.teleop(red);
        p.play().run(0.3);
        return p;
    }

    private static void rt(Pretend p, double v) { p.s.pad1.right_trigger = (float) v; }

    public void holdingCollectRunsIntakeAndRampWithTheGateShut() throws Exception {
        Pretend p = playing(true);
        rt(p, 1);
        p.run(0.5);
        near(p.phys("intake"), 2800, 150, "RT: intake counts/s, + collects");
        near(p.phys("ramp"), 0.35 * 2800, 100, "RT: ramp counts/s, + is up");
        check(p.gateShut(), "gate should stay shut while collecting, is at " + p.s.servo("gate").position);
        rt(p, 0);
        p.run(0.4);
        near(p.asked("intake"), 0, 1, "RT released: intake");
        check(p.asked("ramp") > 500, "ramp should run 1 s after release, asked " + p.asked("ramp") + " after 0.4 s");
        p.run(1.0);
        near(p.asked("ramp"), 0, 1, "ramp 1.4 s after release");
    }

    public void triggerHalfPulledDoesNothing() throws Exception {
        Pretend p = playing(true);
        rt(p, 0.3);
        p.s.pad1.left_trigger = 0.3f;
        p.run(0.5);
        near(p.asked("intake"), 0, 1, "triggers at 0.3: intake");
        near(p.asked("ramp"), 0, 1, "triggers at 0.3: ramp");
    }

    public void ballsAreCountedInOrderWithOneBlipEach() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = playing(red);
            p.collect("P");
            check(p.count() == 1 && p.queue().equals("P"), "after one POLLEN the screen says balls '" + p.say("balls") + "'");
            check(p.say("rumble").equals("1 short"), "rumble after ball 1: " + p.say("rumble"));
            p.collect(red ? "R" : "B");
            check(p.count() == 2 && p.queue().equals("PN"), "after POLLEN then own NECTAR the screen says balls '" + p.say("balls") + "'");
            check(p.say("rumble").equals("2 short"), "rumble after ball 2: " + p.say("rumble"));
        }
    }

    public void aBallThatStaysInFrontOfTheSensorCountsOnce() throws Exception {
        Pretend p = playing(true);
        rt(p, 1);
        p.run(0.2);
        p.colourStuck = "near";
        p.run(3);
        check(p.count() == 1, "colour sensor reading near for 3 s should count 1, counted " + p.count());
    }

    /** Offers one ball and returns how long the intake then ran backwards. */
    private static double reverseAfter(Pretend p, char kind) {
        p.offer(kind);
        double back = 0;
        for (int i = 0; i < 100; i++) {
            p.run(0.02);
            if (p.asked("intake") < -100) back += 0.02;
        }
        return back;
    }

    public void fourthPollenFillsItByTheFullBeam() throws Exception {
        Pretend p = playing(true);
        p.collect("PPP");
        check(p.count() == 3 && p.say("full").equals("no"), "three POLLEN: " + p.say("balls") + " full " + p.say("full"));
        rt(p, 1);
        double back = reverseAfter(p, 'P');
        near(back, 0.25, 0.05, "seconds the intake reversed once full");
        check(p.count() == 4 && p.say("full").equals("yes"), "after the 4th POLLEN: balls " + p.say("balls") + " full " + p.say("full"));
        check(p.say("rumble").equals("1 long"), "full should give 1 long rumble, gave " + p.say("rumble"));
        check(!p.say("warn").contains("FULL BEAM"), "three were counted, so no FULL BEAM warning: " + p.say("warn"));
        near(p.asked("intake"), 0, 1, "intake while RT held and full");
        near(p.asked("ramp"), 0, 1, "ramp 2 s after full");
        check(p.balls.size() == 4 && p.ejected == 0, "all 4 should stay aboard: aboard " + p.balls.size() + ", thrown out " + p.ejected);
        rt(p, 0);
        p.run(0.2);
        rt(p, 1);
        p.run(0.3);
        near(p.asked("intake"), 0, 1, "pulling RT again while full must not run the intake");
    }

    public void twoNectarFillItAndBothStayAboard() throws Exception {
        Pretend p = playing(false);
        p.collect("B");
        rt(p, 1);
        p.offer('B');
        double back = 0, ramp = 0;
        for (int i = 0; i < 100; i++) {
            p.run(0.02);
            if (p.asked("intake") < -100) back += 0.02;
            if (p.say("full").equals("yes") && p.asked("ramp") > 100) ramp += 0.02;
        }
        near(back, 0.30, 0.05, "seconds the intake reversed, full with 2 NECTAR");
        check(p.say("full").equals("yes") && p.queue().equals("NN"), "two NECTAR: balls " + p.say("balls") + " full " + p.say("full"));
        check(ramp >= 0.3 && ramp <= 0.8, "ramp should run about 0.4 s after full (with the eject), ran " + ramp);
        check(p.balls.size() == 2 && p.ejected == 0, "both NECTAR should stay aboard: " + p.balls.size());
    }

    public void aBallCrossingTheFullBeamBrieflyDoesNothing() throws Exception {
        Pretend p = playing(true);
        rt(p, 1);
        p.fullBeamStuck = true;
        p.run(0.1);
        p.fullBeamStuck = null;
        p.run(0.5);
        check(p.say("full").equals("no") && p.asked("intake") > 2000, "a 0.1 s crossing made it full: " + p.say("balls") + " intake " + p.asked("intake"));
    }

    public void lettingGoInTheMiddleOfTheFullEjectStillStopsTheIntake() throws Exception {
        Pretend p = playing(true);
        p.collect("PPP");
        rt(p, 1);
        p.offer('P');
        check(p.until(3, () -> p.asked("intake") < -100), "never ejected");
        rt(p, 0);
        for (int i = 0; i < 60; i++) {
            p.run(0.02);
            check(p.asked("intake") <= 1, "intake ran forward while full");
        }
        near(p.asked("intake"), 0, 1, "intake 1.2 s after letting go mid-eject");
        check(p.say("full").equals("yes"), "still full");
    }

    public void theOpponentsNectarIsThrownBackOutAndNotCounted() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = playing(red);
            rt(p, 1);
            p.offer(red ? 'B' : 'R');
            check(p.until(3, () -> p.asked("ramp") < -100), (red ? "red" : "blue") + ": the opponent's NECTAR did not reverse the ramp, balls " + p.say("balls"));
            check(p.asked("intake") < -100, "intake should reverse too");
            double back = 0;
            while (p.asked("ramp") < -100 && back < 3) { p.run(0.02); back += 0.02; }
            near(back, 0.6, 0.08, "seconds reversing for the wrong colour");
            check(p.count() == 0, "the opponent's ball was counted: " + p.say("balls"));
            check(p.ejected == 1, "it should be out of the robot");
            check(p.say("rumble").equals("2 long") && p.say("warn").contains("WRONG COLOUR"), "rumble " + p.say("rumble") + ", warn " + p.say("warn"));
        }
    }

    public void spitReversesBothAndOnlyALongHoldEmptiesTheCount() throws Exception {
        Pretend p = playing(true);
        p.collect("PP");
        p.s.pad1.left_trigger = 1;
        p.run(0.5);
        check(p.phys("intake") < -2000 && p.phys("ramp") < -1000, "LT: intake " + p.phys("intake") + " ramp " + p.phys("ramp") + ", both should reverse");
        check(p.gateShut(), "gate shut while spitting");
        p.s.pad1.left_trigger = 0;
        p.run(0.3);
        check(p.count() == 2, "a 0.5 s tap emptied the count: " + p.say("balls"));
        near(p.asked("intake"), 0, 1, "LT released: intake");
        near(p.asked("ramp"), 0, 1, "LT released: ramp");
        p.s.pad1.left_trigger = 1;
        p.run(1.8);
        check(p.count() == 0, "LT held 1.8 s should empty the count: " + p.say("balls"));
    }

    public void spitWinsOverCollectUnjamAndFire() throws Exception {
        Pretend p = playing(true);
        p.s.pad1.left_trigger = 1;
        rt(p, 1);
        p.s.pad1.b = p.s.pad1.right_bumper = true;
        p.run(1);
        check(p.asked("intake") < -2000 && p.asked("ramp") < -1000, "LT with RT, B, RB: intake " + p.asked("intake") + " ramp " + p.asked("ramp"));
        check(p.gateShut(), "gate must be shut");
    }

    public void unjamBacksTheRampAndTurnsTheFlywheelBackOnlyOnceStopped() throws Exception {
        Pretend p = playing(true);
        p.press(g -> g.dpad_up = true, g -> g.dpad_up = false);
        if (p.say("idle").equals("off")) p.press(g -> g.dpad_up = true, g -> g.dpad_up = false);
        p.run(2);
        check(p.rpm() > 2200, "idle should have the wheel at speed, " + (int) p.rpm());
        p.s.pad1.b = p.s.pad1.right_bumper = true;
        boolean back = false;
        for (int i = 0; i < 400; i++) {
            p.run(0.02);
            check(p.gateShut(), "gate open during unjam (B wins over RB)");
            if (p.asked("flywheelRight") < -1 || p.asked("flywheelLeft") < -1) {
                check(back || p.rpm() < 200, "flywheel driven backwards while still at " + (int) p.rpm() + " rpm");
                back = true;
            }
            check(p.asked("flywheelRight") <= 1 || p.rpm() < 200, "flywheel driven forwards during unjam");
        }
        check(back, "flywheel never turned back");
        near(p.asked("ramp"), -0.3 * 2800, 100, "unjam ramp");
        near(p.asked("intake"), 0, 1, "unjam intake");
        p.s.pad1.b = p.s.pad1.right_bumper = false;
        p.run(0.2);
        near(p.asked("ramp"), 0, 1, "ramp after B released");
        check(p.asked("flywheelRight") >= 0, "flywheel still backwards after B released");
    }

    public void xStopsAllAndIgnoresHeldButtonsUntilReleased() throws Exception {
        Pretend p = playing(true);
        p.press(g -> g.dpad_up = true, g -> g.dpad_up = false);
        rt(p, 1);
        p.run(1);
        p.press(g -> g.x = true, g -> g.x = false);
        p.run(1.5);
        p.allStill("after X with RT still held");
        check(p.say("idle").equals("off"), "X should turn idle off, screen says " + p.say("idle"));
        rt(p, 0);
        p.run(0.2);
        rt(p, 1);
        p.run(0.5);
        check(p.asked("intake") > 2000, "RT pulled afresh after X should collect again");
    }

    public void xDuringFireShutsTheGateAndStaysShutWhileFireIsHeld() throws Exception {
        Pretend p = playing(true);
        p.collect("PPPP");
        p.s.pad1.right_bumper = true;
        check(p.until(5, p::gateOpen), "never fired");
        p.s.pad1.x = true;
        p.run(0.35);                                 // the ramp backs off first
        check(p.gateShut() && p.pinched.isEmpty(), "X did not shut the gate cleanly: " + p.pinched);
        p.s.pad1.x = false;
        p.run(2);
        check(p.gateShut() && p.asked("ramp") == 0 && p.asked("flywheelRight") == 0, "RB still held after X must be ignored");
    }

    public void stalledIntakeIsStoppedUntilTheButtonIsPulledAgain() throws Exception {
        stalls("intake", "INTAKE STALL");
    }

    public void stalledRampIsStoppedUntilTheButtonIsPulledAgain() throws Exception {
        stalls("ramp", "RAMP STALL");
    }

    private static void stalls(String motor, String warn) throws Exception {
        for (int dead = 0; dead < 2; dead++) {       // stalled, and then only its encoder dead
            Pretend p = playing(true);
            if (dead == 0) p.s.motor(motor).load = 1;
            else p.s.motor(motor).encoderUnplugged = true;
            rt(p, 1);
            p.run(0.6);
            check(p.asked(motor) > 0, motor + " cut after only 0.6 s");
            p.run(1.0);
            near(p.asked(motor), 0, 1, motor + (dead == 0 ? " stalled" : " encoder dead") + " for 1.6 s: should be off");
            check(p.say("warn").contains(warn), "warn should say " + warn + ": " + p.say("warn"));
            rt(p, 0);
            p.run(1.5);
            p.s.motor(motor).load = 0;
            p.s.motor(motor).encoderUnplugged = false;
            rt(p, 1);
            p.run(0.5);
            check(p.asked(motor) > 0, motor + " should run again after release and pull");
        }
    }

    public void ignoringSensorsStopsCountingFullAndEject() throws Exception {
        Pretend p = playing(true);
        p.press(g -> g.back = true, g -> g.back = false);
        p.fullBeamStuck = true;
        rt(p, 1);
        p.offer('B');
        p.run(2);
        check(p.count() == 0 && p.say("full").equals("no"), "ignoring sensors: balls " + p.say("balls") + " full " + p.say("full"));
        check(p.asked("intake") > 2000 && p.asked("ramp") > 500, "ignoring sensors: collect should just run, intake " + p.asked("intake"));
        check(!p.say("warn").contains("BEAM"), "no beam warnings when ignoring: " + p.say("warn"));
        rt(p, 0);
        p.press(g -> g.back = true, g -> g.back = false);
        check(p.say("sensors").equals("on"), "Back again should turn sensors on: " + p.say("sensors"));
    }

    public void fullBeamStuckBlockedClaimsFullOnlyWhenCollectingAndSaysSo() throws Exception {
        Pretend p = playing(true);
        p.fullBeamStuck = true;
        p.run(4);
        check(p.count() == 0, "a blocked beam while idle counted balls: " + p.say("balls"));
        rt(p, 1);
        p.run(1);
        check(p.count() == 4 && p.say("full").equals("yes") && p.say("warn").contains("FULL BEAM"),
                "full beam stuck: balls " + p.say("balls") + " full " + p.say("full") + " warn " + p.say("warn"));
    }

    public void fullBeamStuckClearOnlyMissesTheFourthBall() throws Exception {
        Pretend p = playing(true);
        p.fullBeamStuck = false;
        p.collect("PPPP");
        check(p.count() == 3, "with the full beam dead the 4th is not counted: " + p.say("balls"));
    }

    public void colourSensorDeadOrUnpluggedLeavesTheFullBeamToStopTheIntake() throws Exception {
        for (int unplugged = 0; unplugged < 2; unplugged++) {
            Pretend p = playing(true);
            if (unplugged == 1) p.s.color("colour").unplugged = true;
            else p.colourStuck = "far";
            p.collect("PPP");
            check(p.count() == 0, "a dead colour sensor counted " + p.say("balls"));
            rt(p, 1);
            p.offer('P');
            p.run(2);
            check(p.count() == 4 && p.say("full").equals("yes") && p.asked("intake") == 0,
                    "full beam should still stop it: " + p.say("balls") + " intake " + p.asked("intake"));
        }
    }

    public void gateBeamBlockedWithNothingAboardIsFlaggedAfterThreeSeconds() throws Exception {
        Pretend p = playing(true);
        p.gateBeamStuck = true;
        p.run(2.5);
        check(!p.say("warn").contains("GATE BEAM"), "GATE BEAM flagged before 3 s");
        p.run(1.0);
        check(p.say("warn").contains("GATE BEAM"), "gate beam blocked 3.5 s with count 0, warn: '" + p.say("warn") + "'");
    }

    public void ballsAboardDoNotRaiseBeamWarnings() throws Exception {
        Pretend p = playing(true);
        p.collect("PPPP");
        p.run(5);
        check(!p.say("warn").contains("BEAM"), "4 balls resting on both beams raised: " + p.say("warn"));
        check(p.say("beams").startsWith("gate blocked, full "), "screen beams: " + p.say("beams"));
    }


    public void theOpponentsNectarIsNotTakenAgainWhileRtStaysDown() throws Exception {
        for (boolean red : new boolean[] {true, false}) {
            Pretend p = playing(red);
            rt(p, 1);
            p.offer(red ? 'B' : 'R');
            int ejects = 0, forwardAfter = 0;
            boolean back = false;
            for (int i = 0; i < 250; i++) {
                p.run(0.02);
                boolean now = p.asked("intake") < -100;
                if (now && !back) ejects++;
                if (!now && ejects > 0 && p.asked("intake") > 1) forwardAfter++;
                back = now;
            }
            check(ejects == 1 && forwardAfter == 0, "RT held 5 s: " + ejects + " ejects, intake ran forward again for " + forwardAfter + " loops");
            rt(p, 0);
            p.run(0.2);
            p.collect("P");
            check(p.count() == 1, "after letting go and pulling again it should collect: " + p.say("balls"));
        }
    }

    public void theRampFinishesAfterFullEvenIfRtIsLetGo() throws Exception {
        Pretend p = playing(false);
        p.collect("B");
        rt(p, 1);
        p.offer('B');
        check(p.until(3, () -> p.asked("intake") < -100), "never full");
        rt(p, 0);
        double ramp = 0;
        for (int i = 0; i < 80; i++) {
            p.run(0.02);
            if (p.asked("ramp") > 100 && p.asked("intake") >= -100) ramp += 0.02;
        }
        check(ramp >= 0.33, "ramp should still run its 0.4 s after the eject, ran " + ramp);
    }

    public void gamepadRumblesOncePerEventOnBoth() throws Exception {
        Pretend p = playing(true);
        p.collect("P");
        check(p.buzz1.size() == 1 && p.buzz2.equals(p.buzz1), "one ball: rumbles " + p.buzz1.size() + " and " + p.buzz2.size());
        rt(p, 1);
        p.offer('B');
        p.run(4);
        check(p.buzz1.size() == 2 && p.buzz2.equals(p.buzz1), "wrong colour: rumbles " + p.buzz1.size() + " and " + p.buzz2.size());
    }
}
