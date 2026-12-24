package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import java.util.List;
import java.util.Locale;

/** What every OpMode shares: build the robot, show the screen, close the camera. */
public abstract class RobotOp extends OpMode {
    protected final boolean red;
    protected Robot robot;

    protected RobotOp(boolean red) {
        this.red = red;
    }

    /** A test replaces this with a pretend camera. */
    protected TagCamera makeCamera() { return new WebcamTags(hardwareMap); }

    @Override
    public void init() {
        robot = new Robot(hardwareMap, red, makeCamera());
    }

    @Override
    public void init_loop() {
        robot.update(time);
        show();
    }

    @Override
    public void start() {
        robot.start();
        // presses made during INIT must not act at PLAY
        gamepad1.resetEdgeDetection();
        gamepad2.resetEdgeDetection();
    }

    @Override
    public void stop() {
        if (robot == null) return;
        robot.allOff(time);
        robot.camera.close();
    }

    /** Lines only one OpMode has. */
    protected void addLines(List<String> warnings) {}

    protected void show() {
        Flywheel fly = robot.flywheel;
        BallPath path = robot.ballPath;
        List<String> warnings = robot.warnings(time);
        addLines(warnings);
        line("balls", path.count() + " " + path.letters());
        line("full", path.full() ? "yes" : "no");
        line("path", path.state().name());
        line("rpm", whole(fly.rpm()));
        line("target", whole(fly.target()));
        line("ready", fly.ready() ? "yes" : "no");
        line("encoder", fly.usingLeft() ? "L" : "R");
        line("aim", robot.aim.screenState());
        line("cell", robot.aim.audienceCell() ? "audience" : "far");
        line("heading", whole(robot.drive.heading()));
        line("sensors", path.ignoreSensors ? "IGNORED" : "on");
        line("drive", robot.drive.fieldRelative ? "field" : "robot");
        line("beams", "gate " + beam(path.gateBlocked()) + ", full " + beam(path.fullBlocked()));
        line("camera", robot.camera.ok() ? "ok" : "none");
        line("shot", fly.wallShot ? "wall" : "normal");
        line("idle", fly.idleOn ? "on" : "off");
        line("amps", String.format(Locale.US, "%.1f", robot.amps()));
        line("loop", whole(robot.loopSeconds() * 1000));
        line("warn", String.join("; ", warnings));
        telemetry.update();
    }

    protected void line(String key, String value) {
        telemetry.addData(key, value);
    }

    protected static String whole(double value) {
        return Long.toString(Math.round(value));
    }

    private static String beam(boolean blocked) {
        return blocked ? "blocked" : "clear";
    }
}
