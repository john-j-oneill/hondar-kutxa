# Rules inspection: tip-then-flowers (manual TU12)

Judged from `concept.md`, `concept.json`, `sketch.svg` and the manual. All sizes are the concept's own, mostly computed or assumed; nothing has been built or measured.

No outright rule failure found. The problems are a possible fifth game piece, thin size margins, an open top under the HIVE, and details the concept leaves out.

**To fix before a full build**
1. Make a fifth piece impossible or hard: the claw must not close on NECTAR while 4 POLLEN are aboard, and the claw needs a way to know it is loaded (only two count sensors are listed).
2. Cover the funnel and ramp so spilled balls cannot settle in them.
3. Keep the intake flaps from reaching a NECTAR that hangs below a FLOWER's middle ring.
4. Gain length margin at the start (17.8 of 18 in.) and show where the two ROBOT SIGNS go.

## Findings

| Rule (page) | Requirement | Concept | Result |
|---|---|---|---|
| R102 (p.119) | Start within 18 x 18 x 18; pre-loads may stick out | 17 wide, 17.8 long, 17 high; 0.2 in. length margin on a printed claw | **risk** |
| R103 (p.119) | Self-supported; unpowered or by OpMode | Arm rests on a hard stop by gravity | pass |
| R105, G416 (pp.120, 109) | 18 x 24 x 29 after start, held physically | 23.1 long, top 26.3 (26.5 in json); hard stops both ends. With a NECTAR in the jaws at arm level I get about 23.7 (14 + 7.9 + 1.8). The text does not say whether a held ball counts | pass, 0.3 in. margin |
| R501 (p.129) | Listed motors; gearmotors may run with or without gearbox | Lists kit REV-41-1600 (HD Hex; the listed motor is REV-41-1291, the kit number is not found in the manual) and Core Hex REV-41-1300 | pass; bring proof of the motor inside the kit |
| R502 (p.130) | Servo at most 8 W and 4 A stall at 6 V, documented | REV-41-3334 is not among the manual's examples (it names REV-41-1097); no specs given | **can't tell** |
| R503 (p.131) | At most 8 motors, 8 servos | 7 motors, 2 servos | pass |
| R504 (p.131) | No internal modification of actuators | HD Hex without gear cartridges, which R501's note allows | pass |
| R505, R701 (pp.131, 136) | Actuators on approved devices; one controller, at most one extra Expansion Hub | Control Hub plus one Expansion Hub, 7 motor ports of 8 | pass |
| R506, R801 (pp.131, 141) | No solenoids, relays, pneumatics or blowers | None | pass |
| R601, R603 (p.132) | One listed 12 V battery; one listed main switch, accessible and away from moving parts | REV-31-1302, REV-31-1387; switch position not given | pass (parts); **can't tell** (position) |
| R604-R610, R613 (pp.133-136) | Fuses, isolation, wire size and colour, visible hubs, no cross-powering | Wiring and hub placement not described | **can't tell** |
| R707, R708 (p.140) | USB for single-sensor UVC vision | One UVC webcam, no part number | pass if single-sensor UVC |
| R607, R710 (pp.134, 140) | Custom circuits at most 5 V; lasers only Class I, invisible, inside a sensor | Two count sensors, type and part not chosen | **can't tell** |
| R301, R303 (p.124) | No bought game mechanisms; bought parts single DoF | Claw, launcher and intake are team-built | pass |
| R201, G406 (pp.122, 105) | No damage to TILES or balls | Launch wheel squeezes a holed ball 0.25; flap intake | pass; check balls for marks on the test rig |
| R203 (p.123) | Balls and robot removable unpowered | Jaws hold on a servo; balls sit under ramp rollers and behind a gate pin; no unpowered release described | **can't tell** |
| R204 (p.123) | No gripping the floor | None | pass |
| R401-R403 (pp.126-127) | Two signs, 6.5 x 2.5 in. minimum, at least 90 degrees apart, on the frame | Two signs listed; no location or size. A sign on the rear or front face adds to length | **can't tell** |
| G304 (p.102) | Touch wall, not in LOADING ZONE or a FLOWER, exactly 4 pre-loads | Rear on wall, 4 pre-loads; 4th sits tight under the roller | pass; check that ball fits |
| G401-G404 (pp.104-105) | No driver input in AUTO; no disrupting opponent; still between periods | AUTO stays on own side as described | pass |
| G407, glossary CONTROL (pp.106, 167) | At most 4 pieces controlled | 4 POLLEN fit ball lane; claw is a separate fifth place. Only software refuses a 4th POLLEN while the claw is loaded; nothing stops closing the claw when 4 are already aboard. A stopped roller can also hold or herd a ball | **risk** |
| G408 (p.106) | Never control opponent NECTAR | 3.2 in. mouth keeps it out of the lane; claw relies on the driver. It could be trapped at the intake face | **risk** (low) |
| G409 (p.107) | Don't catch balls spilled by a TIP | Funnel open on top, ramp and claw exposed; driver collects near the HIVE after TIPs | **risk** |
| G410 (p.107) | No NECTAR in FLOWERS before 60 s left | Stated as last-60-s only; driver discipline, MAJOR FOUL per NECTAR | pass as planned |
| G415 (p.109) | Don't grab or entangle field elements | Jaws close only on balls. Flaps (top about 4.5 in., computed from 3.0 axle and 1.5 radius) are higher than the 3.55 in. FLOWER opening | **risk** (snag) |
| G417 (p.109) | Affect HIVE only by launching into an up CELL; no contact, even via a held ball | Raised claw tops out at 26.3-26.5, HIVE low point 30.6; misses that hit a CELL while trying to score are tolerated | pass. Aim should use only own-alliance tags; launching into the opponent's CELL is not addressed by the manual |
| G418 (p.110) | Enter FLOWERS from the top; remove only POLLEN, from the bottom | Claw drops from above; roller pulls POLLEN at the bottom. Flaps may strike or drag out a low NECTAR protruding under the middle ring | **risk** |
| G426, G427 (pp.114-115) | NECTAR enters by hand, on time, touching the LOADING ZONE TILE first | Human player places it on the TILE | pass; claw must not touch it before the TILE does |
| G405, G412 (pp.105, 108) | No deliberate ejection; robot safe | Shots go up and toward the HIVE | pass |

**Verdict:** fixable (nothing found illegal as drawn; the items above need settling).

**Most likely inspection failure or penalty:** the robot ends up controlling five pieces, four POLLEN plus a NECTAR in the claw, because only software and the driver prevent it (G407; MAJOR FOUL and YELLOW CARD if judged strategic).

**Missing information**
- REV-41-3334 stall torque, speed and current at 6 V.
- ROBOT SIGN locations and size.
- Power switch position, wiring, fuses, hub mounting.
- Part numbers for the webcam and count sensors; how the claw detects a NECTAR.
- How balls and NECTAR come out with power off.
- Whether overall width includes wheels, hubs and signs; how far the jaws reach behind the ball centre.
