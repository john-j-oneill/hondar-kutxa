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

    public void lettingGoInTheMiddleOfAFeedShutsTheGate() throws Exception {
        Pretend p = loaded("PPPP");
        rb(p, true);
        check(p.until(5, p::gateOpen), "never opened");
        rb(p, false);
        p.run(0.06);
        check(p.gateShut(), "gate open after RB released");
        near(p.asked("ramp"), 0, 1, "ramp after RB released");
        near(p.asked("intake"), 0, 1, "intake after RB released");
    }

    public void aTapOfFireNeverOpensTheGate() throws Exception {
        Pretend p = loaded("PP");
        rb(p, true);
        p.run(0.1);
        rb(p, false);
        p.run(2);
        check(p.openRpm.isEmpty() && p.thrown == 0, "a 0.1 s tap fired");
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

    public void deadLeftEncoderIsFlaggedAndDpadDownUsesTheRight() throws Exception {
        Pretend p = loaded("PP");
        p.s.motor("flywheelLeft").encoderUnplugged = true;
        rb(p, true);
        p.run(1.5);
        check(p.say("warn").contains("FLY ENCODER?"), "no FLY ENCODER? within 1.5 s: warn '" + p.say("warn") + "'");
        p.run(2);
        check(p.say("ready").equals("no") && p.thrown == 0 && p.gateShut(), "without an encoder the gate must stay shut");
        near(p.rpm(), 2370, 150, "open-loop speed with a dead encoder");
        tap(p, "down");
        p.run(5);
        check(p.say("encoder").equals("R"), "screen encoder: " + p.say("encoder"));
        check(p.thrown == 2, "after switching to the right encoder it should fire: " + p.thrown);
        for (double v : p.throwRpm) near(v, 2370, 110, "rpm on the right encoder");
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
        p.run(0.1);
        check(p.gateShut(), "the speed reading fell to 0: the gate should close at once");
        check(p.count() == 4, "a fall to 0 rpm is a dead encoder, not a shot: " + p.say("balls"));
        p.run(1.5);
        for (int i = 0; i < 150; i++) {
            p.run(0.02);
            check(p.gateShut(), "gate opened again with the encoder dead");
        }
    }
}
