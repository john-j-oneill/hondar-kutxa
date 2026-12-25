public class DriveTest {
    private static Rig drove(float forward, float right, float turn) throws Exception {
        Rig r = Robots.floor();
        r.s.pad1.left_stick_y = -forward;
        r.s.pad1.left_stick_x = right;
        r.s.pad1.right_stick_x = turn;
        r.run(0.8);
        return r;
    }

    public void stickForwardDrivesForwardWithAllFourWheelsRightWayRound() throws Exception {
        Rig r = drove(1, 0, 0);
        for (int i = 0; i < 4; i++) r.check(r.wheelAsked(i) > 500, "wheel " + i + " (fl fr rl rr) should roll forward, asked " + r.wheelAsked(i));
        r.check(r.fwdMm > 200 && Math.abs(r.rightMm) < 30 && Math.abs(r.heading - 90) < 3, "should drive straight forward, went forward "
                + r.fwdMm + " right " + r.rightMm + " mm");
    }

    public void stickBackDrivesBack() throws Exception {
        Rig r = drove(-1, 0, 0);
        r.check(r.fwdMm < -200 && Math.abs(r.rightMm) < 30, "should drive back, went forward " + r.fwdMm);
    }

    public void stickRightMovesRight() throws Exception {
        Rig r = drove(0, 1, 0);
        r.check(r.rightMm > 180 && Math.abs(r.fwdMm) < 30 && Math.abs(r.heading - 90) < 3, "should strafe right, went right "
                + r.rightMm + " forward " + r.fwdMm);
    }

    public void stickLeftMovesLeft() throws Exception {
        Rig r = drove(0, -1, 0);
        r.check(r.rightMm < -180 && Math.abs(r.fwdMm) < 30, "should strafe left, went right " + r.rightMm);
    }

    public void rightStickRightTurnsClockwise() throws Exception {
        Rig r = drove(0, 0, 0.5f);
        r.check(r.heading < 70 && Math.hypot(r.fwdMm, r.rightMm) < 30, "should turn clockwise on the spot, heading " + r.heading + " (from 90)");
    }

    public void halfStickIsSlowerThanFullAndLetGoStops() throws Exception {
        Rig full = drove(1, 0, 0), half = drove(0.5f, 0, 0);
        half.check(half.fwdMm > 30 && half.fwdMm < 0.8 * full.fwdMm, "half stick went " + half.fwdMm + " mm, full " + full.fwdMm);
        half.s.pad1.left_stick_y = 0;
        half.run(1);
        double at = half.fwdMm;
        half.run(1);
        half.check(Math.abs(half.fwdMm - at) < 3, "still creeping after the stick was let go");
    }

    public void headingIsHeldWhenTheRobotIsKnocked() throws Exception {
        for (double start : new double[] {0, 137}) {
            Rig r = new Rig(new org.firstinspires.ftc.teamcode.TeleOpMode());
            r.s.yawDegrees = start;
            r.start().run(0.5);
            r.s.yawDegrees += 15;
            r.run(2);
            r.check(Math.abs(r.heading - 90) < 4, "knocked 15 deg and released stick: heading " + r.heading + ", should return to 90");
        }
    }

    public void headingIsHeldFacingBackwardsWhereTheCompassWraps() throws Exception {
        Rig r = Robots.floor();
        r.s.pad1.right_stick_x = 0.5f;
        r.check(r.until(() -> r.heading <= -85, 8), "could not turn half way round");
        r.s.pad1.right_stick_x = 0;
        r.run(1.5);
        double held = r.heading;
        for (double knock : new double[] {15, -30}) {
            r.s.yawDegrees += knock;
            r.run(2);
            r.check(Math.abs(Math.IEEEremainder(r.heading - held, 360)) < 4, "knocked " + knock + " near 180: heading " + r.heading + ", held was " + held);
        }
    }

    public void headingIsHeldAfterATurnIsReleased() throws Exception {
        Rig r = drove(0, 0, 0.5f);
        r.s.pad1.right_stick_x = 0;
        r.run(1);
        double held = r.heading;
        r.s.yawDegrees -= 12;
        r.run(2);
        r.check(Math.abs(r.heading - held) < 4, "after the turn it should hold heading " + held + ", is " + r.heading);
    }

    /** The rule itself (4400 counts/s^2) is watched by Rig on every loop. */
    public void highLiftNeverJerksTheWheelsWhateverTheStickDoes() throws Exception {
        for (int high = 0; high < 3; high++) {
            Rig r = Robots.floor();
            if (high == 0) r.x(); else if (high == 1) r.y(); else r.hangUp();
            r.run(3);
            float[][] sticks = {{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {1, 1, -1}, {0, 0, 0}, {1, 0, 0}, {0, 0, 0}};
            for (float[] k : sticks) {
                r.s.pad1.left_stick_y = -k[0];
                r.s.pad1.left_stick_x = k[1];
                r.s.pad1.right_stick_x = k[2];
                r.run(0.9);
            }
            r.s.pad1.left_stick_y = -1;
            r.run(1);
            r.check(r.wheelAsked(0) > 700 && r.wheelAsked(0) < 930, "lift high and full stick for 1 s: should be a third of "
                    + "DRIVE_MAX, about 867 counts/s, is " + r.wheelAsked(0));
            r.cancel();
            r.run(0.2);
        }
    }

    public void stickAlreadyFullWhenTheLiftGoesUp() throws Exception {
        Rig r = Robots.floor();
        r.s.pad1.left_stick_y = -1;
        r.run(0.5);
        r.y();
        r.run(0.3);
        r.s.pad1.left_stick_y = 1;
        r.run(2);
    }

    public void cancelBringsTheDriveToRestWithinOneSecond() throws Exception {
        Rig r = Robots.floor();
        r.x();
        r.run(3);
        r.s.pad1.left_stick_y = -1;
        r.run(1);
        r.s.pad1.back = true;
        r.run(0.1);
        r.s.pad1.back = false;
        r.s.pad1.left_stick_y = 0;
        r.run(1);
        r.everythingDriveStill();
    }

    public void deadDriveEncoderDoesNotStopTheDriverDriving() throws Exception {
        Rig r = Robots.floor();
        r.s.motor("frontLeft").encoderUnplugged = true;
        r.s.pad1.left_stick_y = -1;
        r.run(1);
        r.check(r.fwdMm > 200, "with one drive encoder dead the sticks should still drive; went " + r.fwdMm);
    }

    public void stalledWheelsDoNotFreezeTheRestOfTheRobot() throws Exception {
        Rig r = Robots.floor();
        for (String w : new String[] {"frontLeft", "frontRight", "rearLeft", "rearRight"}) r.s.motor(w).load = 1;
        r.s.pad1.left_stick_y = -1;
        r.run(1);
        r.y();
        r.run(3);
        r.atPose(688, 55, true, "BASKET while the wheels are blocked");
    }
}
