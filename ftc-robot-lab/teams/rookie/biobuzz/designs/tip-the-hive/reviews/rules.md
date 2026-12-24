# Rules review: tip-the-hive (after fix round)

Manual TU12. Positions come from the blocky layout; many of its sizes are **assumed** placeholders, and nothing is measured. The official Q&A and Inspection Quick Reference were not read.

**Gate: pass.** No rule fails at inspection. Motors 4 (2 drive and 1 intake REV-41-1600, 1 flywheel REV-41-1291), servos 1; limits 8 and 8 (R503, p.131). Motor ports 4, one motor each (R505 allows 2); servo ports 1.

## Earlier findings

| Rule (page) | Then | Now |
|---|---|---|
| R102, R105 (119-120) | 0.2 in. spare | **Fixed.** 17.5 x 16 x 14 in. in the layout, 0.48 spare in length; same in all poses. |
| R401-R403 (126-127) | Signs unspecified | **Fixed.** 7 x 3 in. plates on both sides, red and blue sets, 2.25 in. white numbers. |
| R502 (130) | No servo data | **Settled.** 2.1 A, 1.73 W at 6 V (search results), within 4 A and 8 W. |
| R603.B (133) | Switch not placed | **Fixed.** Rear right outer side, clear of moving parts. |
| G407 (106, 167) | 5th ball fits | **Partly.** The 4th rests at the nose, so a 5th cannot go up. It can still sit in the funnel mouth under the flaps (up to 0.5 in. contact) and be carried there, which can count as CONTROL. Driver must reverse off. |
| G408 (106-107) | NECTAR lodges in mouth | **Fixed** on nominal sizes: a bar 3.35 in. up stops a 3.6 in. ball outside. |
| G417 AUTO (109) | 0.3 in. from frame | **Fixed.** Route at x -40; concept computes 1.9 in. or more. Drift untested. |
| G417 shooting | Keeps feeding a tipping CELL | **Partly.** Driver releases when the CELL moves; AUTO fires 4 regardless. |
| G418 (110) | Flaps might drag a NECTAR out | **Fixed.** The bar holds NECTAR clear of the flaps (grazing only). |
| R202 (123) | Exposed disc | **Fixed.** Guard modelled. |
| G403, G404 (105) | Flywheel stop not stated | **Fixed.** OpModes stop all motors. |
| R201, G406 (122, 105) | Ball marking untested | **Not fixed**, minor risk. The layout also has the flaps pressing 1.6 in. into the waiting 4th ball. |
| G409 (107) | Open rear top | Unchanged, minor risk: a falling ball could lodge at the hood. |

## Inspection to-do (nothing in the design prevents these)

Sign swap and fixing (R401-R403); wire sizes and colours, hub visible (R606, R609, R610); guard the outboard switch from robot contact (R603 guidance); buy a legal driver station (R901); name the robot and driver station, change the hub Wi-Fi password (R705, R711).

## Layout clashes (none is a rule failure)

| Clash | Small change? |
|---|---|
| Intake motor into right side plate (0.45 in. in layout.md) | Yes: hole in the plate; 0.09 in. left to the sign. Hangs on the placeholder motor length. |
| Clear plate and lip inside flap circle (0.72, 0.99) | Yes: shorten their front end. |
| Flaps into FLOWER middle ring (tips 1.8 in. past its edge; hub 0.1) | Hub: yes, stop 0.1 in. further back, which cuts ball overlap from 0.27 to about 0.12 (computed). Flaps: only if they bend; test. Hangs on the assumed ring radius and hub size. Contact with the FLOWER is allowed (G418). |
| Stacked 2nd POLLEN in way of flaps (1.05) and bar (0.22 to 0.66) | Probably: flaps bend and the ball has about 0.6 in. play in the 4 in. ring; 0.66 exceeds it. Removing from the bottom is legal; reach is unproven. |
| Bar 0.08 in. under middle ring | Yes: lower it to about 3.2 in., which still stops NECTAR but adds to the 2nd-ball overlap. Field tolerance is larger than the gap. |

FLOWER pipes are not modelled, so access past them is unchecked.

**Old verdict:** legal as described, with "can't tell" items open and fixable risks.

**New verdict:** legal. Gate **pass**.

**Most likely penalty:** a 5th POLLEN carried in the mouth while 4 are held (G407).
