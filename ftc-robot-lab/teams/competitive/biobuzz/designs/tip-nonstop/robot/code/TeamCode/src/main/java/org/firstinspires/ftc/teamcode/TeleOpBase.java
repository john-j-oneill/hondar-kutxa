package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.Gamepad;
import java.util.List;

/** The driver's buttons. */
public abstract class TeleOpBase extends RobotOp {
    private boolean over;
    // after X, a button still held does nothing until it is let go
    private boolean skipFire, skipCollect, skipSpit, skipUnjam;
    private int lastCount, lastWrong, lastLocks;
    private boolean lastFull, refusedThisPress;
    private double startHeldSince = -1;
    private boolean zeroed;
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
        // the servo must not move before PLAY (G403)
        robot.ballPath.servoOn = false;
    }

    @Override
    public void loop() {
        if (time >= Tuning.TELEOP_END_S) over = true;
        if (over) {
            // the period has ended: nothing may move again
            robot.allOff(time);
        } else {
            robot.ballPath.servoOn = true;
            buttons();
        }
        robot.update(time);
        rumble();
        show();
    }

    private void buttons() {
        if (gamepad1.backWasPressed()) robot.ballPath.ignoreSensors = !robot.ballPath.ignoreSensors;
        if (gamepad2.backWasPressed()) robot.drive.fieldRelative = !robot.drive.fieldRelative;
        zeroHeadingButton();
        flywheelButtons();
        ballButtons();
        if (gamepad1.aWasPressed()) robot.aim.start(time, robot.drive.heading());
        if (gamepad1.xWasPressed()) stopMechanisms();
        driveSticks();
    }

    /** Start held on its own for a second. Start with A or B is how a gamepad is claimed. */
    private void zeroHeadingButton() {
        if (!gamepad1.start || gamepad1.a || gamepad1.b) {
            startHeldSince = -1;
            zeroed = false;
            return;
        }
        if (startHeldSince < 0) startHeldSince = time;
        if (!zeroed && time - startHeldSince >= Tuning.START_HOLD_S) {
            robot.drive.setHeading(0);
            zeroed = true;
        }
    }

    /** These work on both gamepads. A single | so that both presses are used up. */
    private void flywheelButtons() {
        Flywheel fly = robot.flywheel;
        if (gamepad1.yWasPressed() | gamepad2.yWasPressed()) fly.wallShot = !fly.wallShot;
        if (gamepad1.dpadUpWasPressed() | gamepad2.dpadUpWasPressed()) fly.idleOn = !fly.idleOn;
        if (gamepad1.dpadDownWasPressed() | gamepad2.dpadDownWasPressed()) fly.swapEncoder();
        double base = fly.wallShot ? Tuning.WALL_RPM : robot.ballPath.nextRpm();
        if (gamepad1.dpadLeftWasPressed() | gamepad2.dpadLeftWasPressed()) fly.trim(base, -1);
        if (gamepad1.dpadRightWasPressed() | gamepad2.dpadRightWasPressed()) fly.trim(base, 1);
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
        robot.ballPath.cancel(time);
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

    /** One rumble per loop, the most urgent first. */
    private void rumble() {
        BallPath path = robot.ballPath;
        int count = path.count();
        boolean full = path.full();
        Flywheel.State wheel = robot.flywheel.state();
        boolean refused = path.wantFire && (robot.aim.blocked()
                || wheel == Flywheel.State.LOST || wheel == Flywheel.State.STUCK);
        if (!path.wantFire) refusedThisPress = false;

        if (path.wrongBalls() != lastWrong) {
            send(longs(2), "2 long");
        } else if (refused && !refusedThisPress) {
            send(longs(3), "refused");
            refusedThisPress = true;
        } else if (full && !lastFull) {
            send(new Gamepad.RumbleEffect.Builder().addStep(1, 1, Tuning.FULL_RUMBLE_MS).build(), "1 long");
        } else if (robot.aim.locks() != lastLocks) {
            send(new Gamepad.RumbleEffect.Builder().addStep(1, 1, Tuning.LOCKED_RUMBLE_MS).build(), "locked");
        } else if (count != lastCount && count > 0) {
            gamepad1.rumbleBlips(count);
            gamepad2.rumbleBlips(count);
            rumble = count + " short";
        }
        lastWrong = path.wrongBalls();
        lastLocks = robot.aim.locks();
        lastFull = full;
        lastCount = count;
    }

    private static Gamepad.RumbleEffect longs(int times) {
        Gamepad.RumbleEffect.Builder effect = new Gamepad.RumbleEffect.Builder();
        for (int i = 0; i < times; i++) {
            effect.addStep(1, 1, Tuning.LONG_RUMBLE_MS).addStep(0, 0, Tuning.LONG_RUMBLE_MS / 2);
        }
        return effect.build();
    }

    private void send(Gamepad.RumbleEffect effect, String name) {
        gamepad1.runRumbleEffect(effect);
        gamepad2.runRumbleEffect(effect);
        rumble = name;
    }

    @Override
    protected void addLines(List<String> warnings) {
        line("rumble", rumble);
        if (over) warnings.add("TIME");
    }
}
