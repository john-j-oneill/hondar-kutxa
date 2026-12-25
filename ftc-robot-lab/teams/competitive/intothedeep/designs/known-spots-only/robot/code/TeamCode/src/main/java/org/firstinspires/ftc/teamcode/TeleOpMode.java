package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.eventloop.opmode.TeleOp;
import com.qualcomm.robotcore.hardware.Gamepad;

/** Everything on gamepad1. This class only reads buttons and calls mechanisms. */
@TeleOp(name = "TeleOp")
public class TeleOpMode extends OpMode {
    private Robot robot;
    private final Gamepad last = new Gamepad();   // last loop's buttons, to see new presses
    private boolean afterAuto;
    private double leftSince = -1;                // when D-pad left went down; -1 once it has done its job
    private int rumbled;                          // warnings already rumbled for

    @Override
    public void init() {
        afterAuto = blackboard.containsKey(Robot.ZEROS);
        robot = new Robot(hardwareMap, !afterAuto);
    }

    @Override
    public void start() {
        boolean onRung = Boolean.TRUE.equals(blackboard.remove(Robot.ON_RUNG));
        robot.read();
        robot.drive.start(0, 0, 0, time);
        // Without an AUTO before, the claw was loaded by hand.
        robot.sup.start(!afterAuto, onRung, time);
        robot.hand.update();
        robot.latch.update();
        last.copy(gamepad1);
    }

    @Override
    public void loop() {
        robot.read();
        buttons();
        if (robot.sup.leavingRung()) robot.drive.sticks(0, 0, 0);
        else robot.drive.sticks(gamepad1.left_stick_x, -gamepad1.left_stick_y, gamepad1.right_stick_x);
        // Square-up poses: the stubs must be free to turn the robot against a wall or the barrier.
        Superstructure.Pose p = robot.sup.pose;
        robot.drive.holdHeading = p != Superstructure.Pose.WALL && p != Superstructure.Pose.CHAMBER
                && p != Superstructure.Pose.BASKET;
        robot.update(time);
        if (robot.sup.warnings != rumbled) {
            rumbled = robot.sup.warnings;
            gamepad1.rumble(Tuning.RUMBLE_MS);
        }
        robot.show(telemetry);
        // For measuring DRIVE_COUNTS_PER_MM and STRAFE_SCALE against a tape.
        telemetry.addData("moved", "%.0f ahead, %.0f right, mm", robot.drive.fieldX(), -robot.drive.fieldY());
        telemetry.update();
    }

    private void buttons() {
        Gamepad g = gamepad1;
        Superstructure s = robot.sup;
        boolean a = g.a && !last.a && !g.start;       // Start + A or B picks the gamepad's user
        boolean b = g.b && !last.b && !g.start;
        boolean x = g.x && !last.x;
        boolean y = g.y && !last.y;
        boolean claw = g.right_bumper && !last.right_bumper;
        boolean score = g.right_trigger > Tuning.TRIGGER_PRESS && !(last.right_trigger > Tuning.TRIGGER_PRESS);
        boolean up = g.dpad_up && !last.dpad_up;
        boolean down = g.dpad_down && !last.dpad_down;
        // RE-ZERO is next to the fine-lift buttons, so it needs a hold.
        if (g.dpad_left && !last.dpad_left) {
            leftSince = time;
            s.otherButton();
        }
        boolean rezero = g.dpad_left && leftSince >= 0 && time - leftSince >= Tuning.REZERO_HOLD_S;
        if (rezero) leftSince = -1;
        if (!g.dpad_left) leftSince = -1;
        boolean hangUp = g.left_bumper && !last.left_bumper;
        boolean hang = g.start && !last.start && !g.a && !g.b;
        boolean cancel = g.back && !last.back;

        if (a || b || x || y || claw || score || up || down || rezero || hangUp || hang) s.otherButton();
        if (a) s.floor(time);
        if (b) s.wall(time);
        if (x) s.chamber(time);
        if (y) s.basket(time);
        if (claw) s.toggleClaw(time);
        if (score) s.score(time);
        if (up) s.nudge(Tuning.LIFT_STEP, time);
        if (down) s.nudge(-Tuning.LIFT_STEP, time);
        if (rezero) s.rezero(time);
        if (hangUp) s.hangUp(time);
        if (hang) s.hang(time);
        if (cancel) s.cancel(time);       // last, so it wins over anything pressed with it
        last.copy(g);
    }
}
