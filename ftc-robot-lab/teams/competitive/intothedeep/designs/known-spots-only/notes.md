# Notes

## Hardest job: LEVEL 3. Two ways sketched
A. Fixed vertical slides plus passive chassis hooks. Robot hangs with its centre of mass 6 to 9 in forward of a rear hook, so it pitches about 40 to 55 degrees nose down and the slides point away from the HIGH RUNG (16 in straight above the LOW RUNG). Rejected.
B. Same, but the slides tilt back on a pivot near the centre of mass. The pitch is cancelled by the tilt. Chosen. Costs the eighth motor.
Also considered: rotating hook arms (second mechanism, more gear strength needed, same pitch problem); LEVEL 2 only (strategy says LEVEL 3). If LEVEL 3 fails in testing, drop the tilt drive and chassis hooks and hang from the slide hooks for LEVEL 2.

## Other choices
- Claw on arm rather than roller intake: pieces are single and at known spots; one end effector serves floor, basket, wall and chamber.
- Mecanum is partly habit, partly for squaring up to walls and marks. Tank drive with paired ports would avoid the Expansion Hub (brief-12), at the cost of side alignment. Took the ding.
- Viper slides are also partly habit. REV linear motion parts were not checked.
- A wall-stub reference replaced a camera; AprilTags could be added.

## Worries
- Lift force assumes 1:1 carriage travel to belt travel: vendor listings give 696 mm in about 5.8 turns of a 120 mm/turn pulley. The routing itself is not described; confirm on the kit.
- Lift pulleys on a 5 mm hex shaft at about 1.8 Nm and ratchet on the same shaft: hex may twist or the adapter strip.
- Sharing the tilt axis with the pulley axis means the slide base bracket is custom.
- Height margin 0.15 in at start.
- 2.0 in off the tiles in the intermediate hang: rope stretch or swing could touch, which would spoil the rule that the HIGH RUNG is not touched while on the TILES. Swing from the retract could be large.
- Stage 2b H passes the HIGH RUNG gate from below; horizontal error is trimmed with tilt by eye.
- Resting on the LOW RUNG during the final lift: must not count as support at the end; at the end the robot is clear.
- The pose at rung-riding was not solved; only free-hang poses.
- AUTO with four basket drops and a rung touch in 30 s is demanding for lift travel; no claim made.
- Gravity stop for tilt after power-off: computed free equilibrium pushes onto the -20 stop. Depends on CG assumption.
