package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.Autonomous;

/** AUTO for the Blue alliance. The steps are in AutoBase. */
@Autonomous(name = "Hive AUTO Blue", preselectTeleOp = "Hive TeleOp")
public class AutoBlue extends AutoBase {
    @Override
    protected String alliance() {
        return "BLUE";
    }
}
