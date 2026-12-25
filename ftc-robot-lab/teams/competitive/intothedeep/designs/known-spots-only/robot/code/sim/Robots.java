import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import org.firstinspires.ftc.teamcode.Auto10;
import org.firstinspires.ftc.teamcode.Auto11;
import org.firstinspires.ftc.teamcode.Auto12;
import org.firstinspires.ftc.teamcode.TeleOpMode;

/** The set-ups the tests start from. */
final class Robots {
    private Robots() {}

    static OpMode auto(int samples) {
        return samples == 0 ? new Auto10() : samples == 1 ? new Auto11() : new Auto12();
    }

    /** TeleOp, played, nothing pressed yet. */
    static Rig teleop() throws Exception {
        Rig r = new Rig(new TeleOpMode()).start();
        r.run(0.2);
        return r;
    }

    /** TeleOp after A: the arm and lift at FLOOR, the preload still in the claw. */
    static Rig floor() throws Exception {
        Rig r = teleop();
        r.a();
        r.run(2);
        return r;
    }

    /** An AUTO on a field with walls, barrier and rung, initialised but not yet played. */
    static Rig autoRig(int samples) throws Exception {
        Rig r = new Rig(auto(samples));
        r.field = r.rungStop = r.gravity = true;
        return r;
    }

    /** Runs a played AUTO until it says DONE or STUCK, or 31 s. */
    static void finish(Rig r) {
        r.until(() -> r.step().equals("DONE") || r.step().equals("STUCK"), 31 - r.s.time);
        r.run(0.02);                      // so the last step name is in r.steps
    }
}
