package org.firstinspires.ftc.teamcode;

/**
 * Every number someone might tune. Lengths: lift in mm of carriage travel, arm in degrees (0 level, + up).
 * M measured, S from a vendor or the manual, C computed from the CAD, A assumed. Nothing is M yet.
 */
final class Tuning {
    private Tuning() { }

    // ---- scales (C, from motor and gear data: check each on the bench) ----
    static final double LIFT_COUNTS_PER_MM = 4.405;     // counts/mm
    static final double ARM_COUNTS_PER_DEG = 3.2;       // counts/deg
    static final double DRIVE_COUNTS_PER_MM = 2.244;    // counts/mm

    // ---- lift ----
    static final double LIFT_MIN = 0, LIFT_MAX = 690;   // mm, software.md. There is no top sensor
    static final double LIFT_SLOW = 50;                 // mm from each end where power is limited, A
    static final double LIFT_SLOW_POWER = 0.35;         // power, A
    static final double LIFT_KG = 0.12;                 // power that holds the carriage, C (20 N of 166 N)
    static final double LIFT_KP = 0.008;                // power per count, A: tune
    static final double LIFT_KD = 0.0007;               // power per count/s, damps overshoot, A: tune
    static final double LIFT_TOL = 5;                   // mm, A
    static final double SNAP_TOL = 10;                  // mm for the CHAMBER snap: 30 N of CLIP holds the lift 5.1 mm short, C
    static final double LIFT_MOVE_S = 3;                // s, A
    static final double HANG_S = 6;                     // s, A
    static final double HANG_END = -5;                  // mm: stop pulling here even if the sensor never answers, A
    static final double HANG_HOLD_AT = -1;              // mm: hold just inside the sensor, A
    static final double HANG_HOLD_KP = 0.03;            // power per count while holding the robot, A: tune
    static final double HANG_HOLD_KD = 0.0012;          // power per count/s, A
    static final double HANG_HOLD_POWER = 0.2;          // constant downward power while holding, A: tune

    // ---- arm ----
    static final double ARM_KP = 0.02;                  // power per count, A: tune
    static final double ARM_KD = 0.0013;                // power per count/s, damps overshoot, A: tune
    static final double ARM_KG = 0.09;                  // power that holds the level arm, C (1.2 of 12.8 Nm)
    static final double ARM_CHAMBER_KP = 0.06;          // power per count while holding at CHAMBER (30 N gives under 5 deg), A: tune
    static final double ARM_CHAMBER_KD = 0.0025;        // power per count/s for the same, A: tune
    static final double ARM_TOL = 2;                    // deg, A
    static final double ARM_MOVE_S = 2.5;               // s, A
    static final double ARM_POWER = 0.6;                // power, software.md (1.0 only at CHAMBER)
    static final double ARM_STALL_S = 0.3;              // s, A
    static final double ARM_CHAMBER_ERR_DEG = 5;        // deg, A
    static final double ARM_START = -41;                // deg at the start of a match, C
    static final double ARM_SENSOR = -46.6;             // deg where the arm sensor presses, C
    static final double ARM_SAFE_LOW = -41;             // deg: lowest the arm may be with the lift low, C
    static final double ARM_HOME_PARK = -20;            // deg while the lift runs down to its sensor, C

    // ---- protection ----
    static final double STALL_S = 0.2;                  // s, A (power must be cut within 0.25 s)
    static final double STALL_SPEED = 100;              // counts/s, A
    static final double STALL_POWER = 0.25;             // power below which a still motor is not a stall, A
    static final double ARM_FLOOR_GIVE = 3;             // deg under ARM_SAFE_LOW the arm may sag before the lift waits (-44), A
    static final double ARM_LOW_MIN_LIFT = 60;          // mm: arm below ARM_SAFE_LOW needs the lift this high, A
    static final double ARM_FLOOR_MARGIN = 10;          // mm the lift waits above that while the arm comes up, A
    static final double JAW_LOW = 45, JAW_HIGH = 95;    // mm: jaws closed in here or they hit the decks, C + margin
    static final double JAW_WAIT_ABOVE = 35;            // mm above JAW_HIGH the lift waits while the jaws close, A
    static final double JAW_WAIT_BELOW = 20;            // mm below JAW_LOW the lift waits while the jaws close, A

    // ---- sequences and start position ----
    static final double LIFT_START = 30.5;              // mm at the start of a match, C
    static final double CLAW_S = 0.3;                   // s for the claw to move, A
    static final double LATCH_S = 0.5;                  // s for the latch to move, A
    static final double ARM_DELAY_S = 0.2;              // s the arm starts after the lift, software.md
    static final double HANG_SENSOR_BELOW = 60;         // mm: the hang believes the lift sensor under this reading, A
    static final double HANG_BACK_SPEED = 80;           // mm/s going back up to HANG UP, A
    static final double HANG_BACK_LEAD = 15;            // mm the aim may run ahead of the lift on the way, A
    static final double REZERO_HOLD_S = 1;              // s D-pad left must be held
    static final int RUMBLE_MS = 500;                   // ms of rumble for a new warning, A
    static final double LATCH_MAX_LIFT = 15;            // mm: the latch only goes in at or below this
    static final double HOME_POWER = 0.25;              // power, A
    static final double HOME_S = 4;                     // s, A
    static final double HOME_LIFT = 150;                // mm, A
    static final double RUNG_RAISE = 40;                // mm up at PLAY when AUTO left the claw on the rung, C
    static final double RUNG_RAISE_S = 1;               // s the sticks wait for that at most, A

    // ---- servos, all A: find each on the bench ----
    static final double CLAW_CLOSED = 0.50, CLAW_OPEN = 0.64;
    static final double WRIST_A = 0.33, WRIST_B = 0.67;
    static final double LATCH_OUT = 0.33, LATCH_IN = 0.67;

    // ---- poses: lift mm, arm deg (C) ----
    static final double FLOOR_LIFT = 8, FLOOR_ARM = -41, FLOOR_LIFTED = 85;
    static final double WALL_LIFT = 170, WALL_ARM = -46.6, WALL_LIFTED = 271;
    static final double CHAMBER_LIFT = 595, CHAMBER_ARM = -46.6, CHAMBER_SNAP = 506;
    static final double BASKET_LIFT = 688, BASKET_ARM = 55;
    static final double HANG_LIFT = 381, HANG_ARM = 90;
    static final double TOUCH_LIFT = 340, TOUCH_ARM = 0;
    static final double WALL_BACK = 152, CHAMBER_BACK = 152, BASKET_BACK = 203;  // mm
    static final double LIFT_STEP = 25;                 // mm for one D-pad press

    // ---- drive ----
    static final double ACCEL = 4400;                   // counts/s^2 with the lift up (0.2 g), software.md
    static final double LIFT_UP_STICKS = 1.0 / 3;       // share of DRIVE_MAX the sticks reach above ACCEL_ABOVE
    static final double HALT_RELEASE = 0.15;            // stick under this: sticks work again after CANCEL or ARM STALL
    static final double HALT_CALM = 0.5, HALT_CALM_S = 0.5;  // or under this stick for this many s
    static final double ACCEL_ABOVE = 150;              // mm of lift where that limit starts, software.md
    static final double DRIVE_MAX = 2600;               // counts/s, A
    static final double AUTO_SPEED = 1600;              // counts/s, about 28 in/s, A
    static final double CREEP_SPEED = 340;              // counts/s, about 6 in/s, A
    static final double TURN_MAX = 120;                 // deg/s, A
    static final double TURN_RADIUS = 312.5;            // mm, C (half track + half wheelbase)
    static final double HEADING_KP = 30;                // counts/s per degree, holding a heading with the sticks, A
    static final double TURN_KP = 45;                   // counts/s per degree, turning during a move, A: tune
    static final double POS_KP = 5;                     // 1/s: speed per distance left, for the last few cm, A
    static final double BRAKE_SHARE = 0.6;              // share of ACCEL used to plan stopping a move, A
    static final double BRAKE_SHARE_TURNING = 0.4;      // the same while the robot still has to turn, A
    static final double TURNING_DEG = 20;               // deg left to turn that counts as turning, A
    static final double TURN_BRAKE_SHARE = 0.3;         // the same for stopping a turn, A
    static final double TURN_SHARE = 0.35;               // share of ACCEL a turning move may use to swing its own path, A
    static final double STRAFE_SCALE = 0.9;             // sideways: robot travel / wheel travel, A: measure
    static final double ARRIVE_MM = 15, ARRIVE_DEG = 3; // A
    static final double ARRIVE_SPEED = 600;             // counts/s: faster than this is passing, not arriving, A
    static final double PASS_MM = 50, PASS_DEG = 6;      // close enough to a point that is only passed, A
    static final double BACK_S = 2;                     // s for a back-off, A
    static final double STICK_DEADBAND = 0.05;          // stick, A
    static final double TRIGGER_PRESS = 0.5;            // trigger

    // ---- AUTO. Field inches (field.md axes), heading 0 = +X, CCW +, blue side. Position = wheel centre ----
    static final double FIELD_HALF = 70.5;              // in, A (slightly under 72)
    static final double STUB_OUT = 0;                   // mm, 0..-25, set per field
    static final double STUB_REACH = 254;               // mm from wheel centre to stub tips, C
    static final double CORNER_HALF_WIDTH = 180;        // mm used to put both stubs on the corner walls, C
    static final double PUSH_IN = 1.5;                  // in driven past the corner to square up, A
    static final double START_X = -62.1, START_Y = 38.0, START_H = 90;
    static final double CLEAR_X = -56, CLEAR_Y = 42, CLEAR_H = 90;
    static final double PRE_X = -52.8, PRE_Y = 52.8, BASKET_H = 135;
    static final double STANDOFF_X = -40.4, PICKUP_X = -32.4, MARK_H = 0;
    static final double MARK1_Y = 48, MARK2_Y = 58;
    static final double W1_X = -45, W1_Y = 32;
    static final double W2_X = -8, W2_Y = 32, RUNG_H = 270;
    static final double TOUCH_Y = 24.75;                // in: stubs stop on the barrier here
    static final double TOUCH_SQUARE = 2;               // in asked for beyond that, to square up, A
    static final double AUTO_END = 29.5;                // s, A
    static final double TRIP_MIN = 10.5;                // s needed for another SAMPLE, software.md
    static final double TOUCH_STUCK_ABOVE = 310;        // mm: friction held the lift up, C
    static final double TOUCH_PUSH_TO = 265;            // mm, C
    static final double TOUCH_SETTLE_S = 1.0;           // s, A
    static final double TOUCH_PUSH_S = 1.0;             // s, A
    static final double TOUCH_PUSH = 0.15;              // power, A
    // time limit of each step, s, A
    static final double LEAVE_S = 1.5, RAISE_S = 3.5, IN_S = 2.0, OUT_S = 2.0, FETCH_S = 3.5, GRAB_S = 2.5;
    static final double CLOSE_S = 1.5, BRING_BACK_S = 2.0, LOWER_END_S = 4.0, CROSS_S = 4.0, APPROACH_S = 2.5;
    static final double CORNER_ACCEPT_IN = 3;           // in: a timed-out drive into the corner counts only this close
    static final double RAISED_LIFT = 680, RAISED_ARM = 52;  // mm, deg: high enough to drive into the corner
    static final double FETCH_LIFT = 15;                // mm: low enough to drive to the SAMPLE
}
