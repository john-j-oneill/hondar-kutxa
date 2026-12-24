package org.firstinspires.ftc.teamcode;

import java.util.List;
import java.util.Locale;

/** AUTO as a list of steps, each with a time limit. The short one skips the GARDEN. */
public abstract class AutoBase extends RobotOp {
    private enum Step {
        BACK, AIM1, FIRE1, SETTLE, TO_GARDEN, SWEEP, DWELL, BACK_OUT, TO_LAUNCH, AIM2, FIRE2, PARK1, PARK2, PARK3, DONE
    }

    private final boolean shortAuto;
    private Step step = Step.BACK;
    private double stepStart;
    private int thrownAtStart;
    private double pushingSince = -1;

    protected AutoBase(boolean red, boolean shortAuto) {
        super(red);
        this.shortAuto = shortAuto;
    }

    private double startHeading() {
        return red ? 0 : 180;
    }

    @Override
    public void init() {
        super.init();
        robot.drive.setHeading(startHeading());
        robot.drive.setPosition(Tuning.START_X, Tuning.START_Y);
        robot.ballPath.preload(Tuning.FIRE_BALLS);
        robot.ballPath.closeGate();
    }

    @Override
    public void start() {
        super.start();
        robot.drive.setHeading(startHeading());
        robot.drive.setPosition(Tuning.START_X, Tuning.START_Y);
        go(Step.BACK);
    }

    @Override
    public void loop() {
        if (time >= Tuning.AUTO_END_S && step != Step.DONE) go(Step.DONE);
        else if (time >= Tuning.PARK_BY_S && step.compareTo(Step.PARK1) < 0) go(Step.PARK1);
        checkPushing();
        runStep();
        robot.update(time);
        show();
    }

    @Override
    public void stop() {
        if (robot != null) Drive.carriedHeadingDeg = robot.drive.heading();
        super.stop();
    }

    /** Driving on would only push harder, and the odometry is wrong from here: end AUTO. */
    private void checkPushing() {
        boolean driving = step == Step.BACK || step == Step.TO_GARDEN || step == Step.SWEEP
                || step == Step.BACK_OUT || step == Step.TO_LAUNCH || step == Step.PARK1
                || step == Step.PARK2 || step == Step.PARK3;
        if (!driving || !robot.drive.pushing()) {
            pushingSince = -1;
            return;
        }
        if (pushingSince < 0) pushingSince = time;
        if (time - pushingSince >= Tuning.PUSH_S) go(Step.DONE);
    }

    /** What a step switches on when it begins. */
    private void go(Step next) {
        step = next;
        stepStart = time;
        Drive drive = robot.drive;
        BallPath path = robot.ballPath;
        switch (next) {
            case BACK:
                robot.flywheel.idleOn = true;
                drive.goTo(Tuning.LAUNCH_X, Tuning.LAUNCH_Y, Tuning.AUTO_SPEED);
                break;
            case AIM1:
            case AIM2:
                robot.aim.start(time, drive.heading());
                break;
            case FIRE1:
            case FIRE2:
                if (next == Step.FIRE1) robot.aim.ignoreNoTarget();
                thrownAtStart = path.shots() + path.misses();
                path.startMissCount();
                path.wantFire = true;
                break;
            case SETTLE:
                path.wantFire = false;
                break;
            case TO_GARDEN:
                robot.aim.off();
                drive.goTo(Tuning.GARDEN_X, Tuning.GARDEN_Y, Tuning.AUTO_SPEED);
                break;
            case SWEEP:
                path.wantCollect = true;
                drive.goTo(Tuning.GARDEN_X, Tuning.SWEEP_Y, Tuning.SWEEP_SPEED);
                break;
            case BACK_OUT:
                drive.goTo(Tuning.GARDEN_X, Tuning.GARDEN_Y, Tuning.AUTO_SPEED);
                break;
            case TO_LAUNCH:
                path.wantCollect = false;
                drive.goTo(Tuning.LAUNCH_X, Tuning.LAUNCH_Y, Tuning.AUTO_SPEED);
                break;
            case PARK1:
                robot.aim.off();
                path.wantFire = false;
                path.wantCollect = false;
                robot.flywheel.idleOn = false;
                drive.goTo(Tuning.PARK_X, Tuning.PARK1_Y, Tuning.AUTO_SPEED);
                break;
            case PARK2:
                drive.goTo(Tuning.PARK_X, Tuning.PARK_Y, Tuning.AUTO_SPEED);
                break;
            case PARK3:
                drive.goTo(Tuning.PARK3_X, Tuning.PARK_Y, Tuning.AUTO_SPEED);
                break;
            case DONE:
                robot.allOff(time);
                break;
            default:
                break;
        }
    }

    /** When a step ends, and what comes next. */
    private void runStep() {
        double spent = time - stepStart;
        boolean there = robot.drive.arrived();
        switch (step) {
            case BACK:
                if (there || spent >= Tuning.BACK_LIMIT_S) go(Step.AIM1);
                break;
            case AIM1:
                if (robot.aim.state() == Aim.State.DONE || spent >= Tuning.AIM_STEP_LIMIT_S) go(Step.FIRE1);
                break;
            case FIRE1:
                if (fired() || spent >= Tuning.FIRE1_LIMIT_S) go(Step.SETTLE);
                break;
            case SETTLE:
                if (spent >= Tuning.SETTLE_S) go(gardenWorthIt() ? Step.TO_GARDEN : Step.PARK1);
                break;
            case TO_GARDEN:
                if (there) go(Step.SWEEP);
                else if (spent >= Tuning.GARDEN_LEG_LIMIT_S) go(Step.PARK1);
                break;
            case SWEEP:
                if (there || spent >= Tuning.SWEEP_LIMIT_S) go(Step.DWELL);
                break;
            case DWELL:
                if (spent >= Tuning.DWELL_S) go(Step.BACK_OUT);
                break;
            case BACK_OUT:
                if (there || spent >= Tuning.BACK_OUT_LIMIT_S) go(Step.TO_LAUNCH);
                break;
            case TO_LAUNCH:
                if (there) go(Step.AIM2);
                else if (spent >= Tuning.LAUNCH_LEG_LIMIT_S) go(Step.PARK1);
                break;
            case AIM2:
                if (robot.aim.state() == Aim.State.DONE || spent >= Tuning.AIM_STEP_LIMIT_S) {
                    go(secondShotAllowed() ? Step.FIRE2 : Step.PARK1);
                }
                break;
            case FIRE2:
                if (fired() || spent >= Tuning.FIRE2_LIMIT_S) go(Step.PARK1);
                break;
            case PARK1:
                if (there || spent >= Tuning.PARK1_LIMIT_S) go(clearOfFrame() ? Step.PARK2 : Step.DONE);
                break;
            case PARK2:
                if (there || spent >= Tuning.PARK2_LIMIT_S) go(Step.PARK3);
                break;
            case PARK3:
                if (there || spent >= Tuning.PARK3_LIMIT_S) go(Step.DONE);
                break;
            default:
                break;
        }
    }

    private boolean fired() {
        BallPath path = robot.ballPath;
        return path.shots() + path.misses() - thrownAtStart >= Tuning.FIRE_BALLS
                || path.missesInARow() >= Tuning.FIRE_MISSES
                || path.rampJammed() || robot.aim.blocked();
    }

    /** Only if our cell is still up: a tipped HIVE leaves nothing to shoot the GARDEN balls at. */
    private boolean gardenWorthIt() {
        return !shortAuto && !robot.aim.hiveMoved() && !robot.aim.blocked() && !robot.ballPath.full()
                && time <= Tuning.GARDEN_LATEST_S
                && robot.aim.sawUpSince(time - Tuning.SEEN_RECENTLY_S);
    }

    private boolean secondShotAllowed() {
        // counted from just before the step: the turn can finish before the camera has sent a new frame
        return !robot.aim.hiveMoved() && !robot.aim.blocked() && time <= Tuning.FIRE2_LATEST_S
                && robot.aim.sawUpSince(stepStart - Tuning.SEEN_RECENTLY_S);
    }

    /** PARK2 drives past the HIVE frame, so it only starts if PARK1 really got out to the side. */
    private boolean clearOfFrame() {
        return robot.drive.x() <= Tuning.FRAME_CLEAR_X;
    }

    @Override
    protected void addLines(List<String> warnings) {
        line("step", step.name());
        line("pose", String.format(Locale.US, "%.0f, %.0f", robot.drive.x(), robot.drive.y()));
    }
}
