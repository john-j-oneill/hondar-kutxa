package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.Autonomous;

/** AUTO for the Red alliance. The steps are in AutoBase. */
@Autonomous(name = "Hive AUTO Red", preselectTeleOp = "Hive TeleOp")
public class AutoRed extends AutoBase {
    @Override
    protected String alliance() {
        return "RED";
    }
}
