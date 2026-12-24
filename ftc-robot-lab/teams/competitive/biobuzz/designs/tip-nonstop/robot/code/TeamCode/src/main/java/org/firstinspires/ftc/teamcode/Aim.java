package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.util.Range;
import java.util.List;

/**
 * Turns the back of the robot to our own raised CELL, and watches it so we stop feeding if the HIVE tips.
 * There are two CELLs: "audience" (shot at heading 0) and "far" (heading 180).
 */
public class Aim {
    public enum State { OFF, TURN, DONE }

    private final String audienceName, farName;
    private State state = State.OFF;
    private boolean audience = true;
    private String block;                   // why feeding isn't allowed, null when it is
    private boolean seenInTurn;             // the cell was seen raised during this turn
    private boolean hiveMoved;              // kept for AUTO: a tipped HIVE stays tipped
    private int locks;                      // turns that ended with the cell in sight
    private double targetHeading, turnPower, turnStart, inToleranceSince = -1;
    private double upHeight = Double.NaN;   // height of the cell when we first saw it raised
    private int lowFrames;
    private double audienceSeenUp = -100, farSeenUp = -100;

    public Aim(boolean red) {
        String alliance = red ? "RED" : "BLUE";
        audienceName = alliance + " AUDIENCE";
        farName = alliance + " SCORING";
    }

    public State state() { return state; }
    public boolean audienceCell() { return audience; }
    public boolean blocked() { return block != null; }
    public boolean feedBlocked() { return blocked() || state == State.TURN; }
    public boolean hiveMoved() { return hiveMoved; }
    public int locks() { return locks; }
    public double turnPower() { return turnPower; }
    public String screenState() { return block != null ? block : state.name(); }

    /** Was the cell we are using seen raised at or after this time? */
    public boolean sawUpSince(double time) {
        return (audience ? audienceSeenUp : farSeenUp) >= time;
    }

    /** A new aim also forgets why the last one refused. */
    public void start(double time, double heading) {
        chooseCell(heading);
        forgetCell();
        seenInTurn = false;
        state = State.TURN;
        targetHeading = audience ? 0 : 180;
        turnStart = time;
        inToleranceSince = -1;
        turnPower = 0;
    }

    public void off() {
        state = State.OFF;
        turnPower = 0;
    }

    public void resetTimers() {
        audienceSeenUp = farSeenUp = -100;
        hiveMoved = false;
    }

    /** AUTO's first volley: our CELL is up at the start by rule, so not seeing it doesn't stop us. */
    public void ignoreNoTarget() {
        if ("NO TARGET".equals(block)) block = null;
    }

    private void forgetCell() {
        upHeight = Double.NaN;
        lowFrames = 0;
        block = null;
    }

    private String cellName() {
        return audience ? audienceName : farName;
    }

    private void chooseCell(double heading) {
        audience = Math.abs(heading) <= 90;
    }

    /** Height of a sighting above the tiles. The camera is pitched up, so both y and z count. */
    private static double height(TagCamera.Sight s) {
        double pitch = Math.toRadians(Tuning.CAM_PITCH_DEG);
        return Tuning.CAM_UP_IN + s.y * Math.sin(pitch) + s.z * Math.cos(pitch);
    }

    /** Heading that points the back of the robot at a sighting. */
    private static double headingTo(TagCamera.Sight s, double heading) {
        double pitch = Math.toRadians(Tuning.CAM_PITCH_DEG);
        double behind = Tuning.CAM_BACK_IN + s.y * Math.cos(pitch) - s.z * Math.sin(pitch);
        return Drive.wrap(heading - Math.toDegrees(Math.atan2(s.x, behind)));
    }

    public void update(double time, List<TagCamera.Sight> fresh, double heading, boolean fireHeld,
            boolean cameraOk) {
        boolean watching = state != State.OFF || fireHeld;
        if (!watching) {
            chooseCell(heading);
            forgetCell();
        }
        if (fresh != null) {
            noteRaised(time, fresh);
            if (watching) watchCell(fresh);
        }
        if (state == State.TURN) turn(time, fresh, heading, cameraOk);
    }

    private void noteRaised(double time, List<TagCamera.Sight> fresh) {
        for (TagCamera.Sight s : fresh) {
            if (height(s) < Tuning.CELL_UP_MIN_IN) continue;
            if (s.cluster.equals(audienceName)) audienceSeenUp = time;
            if (s.cluster.equals(farName)) farSeenUp = time;
        }
    }

    private void watchCell(List<TagCamera.Sight> fresh) {
        for (TagCamera.Sight s : fresh) {
            if (!s.cluster.equals(cellName())) continue;
            double h = height(s);
            if (Double.isNaN(upHeight)) {
                if (h < Tuning.CELL_UP_MIN_IN) block = "NOT UP";
                else upHeight = h;
            } else if (h < upHeight - Tuning.TIP_DROP_IN) {
                lowFrames++;
                if (lowFrames >= Tuning.TIP_FRAMES) {
                    block = "HIVE MOVING";
                    hiveMoved = true;
                }
            } else {
                lowFrames = 0;
            }
        }
    }

    private void turn(double time, List<TagCamera.Sight> fresh, double heading, boolean cameraOk) {
        if (fresh != null) {
            for (TagCamera.Sight s : fresh) {
                if (!s.cluster.equals(cellName()) || height(s) < Tuning.CELL_UP_MIN_IN) continue;
                targetHeading = headingTo(s, heading);
                seenInTurn = true;
            }
        }
        double error = Drive.wrap(targetHeading - heading);
        if (Math.abs(error) <= Tuning.AIM_TOL_DEG) {
            turnPower = 0;
            if (inToleranceSince < 0) inToleranceSince = time;
        } else {
            // turn is clockwise positive, heading counter-clockwise, hence the minus
            double size = Range.clip(Tuning.AIM_P * Math.abs(error), Tuning.AIM_MIN, Tuning.AIM_MAX);
            turnPower = -Math.signum(error) * size;
            inToleranceSince = -1;
        }
        // with a camera, don't settle for the IMU heading before it has had the whole turn to find the cell
        boolean held = inToleranceSince >= 0 && time - inToleranceSince >= Tuning.AIM_HOLD_S;
        if ((held && (seenInTurn || !cameraOk)) || time - turnStart >= Tuning.AIM_LIMIT_S) finish(cameraOk);
    }

    private void finish(boolean cameraOk) {
        state = State.DONE;
        turnPower = 0;
        if (block != null) return;
        if (seenInTurn) locks++;
        else if (cameraOk) block = "NO TARGET";
    }
}
