package org.firstinspires.ftc.teamcode;

import com.qualcomm.hardware.lynx.LynxModule;
import com.qualcomm.robotcore.hardware.DcMotorEx;
import com.qualcomm.robotcore.hardware.HardwareMap;
import com.qualcomm.robotcore.util.Range;
import java.util.ArrayList;
import java.util.List;
import org.firstinspires.ftc.robotcore.external.navigation.CurrentUnit;

/** The mechanisms together, in the order each loop must run them, and the current budget. */
public class Robot {
    public final Drive drive;
    public final Flywheel flywheel;
    public final BallPath ballPath;
    public final Aim aim;
    public final TagCamera camera;

    private final List<LynxModule> hubs;
    private final DcMotorEx[] motors = new DcMotorEx[8];
    private final double[] amps = new double[8];
    private int nextMotor;
    private double driveScale = 1, intakeScale = 1;
    private double lastTime, loopSeconds;

    public Robot(HardwareMap map, boolean red, TagCamera camera) {
        hubs = map.getAll(LynxModule.class);
        for (LynxModule hub : hubs) hub.setBulkCachingMode(LynxModule.BulkCachingMode.MANUAL);
        drive = new Drive(map, red);
        flywheel = new Flywheel(map);
        ballPath = new BallPath(map, red);
        aim = new Aim(red);
        this.camera = camera;
        int i = 0;
        for (DcMotorEx m : drive.motors()) motors[i++] = m;
        for (DcMotorEx m : flywheel.motors()) motors[i++] = m;
        for (DcMotorEx m : ballPath.motors()) motors[i++] = m;
    }

    /** At PLAY the clock goes back to 0. */
    public void start() {
        lastTime = 0;
        flywheel.resetTimers();
        ballPath.resetTimers();
        aim.resetTimers();
    }

    public double amps() {
        double total = 0;
        for (double a : amps) total += a;
        return total;
    }

    public double loopSeconds() { return loopSeconds; }

    public void update(double time) {
        loopSeconds = Math.max(0, time - lastTime);
        lastTime = time;
        double dt = Math.min(loopSeconds, 0.1);   // one slow loop must not become one big jump

        for (LynxModule hub : hubs) hub.clearBulkCache();
        drive.read();
        flywheel.read();
        ballPath.read();
        // current isn't in the bulk read, so one motor per loop
        amps[nextMotor] = motors[nextMotor].getCurrent(CurrentUnit.AMPS);
        nextMotor = (nextMotor + 1) % motors.length;
        budget(dt);

        // a shot still going after RB is let go needs the wheel and the cell watch
        boolean shooting = ballPath.state() == BallPath.State.OPEN;
        aim.update(time, camera.fresh(), drive.heading(), ballPath.wantFire || shooting, camera.ok());
        if (aim.state() != Aim.State.OFF) drive.turn(aim.turnPower());
        boolean unjam = ballPath.wantUnjam && !ballPath.wantSpit;
        flywheel.update(time, dt, ballPath.nextRpm(), ballPath.wantFire, ballPath.holding(time), unjam,
                !shooting && ballPath.state() != BallPath.State.BACK_OFF);
        ballPath.update(time, flywheel, aim.feedBlocked(), intakeScale);
        drive.update(dt, driveScale);
    }

    /** Too much current: slow the drive first, then the intake. Recover the other way round. */
    private void budget(double dt) {
        double total = amps(), step = Tuning.SCALE_PER_S * dt;
        if (total > Tuning.AMPS_LIMIT) {
            if (driveScale > Tuning.DRIVE_SCALE_MIN) driveScale -= step;
            else intakeScale -= step;
        } else if (total < Tuning.AMPS_RECOVER) {
            if (intakeScale < 1) intakeScale += step;
            else driveScale += step;
        }
        driveScale = Range.clip(driveScale, Tuning.DRIVE_SCALE_MIN, 1);
        intakeScale = Range.clip(intakeScale, Tuning.INTAKE_SCALE_MIN, 1);
    }

    public List<String> warnings(double time) {
        List<String> warnings = new ArrayList<>();
        if (flywheel.encoderLost()) warnings.add("FLY ENCODER? D-pad down");
        if (flywheel.state() == Flywheel.State.STUCK) warnings.add("FLY STUCK");
        ballPath.addWarnings(warnings, time);
        return warnings;
    }

    /** Every motor off and the gate closed, at once. */
    public void allOff(double time) {
        drive.halt();
        flywheel.idleOn = false;
        flywheel.off();
        aim.off();
        ballPath.stop(time);
    }
}
