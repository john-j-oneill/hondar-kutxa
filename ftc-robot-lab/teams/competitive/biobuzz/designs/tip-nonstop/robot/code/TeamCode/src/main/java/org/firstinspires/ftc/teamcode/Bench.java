package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.Utility;
import com.qualcomm.robotcore.hardware.DistanceSensor;
import com.qualcomm.robotcore.hardware.NormalizedColorSensor;
import com.qualcomm.robotcore.hardware.NormalizedRGBA;
import com.qualcomm.robotcore.util.Range;
import java.util.List;
import java.util.Locale;
import org.firstinspires.ftc.robotcore.external.navigation.DistanceUnit;

/** For the workbench: flywheel sweep, gate positions, dip depth, eject time, colours. The wheels don't drive. */
@Utility(name = "Bench", description = "Flywheel, gate and ball path tests")
public class Bench extends RobotOp {
    private double rpm;
    private double lowest = Double.NaN;
    private int startCounts;
    private NormalizedColorSensor colour;

    public Bench() {
        super(true);
    }

    @Override
    public void init() {
        super.init();
        robot.flywheel.benchRpm = 0;
        startCounts = robot.flywheel.leftCounts();
        colour = hardwareMap.get(NormalizedColorSensor.class, "colour");
    }

    @Override
    public void loop() {
        buttons();
        robot.update(time);
        double now = robot.flywheel.rpm();
        if (Double.isNaN(lowest) || now < lowest) lowest = now;
        show();
    }

    private void buttons() {
        BallPath path = robot.ballPath;
        if (gamepad1.dpadUpWasPressed()) rpm = Range.clip(rpm + 100, 0, Tuning.RPM_MAX);
        if (gamepad1.dpadDownWasPressed()) rpm = Range.clip(rpm - 100, 0, Tuning.RPM_MAX);
        if (gamepad1.bWasPressed()) lowest = Double.NaN;
        if (gamepad1.dpadLeftWasPressed()) moveGate(-Tuning.GATE_BENCH_STEP);
        if (gamepad1.dpadRightWasPressed()) moveGate(Tuning.GATE_BENCH_STEP);
        path.wantFire = gamepad1.a;
        path.wantCollect = gamepad1.right_trigger > 0.5;
        path.wantSpit = gamepad1.left_trigger > 0.5;
        // feeding starts from closed, whatever the servo was moved to
        if (path.wantFire) path.benchGate = Double.NaN;
        if (gamepad1.x) {
            rpm = 0;
            path.cancel(time);
            robot.flywheel.off();
        }
        robot.flywheel.benchRpm = rpm;
        robot.flywheel.idleOn = rpm > 0;
    }

    private void moveGate(double step) {
        BallPath path = robot.ballPath;
        double from = Double.isNaN(path.benchGate) ? Tuning.GATE_CLOSED : path.benchGate;
        double range = Tuning.GATE_BENCH_RANGE;
        double to = Range.clip(from + step, Tuning.GATE_CLOSED - range, Tuning.GATE_CLOSED + range);
        path.benchGate = Range.clip(to, 0, 1);
    }

    @Override
    protected void addLines(List<String> warnings) {
        double servo = robot.ballPath.benchGate;
        if (Double.isNaN(servo)) {
            servo = robot.ballPath.state() == BallPath.State.OPEN ? Tuning.GATE_OPEN : Tuning.GATE_CLOSED;
        }
        NormalizedRGBA c = colour.getNormalizedColors();
        line("counts", Integer.toString(robot.flywheel.leftCounts() - startCounts));
        line("rpmL", whole(robot.flywheel.rpmLeft()));
        line("rpmR", whole(robot.flywheel.rpmRight()));
        line("low rpm", Double.isNaN(lowest) ? "-" : whole(lowest));
        line("servo", String.format(Locale.US, "%.2f", servo));
        line("rgb", String.format(Locale.US, "%.3f %.3f %.3f", c.red, c.green, c.blue));
        line("mm", whole(((DistanceSensor) colour).getDistance(DistanceUnit.MM)));
    }
}
