package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.Gamepad;
import java.util.List;

/** The driver's buttons. */
public abstract class TeleOpBase extends RobotOp {
    private boolean over;
    // after X, a button still held does nothing until it is let go
    private boolean skipFire, skipCollect, skipSpit, skipUnjam;
    private int lastCount, lastWrong;
    private boolean lastFull;
    private String rumble = "none";

    protected TeleOpBase(boolean red) {
        super(red);
    }

    @Override
    public void init() {
        super.init();
        double carried = Drive.carriedHeadingDeg;
        robot.drive.setHeading(Double.isNaN(carried) ? 0 : carried);
        Drive.carriedHeadingDeg = Double.NaN;
    }

    @Override
    public void loop() {
        if (time >= Tuning.TELEOP_END_S) over = true;
        if (over) {
            // the period has ended: nothing may move again
            robot.allOff(time);
        } else {
            buttons();
        }
        robot.update(time);
        rumble();
        show();
    }

    private void buttons() {
        if (gamepad1.backWasPressed()) robot.ballPath.ignoreSensors = !robot.ballPath.ignoreSensors;
        if (gamepad2.backWasPressed()) robot.drive.fieldRelative = !robot.drive.fieldRelative;
        if (gamepad1.startWasPressed()) robot.drive.setHeading(0);
        flywheelButtons();
        ballButtons();
        if (gamepad1.aWasPressed()) robot.aim.start(time, robot.drive.heading());
        if (gamepad1.xWasPressed()) stopMechanisms();
        driveSticks();
    }

    private void flywheelButtons() {
        Flywheel fly = robot.flywheel;
        if (gamepad1.yWasPressed()) fly.wallShot = !fly.wallShot;
        if (gamepad1.dpadUpWasPressed()) fly.idleOn = !fly.idleOn;
        if (gamepad1.dpadDownWasPressed()) fly.swapEncoder();
        double base = fly.wallShot ? Tuning.WALL_RPM : robot.ballPath.nextRpm();
        if (gamepad1.dpadLeftWasPressed()) fly.trim(base, -1);
        if (gamepad1.dpadRightWasPressed()) fly.trim(base, 1);
    }

    private void ballButtons() {
        boolean fire = gamepad1.right_bumper, unjam = gamepad1.b;
        boolean collect = gamepad1.right_trigger > 0.5, spit = gamepad1.left_trigger > 0.5;
        skipFire &= fire;
        skipUnjam &= unjam;
        skipCollect &= collect;
        skipSpit &= spit;
        robot.ballPath.wantFire = fire && !skipFire;
        robot.ballPath.wantUnjam = unjam && !skipUnjam;
        robot.ballPath.wantCollect = collect && !skipCollect;
        robot.ballPath.wantSpit = spit && !skipSpit;
    }

    private void stopMechanisms() {
        skipFire = gamepad1.right_bumper;
        skipUnjam = gamepad1.b;
        skipCollect = gamepad1.right_trigger > 0.5;
        skipSpit = gamepad1.left_trigger > 0.5;
        robot.ballPath.stop(time);
        robot.flywheel.idleOn = false;
        robot.flywheel.off();
        robot.aim.off();
    }

    private void driveSticks() {
        double forward = stick(-gamepad1.left_stick_y);
        double right = stick(gamepad1.left_stick_x);
        double turn = stick(gamepad1.right_stick_x);
        // any stick takes the wheels back from aim
        if (forward != 0 || right != 0 || turn != 0) robot.aim.off();
        double slow = gamepad1.left_bumper ? Tuning.SLOW : 1;
        robot.drive.manual(forward * slow, right * slow, turn * slow);
    }

    private static double stick(double value) {
        return Math.abs(value) > Tuning.DEADBAND ? value : 0;
    }

    /** Full beats the blips, and a wrong colour beats both. */
    private void rumble() {
        BallPath path = robot.ballPath;
        int count = path.count();
        boolean full = path.full();
        if (path.wrongBalls() != lastWrong) {
            gamepad1.runRumbleEffect(new Gamepad.RumbleEffect.Builder()
                    .addStep(1, 1, 500).addStep(0, 0, 250).addStep(1, 1, 500).build());
            rumble = "2 long";
        } else if (full && !lastFull) {
            gamepad1.rumble(800);
            rumble = "1 long";
        } else if (count != lastCount && count > 0) {
            gamepad1.rumbleBlips(count);
            rumble = count + " short";
        }
        lastWrong = path.wrongBalls();
        lastFull = full;
        lastCount = count;
    }

    @Override
    protected void addLines(List<String> warnings) {
        line("rumble", rumble);
        if (over) warnings.add("TIME");
    }
}
