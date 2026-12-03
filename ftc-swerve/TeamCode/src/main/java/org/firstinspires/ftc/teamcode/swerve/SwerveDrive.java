package org.firstinspires.ftc.teamcode.swerve;

import com.qualcomm.robotcore.hardware.HardwareMap;

/**
 * The four-module drivetrain: the blocks version's SquareSwerve.
 *
 * <p>Robot frame: +x right, +y forward, positive omega counter-clockwise.
 */
public class SwerveDrive {

    /** Servo turns per module turn. */
    public static final double SERVO_GEAR_RATIO = 1.08;

    /**
     * Module positions, in the blocks version's units: a square with corners
     * at +/-1. In the robot frame above, module 0 is back-left, 1 back-right,
     * 2 front-right and 3 front-left. Switching to real dimensions
     * (inches) will make turning faster for the same stick input, so retune
     * the turn speeds if you do.
     */
    public static final double[][] MODULE_POSITIONS = {
            {-1, -1},
            {1, -1},
            {1, 1},
            {-1, 1},
    };

    /** Steering calibration, in turns, carried over from the blocks version. */
    public static final double[] SERVO_OFFSETS = {0.45, 0.11, 0.92, 0.55};

    /** Hardware names, as in the robot configuration. */
    public static final String[] MOTOR_NAMES = {"Swerve0", "Swerve1", "Swerve2", "Swerve3"};
    public static final String[] SERVO_NAMES = {"SSwerve0", "SSwerve1", "SSwerve2", "SSwerve3"};

    private final SwerveKinematics kinematics = new SwerveKinematics(MODULE_POSITIONS);
    private final SwerveModule[] modules = new SwerveModule[MODULE_POSITIONS.length];

    public SwerveDrive(HardwareMap hardwareMap) {
        for (int i = 0; i < modules.length; i++) {
            modules[i] = new SwerveModule(hardwareMap, MOTOR_NAMES[i], SERVO_NAMES[i],
                    SERVO_OFFSETS[i], SERVO_GEAR_RATIO);
        }
    }

    /**
     * Drive relative to the robot.
     *
     * @param vx    strafe right, motor-power units
     * @param vy    forward, motor-power units
     * @param omega turn, counter-clockwise positive
     */
    public void drive(double vx, double vy, double omega) {
        SwerveKinematics.ModuleState[] states =
                SwerveKinematics.desaturate(kinematics.toModuleStates(vx, vy, omega), 1.0);
        for (int i = 0; i < modules.length; i++) {
            modules[i].set(states[i]);
        }
    }

    public void stop() {
        drive(0, 0, 0);
    }

    public SwerveModule module(int i) {
        return modules[i];
    }

    public int moduleCount() {
        return modules.length;
    }
}
