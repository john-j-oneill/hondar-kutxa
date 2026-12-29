# Stage 1: one swerve module for an outreach robot

Waiting for the coach to approve the [scorecard](scorecard.md). Nothing has been designed yet.

**The job.** 80 requirements ([list](../../../games/swerve-module/requirements.md)), 63 of them for the module. The "game" is a day of outreach: 4 hours, a 10 kg robot, kids driving at full speed.

**What the numbers say** ([duty.md](duty.md); inputs mostly assumed, nothing measured)

- Every requirement can be met, as the coach has read them.
- Wheel 60 to 65 mm, with the motor upright beside it. Overall gearing about 7.5 to 11:1 for 1.5 to 2 m/s.
- Drive torque twists the steering. The more of the gearing comes after the steering axis, the less the servo has to fight.
- An MG995 at 62 rpm turns 90 degrees in about 0.35 s at 1:1 with the drive idle, and slower while driving.
- Steering servos belong on the Servo Hub: at a hub's 5 V they are too slow.
- Software has to limit drive current: four motors pushing hard pass the battery's 20 A fuse.

**Checks.** The requirements and brief pass their scripts. A second agent found 10 problems in the load model, then 5 smaller ones; all were fixed. The last round of fixes was rerun and spot-checked by the main session, not by the checker.

**Decided by the coach:** the top of [gaps.md](../../../games/swerve-module/gaps.md).

**For the coach**

1. Approve the scorecard, or change its weights.
2. Confirm: D12 passes at about 0.35 s with the drive idle, and D5 covers only the play the design adds.
3. Test one MG995 at 6 V if you can: speed, play, and the slowest speed it turns steadily.
