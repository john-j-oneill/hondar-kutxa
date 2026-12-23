# Rules inspection: flower-keeper (recheck after fix round)

Manual TU12. Checked: the revised `concept.md`, `concept.json`, `sketch.svg`, `layout.md`, `layout.json`, `clashes.json`. Robot sizes are mostly assumed; nothing is measured.

**Gate result: pass.**

**Actuators:** 6 of 8 motors, 1 of 8 servos. 4 motor ports for 6 motors (each side's drive pair shares a port, 2 allowed per port, R505), so no spare port without an Expansion Hub.

## Earlier findings

| Earlier finding | Now | Check |
|---|---|---|
| R105.B: no hard stops; arm could reach about 28 in | **fixed** | Arm gone. Bolted stops at 12.0 + 10.7 = 22.7 in, which matches the layout poses. The layout draws only one stop, and it sits beside the middle rail, not in its path; the real stops must catch |
| Early POLLEN in FLOWERS (10.5.2, G410) | **fixed** | Nothing goes into a FLOWER before the last 60 s |
| G407: no physical limit | **partly fixed** | Ramp sensor, wheel stop and reverse. 4 POLLEN still fit the tray (10.78 of 11.2 in), so a count failure can give 5 |
| R102/R103: thin width, signs not placed | **fixed** | 17.75 in with sign plates, 0.125 in a side. Start height 17.27 in the layout (17.1 claimed) |
| G403: TELEOP init might move the lift | **fixed** | AUTO ends tray low; init moves nothing |
| R502 servo, motor part number | **fixed** | 2.1 A and 1.73 W at 6 V, inside 4 A and 8 W; HD Hex motor is legal (from search results, pages not opened by me) |
| G418: passed | **I was wrong** | See below. The earlier arm put the roller in about the same place |

## New: flaps enter the side of the FLOWER (G418, p. 110): risk

The flaps (radius 3.5 at x 2.9, z 4.75) reach x 6.4 above the middle ring. The FLOWER opening starts at x 3.9. So in rigid geometry they sweep 2.5 in into the scoring volume from the open side, where stacked POLLEN or a NECTAR sit. Touching balls while removing from the bottom is tolerated; moving one through the side is not allowed. A small change may clear it: a fixed printed shield over the roller, above the middle ring, at x 3.8 or less. The flaps would then fold on it about 0.9 in from the axle, which needs test 1. This depends on the assumed ring width and on FLOWER position read from a picture.

## Layout clashes

| Clash | Clears with | Breaks concept? |
|---|---|---|
| Drive motors 0.15 in into pod outer walls | Hole in each wall (the motor ends flush with the outer face, under the sign plate), or a 1-cartridge gearbox. Do not widen the pods | No; hangs on motor length |
| Flaps against middle ring and pipe | Shield above; trim flaps to y -1.4 to 0.4 for the pipe | Not shown to; hangs on invented pipe positions and on test 1 |
| Flaps over funnel plate and ramp wall | Trim flaps or lower the walls | No; wall heights assumed |
| Tray through stopped flaps | Soft flaps bend 0.8 in | No |

## Current rule status

| Rule (page) | Result | Note |
|---|---|---|
| R102, R103 (119) | pass | 17.75 x 17.8 x 17.3. Tray low the robot is 21 in long, so whichever OpMode is initialized before the MATCH (AUTO or TELEOP) must hold the tray up. `concept.json` no longer lists that hold |
| R105, G416 (120-121, 109) | pass | 17.75 wide, 21.0 long, about 28.1 high with 3 NECTAR raised in the layout (limit 29) |
| R501-R506 (129-131) | pass | See actuator count |
| R601-R613, R701 (132-136) | to-do | Wiring not designed; nothing prevents it |
| R707-R710 (140) | pass | Sensors are not USB. If a sensor uses a laser, it must be Class I and non-visible |
| R201-R204, R301, R303, R305 (122-125) | pass | Plain slide; part number still needed |
| R401-R403 (126-127) | to-do | Plates 180 degrees apart. 2.6 in tall meets the 2.5 minimum, but 2.25 in numbers with 0.25 in border need about 2.75 |
| G304 (102) | pass | Wall start, 3 pre-loads in tray, 1 touching |
| G407 (106) | risk | See above; the funnel front can also herd balls |
| G408 (106-107) | risk | Intake takes either color |
| G409 (107) | risk, low | Open tray |
| G415, G406 (109, 105) | risk, low | Lip under top ring now blocked by the wall sensor, in software only |
| G418 (110) | risk | New item above |
| G405, G410, G417, G426, G427 | pass | |

**Inspection to-do:** show both lift stops; taller sign plates; start-hold in the initialized OpMode; wire sizes and colors; switch reachable and shielded from contact; servo datasheet; slide and sensor part numbers.

**Most likely inspection failure or penalty:** a foul for the flaps moving balls in a FLOWER from the side (G418).

**Missing information:** slide part number and stop design; middle ring width, pipe positions and FLOWER position (field CAD); flap test beside a loaded FLOWER.

**Old verdict:** fixable. **New verdict:** legal (inspection), with the G418 play risk to fix.
