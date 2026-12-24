import static ftcsim.Sim.*;

import ftcsim.Sim;
import org.firstinspires.ftc.teamcode.ExampleOp;

public class ExampleTest {
    public void buttonTurnsTheWheelOnUntilThreeSeconds() throws Exception {
        Sim s = new Sim().init(new ExampleOp());
        s.play();
        s.loop(0.1);
        s.pad1.a = true;
        s.loop(0.5);                    // held: still one press
        s.pad1.a = false;
        s.loop(0.9);
        near(s.motor("wheel").speed, -1000, 10, "reversed motor");
        s.loop(2.5);
        near(s.motor("wheel").speed, 0, 1, "after 3 s");
    }

    public void beamMovesTheGate() throws Exception {
        Sim s = new Sim().init(new ExampleOp());
        s.yawDegrees = 90;
        s.play();
        s.loop(0.1);
        near(s.servo("gate").position, 0.2, 0, "gate, beam clear");
        s.digital("beam").high = false;
        s.loop(0.1);
        near(s.servo("gate").position, 0.7, 0, "gate, beam blocked");
        check(s.screen.get("heading").equals("90.0"), "heading on screen: " + s.screen);
    }
}
