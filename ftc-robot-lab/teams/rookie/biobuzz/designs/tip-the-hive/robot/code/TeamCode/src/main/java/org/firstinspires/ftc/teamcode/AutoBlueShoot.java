package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.Autonomous;

/** AUTO for the Blue alliance that shoots and then stays put. */
@Autonomous(name = "Hive AUTO Blue shoot only", preselectTeleOp = "Hive TeleOp")
public class AutoBlueShoot extends AutoBlue {
    @Override
    protected boolean shootOnly() {
        return true;
    }
}
