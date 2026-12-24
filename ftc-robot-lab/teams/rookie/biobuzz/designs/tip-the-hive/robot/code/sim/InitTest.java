import static ftcsim.Sim.*;

import com.qualcomm.robotcore.eventloop.opmode.Autonomous;
import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.eventloop.opmode.TeleOp;
import org.firstinspires.ftc.teamcode.*;

public class InitTest {
    private static void pressEverything(RobotSim r) {
        r.s.pad1.left_stick_y = -1;
        r.s.pad1.right_stick_x = 1;
        r.s.pad1.right_trigger = 1;
        r.s.pad1.right_bumper = r.s.pad1.a = r.s.pad1.b = r.s.pad1.dpad_up = true;
    }

    private static void quietInInit(OpMode o, String name) throws Exception {
        RobotSim r = new RobotSim(o);
        pressEverything(r);
        for (int i = 0; i < 100; i++) {
            r.s.initLoop(0.02);
            check(r.still(r.left, r.right, r.intake, r.fly), name + " INIT: no motor may be asked before PLAY. " + r.state());
            check(Double.isNaN(r.gate.position) || r.gateClosed(), name + " INIT: the gate may only be sent closed. " + r.state());
        }
    }

    public void teleopInitSendsTheServoNothingAndTheFirstLoopClosesTheGate() throws Exception {
        RobotSim r = new RobotSim(new TipTeleOp());
        pressEverything(r);
        r.s.initLoop(1);
        check(Double.isNaN(r.gate.position), "TeleOp INIT must not send the servo anything (G403), sent " + r.gate.position);
        RobotSim still = new RobotSim(new TipTeleOp()).play().loop(0.02);
        check(still.gateClosed(), "the first loop should close the gate, servo is " + still.gate.position);
    }

    public void teleopInitMovesNothingEvenWithEveryButtonHeld() throws Exception { quietInInit(new TipTeleOp(), "TeleOp"); }

    public void autoRedInitMovesNothing() throws Exception { quietInInit(new AutoRed(), "AUTO red"); }

    public void autoBlueInitMovesNothing() throws Exception { quietInInit(new AutoBlue(), "AUTO blue"); }

    public void autoRedShootOnlyInitMovesNothing() throws Exception { quietInInit(new AutoRedShoot(), "AUTO red shoot only"); }

    public void autoBlueShootOnlyInitMovesNothing() throws Exception { quietInInit(new AutoBlueShoot(), "AUTO blue shoot only"); }

    public void benchInitMovesNothingAndSendsNoServo() throws Exception {
        RobotSim r = new RobotSim(new BenchTest());
        pressEverything(r);
        r.s.initLoop(2);
        check(r.still(r.left, r.right, r.intake, r.fly), "bench INIT: no motor may be asked. " + r.state());
        check(Double.isNaN(r.gate.position), "bench INIT: the servo must not be sent anywhere. " + r.state());
    }

    public void benchPlayWithNoButtonsMovesNothing() throws Exception {
        RobotSim r = new RobotSim(new BenchTest());
        r.play().during(5, () -> r.still(r.left, r.right, r.intake, r.fly) && Double.isNaN(r.gate.position),
                "bench with nothing pressed: no motor and no servo may move");
    }

    public void teleopWithNoButtonsMovesNothing() throws Exception {
        RobotSim r = new RobotSim(new TipTeleOp()).limitServo().play();
        r.during(5, () -> r.still(r.left, r.right, r.intake, r.fly) && !r.gateOpen(), "nothing pressed: everything should stay off");
    }

    public void driveMotorsBrake() throws Exception {
        RobotSim r = new RobotSim(new TipTeleOp()).play().loop(0.1);
        check(r.left.brake && r.right.brake, "drive motors should be set to brake");
    }

    public void opModesHaveTheSharedNames() {
        check(TipTeleOp.class.getAnnotation(TeleOp.class).name().equals("Hive TeleOp"), "TipTeleOp should be @TeleOp \"Hive TeleOp\"");
        Autonomous red = AutoRed.class.getAnnotation(Autonomous.class), blue = AutoBlue.class.getAnnotation(Autonomous.class);
        check(red.name().equals("Hive AUTO Red") && red.preselectTeleOp().equals("Hive TeleOp"), "AutoRed name or preselected TeleOp is wrong: " + red);
        check(blue.name().equals("Hive AUTO Blue") && blue.preselectTeleOp().equals("Hive TeleOp"), "AutoBlue name or preselected TeleOp is wrong: " + blue);
        Class<?>[] shoot = {AutoRedShoot.class, AutoBlueShoot.class};
        String[] names = {"Hive AUTO Red shoot only", "Hive AUTO Blue shoot only"};
        for (int i = 0; i < 2; i++) {
            Autonomous a = shoot[i].getAnnotation(Autonomous.class);
            check(a != null && a.name().equals(names[i]) && a.preselectTeleOp().equals("Hive TeleOp"), shoot[i].getSimpleName() + " should be \"" + names[i] + "\": " + a);
        }
        check(BenchTest.class.getAnnotation(TeleOp.class) == null && BenchTest.class.getAnnotation(Autonomous.class) == null,
                "BenchTest must be in the Utility menu only, not pickable for a match");
    }
}
