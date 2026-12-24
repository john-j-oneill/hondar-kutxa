# tip-then-flowers: blocky layout

`layout.json`: 156 parts (109 with assumed sizes), 12 poses. `s` below is inches ahead of the rear face. Count matches `concept.json`: 7 motors, 2 servos. Also 2 hubs, battery, switch, 2 signs, webcam, 2 count sensors.

## Sizes (limit)

| Pose | Long x wide x high |
|---|---|
| start | 15.5 x 17.5 x 17.0 (18 x 18 x 18) |
| arm level | 22.8, or 23.2 with the NECTAR (24) |
| arm at FLOWER / at 44 deg stop | 25.1 / 25.7 high, 26.1 with the NECTAR (29) |

## What doesn't fit

1. **Intake flaps sweep through the funnel walls:** 1.08 (left) and 0.76 (right) cu in. Flaps of radius 2.5 on an axle at s 13 reach back to s 10.5 at axle height; the sketch's walls run to s 12.5. Walls cut back to s 10.5 give a mouth about 6.9 wide, not 11.5.
2. **FLOWER bottom:** flaps overlap the middle ring (0.92) and two pipes (0.17 each). The concept expects them to fold on the ring. The pipe positions are assumed. The hub clears the ring by 0.32.
3. **Claw jaws graze the stop fingers** at arm angle 13 to 15 deg (under 0.01 cu in, below the script's limit). The jaws' inner corners and the fingers overlap 0.4 sideways.

## Tight

- Right side: flywheel wheel, 60:30 gears and a 1-cartridge launch motor use all 5.5 in outside the lane. Motor end touches the right side plate; flywheel to gear 0.08. A longer motor makes the robot too wide (placeholder).
- Claw: 0.1 a side in the notch when open. Hood to rear face: under 0.1.
- Intake chain to front right drive motor: 0 (touching). Intake motor to ramp lid 0.07. Hubs to left arm tower 0.1, so no 0.5 wiring space behind the hubs.
- Arm at FLOWER: NECTAR to backstop 0.26, at least 0.41 over the ring while backing in. Gate pin to first POLLEN 0.23. POLLEN 4 to roller hub 0.3.

## Placed by me (concept gives no place, or it couldn't be kept)

- **Intake motor:** right side over the battery, s 7.7, z 8.3, chain at y -6.2.
- **Arm motor:** ahead of the pivot, z 13.4. **Webcam:** mast on the right at s 12.3, 5.4 right of the ball lane (aim offset). **Switch:** s 10.6, ahead of the right sign, which would otherwise cover it.
- **Jaw servo:** 1.5 up the arm from the crossbar with a link. On the crossbar it hit the left stop finger (0.28 cu in).
- **Drive motors:** left pair moved inboard (y 1.9 to 6.25, sketch 4.0 to 8.45) and front right moved inboard (y -6.5 to -2.15, sketch -8.65 to -4.25). As drawn, the left chain would sit over the wheel and the front right axle would pass through the funnel wall.
- Shifts up to 0.5: launch motor z 10.33 (gear centres), front right motor z 7.1, mast s, POLLEN at s 6.0 / 8.35 / 10.65 / 13.45 (as stated they overlap by 0.08).

## Text and sketch disagree

- Ramp rollers: sketch has z 8.4 at s 6.9; wheels touching the balls sit at 6.8 (used).
- Claw: closed on the fixed jaw, the NECTAR sits 0.5 off the notch middle (the sketch draws it centred). The FLOWER is lined up with the ball.
- The top view puts "left" at the top with the front pointing left, which is mirrored. I followed the text's left and right.

## Depends on placeholders

Items 1 and 2 follow from the assumed flap radius; 1 also from the sketched wall shape, 2 from the FLOWER's assumed front. Item 3 and the tight fits depend on assumed jaw, motor, gear and sensor sizes. No real frame or mounts are designed; a clean pair of parts is not proof the mechanism works.
