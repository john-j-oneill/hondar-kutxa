# Code review: tip-the-hive (rookie)

Shown with the repo's pretend robot and `RobotSim`'s balls (four small, 60 mm step). "Pinched" means the gate finger closed on a ball. The ball movement is modelled, not measured.

## 1. A step cut short leaves the queue out of place, and the gate then closes on ball after ball (shown)

`Shooter.java:68` (flywheel switched off), `:132` (X, or AUTO's shoot time limit), and `plan.md` section 2: the fault is in the plan too.

**Inputs:** 4 balls, A, hold right bumper, press A 0.1 s into a feed step, then A again and shoot normally.
**Happens:** the belt stops part-way and nothing seats the queue. The next shot runs a full 508 counts from there, so each following ball ends past the finger and the gate closes on it: 19, 12, 27 and 42 mm past. A cut at 0.2 s gives 35, 28 and 43 mm. A servo held against a ball can overheat or strip (not tested).

**Fix, in `Shooter`:**
- When a step is cut, remember the counts still to go (`owed`), and feed only those next time.
- Seating on its own is not enough: the unfinished part of the step would still be added to the next one.
- Forget `owed` if the driver collects or reverses, since the balls have moved.

In a scratch copy this left only the one touch as the finger lands on the lead ball at the moment of the cut, which software alone can't avoid without leaving the gate open. All 120 existing tests still passed. Add a test that shoots again after `aDuringAFeedStopsTheIntakeAndClosesTheGate`.

## 2. After a B pulse, the first shot misses and the gate closes on a ball (shown)

`Intake.java:98`, `Shooter.java:60`. **Inputs:** 4 seated balls, B once, then A and hold shoot.
**Happens:** the pulse moves the balls about 35 mm down. The 60 mm step no longer reaches the wheel: nothing is thrown and the finger closes 29 mm past on the lead ball, then 44 mm on the next step.
**Fix:** set an `unseated` flag on a reverse, and if it is set, seat (gate closed) before opening. Also set it when a full step ran and clear it only when a seat finishes, which covers A or X during CLOSING or SEATING. `SEAT_COUNTS` 170 was enough in the pretend robot; check on the real one.

## 3. A jam during a step does the same as finding 1 (shown)

`Shooter.java:71`. **Inputs:** intake stalls 0.1 s into a step, clears, driver releases and shoots again.
**Happens:** full step from part-way: pinched at 7, 22 and 37 mm on the following steps.
**Fix:** save `owed` in the stall branch too (only if the step really started). Tried in the scratch copy with fixes 1 and 2: the later pinches went.

Nothing else found that is worth changing before the robot is run.
