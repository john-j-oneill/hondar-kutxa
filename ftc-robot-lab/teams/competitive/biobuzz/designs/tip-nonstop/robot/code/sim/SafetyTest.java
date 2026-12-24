import static ftcsim.Sim.*;

import ftcsim.Sim;
import org.firstinspires.ftc.teamcode.Drive;

/** Before PLAY, after the period, at Stop, and too much current. */
public class SafetyTest {
    private static void mashEverything(Pretend p) {
        p.s.pad1.left_stick_y = -1;
        p.s.pad1.right_stick_x = 1;
        p.s.pad1.a = p.s.pad1.right_bumper = p.s.pad1.b = p.s.pad1.dpad_up = true;
        p.s.pad1.right_trigger = 1;
    }

    public void nothingMovesBeforePlay() throws Exception {
        for (Pretend p : new Pretend[] {Pretend.teleop(true), Pretend.teleop(false), Pretend.auto(true), Pretend.auto(false),
                Pretend.autoShort(true), Pretend.autoShort(false), Pretend.bench()}) {
            mashEverything(p);
            String n = p.op.getClass().getSuperclass().getSimpleName();
            for (int i = 0; i < 100; i++) {
                p.s.initLoop(0.02);
                p.allStill(n + " before PLAY");
            }
            double at = p.s.servo("gate").position;
            if (n.startsWith("TeleOp")) {
                check(Double.isNaN(at), n + ": INIT must send the servo nothing, sent " + at);
                p.s.pad1.right_trigger = 0;
                p.s.pad1.a = p.s.pad1.right_bumper = p.s.pad1.b = p.s.pad1.dpad_up = false;
                p.s.pad1.left_stick_y = p.s.pad1.right_stick_x = 0;
                p.play().run(0.04);
                check(p.gateShut(), n + ": the first loop should close the gate");
            } else if (n.startsWith("Auto")) check(p.gateShut(), n + ": AUTO INIT should close the gate, it is at " + at);
        }
    }

    public void teleOpDrivesAndCollectsWithNoCamera() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.cameraOk = false;
        p.play().run(0.2);
        check(p.say("camera").equals("none"), "screen camera should say none, says '" + p.say("camera") + "'");
        p.collect("PP");
        check(p.count() == 2, "with no camera collecting should still count 2, counted " + p.count());
        p.s.pad1.left_stick_y = -1;
        p.run(1);
        check(Math.abs(p.asked("driveFL")) > 2000, "with no camera the robot should still drive, FL asked " + p.asked("driveFL"));
    }

    public void atOneNineteenEverythingStopsForGood() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play();
        p.collect("PPPP");
        p.press(g -> g.dpad_up = true, g -> g.dpad_up = false);
        p.run(117 - p.s.time);
        p.s.pad1.right_bumper = true;
        p.s.pad1.left_stick_y = -0.3f;
        p.run(118.7 - p.s.time);
        check(p.asked("driveFL") != 0 && p.asked("flywheelRight") > 0, "should still be working at 118.7 s");
        p.run(119.1 - p.s.time);
        p.allStill("at 119.1 s of TeleOp");
        check(p.gateShut(), "gate at " + p.s.servo("gate").position + " after TeleOp ended, should be closed");
        check(p.say("warn").contains("TIME"), "warn should say TIME, says '" + p.say("warn") + "'");
        p.s.pad1.right_bumper = false;
        p.run(0.2);
        mashEverything(p);
        for (int i = 0; i < 200; i++) {
            p.run(0.02);
            p.allStill("buttons after TeleOp ended");
            check(p.gateShut(), "a button opened the gate after TeleOp ended");
        }
    }

    public void stopInTheMiddleOfFiringClosesTheCameraWithoutError() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play();
        p.collect("PPPP");
        p.s.pad1.right_bumper = true;
        check(p.until(5, p::gateOpen), "the gate never opened");
        p.s.stop();
        check(p.closed >= 1, "stop() did not close the camera");
    }

    public void stopDuringInitIsHarmless() throws Exception {
        for (Pretend p : new Pretend[] {Pretend.teleop(true), Pretend.auto(false), Pretend.bench()}) {
            p.s.initLoop(0.3);
            p.s.stop();
            check(p.closed >= 1, "stop() in INIT did not close the camera");
        }
    }

    private static void amps(Pretend p, double each) { for (Sim.Motor m : p.s.motors.values()) m.amps = each; }

    public void overFifteenAmpsSlowsTheDriveFirstThenTheIntake() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play();
        p.s.pad1.left_stick_y = -1;          // red at heading 0: pure strafe, all four at full
        p.s.pad1.right_trigger = 1;
        p.run(1);
        near(Math.abs(p.asked("driveFL")), 2500, 100, "full stick, drive counts/s before any overload");
        double intake = p.asked("intake");
        amps(p, 2.5);                        // 20 A in all
        p.run(0.45);
        check(Math.abs(p.asked("driveFL")) < 2200, "at 20 A the drive should be slowing, asked " + p.asked("driveFL"));
        near(p.asked("intake"), intake, 100, "intake must not be slowed before the drive is down to its floor");
        p.run(2);
        near(Math.abs(p.asked("driveFL")), 1000, 100, "drive at 20 A should be scaled to 0.4");
        near(p.asked("intake"), 0.5 * intake, 150, "intake at 20 A should be scaled to 0.5");
        amps(p, 1.5);                        // 12 A
        p.run(3);
        near(Math.abs(p.asked("driveFL")), 2500, 100, "under 13 A the drive should recover");
        near(p.asked("intake"), intake, 100, "under 13 A the intake should recover");
    }

    public void underFifteenAmpsNothingIsSlowed() throws Exception {
        Pretend p = Pretend.teleop(true);
        p.play();
        amps(p, 1.8);                        // 14.4 A
        p.s.pad1.left_stick_y = -1;
        p.s.pad1.right_trigger = 1;
        p.run(3);
        near(Math.abs(p.asked("driveFL")), 2500, 100, "drive at 14.4 A");
        near(p.asked("intake"), 2800, 150, "intake at 14.4 A");
        near(Double.parseDouble(p.say("amps")), 14.4, 0.3, "amps on screen, the sum of all eight");
    }

    public void teleOpUsesACarriedHeadingOnceOnly() throws Exception {
        Pretend.carry = 90;
        Pretend p = Pretend.teleop(true);
        p.play().run(0.2);
        near(Double.parseDouble(p.say("heading")), 90, 2, "heading carried over from AUTO");
        check(Double.isNaN(Drive.carriedHeadingDeg), "carriedHeadingDeg should be NaN once TeleOp has taken it, is " + Drive.carriedHeadingDeg);
    }
}
