import static ftcsim.Sim.*;

import org.firstinspires.ftc.teamcode.TipTeleOp;

/** Sim signs (plan.md section 3): forward is left negative, right positive. */
public class DriveTest {
    private static RobotSim start() throws Exception { return new RobotSim(new TipTeleOp()).limitServo().play().loop(0.1); }

    private static void drives(RobotSim r, double l, double rt, String what) {
        near(RobotSim.share(r.left), l, 0.03, what + ": left power as a share. " + r.state());
        near(RobotSim.share(r.right), rt, 0.03, what + ": right power. " + r.state());
    }

    public void leftStickUpDrivesForward() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_stick_y = -1;
        r.loop(1);
        drives(r, -1, 1, "full forward");
        check(r.y > 20 && Math.abs(r.x) < 1, "should have gone straight forward, is at " + r.x + "," + r.y);
    }

    public void leftStickDownDrivesBackward() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_stick_y = 1;
        r.loop(1);
        drives(r, 1, -1, "full backward");
    }

    public void rightStickRightTurnsRight() throws Exception {
        RobotSim r = start();
        r.s.pad1.right_stick_x = 1;
        r.loop(0.6);
        drives(r, -0.5, -0.5, "turn right, at half power");
        check(r.trueYaw < -20, "robot should turn clockwise, yaw is " + r.trueYaw);
    }

    public void rightStickLeftTurnsLeft() throws Exception {
        RobotSim r = start();
        r.s.pad1.right_stick_x = -1;
        r.loop(0.6);
        drives(r, 0.5, 0.5, "turn left, at half power");
    }

    public void halfStickIsHalfPower() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_stick_y = -0.5f;
        r.loop(1);
        drives(r, -0.5, 0.5, "half forward");
    }

    public void forwardAndTurnTogetherStayWithinOne() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_stick_y = -1;
        r.s.pad1.right_stick_x = 1;
        r.loop(1);
        drives(r, -1, 0.333, "full forward and full right (1.5 and 0.5, scaled to 1)");
    }

    public void fullStickTakesAbout400msToReachFullPower() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_stick_y = -1;
        r.loop(0.2);
        double half = r.right.asked() / r.right.top;
        check(half > 0.35 && half < 0.65, "0.2 s after full stick, power should be about half (tipping), was " + half);
        check(-r.left.asked() / r.left.top < 0.65, "left ramps too. " + r.state());
        r.loop(0.3);
        drives(r, -1, 1, "0.5 s after full stick");
    }

    public void releasingTheStickRampsDown() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_stick_y = -1;
        r.loop(1);
        r.s.pad1.left_stick_y = 0;
        r.loop(0.2);
        double p = r.right.asked() / r.right.top;
        check(p > 0.35 && p < 0.65, "0.2 s after release, power should be about half (rear lifts if cut), was " + p);
        r.loop(0.3);
        drives(r, 0, 0, "0.5 s after release");
    }

    public void throwingTheStickFromForwardToBackRampsThroughZero() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_stick_y = -1;
        r.loop(1);
        r.s.pad1.left_stick_y = 1;
        r.loop(0.2);
        double p = r.right.asked() / r.right.top;
        check(p > 0.3, "0.2 s after reversing the stick, power should still be forward about half, was " + p);
        r.loop(0.8);
        drives(r, 1, -1, "1 s after reversing");
    }

    public void leftBumperCapsAt035() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_bumper = true;
        r.s.pad1.left_stick_y = -1;
        r.loop(1);
        drives(r, -0.35, 0.35, "slow forward");
        check(r.word("drive").equals("SLOW"), "screen drive should say SLOW: " + r.s.screen);
        r.s.pad1.left_bumper = false;
        r.loop(1);
        drives(r, -1, 1, "slow let go, stick still full");
        check(r.word("drive").equals("NORMAL"), "screen drive should say NORMAL: " + r.s.screen);
    }

    public void xStopsTheDriveAtOnceAndHoldsIt() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_stick_y = -1;
        r.loop(1);
        r.s.pad1.x = true;
        r.loop(0.04);
        drives(r, 0, 0, "X held (no ramp)");
        r.during(1, () -> r.still(r.left, r.right), "X held with the stick forward: drive should stay at zero");
        check(r.word("drive").equals("STOP"), "screen drive should say STOP while X is held: " + r.s.screen);
        r.s.pad1.x = false;
        r.loop(1);
        drives(r, -1, 1, "X let go");
    }

    public void deadDriveEncodersDoNotStopTheDriver() throws Exception {
        RobotSim r = start();
        r.left.encoderUnplugged = r.right.encoderUnplugged = true;
        r.s.pad1.left_stick_y = -1;
        r.loop(3);
        drives(r, -1, 1, "encoders unplugged in TeleOp");
    }

    public void aStalledDriveMotorLeavesTheOtherSideWorking() throws Exception {
        RobotSim r = start();
        r.left.load = 1;
        r.s.pad1.left_stick_y = -1;
        r.loop(2);
        near(RobotSim.share(r.right), 1, 0.03, "right side with left stalled. " + r.state());
    }

    public void turningStartsAndStopsAtOnce() throws Exception {
        RobotSim r = start();
        r.s.pad1.right_stick_x = 1;
        r.loop(0.04);
        drives(r, -0.5, -0.5, "one loop after the turn stick");
        r.s.pad1.right_stick_x = 0;
        r.loop(0.04);
        drives(r, 0, 0, "one loop after letting go of the turn stick");
        r.s.pad1.right_stick_x = -1;
        r.loop(0.04);
        drives(r, 0.5, 0.5, "one loop after the other way");
    }

    public void turningIsImmediateWhileForwardStillRamps() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_stick_y = -1;
        r.s.pad1.right_stick_x = 1;
        r.loop(0.04);
        double turn = -(r.left.asked() + r.right.asked()) / 2 / r.left.top;
        double forward = (r.right.asked() - r.left.asked()) / 2 / r.left.top;
        // full forward (1) and full turn (0.5) don't both fit, so each is shrunk by 1.5 from the start
        near(turn, 0.5 / 1.5, 0.03, "turn part after one loop. " + r.state());
        check(forward < 0.2, "forward part should still be ramping, is " + forward);
    }

    public void slowTurnIsSlower() throws Exception {
        RobotSim r = start();
        r.s.pad1.left_bumper = true;
        r.s.pad1.right_stick_x = 1;
        r.loop(0.5);
        drives(r, -0.175, -0.175, "slow turn: 0.35 of half");
    }

    public void teleOpDoesNotLetTheHubHoldDriveSpeed() throws Exception {
        RobotSim r = start();
        check(r.left.mode == com.qualcomm.robotcore.hardware.DcMotor.RunMode.RUN_WITHOUT_ENCODER
                && r.right.mode == com.qualcomm.robotcore.hardware.DcMotor.RunMode.RUN_WITHOUT_ENCODER,
                "TeleOp drive should be RUN_WITHOUT_ENCODER, is " + r.left.mode + " / " + r.right.mode);
    }

    private static void smallStick(boolean leftOut, float forward, float turn) throws Exception {
        RobotSim r = start();
        (leftOut ? r.left : r.right).encoderUnplugged = true;
        r.s.pad1.left_stick_y = -forward;
        r.s.pad1.right_stick_x = turn;
        for (int i = 0; i < 100; i++) {
            r.loop(0.02);
            check(Math.abs(r.left.speed) <= 0.3 * r.left.top && Math.abs(r.right.speed) <= 0.3 * r.right.top,
                    "small stick (" + forward + ", " + turn + ") with one encoder out: a side ran at " + r.left.speed + " / " + r.right.speed + " counts/s");
        }
        check(r.left.speed != 0 || r.right.speed != 0, "the robot should still move. " + r.state());
    }

    public void smallStickStaysSmallWithTheLeftEncoderOut() throws Exception {
        smallStick(true, 0.25f, 0);
        smallStick(true, 0, 0.25f);
    }

    public void smallStickStaysSmallWithTheRightEncoderOut() throws Exception {
        smallStick(false, 0.25f, 0);
        smallStick(false, 0, -0.25f);
    }
}
