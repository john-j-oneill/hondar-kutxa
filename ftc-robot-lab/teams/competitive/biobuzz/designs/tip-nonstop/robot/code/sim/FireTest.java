import static ftcsim.Sim.*;

/** Firing, the flywheel's speed and its failures. */
public class FireTest {
    private static Pretend playing() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play().run(0.3);
        return p;
    }

    private static Pretend loaded(String kinds) throws Exception {
        Pretend p = playing();
        p.collect(kinds);
        return p;
    }

    private static void rb(Pretend p, boolean v) { p.s.pad1.right_bumper = v; }

    private static void clean(Pretend p) {
        check(p.openWhileSlow.isEmpty(), "gate open with the wheel not at speed: " + p.openWhileSlow);
    }

    public void fourBallsAreFiredOneAtATimeAtSpeed() throws Exception {
        Pretend p = loaded("PPPP");
        rb(p, true);
        for (int i = 0; i < 500; i++) {
            p.run(0.02);
            if (p.gateOpen()) check(p.asked("ramp") <= 0.5 * 2800 + 1, "ramp over half power with the gate open: " + p.asked("ramp"));
            if (p.thrown == 4) break;
        }
        p.run(0.1);
        check(p.thrown == 4, "should fire 4 balls in 10 s, fired " + p.thrown);
        check(p.count() == 0, "count after 4 shots: " + p.say("balls"));
        check(p.openRpm.size() == 4, "one gate opening per ball; openings at rpm " + p.openRpm);
        for (double v : p.throwRpm) near(v, 2370, 2370 * 0.045, "wheel rpm as a ball left");
        clean(p);
    }

    public void closingOnTheDipNeverMeetsTheNextBall() throws Exception {
        for (String load : new String[] {"PPPP", "RR", "PPR", "RPP", "PRP"}) {
            Pretend p = loaded(load);
            rb(p, true);
            p.run(10);
            check(p.count() == 0, load + ": did not fire all, " + p.say("balls"));
            check(p.pinched.isEmpty(), load + ": the gate closed onto a ball: " + p.pinched);
        }
    }

    public void aRampThatNeverTurnsIsCalledAStallNotAMissedShot() throws Exception {
        Pretend p = loaded("PP");
        p.s.motor("ramp").load = 1;
        rb(p, true);
        check(p.until(5, p::gateOpen), "never opened");
        p.run(1.2);
        check(p.say("warn").contains("RAMP STALL") && !p.say("warn").contains("NO DIP"), "warn should say RAMP STALL, not NO DIP: " + p.say("warn"));
        check(p.gateShut() || p.asked("ramp") == 0, "still feeding a stalled ramp");
        for (int i = 0; i < 150; i++) {
            p.run(0.02);
            near(p.asked("ramp"), 0, 1, "stalled ramp while RB is still held");
        }
        check(p.count() == 2, "count changed: " + p.say("balls"));
        rb(p, false);
        p.run(1.5);
        p.s.motor("ramp").load = 0;
        rb(p, true);
        p.run(6);
        check(p.thrown == 2, "after releasing RB it should feed again: fired " + p.thrown);
    }

    public void theGateWaitsForSpinUpFromRest() throws Exception {
        Pretend p = loaded("PP");
        near(p.asked("flywheelRight"), 0, 1, "flywheel before fire with idle off");
        rb(p, true);
        check(p.until(5, () -> !p.openRpm.isEmpty()), "never opened");
        near(p.openRpm.get(0), 2370, 2370 * 0.035, "rpm when the gate first opened (3% rule)");
    }

    public void theDipClosesTheGateAndStopsTheRamp() throws Exception {
        Pretend p = loaded("PP");
        rb(p, true);
        check(p.until(5, () -> p.thrown == 1), "no first shot");
        p.run(0.06);
        check(p.gateShut(), "gate still open 0.06 s after the ball left");
        near(p.asked("ramp"), 0, 1, "ramp just after the shot");
        check(p.count() == 1, "count after one shot: " + p.say("balls"));
    }

    public void lettingGoInTheMiddleOfAFeedFinishesThatShotOnly() throws Exception {
        Pretend p = loaded("PPPP");
        rb(p, true);
        check(p.until(5, p::gateOpen), "never opened");
        rb(p, false);
        p.run(3);
        check(p.thrown == 1 && p.count() == 3, "RB let go during a feed: fired " + p.thrown + ", count " + p.say("balls"));
        check(p.gateShut() && p.asked("ramp") == 0 && p.asked("intake") == 0, "not stopped afterwards");
        check(p.pinched.isEmpty(), "" + p.pinched);
    }

    public void aTapOfFireNeverOpensTheGate() throws Exception {
        Pretend p = loaded("PP");
        rb(p, true);
        p.run(0.1);
        rb(p, false);
        p.run(2);
        check(p.openRpm.isEmpty() && p.thrown == 0, "a 0.1 s tap fired");
        rb(p, true);
        p.run(5);
        check(p.thrown == 2, "held, it should fire: " + p.thrown);
    }

    public void noDipInOneSecondClosesTheGateAndKeepsTheCount() throws Exception {
        Pretend p = loaded("PP");
        p.jammed = true;
        rb(p, true);
        check(p.until(5, p::gateOpen), "never opened");
        double open = 0;
        while (p.gateOpen() && open < 3) { p.run(0.02); open += 0.02; }
        near(open, 1.0, 0.1, "seconds the gate stayed open with no dip");
        near(p.asked("ramp"), 0, 1, "ramp after NO DIP");
        check(p.count() == 2 && p.say("warn").contains("NO DIP"), "balls " + p.say("balls") + " warn " + p.say("warn"));
    }

    public void aStalledFlywheelNeverOpensTheGateWhateverIsPressed() throws Exception {
        Pretend p = loaded("PPPP");
        p.s.motor("flywheelLeft").load = 1;
        rb(p, true);
        for (int i = 0; i < 600; i++) {
            if (i == 100) p.s.pad1.b = true;
            if (i == 150) p.s.pad1.b = false;
            if (i == 200) p.s.pad1.left_trigger = 1;
            if (i == 250) p.s.pad1.left_trigger = 0;
            if (i == 300) p.s.pad1.right_trigger = 1;
            if (i == 350) p.s.pad1.a = true;
            if (i == 400) p.s.pad1.x = true;
            p.run(0.02);
            check(p.gateShut(), "gate opened with the flywheel stalled");
        }
        p.s.pad1.x = p.s.pad1.a = false;
        p.s.pad1.right_bumper = false;
        p.s.pad1.right_trigger = 0;
        p.s.pad1.right_stick_x = 0.3f;
        p.run(0.2);
        p.s.pad1.right_stick_x = 0;
        p.s.motor("flywheelLeft").load = 0;
        p.run(0.5);
        rb(p, true);
        p.run(8);
        check(!p.openRpm.isEmpty(), "with the wheel freed, RB pressed afresh should open the gate, or the block above proved nothing");
    }

    public void gateBeamStuckEitherWayDoesNotStopFiring() throws Exception {
        for (boolean stuck : new boolean[] {true, false}) {
            Pretend p = loaded("PPPP");
            p.gateBeamStuck = stuck;                 // an unplugged beam reads clear (assumed)
            rb(p, true);
            p.run(10);
            check(p.thrown == 4 && p.count() == 0, "gate beam stuck " + (stuck ? "blocked" : "clear") + ": fired " + p.thrown + ", count " + p.say("balls"));
        }
    }

    public void firingWorksWhileIgnoringSensors() throws Exception {
        Pretend p = loaded("PP");
        p.press(g -> g.back = true, g -> g.back = false);
        rb(p, true);
        p.run(6);
        check(p.thrown == 2 && p.count() == 0, "ignoring sensors: fired " + p.thrown + ", count " + p.say("balls"));
    }

    public void collectAndFireTogetherMeansFire() throws Exception {
        Pretend p = loaded("PP");
        p.s.pad1.right_trigger = 1;
        rb(p, true);
        p.run(6);
        check(p.thrown == 2, "RB with RT: fired " + p.thrown);
        clean(p);
    }

    private static int target(Pretend p) { return Integer.parseInt(p.say("target")); }

    private static void tap(Pretend p, String button) {
        java.util.function.BiConsumer<com.qualcomm.robotcore.hardware.Gamepad, Boolean> set = (g, v) -> {
            if (button.equals("y")) g.y = v;
            if (button.equals("left")) g.dpad_left = v;
            if (button.equals("right")) g.dpad_right = v;
            if (button.equals("up")) g.dpad_up = v;
            if (button.equals("down")) g.dpad_down = v;
        };
        set.accept(p.s.pad1, true);
        p.run(0.1);
        set.accept(p.s.pad1, false);
        p.run(0.1);
    }

    private static void idleOn(Pretend p) {
        if (p.say("idle").equals("off")) tap(p, "up");
        check(p.say("idle").equals("on"), "idle on: " + p.say("idle"));
    }

    public void targetsWallShotTrimAndLimits() throws Exception {
        Pretend p = playing();
        idleOn(p);
        p.run(2);
        check(target(p) == 2370, "normal target " + target(p) + ", should be 2370");
        near(p.rpm(), 2370, 70, "wheel rpm idling");
        tap(p, "y");
        p.run(1.5);
        check(target(p) == 2280 && p.say("shot").equals("wall"), "wall shot target " + target(p) + " shot " + p.say("shot"));
        near(p.rpm(), 2280, 70, "wheel rpm for the wall shot");
        tap(p, "y");
        check(target(p) == 2370 && p.say("shot").equals("normal"), "Y again: " + target(p));
        tap(p, "right");
        check(target(p) == 2395, "one trim up: " + target(p));
        tap(p, "left");
        tap(p, "left");
        check(target(p) == 2345, "trim down twice from 2395: " + target(p));
        for (int i = 0; i < 20; i++) tap(p, "right");
        check(target(p) == 2700, "trim upper limit: " + target(p));
        for (int i = 0; i < 40; i++) tap(p, "left");
        check(target(p) == 2100, "trim lower limit: " + target(p));
    }

    public void heldButtonsActOnce() throws Exception {
        Pretend p = playing();
        p.s.pad1.dpad_right = true;
        p.s.pad1.y = true;
        p.run(1);
        check(target(p) == 2305, "Y and D-pad right held 1 s should act once each (2280 + 25): " + target(p));
    }

    public void bothMotorsAlwaysGetTheSamePowerAndTheSameDirection() throws Exception {
        Pretend p = loaded("PPPP");
        rb(p, true);
        for (int i = 0; i < 300; i++) {
            p.run(0.02);
            near(p.asked("flywheelLeft"), p.asked("flywheelRight"), 30, "physical drive of the two flywheel motors (they are geared together)");
        }
        check(p.wheel > 1000, "flywheel is not turning the launching way: " + p.wheel);
    }

    public void idleOffLetsTheWheelCoast() throws Exception {
        Pretend p = playing();
        idleOn(p);
        p.run(2);
        tap(p, "up");
        check(p.say("idle").equals("off"), "idle off: " + p.say("idle"));
        near(p.asked("flywheelRight"), 0, 1, "power with idle off");
        check(!p.s.motor("flywheelLeft").brake && !p.s.motor("flywheelRight").brake, "flywheel motors must be FLOAT, not BRAKE");
    }

    public void oneDeadFlywheelMotorStillReachesSpeedAndFires() throws Exception {
        for (boolean left : new boolean[] {true, false}) {
            Pretend p = loaded("PP");
            if (left) p.leftFlyDead = true; else p.rightFlyDead = true;
            rb(p, true);
            p.run(8);
            check(p.thrown == 2, "one motor dead: fired " + p.thrown);
            clean(p);
        }
    }

    public void aDeadEncoderOnEitherSideIsFlaggedAtOnceAndNeverOverspeeds() throws Exception {
        for (boolean left : new boolean[] {true, false})
            for (boolean spinning : new boolean[] {false, true}) {
                String dead = left ? "flywheelLeft" : "flywheelRight", what = dead + (spinning ? " dies at speed" : " dead from rest");
                Pretend p = loaded("PP");
                if (!left) tap(p, "down");                       // use the right one, then lose it
                if (spinning) { idleOn(p); p.run(2); }
                p.s.motor(dead).encoderUnplugged = true;
                if (!spinning) rb(p, true);
                double peak = 0;
                for (int i = 0; i < 75; i++) {
                    p.run(0.02);
                    peak = Math.max(peak, p.rpm());
                }
                check(p.say("warn").contains("FLY ENCODER?"), what + ": no warning within 1.5 s: " + p.say("warn"));
                for (int press = 0; press < 3; press++) {        // and again on every new press
                    rb(p, false);
                    p.run(0.3);
                    rb(p, true);
                    for (int i = 0; i < 75; i++) {
                        p.run(0.02);
                        peak = Math.max(peak, p.rpm());
                    }
                }
                check(peak < 2800, what + ": the wheel reached " + (int) peak + " rpm, must stay under 2800");
                check(p.thrown == 0 && p.gateShut(), what + ": fed without a speed reading");
                near(p.rpm(), 2370, 150, what + ": open-loop speed");
                tap(p, "down");
                p.run(5);
                check(p.thrown == 2, what + ": after swapping encoder it should fire: " + p.thrown);
                for (double v : p.throwRpm) near(v, 2370, 110, "rpm on the good encoder");
            }
    }

    public void bothEncodersDeadNeverOpensTheGate() throws Exception {
        Pretend p = loaded("PP");
        p.s.motor("flywheelLeft").encoderUnplugged = p.s.motor("flywheelRight").encoderUnplugged = true;
        rb(p, true);
        for (int i = 0; i < 300; i++) {
            p.run(0.02);
            check(p.gateShut(), "gate opened with no flywheel encoder");
        }
    }

    public void encoderFailingDuringAFeedShutsTheGate() throws Exception {
        Pretend p = loaded("PPPP");
        p.jammed = true;
        rb(p, true);
        check(p.until(5, p::gateOpen), "never opened");
        p.s.motor("flywheelLeft").encoderUnplugged = true;
        p.run(0.35);
        check(p.gateShut(), "gate still open 0.35 s after the encoder died");
        check(p.count() == 4, "a fall to 0 rpm is a dead encoder, not a shot: " + p.say("balls"));
        p.run(1.5);
        for (int i = 0; i < 150; i++) {
            p.run(0.02);
            check(p.gateShut(), "gate opened again with the encoder dead");
        }
    }


    public void aStuckWheelIsCutUntilRbIsUpAndIdleOff() throws Exception {
        Pretend p = loaded("PP");
        p.s.motor("flywheelLeft").load = p.s.motor("flywheelRight").load = 1;
        rb(p, true);
        p.run(0.5);
        check(p.asked("flywheelRight") > 500, "the wheel should be trying: " + p.asked("flywheelRight"));
        p.run(1.1);
        near(p.asked("flywheelLeft"), 0, 1, "power into a stuck wheel after 1.6 s");
        near(p.asked("flywheelRight"), 0, 1, "power into a stuck wheel after 1.6 s");
        check(p.say("warn").contains("FLY STUCK") && !p.say("warn").contains("ENCODER"), "warn " + p.say("warn"));
        for (int i = 0; i < 200; i++) {
            p.run(0.02);
            near(p.asked("flywheelRight"), 0, 1, "still stuck with RB held");
        }
        rb(p, false);
        p.s.motor("flywheelLeft").load = p.s.motor("flywheelRight").load = 0;
        p.run(0.3);
        rb(p, true);
        p.run(5);
        check(p.thrown == 2, "freed, RB up and pressed again should fire: " + p.thrown);
    }

    // ---- the gate must never come down on a ball, and the count must stay true

    private static final String[] STOPS = {"RB let go", "X", "B", "LT", "A", "HIVE moving", "wall shot", "trim"};

    private static void stop(Pretend p, String what) {
        switch (what) {
            case "RB let go": rb(p, false); p.run(0.1); break;
            case "X": p.s.pad1.x = true; p.run(0.1); p.s.pad1.x = false; break;
            case "B": p.s.pad1.b = true; p.run(0.1); p.s.pad1.b = false; break;
            case "LT": p.s.pad1.left_trigger = 1; p.run(0.1); p.s.pad1.left_trigger = 0; break;
            case "A": p.s.pad1.a = true; p.run(0.1); p.s.pad1.a = false; break;
            case "HIVE moving": p.tip(true); p.run(0.1); break;
            case "wall shot": p.s.pad1.y = true; p.run(0.1); p.s.pad1.y = false; break;
            default: p.s.pad1.dpad_right = true; p.run(0.1); p.s.pad1.dpad_right = false;
        }
    }

    private static void sameAsAboard(Pretend p, String what) {
        check(p.pinched.isEmpty(), what + ": " + p.pinched);
        check(p.count() == p.balls.size(), what + ": the screen says " + p.say("balls") + " but " + p.balls.size() + " are aboard");
    }

    private static void stopped(String kinds, boolean big) throws Exception {
        for (String how : STOPS)
            for (int ball = 0; ball < 2; ball++)                      // during the first shot, and the second
                for (double after : new double[] {0.02, 0.06, 0.10, 0.12, 0.14}) {
                    Pretend p = playing();
                    p.big = big;
                    p.collect(kinds);
                    String what = (big ? "big " : "small ") + kinds + ", " + how + " " + after + " s into feed " + (ball + 1);
                    check(p.count() == kinds.length(), what + ": loading gave " + p.say("balls"));
                    rb(p, true);
                    final int n = ball;
                    check(p.until(8, () -> p.openRpm.size() == n + 1), what + ": feed never started, " + p.say("balls") + " " + p.say("aim"));
                    p.run(after);
                    stop(p, how);
                    p.run(1.5);
                    sameAsAboard(p, what);
                    // clear whatever the stop left, then fire the rest
                    rb(p, false);
                    if (how.equals("HIVE moving")) p.tip(true);
                    p.s.pad1.right_stick_x = 0.3f;
                    p.run(0.1);
                    p.s.pad1.right_stick_x = 0;
                    p.run(1);
                    rb(p, true);
                    p.run(9);
                    sameAsAboard(p, what + ", then fire again");
                    check(p.balls.isEmpty(), what + ": the next volley left " + p.balls.size() + " aboard");
                }
    }

    public void noStopClosesTheGateOnASmallPollen() throws Exception { stopped("PPPP", false); }

    public void noStopClosesTheGateOnABigPollen() throws Exception { stopped("PPPP", true); }

    public void noStopClosesTheGateOnASmallNectar() throws Exception { stopped("RR", false); }

    public void noStopClosesTheGateOnABigNectar() throws Exception { stopped("RR", true); }

    public void aShotThatLandsJustAfterTheGateClosesIsCountedOnce() throws Exception {
        for (double late : new double[] {0.04, 0.12}) {
            Pretend p = loaded("PPPP");
            p.jammed = true;
            rb(p, true);
            check(p.until(8, p::gateOpen), "never opened");
            check(p.until(2, p::gateShut), "never closed");
            p.run(late);
            p.fling();
            p.run(0.04);
            check(p.count() == 3, "dip " + late + " s after the gate closed: count " + p.say("balls"));
            rb(p, false);
        }
        Pretend p = loaded("PPPP");
        p.jammed = true;
        rb(p, true);
        check(p.until(8, p::gateOpen), "never opened");
        check(p.until(2, p::gateShut), "never closed");
        rb(p, false);
        p.run(0.5);
        p.wheel *= 0.9;                              // something brushes the wheel long after
        p.run(0.2);
        check(p.count() == 4, "a dip half a second after the gate closed is no shot: " + p.say("balls"));
    }

    public void collectingAgainAfterOneShotDoesNotCountTheFourthBallTwice() throws Exception {
        Pretend p = loaded("PPPP");                  // the 4th was counted by the full beam, never by the colour sensor
        rb(p, true);
        check(p.until(8, () -> !p.openRpm.isEmpty()), "never opened");
        rb(p, false);
        p.run(2);
        p.s.pad1.right_trigger = 1;
        p.run(2);
        p.s.pad1.right_trigger = 0;
        p.run(1.5);
        check(p.count() == p.balls.size() && p.count() == 3, "3 aboard, screen says " + p.say("balls"));
    }

    public void theFourthPollenIsFetchedEvenIfItIsOffTheBeam() throws Exception {
        Pretend p = loaded("PPPP");
        p.balls.sort((a, b) -> Double.compare(b.s, a.s));
        p.balls.get(3).s = -60;
        rb(p, true);
        p.run(10);
        check(p.thrown == 4 && p.count() == 0, "4th ball off the beam: fired " + p.thrown + ", count " + p.say("balls"));
    }

    public void refusingToShootRumblesOncePerPress() throws Exception {
        for (String why : new String[] {"stuck", "encoder"}) {
            Pretend p = loaded("PP");
            if (why.equals("stuck")) p.s.motor("flywheelLeft").load = p.s.motor("flywheelRight").load = 1;
            else p.s.motor("flywheelLeft").encoderUnplugged = true;
            int before = p.buzz1.size();
            rb(p, true);
            p.run(3);
            check(p.buzz1.size() == before + 1 && p.say("rumble").equals("refused"), why + ": " + (p.buzz1.size() - before) + " rumbles, last " + p.say("rumble"));
            rb(p, false);
            p.run(0.3);
            rb(p, true);
            p.run(2);
            check(p.buzz1.size() == before + 2 && p.buzz2.size() == p.buzz1.size(), why + ", second press: " + (p.buzz1.size() - before) + " and pad 2 " + p.buzz2.size());
        }
        Pretend p = loaded("PP");
        int before = p.buzz1.size();
        rb(p, true);
        for (int i = 0; i < 300; i++) {
            p.run(0.02);
            check(!p.say("rumble").equals("refused"), "an ordinary volley was rumbled as refused");
        }
        check(p.thrown == 2 && p.buzz1.size() <= before + 2, "an ordinary volley of 2: at most one rumble a shot, got " + (p.buzz1.size() - before));
    }
}
