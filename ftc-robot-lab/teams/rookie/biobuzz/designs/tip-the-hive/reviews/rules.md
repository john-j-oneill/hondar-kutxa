# Rules review: tip-the-hive

Legality only. Manual TU12. Robot dimensions are the concept's and are **assumed** (no CAD, nothing measured). The official Q&A and Inspection Quick Reference were not read.

**Summary.** No rule is failed as described. The robot is small, moves no structure after the start, and uses 4 motors and 1 servo. The open items are a possible 5th ball at the intake (G407), ROBOT SIGNS that are not specified enough (R401 to R403), a servo that needs documents (R502), and very little margin in length and in the AUTO path.

## Findings

| Rule (page) | What it requires | What the concept does | Result |
|---|---|---|---|
| R102 (119) | Start inside 18 x 18 x 18 in. | 16 x 17.8 x 14 in. Only 0.2 in. to spare in length; bolt heads, signs or flaps could use it up. | pass on paper, **risk** |
| R103 (119) | Self-supported in the starting shape | Nothing unfolds or leans on a sizer. | pass |
| R105, G416 (120, 109) | 18 x 24 x 29 in. after start, held physically; no detaching | Same size all match. The clear plate comes off only by hand. | pass |
| G304 A-F, H (102) | Own side, touching wall, clear of FLOWER and LOADING ZONE, still | Rear on audience wall at X -12.75, red side. | pass |
| G304.G (102), p.82 | Touching exactly 4 pre-load POLLEN | 4 in the ramp. | pass |
| R401, R402, R403 (126-127) | 2 signs, 90 degrees or more apart, frame-supported, 6.5 x 2.5 in. red or blue background, white numbers about 2.25 in., only the current colour visible | 2 printed "robot signs". Colours, size, places and alliance swap not given. | **can't tell** |
| R501 (129) | Listed motors only; gearboxes may be swapped | HD Hex, REV-41-1291 bare; three as REV-41-1600 (HD Hex plus UltraPlanetary; that number is the assembly, not the listed one). | pass |
| R502 (130) | Servo 8 W and 4 A stall or less at 6 V, with proof if not pre-approved | REV-41-3334. Not among the manual's examples (they are examples only). | **can't tell** |
| R503, R505 (131) | 8 motors and 8 servos at most; approved power devices, 2 per port | 4 motors, 1 servo, on a Control Hub. | pass |
| R504, R506 (131) | No modified actuators; no relays or solenoids | None. | pass |
| R601, R603.A (132-133) | One listed battery and one listed main switch | REV-31-1302 and REV-31-1387. | pass |
| R603.B (133) | Switch reachable, away from fast parts and pinch points | Location not given. The flywheel area is open at the rear top, near the rear-mounted hub and battery. | **can't tell** |
| R606, R609, R610 (134-135) | Inspectable electrics; wire sizes and colours | Hub at the rear; wiring not described. | **can't tell** |
| R701, R706 (136, 138) | Control Hub or phone plus Expansion Hub; core devices unaltered | REV-31-1595. | pass |
| R901 (141) | An approved Android driver station | "Needs part number". | **can't tell** |
| R101, R301, R303, R305 (118, 124-125) | Team-built; no bought game-task mechanism; no game balls as parts | Printed by the team; only wheels, shafts, bearings, motors bought. | pass |
| R201, G406 (122, 105) | No damage or mess, including to the balls | TPU tyres and flaps. A flywheel with 0.25 in. squeeze must not mark or gouge balls; untested. | pass, minor **risk** |
| R202 (123) | No hazards | Exposed flywheel and printed inertia disc. No rule found requiring a guard; an inspector could still question a disc that may crack. | **risk** |
| R203 (123) | Balls and robot removable with power off | Lift the clear plate by hand. | pass |
| R801 (141) | No pneumatics or blowers; flywheels alone are fine | Flywheel. | pass |
| G407 (106) | CONTROL 4 balls at most (CONTROL includes stuck in or under, p.167) | Ramp holds 4; a 5th fits under the roller. No count sensor, no guard or software stop; driver counts. | **risk** |
| G408 (106-107) | Never CONTROL opponent NECTAR | A 3.6 in. NECTAR enters the 6 in. mouth, is pulled by the flaps and stops at the 3.4 in. throat. That is likely CONTROL until reversed out. No guard keeps it out. A NECTAR held there with 4 POLLEN also breaks G407. | **risk** |
| G409 (107) | Don't catch or deflect balls from a TIPPED HIVE before they touch something else | Launches from about 29 in. short of the lip, and the spill is on that side. Top over the ramp is covered; the rear top is open. Where balls land is unknown. | pass, minor **risk** |
| G417 (109-110) | Affect the HIVE only by launching into an up CELL; no frame hits | Misses while aiming are treated as not STRATEGIC. Feeding on flywheel recovery alone could keep firing at a CELL that is tipping (note p.85). Robot (14 in.) clears the down CELL (30.6 in.). | pass, **risk** |
| G417 in AUTO (109-110) | Same, frame hits | Path at x below -33. At x = -33 the 16 in. robot's side is at -25; the frame edge is about -24.7 (field.md, +/- 1): 0.3 in. clear on dead reckoning. An accidental bump is likely not STRATEGIC. | **risk** |
| G418 (110) | Only remove POLLEN, and only from the FLOWER bottom | Flaps reach into the Retrieval Opening. Legal for POLLEN. If a NECTAR has dropped low, flaps must not drag it out. Whether it can get there is unknown. | pass, **risk** |
| G410 (107) | No NECTAR into a FLOWER before the last 60 s | Cannot handle or place NECTAR. | pass |
| G415 (109) | No grabbing or entangling field elements | Soft flaps only. | pass |
| G402 (104) | No disrupting the opponent in AUTO | Stays on the red side. | pass |
| G403, G404 (105) | No powered movement between AUTO and TELEOP or after the end | A speed-held flywheel must be switched off by the OpMode; coasting is allowed. Stop not stated. | **can't tell** |
| G405 (105) | No deliberate ejection from the field | Shots are scoring attempts. | pass |
| 10.5.4 (88) | LEAVE: off the wall. PARK: partly in LOADING ZONE | 19 in. drive, then partly in the red zone. | pass |

## What would close the risks

- G407, G408: a physical stop or guard at the mouth so a 5th ball or a NECTAR cannot be drawn in.
- R102, G417: confirm length in CAD; widen the AUTO path margin.
- R401 to R403: specify both alliance colours, size and placement.

**Verdict:** legal as described (no rule failed), provided the "can't tell" items are settled; the risks above are fixable.

**Most likely inspection failure or penalty:** a 5th ball held under the intake roller while the ramp is full, because only the driver's counting prevents it (G407).

**Missing information:**

- ROBOT SIGN colours, size, locations and how they swap
- REV-41-3334 power and stall current at 6 V, or its Quick Reference listing
- Main switch and hub placement, wiring gauge and colours
- Driver station and gamepad parts
- Whether the OpMode stops the flywheel at the end of AUTO and of the match
- CAD dimensions, including bolt heads and signs
