# Drive coach review: tip-nonstop code

Opinions, from reading the code. Nothing run on a robot. Worst first.

**1. A finds nothing, says DONE, and lets you fire (confident).** `Aim` picks the CELL from heading alone (|heading| <= 90 is audience). At the far end with the intake still pointing audience-ward, A squares the back to the far wall, the camera sees nothing, `DONE` shows after 1.5 s at most, and RB throws 4 balls away from the HIVE, maybe off the field. From the station it looks like a normal aim. The plan asks for this (section 4 Aim, test 19). Fix: camera `ok` and no up CELL seen by the end of the turn means `NO TARGET`, feed blocked, long rumble, until RB is let go; RB without A stays the manual shot.

**2. The driver can't tell without looking down (confident).** Rumble covers only ball count, full and wrong colour. Aim done, `NOT UP`, `HIVE MOVING`, stalls, encoder lost and wall shot (Y, beside B) are screen text. A held RB that does nothing looks like a slow flywheel. A block also survives letting go of RB and pressing A again: aim stays `DONE`, so `block` is never cleared until a stick moves or X. After one false `HIVE MOVING` (a bump) the robot seems dead. Fix: one rumble for "locked", another for "won't feed"; A clears the block; put range from the camera on screen and flag outside 31 to 41 in.

**3. Reconnecting a gamepad may re-zero the field steering (test it).** Start+A is how a dropped pad is re-claimed, and Start alone means `setHeading(0)` (A also starts an aim). Mid-match the sticks would then drive at a random angle. Test, 10 min: turn the robot 90 degrees, unplug the pad, replug, Start+A, push forward. Fix: zero only on Start held 1 s with A and B up.

**4. The second driver has one button (hunch).** `gamepad2` only has Back. Trim, idle, encoder swap and wall shot sit on the driver's D-pad and face buttons, so each costs a thumb off a stick. With one driver, the dead-IMU switch (gamepad2 Back) can't be reached. Fix: mirror D-pad, Y, B and gamepad1 Back on gamepad2, rumble both, and let either pad switch robot-relative (on a different button from "ignore sensors").

**5. The GARDEN trip is the risky part of AUTO (test it).** About 48 in of strafe each way on encoder odometry with a guessed slip (1.15), then 1.3 in off one wall and 2.3 in off the other, along the partner's end, for 2 or 3 balls. A miss spoils the second shot; PARK then runs from a wrong position. Start matches with the short AUTO. Test, 45 min: 10 full runs on worn tiles, fresh and tired battery; use the long one only if 9 end parked without touching a wall. Also: balls still aboard after AUTO are counted as 0 in TeleOp, so rumble and screen are wrong until the full beam catches up.

**Good:** any stick cancels aim, X works over held buttons, the gate cannot open on a slow wheel, and a dead camera, encoder or ball sensor each leaves a way to keep shooting.

**Verdict:** fix
**What dies first:** the driver's trust in A, the first time it says `DONE` facing the wrong way or silently refuses to feed.
**What I'd steal from this:** the single enforced rule that the gate opens only with the flywheel ready, whatever is pressed.
