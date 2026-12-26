# Rules inspection: hive-tips (team rookie, BIOBUZZ), recheck after K2 and K4 changes

Scope: `concept.md`, `concept.json`, `layout.md`, `layout.json` and `inventory/motor_specs.csv` and `inventory/dimensions.csv` checked against the manual (TU12, `games/biobuzz/manual/text/`, pages cited as printed) and the game facts in `games/biobuzz/facts/` (fact IDs in brackets). The manual's rule text was read directly for every rule cited below. Nothing comes from memory of another game. The official Q&A and the Inspection Quick Reference are not in the workspace.

Summary: nothing in the design is proven illegal as described. Size, counts, battery, switch, controller, port loads, banned-mechanism rules and field-element rules pass. The open items are the servo operating range against the 5 V hub (R502), the S2 jam-sweep and in-match door envelope (R105.B), team-made wiring (R609), the sign panel height (R403), and three in-match risks the changes introduced or left open: the INIT servo zeroing (G403), the sustained fifth ball on a full column (G407), and drive power after TELEOP (G404).

## Earlier findings: status now

| Earlier finding | Status now |
|---|---|
| R502: REV-41-3334 "not among the example servos, likely inspection failure" | **Corrected.** Table 12-2 lists examples "including, but not limited to", so absence is not a failure. With the 6 V figures now in `motor_specs.csv`, output power and stall current pass. **Still open:** 5 V hub compatibility (can't tell). |
| R501: REV-41-1600 motor vendor confirmation missing | **Resolved on the workspace's own evidence.** `inventory/motor_specs.csv` describes REV-41-1600 as an HD Hex motor with an UltraPlanetary gearbox kit, and R501 allows any compatible gearbox [robot-83]. Confirm the motor at inspection. |
| R603: switch placement unspecified | **Fixed.** Rear panel, away from wheels, intake and flywheel. |
| R605-R613: wiring plan absent | **Partly fixed.** Isolation, bus colours, inspection visibility and battery power are now stated. The COTS-wire exemption is overstated, and team-made leads have no gauge stated (see R609 row). |
| R401-R403: sign placement and size unspecified | **Partly fixed.** Placement is legal, but the panel is too short for the stated numerals and margin (see R403 row). |
| G304.A: start side not stated | **Still open** (minor). The concept now calls it a setup rule, but gives no start location. |
| G407: momentary fifth element | **Partly fixed, and still a risk.** The feed interlock covers a fire pulse, not a full column with intake running (sustained case). |
| G403 / G404 / R105.B: not addressed or can't tell | **G403 is now a risk** because the concept zeroes servos at start. **G404 is a low risk** because drive power after TELEOP is left to the driver. **R105.B is still can't tell** (S2 sweep check covers height only). |

## Findings

| Rule | Page | Requirement (own words) | Concept does | Verdict |
|---|---|---|---|---|
| R102 [robot-13-17] | 119 | Starting configuration fits an 18 in cube, all parts stationary; pre-loads may stick out. | Declared 17.6 x 17.0 x 17.0 in; layout 17.59 x 17.00 x 16.89 in (`layout.md`). | **pass** |
| R105.A / G416 [robot-20-22; match-66] | 120 | After start, stay within 18 x 24 x 29 in at all times, with the 29 in dimension vertical. | `max_in` = `start_in`; the full-pose gate stays inside the box in the layout. | **pass** |
| R105.B / R105 p.121 [robot-23, 25, 26] | 120-121 | Expansion must be physically limited inside the sizing volume, not by software. Inspectors see the maximum mechanical extension. | Concept says nothing leaves the start box. The S2 arm (4 in, pivot Y 5.8 in) has no sweep plane, direction or stop, and the S2 check (script 3c) is height only. The side clear door is opened by hand in-match; hinge side and open angle are not given. | **can't tell**: sweep plane and stop, and door hinge and open angle, all shown within 18 x 24 x 29 |
| R203 [robot-41] | 123 | Scoring elements can be removed from the robot, and the robot from field elements, while powered off. | The clear door gives access to chute and column (driving review). Power-off removal of balls and the robot from a FLOWER is not stated. | **can't tell**: need power-off ball removal and back-out from a FLOWER |
| R503 [robot-93, 94] | 131 | At most 8 motors and 8 servos across all configurations. | 4 motors, 2 servos. | **pass** |
| R501, Table 12-1 [robot-76, 77, 83] | 129 | Only listed motors. Any compatible gearbox is allowed with a listed motor. | Drive and launcher: REV-41-1600 (HD Hex, per `motor_specs.csv`) with REV-41-1603 cartridges. Intake: REV-41-1300, listed. | **pass** on the inventory evidence; confirm the REV-41-1600 motor at inspection |
| R501, Table 12-8 [robot-140] | 135 | Core Hex is listed as REV-41-1300 in Table 12-1, and as REV-14-1300 in Table 12-8. | Concept uses REV-41-1300. | **risk (low)**: confirm in Q&A |
| R502, Table 12-2 [robot-86, 87, 91] | 130 | Each servo: mechanical output power at most 8 W at 6 V, where power = 0.25 x stall torque (N m) x no-load speed (rad/s); stall current at most 4 A at 6 V. Must be compatible with its regulator. Hub supplies 5 V; servos with a 6-8.4 V range may not run on 5 V. | 2x REV-41-3334 (S1, S2). `inventory/motor_specs.csv` (vendor page, 6 V): stall torque 1.324 N m, no-load 71.4 rpm = 7.48 rad/s, stall current 2.1 A. Output power = 0.25 x 1.324 x 7.48 = **2.47 W** (limit 8 W). Stall current 2.1 A (limit 4 A). The file's vendor 7.4 V figures (83.3 rpm, 1.638 N m) give 3.6 W, but the rule uses 6 V data. Operating voltage range is not in the file. | **pass** on output power (2.5 W of 8 W) and stall current (2.1 A of 4 A). **can't tell** on 5 V compatibility: need the servo's operating voltage range |
| R505, Table 12-3 [robot-98, 99] | 131 | Control Hub: 2 motors per motor port, 2 servos per servo port. | Drive pair on one motor port pair; S1 and S2 on one servo port (at the limit). | **pass** |
| R601 [robot-105, 106, 111] | 132 | One approved 12 V NiMH battery (REV-31-1302 listed). The stock fuse may be swapped for a 20 A in-line fuse. | REV-31-1302 into hub XT30. Fuse not mentioned. | **pass** (battery); fuse is a missing detail |
| R603, Table 12-5 [robot-119, 122] | 132-133 | Exactly one approved main switch (REV-31-1387 listed). | One REV-31-1387. | **pass** |
| R603 B [robot-126] | 133 | Switch accessible to the team, away from high-speed moving parts and pinch points; may sit behind a removable panel. | Rear panel, away from wheels, intake and flywheel (`concept.json`). | **pass** |
| R605 [robot-129-133] | 133 | Frame is not a current path; wiring isolated from frame. No grounding unless by approved strap. | Concept states isolation; no strap. | **pass** as stated; wiring plan not shown |
| R606 [robot-134] | 134 | Power devices, wiring, fuses and hub lights visible for inspection. | Stated for hub, battery and switch. | **pass** as stated |
| R608 [robot-136] | 134 | Control Hub powered only through its XT30 from the main battery. | Battery into hub XT30 "per maker instructions". | **pass** |
| R609, Table 12-8 [robot-137, 138] | 135 | 18 AWG for main battery and 11-20 A circuits; 22 AWG for PWM and servo. No parallel wires. Integrated wires from a legal COTS device are exempt. | Concept says "COTS wires gauge-exempt". That covers only wires that came attached to a COTS device. Team-made battery, switch and bus leads are not exempt. | **can't tell**: gauges for team-made leads |
| R610 [robot-142, 143] | 135 | 12 V and 5 V aux buses colour-coded along their full length: positive red, yellow, white, brown or black-striped; negative black or blue. | Stated. | **pass** as stated |
| R401 [robot-53-59] | 126 | At least 2 signs on opposite or adjacent faces, at least 90 degrees apart. The top of the robot may be used. Each at least 6.5 in wide and 2.5 in tall, robust, frame-supported, readable from 12 ft. | Top face (on a post) and left face (+Y), both 6.5 x 2.5 in minimum. | **pass** on placement; **risk (low)** that the top sign is hard to read from 12 ft |
| R402 [robot-60-63] | 127 | Solid opaque alliance rectangle at least 6.5 x 2.5 in. Other visible markings prohibited except listed. | Exactly 6.5 x 2.5 in, so no size margin. | **pass** |
| R403 [robot-64-68] | 127 | White numerals about 2.25 in tall, at least about 0.25 in of background around them, not stacked, unpowered. | Concept states both numerals about 2.25 in and at least 0.25 in margin, on a 2.5 in tall panel. That leaves about 0.125 in above and below. | **risk**: fix by making the panel about 2.75 to 3 in tall (R401C sets a minimum of 2.5 in, no maximum) |
| R301-R303 [robot-43-47, 49] | 124 | No COTS major mechanism built for a game task. COTS parts may be modified. COTS parts limited to 1 DoF, with listed exceptions. | Mechanisms custom printed. Omni wheels are a listed exception; cartridges and servos are 1 DoF. Manual is silent on passive grip wheels. | **pass** |
| R305 [robot-52] | 125 | Scoring elements or replicas not used in construction. | Test balls for bench work only. | **pass** |
| R504 [robot-95] | 131 | Actuators not modified, except mounting and output interface, leads, labels and similar. | Servo horn and crank only. | **pass** |
| R701 [robot-150, 151] | 136 | One controller (Control Hub), plus at most one extra Expansion Hub. | One Control Hub. | **pass** |
| R204 / R506 / R801 [robot-42, 104, 165, 167] | 123, 131, 141 | No downforce by grabbing or suction; no pneumatics or pressure; no relays, electromagnets or solenoids. Flywheels handling elements are exempt. | None. Launcher is a flywheel. Gate is a servo blade. | **pass** |
| R202 [robot-32] | 123 | Parts must not be unsafe or cause an unsafe condition. | 4241 rpm flywheel under a printed hood. Launch at about 236 in/s. | **risk (low)**: confirm the hood covers all wheel edges |
| G304 [match-34, 35, 39, 40] | 102 | Setup only: own alliance side, touching the perimeter wall, not touching a FLOWER scoring volume, exactly 4 pre-loads, motionless after INIT. | Wall touch and 4 pre-loads are stated. Own side is "setup", but no start location. Not touching a FLOWER at start is not stated. | **can't tell** (minor): start location and FLOWER clearance |
| G401 / G402 [no fact ID; read in the manual text] | 104 | No driver input to the robot during AUTO. No navigating into the opposing side in AUTO. | AUTO is pre-programmed and stays on own side. | **pass** |
| G403 [match-45, 46] | 105 | No powered movement of robot or mechanisms in the AUTO-to-TELEOP transition. If INIT moves an actuator, wait for TELEOP to start before pressing INIT. R103B allows pre-positioning servos at setup, not in this transition. | "INIT must cause no actuator movement, so the software zeroes gate/sweep commands at start." A commanded move to zero moves a servo that is not already there. | **risk**: VERBAL WARNING; MAJOR FOUL and YELLOW CARD if strategic. Fix: read and hold current servo positions at INIT; zero only once servos are known to be at zero |
| G404 [match-47] | 105 | No powered movement after TELEOP ends until the referee signals. | Launcher and feed inhibited at T-minus. Drive power after end is left to the driver ("nudge toward nothing"). | **risk (low)**: software should cut drive power at TELEOP end |
| G405 [match-48] | 105 | No deliberate ejection from the field. Scoring attempts that leave the field are not deliberate. | Launches only at the up CELL; misses are scoring attempts. | **pass** |
| G406 / R201 [match-50, robot-30] | 105-106, 122 | Routine gouging or marking of scoring elements is a violation. | Grip wheel presses each POLLEN against the ramp repeatedly. Ball properties unknown. | **risk (low)** |
| G407 / match-98 [match-51, 52, 53] | 106, 167 | At most 4 controlled at once. Momentary 5 that is quickly reversed is likely not strategic. Repeated control of 5 or more is scrutinized even with a "keep 4" sorter. "Controlled" includes stuck in or supported by the robot. | The column cap stops a 5th ball seating (pass). Not covered: with the column full and intake running, a 5th ball held in the chute by the grip wheel stays controlled until the driver stops intake. The software inhibit covers only an armed or pulsing fire; there is no ball count and no full-column inhibit. | **risk**: VERBAL WARNING; repeated control draws MAJOR FOUL and YELLOW CARD if strategic |
| G408 [match-54] | 106 | No control of opponent NECTAR. | Intake is POLLEN-only at the bottom. | **pass** |
| G409 [match-55, 56] | 107 | No catching or deflecting of elements released by a tipped hive, except incidental landings on a flat surface. Open mechanisms at the top that catch are strategic. | Magazine feed port is open at the column top. Route avoids driving under the hive. | **pass**: keep the open port away from a tipping hive |
| G415 [match-64, 65] | 109 | No grabbing, attaching, entangling or suspending from arena elements, except scoring elements. A concave shape partly wrapping a FLOWER for alignment is allowed. | Compliant funnel wraps the retrieval opening, with a hard depth stop. | **risk (low)**: the funnel must not clamp or hold the FLOWER; keep it to the alignment role |
| G417 [match-67, 68, 69] | 109-110 | The hive moves only by launching into an upward CELL. Ramming and contacting the hive through a controlled element is strategic. Accidental bumps and missed shots are not. | Launch from about 3 ft at a fixed 68 degrees; no ramming planned; re-park route avoids the hive. | **pass** |
| G418 [match-71, 72, 73] | 110 | POLLEN only, only from the FLOWER bottom. Contact allowed. Pulling through the side or shaking is strategic. | Bottom retrieval opening; grip wheel pulls POLLEN up the ramp. No shake commanded. | **pass** |

## Verdict

**Verdict:** fixable. Nothing is proven illegal as described. The sign panel height is a fixable arithmetic issue. The servo 5 V compatibility and the S2 and door envelopes need data or a drawing before a build. The servo output power and stall current now pass.

**Most likely inspection failure or penalty:** Sustained control of a fifth POLLEN on a full column with intake running (G407, match-51/52; glossary CONTROL, p.167), which draws a VERBAL WARNING and then scrutiny if repeated.

**Missing information:**
- REV-41-3334 operating voltage range, to test against the hub's 5 V supply (R502, robot-91). Output power and stall current are now checked from `motor_specs.csv`.
- S2 sweep plane, direction and stop, plus the clear door's hinge side and open angle, each shown within 18 x 24 x 29 in (R105.B, R105 p.121).
- Gauges and colours for team-made battery, switch and bus leads, and the fuse plan (R601, R609, R610).
- Sign panel height (at least 2.75 in for the stated numerals and margin) (R403).
- Power-off removal of balls and the robot from a FLOWER (R203).
- Start location: own side, and not touching a FLOWER (G304.A, G304.D).
- Servo handling at INIT and at TELEOP start (G403), and drive power at TELEOP end (G404).
- Full-column behaviour: a ball count or inhibit, or a mechanical stop for the intake (G407).
- Table 12-8 Core Hex part number (REV-14-1300 vs REV-41-1300): Q&A (robot-140).
