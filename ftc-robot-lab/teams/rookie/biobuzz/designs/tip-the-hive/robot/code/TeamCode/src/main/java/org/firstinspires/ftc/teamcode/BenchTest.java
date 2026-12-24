package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.eventloop.opmode.Utility;
import com.qualcomm.robotcore.util.Range;
import java.util.Locale;

/**
 * Try one thing at a time, with the robot ON BLOCKS and no balls (except for FEED).
 * dpad left/right: choose. dpad up/down: change the number. A: run it. X: stop.
 */
@Utility(name = "Hive Bench", description = "Check motors, gate, feed step and speed. Robot on blocks.")
public class BenchTest extends OpMode {
    private enum Item { LEFT, RIGHT, INTAKE, FLYWHEEL, GATE_CLOSED, GATE_OPEN, FEED, SPEED, COUNTS }

    private Robot robot;
    private Item item = Item.LEFT;
    private boolean armed;              // A has been pressed since this item was chosen
    private boolean gateMoved;
    private int shownCounts;
    private int leftZero;
    private int rightZero;

    @Override
    public void init() {
        robot = new Robot(hardwareMap);     // nothing moves until a button is pressed
        showScreen();
    }

    @Override
    public void start() {
        gamepad1.resetEdgeDetection();
    }

    @Override
    public void loop() {
        boolean next = gamepad1.dpadRightWasPressed();
        boolean previous = gamepad1.dpadLeftWasPressed();
        boolean up = gamepad1.dpadUpWasPressed();
        boolean down = gamepad1.dpadDownWasPressed();
        boolean pressed = gamepad1.aWasPressed();

        if (next) {
            choose(1);
        } else if (previous) {
            choose(-1);
        } else if (gamepad1.x) {
            stopMotors();
        } else {
            if (up) {
                change(1);
            }
            if (down) {
                change(-1);
            }
            if (pressed) {
                press();
            }
        }
        runItem();
        showScreen();
    }

    private void choose(int direction) {
        stopMotors();
        Item[] all = Item.values();
        item = all[(item.ordinal() + direction + all.length) % all.length];
        shownCounts = 0;
    }

    private void stopMotors() {
        armed = false;
        robot.drive.stop();
        robot.intake.stop(time);
        robot.flywheel.off(time);
    }

    /** dpad up (+1) or down (-1). Found values go straight into Tuning until the app restarts. */
    private void change(int direction) {
        switch (item) {
            case GATE_CLOSED:
                Tuning.GATE_CLOSED = Range.clip(Tuning.GATE_CLOSED + 0.01 * direction, 0, 1);
                break;
            case GATE_OPEN:
                Tuning.GATE_OPEN = Range.clip(Tuning.GATE_OPEN + 0.01 * direction, 0, 1);
                break;
            case FEED:
                Tuning.FEED_COUNTS = Range.clip(Tuning.FEED_COUNTS + 20 * direction, 20, 1200);
                break;
            case SPEED:
                Tuning.RPM_START = Range.clip(Tuning.RPM_START + Tuning.RPM_STEP * direction,
                        Tuning.RPM_MIN, Tuning.RPM_MAX);
                robot.flywheel.setTarget(Tuning.RPM_START, time);
                break;
            default:
                break;                  // nothing to change on the other items
        }
    }

    /** What happens once, at the moment A is pressed. */
    private void press() {
        armed = true;
        if (item == Item.FEED && !robot.intake.feeding()) {
            robot.shooter.benchGate(Tuning.GATE_CLOSED);
            gateMoved = true;
            robot.intake.startFeed(time);
        } else if (item == Item.SPEED) {
            robot.flywheel.setTarget(Tuning.RPM_START, time);
            robot.flywheel.toggle(time);
        } else if (item == Item.COUNTS) {
            leftZero = robot.drive.leftCounts();
            rightZero = robot.drive.rightCounts();
        }
    }

    /** Every loop: move only what the chosen item needs. */
    private void runItem() {
        boolean held = armed && gamepad1.a;
        double power = held ? 0.2 : 0;
        switch (item) {
            case LEFT:
                robot.drive.benchRun(power, 0);
                shownCounts = robot.drive.leftCounts();
                break;
            case RIGHT:
                robot.drive.benchRun(0, power);
                shownCounts = robot.drive.rightCounts();
                break;
            case INTAKE:
                robot.intake.benchHold(held, time);
                robot.intake.update(time, false);
                shownCounts = robot.intake.counts();
                break;
            case FLYWHEEL:
                shownCounts = robot.flywheel.benchRun(power);
                break;
            case GATE_CLOSED:
            case GATE_OPEN:
                if (armed) {
                    robot.shooter.benchGate(item == Item.GATE_OPEN ? Tuning.GATE_OPEN : Tuning.GATE_CLOSED);
                    gateMoved = true;
                }
                break;
            case FEED:
                // Holding A keeps a STALLED message on the screen.
                robot.intake.setButtons(false, held);
                robot.intake.update(time, false);
                break;
            case SPEED:
                robot.flywheel.update(time);
                break;
            case COUNTS:
                robot.drive.benchRoll();
                break;
            default:
                break;
        }
    }

    private String value() {
        switch (item) {
            case GATE_CLOSED:
                return String.format(Locale.US, "%.2f", Tuning.GATE_CLOSED);
            case GATE_OPEN:
                return String.format(Locale.US, "%.2f", Tuning.GATE_OPEN);
            case FEED:
                return String.valueOf(Tuning.FEED_COUNTS);
            case SPEED:
                return String.valueOf(Tuning.RPM_START);
            case COUNTS:
                return "left=" + (robot.drive.leftCounts() - leftZero)
                        + " right=" + (robot.drive.rightCounts() - rightZero);
            default:
                return String.valueOf(shownCounts);
        }
    }

    private void showScreen() {
        telemetry.addData("item", item);
        telemetry.addData("value", value());
        if (item == Item.SPEED) {
            telemetry.addData("flywheel", robot.flywheel.status());
        }
        if (item == Item.INTAKE || item == Item.FEED) {
            telemetry.addData("intake", robot.intake.status());
        }
        telemetry.addData("note", "copy the values you like into Tuning.java");
        telemetry.update();
    }

    @Override
    public void stop() {
        if (robot == null) {
            return;
        }
        stopMotors();
        // Only close a gate that this test moved.
        if (gateMoved) {
            robot.shooter.benchGate(Tuning.GATE_CLOSED);
        }
    }
}
