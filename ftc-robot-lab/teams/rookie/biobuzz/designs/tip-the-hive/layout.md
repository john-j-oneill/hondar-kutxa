# tip-the-hive: blocky layout

105 parts, 14 poses, 70 sizes assumed. Built by `layout.json`, checked by `scripts/layout.py`. Inches. y = distance forward from the rear of the start box, as in the concept.

## What does not fit

| Fault | By how much | Rests on |
|---|---|---|
| FLOWER: flap roller hits the middle ring at the stated stopping place (flap axis 2.7 short of the ball) | tips reach 1.8 past the ring's front edge; the 1.0 hub also touches, by 0.1 | ring outer radius 2.4 (top ring, field-66) and hub size, assumed |
| FLOWER: the 2nd stacked POLLEN is in the way of the flaps and the NECTAR bar (the concept does not mention the stack) | flaps 1.05 into it; bar 0.22 (0.66 if the bottom ball sits down on the TILES) | stack as 2.8 balls resting on each other |
| Intake motor, at the sketch's place (y 5, beside the upper roller), runs into the right side plate | 0.45 (0.05 with one cartridge) | motor length placeholder, 2 cartridges |
| Clear plate and its lip (as sketched) are inside the flap circle | plate 0.72, lip 0.99; flaps are soft, the plate is not | plate ends from the sketch |

A free spot for the intake motor: across the robot behind the ramp's top end (y 3, z 6.4). Nothing hits it there; the drive to the gears would need rework.

## What fits, closest clearances

- Size 17.5 long x 16 wide x 14 high in every pose (limit 18 cube at start): 0.48 spare in length.
- NECTAR bar under the middle ring: 0.08. NECTAR at the bar: bar 0.01, flaps 0.03 (the concept says flaps graze by up to 0.16).
- Gate finger to lead ball 0.03; lead ball to flywheel 0.96; the 4th ball rests at y 14.9, with the flaps pressing 1.6 into it.
- Flaps to funnel wall 0.20. Battery to channel wall 0.24, to belt return 0.28.
- Intake motor to stub gear 0.05, to robot sign 0.09, to stub pulley 0.14.
- Flywheel motor's back end to left side plate 0.30: less than the 0.5 wanted for wiring.
- The 5.31 shaft just takes coupler, wheel, two bearings and the disc.

## Also found

- Drive motor output (0.25) does not reach the wheel: 0.6 gap across plate and clearance. Needs a hex shaft (modelled).
- The FLOWER overlap of 0.27 needs the ball's bottom on top of the lower ring. The hole is 2.79 and the ball about 2.8; if it drops to the TILES, the flaps miss it by 0.02.
- Moved: upper roller 0.3 down the ramp, so it clears the hood's lower end (intake motor and gear moved with it).

## Parts the concept did not place (positions are mine)

Cross braces, motor mounts, intake motor shelf, servo bracket, battery tray, switch height, sign plates, flywheel bearings and their mounts, inertia disc (3.5 dia, assumed, right end) and guard, gear and pulley stub, flap axle (run through to both side plates), bar posts. No sensor in the concept. The 12 skateboard bearings are not drawn one by one. FLOWER pipes are not modelled (size not given).

## Text and sketch disagreements

- Battery drawn about 3.0 x 3.2 x 2.2; sourced size is 4.47 x 3.56 x 0.91 (used).
- Flywheel drawn 1.6 wide; the listed wheel is 1.0 (used).
- Intake motor drawn 2.8 long; with gearbox it is about 4.6.
- Text gives the channel as 3.4 wide; the sketch's walls are 3.5 apart (3.4 used).

A clean item here is not proof that the mechanism works. Ball feed, grip and the shot are untested.
