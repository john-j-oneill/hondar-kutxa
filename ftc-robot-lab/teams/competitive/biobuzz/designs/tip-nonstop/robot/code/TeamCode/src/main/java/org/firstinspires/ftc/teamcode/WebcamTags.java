package org.firstinspires.ftc.teamcode;

import android.util.Size;
import com.qualcomm.robotcore.hardware.HardwareMap;
import java.util.ArrayList;
import java.util.List;
import org.firstinspires.ftc.robotcore.external.hardware.camera.WebcamName;
import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;
import org.firstinspires.ftc.robotcore.external.navigation.DistanceUnit;
import org.firstinspires.ftc.vision.VisionPortal;
import org.firstinspires.ftc.vision.apriltag.AprilTagClusterDetection;
import org.firstinspires.ftc.vision.apriltag.AprilTagDetection;
import org.firstinspires.ftc.vision.apriltag.AprilTagProcessor;

/** The webcam, through the SDK's AprilTag processor. */
public class WebcamTags implements TagCamera {
    private VisionPortal portal;
    private AprilTagProcessor tags;

    public WebcamTags(HardwareMap map) {
        try {
            // first, so a robot with no camera configured never loads the vision libraries
            WebcamName webcam = map.get(WebcamName.class, "Webcam 1");
            // the default tag library is the current game's
            tags = new AprilTagProcessor.Builder()
                    .setOutputUnits(DistanceUnit.INCH, AngleUnit.DEGREES)
                    .build();
            tags.setDecimation(Tuning.CAM_DECIMATION);
            portal = new VisionPortal.Builder()
                    .setCamera(webcam)
                    .setCameraResolution(new Size(Tuning.CAM_WIDTH, Tuning.CAM_HEIGHT))
                    .setStreamFormat(VisionPortal.StreamFormat.MJPEG)
                    .addProcessor(tags)
                    .build();
        } catch (RuntimeException e) {
            // a robot without a camera must still drive and shoot
            portal = null;
        }
    }

    @Override
    public List<Sight> fresh() {
        if (!ok()) return null;
        List<AprilTagDetection> found = tags.getFreshDetections();
        if (found == null) return null;
        List<Sight> sights = new ArrayList<>();
        for (AprilTagDetection d : found) {
            if (!(d instanceof AprilTagClusterDetection) || d.ftcPose == null) continue;
            String name = ((AprilTagClusterDetection) d).metadata.name;
            sights.add(new Sight(name, d.ftcPose.x, d.ftcPose.y, d.ftcPose.z));
        }
        return sights;
    }

    @Override
    public boolean ok() {
        return portal != null && portal.getCameraState() != VisionPortal.CameraState.ERROR;
    }

    @Override
    public void close() {
        if (portal != null) portal.close();
        portal = null;
    }
}
