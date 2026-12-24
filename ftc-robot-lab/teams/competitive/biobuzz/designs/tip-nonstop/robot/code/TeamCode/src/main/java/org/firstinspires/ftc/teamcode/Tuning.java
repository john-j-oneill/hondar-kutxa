package org.firstinspires.ftc.teamcode;

/**
 * Every number someone might tune. Nothing here has been checked on the robot.
 * M = measured from CAD, S = from a source, C = computed, A = assumed (a guess to tune).
 */
public final class Tuning {
    private Tuning() {}

    // Flywheel. Speeds are wheel rpm.
    public static final double POLLEN_RPM = 2370;            // C
    public static final double NECTAR_RPM = 2370;            // C, same as POLLEN until tested
    public static final double WALL_RPM = 2280;              // C
    public static final double RPM_MIN = 2100;               // C
    public static final double RPM_MAX = 2700;               // C, shakes above this
    public static final double RPM_CUT = 2800;               // C, rpm: power off above this
    public static final double TRIM_RPM = 25;                // A, one D-pad press
    public static final double FLY_COUNTS_PER_REV = 40.55;   // C, encoder counts per wheel turn
    public static final double FLY_FF = 1.0 / 4143;          // C, power per rpm
    public static final double FLY_P = 0.001;                // A, power per rpm of error
    public static final double FLY_I = 0.002;                // A, power per rpm per second
    public static final double FLY_I_ZONE = 300;             // A, rpm: add up error only this close
    public static final double FLY_I_MAX = 0.2;              // A, power
    public static final double READY_FRACTION = 0.03;        // A, of target
    public static final int READY_LOOPS = 2;                 // A
    public static final double LOST_RPM = 300;               // A
    public static final double LOST_POWER = 0.3;             // A
    public static final double LOST_S = 1.0;                 // A, seconds
    public static final double STOPPED_RPM = 100;            // A, slow enough to run backward
    public static final double BACK_POWER = 0.15;            // A
    public static final double LOST_OTHER_RPM = 1000;        // A, the other encoder this fast: ours is dead

    // Feeding
    public static final double DIP_FRACTION = 0.05;          // A, of target: a ball was thrown
    public static final double DIP_FAILED_FRACTION = 0.5;    // A, lower than this is a dead encoder, not a ball
    public static final double FEED_LIMIT_S = 1.0;           // S (software.md), seconds
    public static final double GATE_SETTLE_S = 0.25;         // A, seconds closed before it opens again
    public static final double FEED_RAMP = 0.5;              // S (software.md), power
    public static final double FEED_INTAKE = 0.5;            // A, power
    public static final double BACK_OFF_S = 0.2;             // A, seconds the ramp runs back before the flag closes
    public static final double LATE_DIP_S = 0.2;             // A, a dip this soon after closing is still a shot

    // Gate servo. Find both positions on the Bench OpMode.
    public static final double GATE_CLOSED = 0.50;           // A
    public static final double GATE_OPEN = 0.89;             // A, about 95 degrees
    public static final double GATE_BENCH_RANGE = 0.45;      // A, how far Bench may move it
    public static final double GATE_BENCH_STEP = 0.01;       // A

    // Ball path. Powers are 0 to 1, times are seconds. All A.
    public static final double COLLECT_INTAKE = 1.0;
    public static final double COLLECT_RAMP = 0.35;
    public static final double COAST_S = 1.0;
    public static final double FULL_EJECT_S = 0.25;
    public static final double FULL_EJECT_NECTAR_S = 0.30;
    public static final double FULL_SETTLE_S = 0.4;
    public static final double FULL_BEAM_S = 0.3;
    public static final double WRONG_S = 0.6;
    public static final double REVERSE_RAMP = 0.5;
    public static final double UNJAM_RAMP = 0.3;
    public static final double SPIT_EMPTY_S = 1.5;
    public static final double BEAM_STUCK_S = 3.0;
    public static final double WARN_S = 3.0;

    // Colour sensor. All A.
    public static final double BALL_NEAR_MM = 60;
    public static final double BALL_GONE_MM = 70;
    public static final double RED_OVER_GREEN = 1.2;         // ratio: redder than this is red, not yellow
    public static final float COLOUR_GAIN = 2;

    // Drive
    public static final double COUNTS_PER_IN = 44.66;        // C
    public static final double STRAFE_SLIP = 1.15;           // A, extra wheel travel when strafing
    public static final double DRIVE_MAX_CPS = 2500;         // A, encoder counts per second
    public static final double SLOW = 0.35;                  // A
    public static final double DEADBAND = 0.05;              // A
    public static final double SLEW_PER_S = 2.5;             // C, full speed in 0.4 s
    public static final double GOTO_PER_IN = 3;              // A, inches per second for each inch to go
    public static final double ARRIVED_IN = 1;               // A

    // Camera (M) and aim (A). Inches and degrees.
    public static final double CAM_BACK_IN = 7.13;
    public static final double CAM_UP_IN = 7.40;
    public static final double CAM_PITCH_DEG = 48;
    public static final int CAM_WIDTH = 640;
    public static final int CAM_HEIGHT = 480;
    public static final float CAM_DECIMATION = 2;
    public static final double CELL_UP_MIN_IN = 52;          // height above the tiles
    public static final double TIP_DROP_IN = 3;
    public static final int TIP_FRAMES = 2;
    public static final double AIM_TOL_DEG = 3;
    public static final double AIM_LIMIT_S = 1.5;
    public static final double AIM_HOLD_S = 0.1;
    public static final double AIM_P = 0.015;                // turn power per degree
    public static final double AIM_MIN = 0.08;
    public static final double AIM_MAX = 0.4;

    // Protection and match time
    public static final double AMPS_LIMIT = 15;              // A
    public static final double AMPS_RECOVER = 13;            // A
    public static final double SCALE_PER_S = 1.0;            // A
    public static final double DRIVE_SCALE_MIN = 0.4;        // A
    public static final double INTAKE_SCALE_MIN = 0.5;       // A
    public static final double STALL_POWER = 0.2;            // A
    public static final double STALL_CPS = 100;              // A, encoder counts per second
    public static final double STALL_S = 1.0;                // A
    public static final double TELEOP_END_S = 119;           // A, PLAY comes after the field's clock starts
    public static final double AUTO_END_S = 29.0;            // A

    // Driver
    public static final double START_HOLD_S = 1.0;           // A, so claiming a gamepad doesn't zero the heading
    public static final int LOCKED_RUMBLE_MS = 300;          // A
    public static final int LONG_RUMBLE_MS = 500;            // A, each of the 2 or 3 long ones
    public static final int FULL_RUMBLE_MS = 800;            // A

    // AUTO pushing on something: a wheel asked for this much and hardly turning ends AUTO
    public static final double PUSH_ASKED_IPS = 8;           // A, inches per second
    public static final double PUSH_MOVING_FRACTION = 0.25;  // A, of what was asked
    public static final double PUSH_S = 0.4;                 // A

    // AUTO. Red field inches, blue is the same numbers turned 180 degrees. All A.
    public static final double AUTO_SPEED = 33;              // inches per second
    public static final double SWEEP_SPEED = 10;
    public static final double GARDEN_LATEST_S = 10;
    public static final double FIRE2_LATEST_S = 19;
    public static final double PARK_BY_S = 21;
    public static final double START_X = -13, START_Y = -62.8;
    public static final double LAUNCH_X = -13, LAUNCH_Y = -58.8;
    public static final double GARDEN_X = -61, GARDEN_Y = -50, SWEEP_Y = -61.5;
    public static final double PARK_X = -44, PARK1_Y = -55, PARK_Y = 36, PARK3_X = -56;
    public static final double FRAME_CLEAR_X = -35.4;        // C: beyond this the robot misses the HIVE frame
    public static final double BACK_LIMIT_S = 1.5;
    public static final double AIM_STEP_LIMIT_S = 2;
    public static final double FIRE1_LIMIT_S = 7;
    public static final double FIRE2_LIMIT_S = 5;
    public static final int FIRE_BALLS = 4;
    public static final int FIRE_MISSES = 2;
    public static final double SETTLE_S = 1.0;
    public static final double SEEN_RECENTLY_S = 0.5;
    public static final double GARDEN_LEG_LIMIT_S = 3;
    public static final double SWEEP_LIMIT_S = 2;
    public static final double DWELL_S = 0.5;
    public static final double BACK_OUT_LIMIT_S = 1.5;
    public static final double LAUNCH_LEG_LIMIT_S = 3;
    public static final double PARK1_LIMIT_S = 3;
    public static final double PARK2_LIMIT_S = 3.6;
    public static final double PARK3_LIMIT_S = 2;
}
