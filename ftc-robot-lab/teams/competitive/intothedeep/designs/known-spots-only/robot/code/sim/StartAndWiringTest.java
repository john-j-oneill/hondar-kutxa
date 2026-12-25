import com.qualcomm.robotcore.eventloop.opmode.Autonomous;
import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.eventloop.opmode.TeleOp;
import ftcsim.Sim;
import java.util.Arrays;
import org.firstinspires.ftc.teamcode.TeleOpMode;
import org.w3c.dom.Element;
import org.w3c.dom.NodeList;

public class StartAndWiringTest {
    private static OpMode[] all() {
        return new OpMode[] {new TeleOpMode(), Robots.auto(0), Robots.auto(1), Robots.auto(2)};
    }

    public void beforePlayNothingMovesAndOnlyAutosClawIsCommandedClosed() throws Exception {
        for (OpMode o : all()) {
            Rig r = new Rig(o).init();
            r.s.pad1.y = r.s.pad1.right_bumper = r.s.pad1.dpad_up = r.s.pad1.back = true;
            r.s.pad1.left_stick_y = -1;
            r.s.initLoop(2);
            r.everythingOff(o.getClass().getSimpleName() + " before PLAY");
            for (Sim.Motor m : r.s.motors.values())
                r.check(m.power == 0 && m.target == 0, "before PLAY " + m.name + " was given power " + m.power + " speed " + m.target);
            boolean auto = !(o instanceof TeleOpMode);
            if (auto) r.check(r.clawClosed(), o.getClass().getSimpleName() + " should grip the preload at INIT: claw CLOSED");
            for (String n : r.s.servos.keySet())
                if (!(auto && n.equals("claw"))) r.check(Double.isNaN(r.servo(n)), o.getClass().getSimpleName() + " moved servo " + n + " before PLAY");
        }
    }

    public void atPlayClawClosesWristGoesToAAndLatchStaysOut() throws Exception {
        for (OpMode o : all()) {
            Rig r = new Rig(o).start();
            r.run(0.06);
            r.check(r.clawClosed(), "claw at PLAY is " + r.servo("claw") + ", should be CLOSED 0.50");
            r.check(r.wristA(), "wrist at PLAY is " + r.servo("wrist") + ", should be A 0.33");
            r.check(r.latchOut(), "latch at PLAY is " + r.servo("latch") + ", should be OUT 0.33");
        }
    }

    public void teleOpDoesNotMoveByItselfAfterPlay() throws Exception {
        Rig r = Robots.teleop();
        r.run(3);
        r.check(Math.abs(r.lift - 30.5) < 6 && Math.abs(r.arm + 41) < 3, "nobody pressed anything, yet lift or arm left the start pose");
        r.check(Math.hypot(r.fwdMm, r.rightMm) < 5, "nobody touched the sticks, yet the robot drove");
    }

    public void portsAndNamesAreTheOnesOnTheWiringList() throws Exception {
        NodeList all = javax.xml.parsers.DocumentBuilderFactory.newInstance().newDocumentBuilder().parse(Sim.config).getElementsByTagName("*");
        String got = "";
        for (int i = 1; i < all.getLength(); i++) {
            Element e = (Element) all.item(i), hub = (Element) e.getParentNode();
            if (!e.getTagName().equals("LynxModule") && hub.getTagName().equals("LynxModule"))
                got += (hub.getAttribute("name").startsWith("Control") ? "C " : "E ") + e.getAttribute("name") + " " + e.getAttribute("port") + ";";
        }
        for (String want : Arrays.asList("C frontLeft 0", "C frontRight 1", "C rearLeft 2", "C rearRight 3", "C imu 0", "E liftA 0",
                "E liftB 1", "E arm 2", "E claw 0", "E wrist 2", "E latch 4", "E armTouch 1", "E liftTouch 3"))
            Sim.check(got.contains(want + ";"), "configuration lacks '" + want + "' (hub, name, port); it has " + got);
        Sim.check(new Rig(new TeleOpMode()).s.cameras.isEmpty(), "this robot has no camera, but one is configured");
    }

    public void opModesHaveTheNamesDriversExpect() throws Exception {
        TeleOp t = TeleOpMode.class.getAnnotation(TeleOp.class);
        Sim.check(t != null && t.name().equals("TeleOp"), "TeleOpMode should be @TeleOp(name = \"TeleOp\")");
        for (int n = 0; n < 3; n++) {
            Autonomous a = Robots.auto(n).getClass().getAnnotation(Autonomous.class);
            Sim.check(a != null && a.name().equals("AUTO 1+" + n) && a.preselectTeleOp().equals("TeleOp"),
                    "Auto1" + n + " should be @Autonomous(name = \"AUTO 1+" + n + "\", preselectTeleOp = \"TeleOp\")");
        }
    }

    public void screenShowsEveryValueWithTheAgreedWords() throws Exception {
        Rig r = Robots.floor();
        for (String k : new String[] {"pose", "lift", "arm", "claw", "latch", "drive", "warn"})
            r.check(r.s.screen.containsKey(k), "screen has no '" + k + "' line; it shows " + r.s.screen);
        r.check(r.screen("pose").equals("FLOOR"), "pose should read FLOOR");
        r.check(Math.abs(Integer.parseInt(r.screen("lift")) - r.lift) <= 2, "screen lift " + r.screen("lift") + " is not where the lift is");
        r.check(Math.abs(Integer.parseInt(r.screen("arm")) - r.arm) <= 2, "screen arm " + r.screen("arm") + " is not where the arm is");
        r.check(r.screen("claw").equals("CLOSED") && r.screen("latch").equals("OUT") && r.screen("drive").equals("MANUAL"),
                "claw/latch/drive read " + r.screen("claw") + "/" + r.screen("latch") + "/" + r.screen("drive"));
        r.check(r.warn().isEmpty(), "warn should be empty");
    }

    public void stopAtAnyMomentOfTeleOpDoesNotCrash() throws Exception {
        for (double after : new double[] {0, 0.1, 0.4, 1.2}) {
            Rig r = Robots.floor();
            r.s.pad1.left_stick_y = -1;
            r.y();
            r.run(after);
            r.stop();
        }
        Rig r = new Rig(new TeleOpMode()).init();
        r.stop();
    }
}
