package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.OpMode;
import com.qualcomm.robotcore.eventloop.opmode.TeleOp;
import com.qualcomm.robotcore.hardware.*;
import org.firstinspires.ftc.robotcore.external.navigation.AngleUnit;

/** Only here so scripts/selfcheck.py can see that the simulator works. */
@TeleOp(name = "Example")
public class ExampleOp extends OpMode {
    DcMotorEx wheel;
    Servo gate;
    DigitalChannel beam;
    IMU imu;
    boolean on;

    @Override public void init() {
        wheel = hardwareMap.get(DcMotorEx.class, "wheel");
        wheel.setDirection(DcMotorSimple.Direction.REVERSE);
        gate = hardwareMap.get(Servo.class, "gate");
        beam = hardwareMap.get(DigitalChannel.class, "beam");
        imu = hardwareMap.get(IMU.class, "imu");
        imu.resetYaw();
    }

    @Override public void loop() {
        if (gamepad1.aWasPressed()) { on = !on; gamepad1.rumbleBlips(2); }
        wheel.setVelocity(on && time < 3 ? 1000 : 0);
        gate.setPosition(beam.getState() ? 0.2 : 0.7);
        telemetry.addData("heading", "%.1f", imu.getRobotYawPitchRollAngles().getYaw(AngleUnit.DEGREES));
        telemetry.update();
    }
}
