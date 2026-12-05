package org.firstinspires.ftc.teamcode.swerve;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/**
 * A recorded drive: what the robot was told to do, sampled every loop.
 *
 * <p>Velocities are stored relative to the field (rotated by the robot's
 * heading at the time), alongside the heading itself. On replay they're
 * rotated back by the robot's actual heading, and the heading is steered
 * back toward the recorded one, so small turning errors don't send the robot
 * off at an angle. Positions still drift: nothing measures where the robot
 * actually is.
 *
 * <p>Saved as CSV, one sample per line. No FTC classes, so it can be
 * unit-tested on a laptop.
 */
public final class Recording {

    public static final String HEADER = "t,vx_field,vy_field,omega,heading_deg";

    public static final class Sample {
        /** Seconds since the recording started. */
        public final double t;
        /** Velocity relative to the field, motor-power units. */
        public final double vxField;
        public final double vyField;
        /** Turn command, counter-clockwise positive. */
        public final double omega;
        /** Robot heading when the sample was taken, degrees. */
        public final double headingDeg;

        public Sample(double t, double vxField, double vyField, double omega, double headingDeg) {
            this.t = t;
            this.vxField = vxField;
            this.vyField = vyField;
            this.omega = omega;
            this.headingDeg = headingDeg;
        }
    }

    private final List<Sample> samples = new ArrayList<>();

    /** Records a robot-relative command, given the heading it was sent at. */
    public void add(double t, DriveCommand command, double headingDeg) {
        double[] field = DriveCommand.rotate(command.vx, command.vy, Math.toRadians(headingDeg));
        samples.add(new Sample(t, field[0], field[1], command.omega, headingDeg));
    }

    public int size() {
        return samples.size();
    }

    public double duration() {
        return samples.isEmpty() ? 0 : samples.get(samples.size() - 1).t;
    }

    /** The last sample at or before {@code t}, or null before the first one. */
    public Sample sampleAt(double t) {
        int lo = 0;
        int hi = samples.size() - 1;
        Sample found = null;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            if (samples.get(mid).t <= t) {
                found = samples.get(mid);
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return found;
    }

    /**
     * What to send the drive on replay, given a sample and the robot's actual
     * heading now.
     *
     * @param kP    extra turn per degree of heading error
     * @param limit largest heading correction, either way
     */
    public static DriveCommand replayCommand(Sample s, double headingDeg, double kP, double limit) {
        double[] robot = DriveCommand.rotate(s.vxField, s.vyField, -Math.toRadians(headingDeg));
        double error = HeadingController.wrapDegrees(s.headingDeg - headingDeg);
        // Ignore tiny errors: correcting them makes the wheels twitch between
        // turning and standing still.
        double correction = Math.abs(error) < 1.0
                ? 0 : HeadingController.turnSpeed(s.headingDeg, headingDeg, kP, limit);
        return new DriveCommand(robot[0], robot[1], s.omega + correction);
    }

    public String toCsv() {
        StringBuilder sb = new StringBuilder(HEADER).append('\n');
        for (Sample s : samples) {
            sb.append(String.format(Locale.US, "%.3f,%.4f,%.4f,%.4f,%.2f%n",
                    s.t, s.vxField, s.vyField, s.omega, s.headingDeg));
        }
        return sb.toString();
    }

    public static Recording fromCsv(String text) {
        Recording r = new Recording();
        for (String line : text.split("\\r?\\n")) {
            line = line.trim();
            if (line.isEmpty() || line.startsWith("#") || line.startsWith("t,")) {
                continue;
            }
            String[] f = line.split(",");
            if (f.length < 5) {
                throw new IllegalArgumentException("bad line: " + line);
            }
            r.samples.add(new Sample(Double.parseDouble(f[0]), Double.parseDouble(f[1]),
                    Double.parseDouble(f[2]), Double.parseDouble(f[3]), Double.parseDouble(f[4])));
        }
        return r;
    }
}
