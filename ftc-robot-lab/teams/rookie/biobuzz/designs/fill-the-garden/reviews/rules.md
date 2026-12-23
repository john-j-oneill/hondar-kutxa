# Rules inspection: fill-the-garden (manual TU12)

No rule I checked is failed by the concept as written. The open items are documents and details (servo, signs, driver station, wiring) and how a referee treats a few match situations.

The point to settle first: the 4 pre-loads are set in the GARDEN at setup. G304.G and 10.3.4 allow them on the TILES touching the robot (p. 82, p. 102). Section 10.5 (p. 84) also says achievements scored before the MATCH starts "may be subject to penalties", while GARDEN points are assessed at the end of TELEOP (10.5.E). I found no rule that says whether pre-loads left there score or draw a penalty. Ask in the official Q&A.

Number marks: rule limits are sourced (manual page shown); robot sizes and positions are the concept's own design figures (assumed or computed there), not measured.

## Findings

| Rule | Page | Requirement | What the concept does | Result |
|---|---|---|---|---|
| R102, R103 | 119 | Start inside 18 x 18 x 18; OpMode may hold servos | 15 x 17.7 x 9.5; gate held raised from INIT | pass |
| R105, G416 | 120, 109 | 18 x 24 x 29, physically limited | 15 x 18.7 x 9.5 at gate mid-swing; hinge geometry limits it | pass |
| G304.A-F, H | 102 | Own side, touching wall, clear of FLOWER and LOADING ZONE, motionless | Cheek tips on the audience wall beside the red GARDEN | pass |
| G304.G, 10.3.4 | 102, 82 | Contacting exactly 4 pre-loads, on own side; they may be on the TILES. Other staged POLLEN may be touched but do not count | 4 balls touching the back bar | pass (each must be touching) |
| 10.5 | 84 | Achievements made before the start may be penalized | Pre-loads are already in the GARDEN | risk (not settled by the text) |
| G302 | 101 | Alignment device allowed if no delay | Printed setup stick | pass |
| R501, R503 | 129, 131 | Listed motors; max 8 motors, 8 servos | 2 motors (REV-41-1600 gearbox and HD Hex kit; the listed motor is REV-41-1291), 1 servo | pass (confirm motor label) |
| R502 | 130 | Servo at most 8 W and 4 A stall at 6 V, with documentation if not pre-approved | REV-41-3334; not named in the manual, no datasheet checked | can't tell |
| R505, R701 | 131, 136 | Actuators powered by approved devices; one Control Hub | REV-31-1595 | pass |
| R601, R603 | 132-133 | One listed battery; listed main switch, accessible | REV-31-1302, REV-31-1387; switch location not given | pass on parts; location can't tell |
| R604-R606, R609, R610 | 133-135 | Fuses, frame isolation, visible electronics, wire size and colour | Wiring not detailed | can't tell |
| R801, R506, R204 | 141, 131, 123 | No air, solenoids or floor grabbing | None | pass |
| R301-R303, R305, R504 | 124-125, 131 | No purpose-built COTS mechanism, no game pieces on robot, unmodified actuators | Printed pen and gate; COTS wheels, shaft, bearings | pass |
| R201, G406, R202.I | 122-123, 105 | No sharp edges, damage or entanglement risk | Thin printed cheeks touch the wall; bail gate | pass if edges are rounded |
| R203 | 123 | Balls and robot removable with power off | Bottomless pen; robot lifts off | pass |
| R401-R403 | 126-127 | 2 signs, at least 90 degrees apart, 6.5 x 2.5 in. solid red or blue, white numbers about 2.25 in. | "Two team sign plates"; size, colour, numbers and places not given | can't tell |
| R901 | 141 | Approved DRIVER STATION | "needs part number" | can't tell |
| G401, G305 | 104, 103 | No driver input in AUTO; OpMode with 30 s timer | Encoder AUTO | pass |
| G402 | 104 | No disrupting opponent AUTO | Path stays on own side | pass |
| 10.5.4 | 88 | PARK: at least partly in LOADING ZONE | Path at X -55 puts a 15 in. body about 1.5 in. into the zone (edge about X -61, +/- 2 assumed) | risk (scoring, not legality) |
| G403, G404 | 105 | No powered movement in transition or after the end | Not stated; holding the gate still is not movement | pass if AUTO ends stopped |
| G407 | 106 | No more than 4 CONTROLLED; herding and contact through other balls count (p. 167) | Pen holds 4 POLLEN or 3 NECTAR in a row; a loaded pen could push staged or loose balls ahead or beside it | risk |
| G408 | 106 | Don't CONTROL opponent NECTAR | Driver picks up by eye; an open pen can take blue NECTAR | risk |
| G409 | 107 | Don't catch balls from a TIPPED HIVE before they touch something else | Low robot; flat deck top has no guard | risk (small; accidental catches are not the target) |
| G410, G418 | 107, 110 | FLOWER timing and handling | Never scores or takes from a FLOWER; drives past one | pass |
| G411 | 108 | Don't deny opponents access to more than 8 elements | Pushes into own GARDEN, leaves it open | pass |
| G415, G417 | 109 | No grabbing field elements or moving the HIVE | No such mechanism | pass |
| G405, G419-G421 | 105, 111-112 | No ejecting balls, damaging, tipping or pinning | Nothing designed to | pass |

## Summary

- **Verdict:** legal (as written; confirm the "can't tell" rows before inspection).
- **Most likely inspection failure or penalty:** the two ROBOT SIGNS not meeting size, colour and number requirements, since the concept gives none of them (R401-R403).
- **Missing information:**
  - Servo REV-41-3334 torque, speed and stall current at 6 V, or its place on the pre-approved list.
  - Sign size, colours (red and blue versions), number height and mounting places.
  - Main switch location, wiring sizes and colours, fuse, DRIVER STATION and gamepad part numbers.
  - Q&A answer on pre-loads left in the GARDEN at setup (10.5, p. 84).
