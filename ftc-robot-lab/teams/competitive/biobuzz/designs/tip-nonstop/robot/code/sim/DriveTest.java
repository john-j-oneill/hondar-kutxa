import static ftcsim.Sim.*;

/** Sticks against wheel directions. Expected values come from where the driver stands, not from the plan's formula. */
public class DriveTest {
    static final String[] W = {"driveFL", "driveFR", "driveRL", "driveRR"};

    /** stick: forward (away from the driver), right (the driver's right), turn (clockwise). */
    private static void expect(Pretend p, double f, double r, double t, double full, String what) {
        double ax = p.red ? 1 : -1;                  // red stands at -x, so "away" is +x
        double vx = ax * f, vy = -ax * r;            // the driver's right is -y for red, +y for blue
        double h = Math.toRadians(p.psi);
        double forward = vx * Math.sin(h) - vy * Math.cos(h);      // onto the robot's front
        double right = -(vx * Math.cos(h) + vy * Math.sin(h));     // onto its right
        double[] w = {forward + right + t, forward - right - t, forward - right + t, forward + right - t};
        double big = 1;
        for (double v : w) big = Math.max(big, Math.abs(v));
        for (int i = 0; i < 4; i++)
            near(p.asked(W[i]), full * w[i] / big, 120, what + " (heading " + Math.round(p.psi) + "), " + W[i] + " counts/s, + is forward");
    }

    private static void sticks(Pretend p, double f, double r, double t) {
        p.s.pad1.left_stick_y = (float) -f;
        p.s.pad1.left_stick_x = (float) r;
        p.s.pad1.right_stick_x = (float) t;
    }

    public void eachStickAtTwoHeadingsForBothAlliances() throws Exception {
        double[][] moves = {{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}};
        String[] names = {"stick away", "stick back", "stick right", "stick left", "turn right", "turn left"};
        for (boolean red : new boolean[] {true, false})
            for (double heading : new double[] {0, 90, -135})
                for (int i = 0; i < moves.length; i++) {
                    Pretend p = Pretend.teleop(red);
                    p.play().run(0.1);
                    p.place(red ? -46 : 46, -46, heading);
                    sticks(p, moves[i][0], moves[i][1], moves[i][2]);
                    p.run(0.7);
                    if (moves[i][2] != 0) p.place(p.x, p.y, p.psi);
                    expect(p, moves[i][0], moves[i][1], moves[i][2], 2500, (red ? "red " : "blue ") + names[i]);
                }
    }

    public void turnRightTurnsClockwiseSeenFromAbove() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play().run(0.1);
        sticks(p, 0, 0, 0.5);
        p.run(0.5);
        check(p.psi < -5, "right stick right should turn clockwise (heading falls), heading is " + p.psi);
    }

    public void slowButtonGivesAboutAThird() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play();
        p.s.pad1.left_bumper = true;
        sticks(p, 0, 1, 0);
        p.run(1);
        near(Math.abs(p.asked("driveFL")), 0.35 * 2500, 60, "LB held, full stick");
        p.s.pad1.left_bumper = false;
        p.run(1);
        near(Math.abs(p.asked("driveFL")), 2500, 100, "LB released");
    }

    public void fullSpeedAndStoppingTakeAtLeastAThirdOfASecond() throws Exception {
        double[][] moves = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}};
        for (double[] m : moves) {
            Pretend p = Pretend.teleop(true);
            p.play().run(0.1);
            sticks(p, m[0], m[1], m[2]);
            p.run(0.3);
            double early = Math.abs(p.asked("driveFL"));
            check(early < 0.82 * 2500, "0.3 s after full stick the wheels are asked " + early + " counts/s: too sharp, would take under 0.35 s");
            p.run(0.4);
            near(Math.abs(p.asked("driveFL")), 2500, 120, "0.7 s after full stick");
            sticks(p, 0, 0, 0);
            p.run(0.3);
            check(Math.abs(p.asked("driveFL")) > 0.18 * 2500, "0.3 s after letting go the wheels are already at " + p.asked("driveFL") + ": stops too sharply");
            p.run(0.4);
            p.allStill("0.7 s after letting go");
        }
    }

    public void stickInsideTheDeadbandDoesNothing() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play();
        sticks(p, 0.03, -0.03, 0.03);
        p.run(1);
        p.allStill("sticks at 0.03");
        sticks(p, 0, 0.2, 0);
        p.run(1);
        check(Math.abs(p.asked("driveFL")) > 100, "a stick at 0.2 should drive");
    }

    public void startZeroesTheHeadingOnlyWhenHeldASecondAlone() throws Exception {
        for (int with = 0; with < 4; with++) {
            Pretend p = Pretend.teleop(true);
            p.play().run(0.1);
            p.place(p.x, p.y, 90);
            p.run(0.1);
            for (String w : W) p.s.motor(w).load = 1;          // held still, so that A's aim cannot turn it
            p.s.pad1.a = with == 2;
            p.s.pad1.b = with == 3;
            p.s.pad1.start = true;
            p.run(with == 0 ? 0.6 : 1.4);
            p.s.pad1.start = p.s.pad1.a = p.s.pad1.b = false;
            p.run(0.1);
            double h = Double.parseDouble(p.say("heading"));
            if (with == 1) near(h, 0, 2, "heading after Start held 1.4 s");
            else check(Math.abs(h) > 20, (with == 0 ? "a 0.6 s Start" : with == 2 ? "Start with A" : "Start with B") + " zeroed the heading: " + h);
        }
    }

    public void theSecondGamepadHasTheDpadAndYAndNothingElse() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play().run(0.3);
        check(p.say("idle").equals("off"), "idle should start off: " + p.say("idle"));
        p.s.pad2.right_trigger = p.s.pad2.left_trigger = 1;
        p.s.pad2.right_bumper = p.s.pad2.a = p.s.pad2.b = true;
        p.s.pad2.left_stick_y = p.s.pad2.right_stick_x = -1;
        p.run(1);
        p.allStill("gamepad2 sticks, triggers and buttons");
        p.s.pad2.right_trigger = p.s.pad2.left_trigger = 0;
        p.s.pad2.right_bumper = p.s.pad2.a = p.s.pad2.b = false;
        p.s.pad2.left_stick_y = p.s.pad2.right_stick_x = 0;
        p.s.pad2.y = true; p.run(0.5); p.s.pad2.y = false; p.run(0.1);
        check(p.say("shot").equals("wall"), "gamepad2 Y: " + p.say("shot"));
        p.s.pad2.dpad_right = true; p.run(0.5); p.s.pad2.dpad_right = false; p.run(0.1);
        check(p.say("target").equals("2305"), "gamepad2 right: " + p.say("target"));
        p.s.pad2.dpad_left = true; p.run(0.5); p.s.pad2.dpad_left = false; p.run(0.1);
        check(p.say("target").equals("2280"), "gamepad2 left: " + p.say("target"));
        p.s.pad2.dpad_up = true; p.run(0.5); p.s.pad2.dpad_up = false; p.run(1.5);
        check(p.say("idle").equals("on") && p.rpm() > 2000, "gamepad2 up: idle " + p.say("idle") + ", " + (int) p.rpm() + " rpm");
        p.s.pad2.dpad_down = true; p.run(0.5); p.s.pad2.dpad_down = false; p.run(0.1);
        check(p.say("encoder").equals("R"), "gamepad2 down: " + p.say("encoder"));
    }

    public void secondGamepadBackSwitchesToRobotRelativeAndBack() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play().run(0.1);
        p.s.pad2.back = true;
        p.run(0.5);                                  // held: one switch only
        p.s.pad2.back = false;
        check(p.say("drive").equals("robot"), "screen drive should say robot, says " + p.say("drive"));
        sticks(p, 1, 0, 0);
        p.run(0.7);
        for (String w : W) near(p.asked(w), 2500, 120, "robot-relative, stick forward, " + w);
        sticks(p, 0, 0, 0);
        p.run(0.7);
        p.s.pad2.back = true;
        p.run(0.1);
        p.s.pad2.back = false;
        sticks(p, 1, 0, 0);
        p.run(0.7);
        check(p.say("drive").equals("field"), "second press should go back to field, says " + p.say("drive"));
        near(p.asked("driveFL"), -p.asked("driveFR"), 150, "field-relative again: red pushing away at heading 0 strafes");
    }

    public void ignoringSensorsLeavesTheSteeringAlone() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play();
        p.press(g -> g.back = true, g -> g.back = false);
        check(p.say("sensors").equals("IGNORED"), "screen sensors should say IGNORED, says " + p.say("sensors"));
        check(p.say("drive").equals("field"), "gamepad1 Back changed the steering to " + p.say("drive"));
        sticks(p, 1, 0, 0);
        p.run(0.7);
        expect(p, 1, 0, 0, 2500, "after gamepad1 Back");
    }

    public void frozenHeadingSensorStillLeavesRobotRelativeDriving() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play().run(0.1);
        p.psi = 137;                                 // turned, and the IMU did not notice
        p.press(g -> g.back = false, g -> g.back = false);
        p.s.pad2.back = true;
        p.run(0.1);
        p.s.pad2.back = false;
        sticks(p, 1, 0, 0);
        p.run(0.7);
        for (String w : W) near(p.asked(w), 2500, 120, "robot-relative with a dead heading sensor, " + w);
    }
}
