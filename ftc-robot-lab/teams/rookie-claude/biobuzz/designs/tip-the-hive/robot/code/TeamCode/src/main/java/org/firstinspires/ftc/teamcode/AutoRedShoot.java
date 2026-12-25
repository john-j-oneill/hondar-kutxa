package org.firstinspires.ftc.teamcode;

import com.qualcomm.robotcore.eventloop.opmode.Autonomous;

/** AUTO for the Red alliance that shoots and then stays put. */
@Autonomous(name = "Hive AUTO Red shoot only", preselectTeleOp = "Hive TeleOp")
public class AutoRedShoot extends AutoRed {
    @Override
    protected boolean shootOnly() {
        return true;
    }
}
