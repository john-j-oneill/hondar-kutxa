package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.eventloop.opmode.Utility;
import com.qualcomm.robotcore.util.Range;
import java.util.Locale;

/**
 * Try one thing at a time, with the robot ON BLOCKS and no balls (except for FEED).
 * dpad left/right: choose. dpad up/down: change the number. A: run it. X: stop.
 *
 * The numbers changed here are this test's own copies. TeleOp and AUTO don't see them: write the ones you
 * like into Tuning.java.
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
    private double gateClosed;
    private double gateOpen;
    private int feedCounts;
    private int rpm;

    @Override
    public void init() {
        robot = new Robot(hardwareMap);     // nothing moves until a button is pressed
        gateClosed = Tuning.GATE_CLOSED;
        gateOpen = Tuning.GATE_OPEN;
        feedCounts = Tuning.FEED_COUNTS;
        rpm = Tuning.RPM_START;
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

    /** dpad up (+1) or down (-1). */
    private void change(int direction) {
        switch (item) {
            case GATE_CLOSED:
                gateClosed = Range.clip(gateClosed + 0.01 * direction, 0, 1);
                break;
            case GATE_OPEN:
                gateOpen = Range.clip(gateOpen + 0.01 * direction, 0, 1);
                break;
            case FEED:
                feedCounts = Range.clip(feedCounts + 20 * direction, 20, 1200);
                break;
            case SPEED:
                rpm = Range.clip(rpm + Tuning.RPM_STEP * direction,
                        Tuning.RPM_MIN, Tuning.RPM_MAX);
                robot.flywheel.setTarget(rpm, time);
                break;
            default:
                break;                  // nothing to change on the other items
        }
    }

    /** What happens once, at the moment A is pressed. */
    private void press() {
        armed = true;
        if (item == Item.FEED && !robot.intake.feeding()) {
            robot.shooter.benchGate(gateClosed);
            gateMoved = true;
            robot.intake.forgetStep();      // the bench always runs a whole step
            robot.intake.startFeed(time, feedCounts);
        } else if (item == Item.SPEED) {
            robot.flywheel.setTarget(rpm, time);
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
                    robot.shooter.benchGate(item == Item.GATE_OPEN ? gateOpen : gateClosed);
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
                return String.format(Locale.US, "%.2f", gateClosed);
            case GATE_OPEN:
                return String.format(Locale.US, "%.2f", gateOpen);
            case FEED:
                return String.valueOf(feedCounts);
            case SPEED:
                return String.valueOf(rpm);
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
            robot.shooter.benchGate(gateClosed);
        }
    }
}
