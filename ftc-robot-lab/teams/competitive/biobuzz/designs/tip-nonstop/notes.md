# Notes: tip-nonstop

## Ways to do the hardest job (collect a spill, put it in the CELL from either side)

1. **Front roller, single-file ramp, rear flywheel** (chosen). Balls go one way; drive forward to the far side and shoot without turning round. Weak point: funnelling to single file.
2. **Wide bucket and 4-ball catapult.** Intake dumps into a tray, one swing throws all four. No funnel. Rejected: needs a high-torque, reliable reset (servos unlikely to manage, A), four balls of two sizes bump in flight, arm sweep eats the 18 in. box, and a miss loses all four.
3. **Wide two-lane ramp with a wide flywheel.** No tight funnel, but the lanes fight over NECTAR (two 3.6 need 7.2+) and the launcher gets twice the width to keep consistent. Keep as the fallback if the funnel test fails.
4. **Turret.** Not worth it: the opening is 20 wide, so turning the chassis is accurate enough.

## Choices partly from habit

- Mecanum. The team owns omni and traction wheels, so a tank base costs nothing and, with +/-12 degrees of aim slack, would aim fine. I took mecanum for squaring up to FLOWERS and sweeping along walls. If money or time is short, start on tank.
- Flywheel with hood is the usual answer. Two motors on it may be more than needed; dropping one gives 7 motors.

## Worries

- The finger-roller-above-ramp transfer depends on finger length and stiffness I have not worked out. The sketch's gap is a starting point only. A belt may be better.
- Flywheel motors sit beside a 4.4 in. channel; with 3:1 gearbox they need roughly 4+ in. each side (not checked against a drawing).
- Control Hub and battery under the ramp: sizes not checked.
- FLOWER pickup is the least convincing part. The strategy only needs it when the floor is dry.
- GARDEN balls sit in a line against the wall; 4 arriving together is the funnel's worst case. Approach at an angle.
- 45 degree ramp is steep; POLLEN may roll back when the motor stops. The entry beam break and gate do not stop that; may need the ramp motor holding or a one-way TPU tab.
- Count limit: 16 in. of path can take 5 POLLEN, and intake can touch a 5th. Software must be quick.
- Blocking or defence while aiming is not handled.
- Parts list is missing hardware (screws, sprocket count on rollers) and the driver station.

## Fix round
- Kept two flywheel motors (hubs are owned; brief-12 is only a small mark). One motor would save a port but not remove the second hub, since mecanum takes all four Control Hub ports.
- Shortening the funnel to keep a 5th ball out made its walls steeper. That is a trade against arching; the two-lane fallback would change the count logic.
- Motor, hub, battery and camera sizes are all assumed. The layout is tight and could fail on real sizes.
- FLOWER reach margin (0.4 in.) is smaller than the field tolerance.
