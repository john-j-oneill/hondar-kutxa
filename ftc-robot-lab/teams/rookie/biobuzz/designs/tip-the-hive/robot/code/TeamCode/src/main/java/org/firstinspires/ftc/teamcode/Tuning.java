package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.hardware.DcMotorSimple;

/**
 * Every number you might want to change. Nothing here has been run on the real robot yet.
 *
 * Each line says where the number came from:
 *   CAD      = measured or worked out from the 3D model
 *   SOURCE   = from a part's data sheet or the game rules
 *   COMPUTED = calculated from other numbers
 *   ASSUMED  = a sensible guess. Check these first.
 *
 * The Hive Bench OpMode tries other values on its own copies. A match only ever uses what is written here,
 * so type the values you like into this file.
 */
public final class Tuning {
    private Tuning() { }

    // ---- motor directions (CAD: mirrored motors, gears, belts). CHECK with wheels off the ground ----
    public static final DcMotorSimple.Direction LEFT_DIR = DcMotorSimple.Direction.REVERSE;
    public static final DcMotorSimple.Direction RIGHT_DIR = DcMotorSimple.Direction.FORWARD;
    public static final DcMotorSimple.Direction INTAKE_DIR = DcMotorSimple.Direction.REVERSE;
    public static final DcMotorSimple.Direction FLYWHEEL_DIR = DcMotorSimple.Direction.FORWARD;

    // ---- driving ----
    /** Encoder counts per inch of travel. COMPUTED from 28 counts per motor turn, 18.9:1, 90 mm wheel. */
    public static final double COUNTS_PER_INCH = 47.5;
    /** Power limit while the slow button is held. COMPUTED. */
    public static final double SLOW_POWER = 0.35;
    /** Seconds to go from stopped to full power, so the robot doesn't tip. COMPUTED. */
    public static final double ACCEL_S = 0.4;

    /** The turn stick is multiplied by this, because full power turns are too fast to aim. */
    public static final double TURN_SCALE = 0.5;

    // ---- intake ----
    /** Motor power for collecting and feeding. ASSUMED. */
    public static final double INTAKE_POWER = 0.5;
    /** Encoder counts for one feed step (about 120 mm of belt). COMPUTED: measure on the bench. */
    public static final int FEED_COUNTS = 508;
    /** A feed step gives up after this many seconds. ASSUMED. Longer than STALL_S, so a jam shows as a stall. */
    public static final double FEED_LIMIT_S = 2.0;
    // After each feed step the belt pushes the waiting balls back against the closed gate, so that every
    // ball starts its step from the same place. COMPUTED: 40 mm of belt.
    public static final int SEAT_COUNTS = 170;
    public static final double SEAT_LIMIT_S = 0.4;      // seconds, ASSUMED
    /** Length of one jam-clearing reverse pulse, seconds. ASSUMED. Long reverses empty the robot. */
    public static final double REVERSE_S = 0.2;
    /** Longest we let the belt run into the closed gate, seconds. ASSUMED. */
    public static final double COLLECT_LIMIT_S = 10;
    /** A motor that moves fewer than STALL_COUNTS in STALL_S seconds is stuck. ASSUMED. */
    public static final double STALL_S = 1.0;
    public static final int STALL_COUNTS = 20;

    // ---- flywheel ----
    /** Speed the flywheel starts at, rpm. COMPUTED range is 2200 to 2700. */
    public static final int RPM_START = 2200;
    public static final int RPM_MIN = 2000;       // rpm, COMPUTED
    public static final int RPM_MAX = 3000;       // rpm, ASSUMED: shaking has not been checked above this
    public static final int RPM_STEP = 50;        // rpm per dpad press, ASSUMED
    public static final double FLY_COUNTS_PER_REV = 28;    // SOURCE: bare motor encoder
    // Speed controller gains. ASSUMED. F is 32767 / 2800, the motor's top speed in counts per second.
    public static final double FLY_P = 10;
    public static final double FLY_I = 3;
    public static final double FLY_D = 0;
    public static final double FLY_F = 11.7;
    /** "Up to speed" means within this fraction of the target. COMPUTED. */
    public static final double READY_BAND = 0.04;
    /** ...and staying there this long, seconds. ASSUMED. */
    public static final double READY_HOLD_S = 0.1;
    /** Give up if not up to speed after this many seconds. ASSUMED. */
    public static final double SPIN_LIMIT_S = 4;
    // If the wheel reads under DEAD_RPM after DEAD_S seconds it isn't turning, or its encoder is unplugged.
    // We must notice, because the speed controller would then use full power. ASSUMED.
    public static final double DEAD_S = 0.5;
    public static final double DEAD_RPM = 200;

    // Backup mode (Y), for when the flywheel's speed sensor has failed: a fixed power and no speed check.
    public static final double BACKUP_FULL_RPM = 6000;  // power = target / this. SOURCE: motor's free speed
    public static final double BACKUP_S = 3;            // seconds to spin up before the first shot, ASSUMED
    public static final double BACKUP_GAP_S = 0.8;      // seconds between shots, ASSUMED

    // ---- gate and shooting ----
    // Servo positions, 0 to 1. ASSUMED: find them on the bench before shooting. Open may be the other way.
    public static final double GATE_CLOSED = 0.50;
    public static final double GATE_OPEN = 0.72;
    /** Time the servo needs to move, seconds. ASSUMED. */
    public static final double GATE_S = 0.2;
    /** Longest to wait for the flywheel while shoot is held, seconds. ASSUMED. */
    public static final double WAIT_LIMIT_S = 5;

    // ---- AUTO ----
    public static final double AUTO_POWER = 0.4;        // ASSUMED: go slowly
    public static final double AUTO_MIN_POWER = 0.15;   // ASSUMED: slowest that still moves the robot
    public static final double SLOWDOWN_IN = 8;         // inches before the end where we start slowing, ASSUMED
    public static final double HEADING_KP = 0.02;       // power per degree off course while driving, ASSUMED
    public static final double TURN_KP = 0.012;         // power per degree still to turn, ASSUMED
    public static final double TURN_MIN = 0.12;         // power, ASSUMED
    public static final double TURN_MAX = 0.35;         // power, ASSUMED
    public static final double TURN_TOL_DEG = 3;        // close enough, degrees, ASSUMED
    // Facing this many degrees away from a straight drive's heading means something is badly wrong. ASSUMED.
    public static final double OFF_COURSE_DEG = 25;
    public static final double SETTLE_S = 0.25;         // pause after each move, seconds, ASSUMED
    /** Feed steps in AUTO. COMPUTED: 4 balls and one spare. */
    public static final int AUTO_FEEDS = 5;
    public static final double AUTO_STOP_S = 29;        // everything off, SOURCE: AUTO is 30 s

    // ---- match timer ----
    /**
     * TeleOp switches everything off this many seconds after PLAY. 0 = never, for practice.
     * The rules give 120; one less because PLAY is pressed after the field's clock starts.
     */
    public static final double TELEOP_S = 119;
    /** When the screen starts saying PARK NOW. ASSUMED. */
    public static final double PARK_WARN_S = 104;
}
