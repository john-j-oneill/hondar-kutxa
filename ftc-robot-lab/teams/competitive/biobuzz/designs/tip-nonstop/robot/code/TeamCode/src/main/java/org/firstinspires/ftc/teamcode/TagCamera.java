package org.firstinspires.ftc.teamcode;

/** What the robot needs from a camera. Kept small so a test can put a pretend one in. */
public interface TagCamera {
    /** One tag cluster: where a CELL's opening is, in inches from the lens. */
    final class Sight {
        public final String cluster;
        public final double x, y, z;

        public Sight(String cluster, double x, double y, double z) {
            this.cluster = cluster;
            this.x = x;
            this.y = y;
            this.z = z;
        }
    }

    /** null: no new frame since the last call. Empty: a new frame with no cluster in it. */
    java.util.List<Sight> fresh();

    /** false: no camera. */
    boolean ok();

    void close();
}
