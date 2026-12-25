package org.firstinspires.ftc.teamcode;

import com.qualcomm.hardware.lynx.LynxModule;
import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.hardware.HardwareMap;
import java.util.List;
import org.firstinspires.ftc.robotcore.external.Telemetry;

/** Finds the devices, reads them once a loop, updates the mechanisms and writes the screen. */
final class Robot {
    static final String ZEROS = "zeros";     // blackboard: {lift mm, arm deg} to add to the encoders
    static final String ON_RUNG = "onRung";  // blackboard: AUTO ended with the claw on the rung

    final Drive drive;
    final Lift lift;
    final Arm arm;
    final Hand hand;
    final Latch latch;
    final Superstructure sup;
    private final List<LynxModule> hubs;

    /** reset: the robot is in its start position and the encoders count from here. */
    Robot(HardwareMap map, boolean reset) {
        hubs = map.getAll(LynxModule.class);
        for (LynxModule h : hubs) h.setBulkCachingMode(LynxModule.BulkCachingMode.MANUAL);
        drive = new Drive(map);
        lift = new Lift(map, reset);
        arm = new Arm(map, reset);
        hand = new Hand(map);
        latch = new Latch(map);
        sup = new Superstructure(drive, lift, arm, hand, latch);
        double[] zeros = (double[]) OpMode.blackboard.get(ZEROS);
        if (reset || zeros == null) {
            lift.offset = Tuning.LIFT_START;
            arm.offset = Tuning.ARM_START;
        } else {
            lift.offset = zeros[0];
            arm.offset = zeros[1];
        }
        if (reset || zeros == null) lift.zeroAtInit();
        saveZeros();
    }

    private void saveZeros() {
        OpMode.blackboard.put(ZEROS, new double[] {lift.offset, arm.offset});
    }

    void read() {
        for (LynxModule h : hubs) h.clearBulkCache();
        drive.read();
        lift.read();
        arm.read();
    }

    void update(double time) {
        sup.update(time);
        boolean liftHigh = lift.pos > Tuning.ACCEL_ABOVE || lift.goal() > Tuning.ACCEL_ABOVE;
        drive.update(time, liftHigh);
        if (drive.fault != null) {
            sup.warn(drive.fault);
            drive.fault = null;
        }
        saveZeros();
    }

    void show(Telemetry screen) {
        screen.addData("pose", sup.pose);
        screen.addData("lift", Math.round(lift.pos));
        screen.addData("arm", Math.round(arm.pos));
        screen.addData("claw", hand.closed() ? "CLOSED" : "OPEN");
        screen.addData("latch", latch.in ? "IN" : "OUT");
        screen.addData("drive", drive.state);
        screen.addData("warn", sup.warn);
    }
}
