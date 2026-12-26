# Rules inspection: hive-tips (team rookie, BIOBUZZ), recheck after the chain-lift redesign

Scope: `concept.md` (including "Changes after review", newest round), `concept.json`, `layout.md`, `layout.json`, `inventory/motor_specs.csv` and `inventory/dimensions.csv`, checked against the manual (TU12, `games/biobuzz/manual/text/`, pages as printed) and the game facts in `games/biobuzz/facts/` (fact IDs in brackets). Every rule cited was read in the manual text. Nothing comes from memory of another game. The official Q&A and the Inspection Quick Reference are not in the workspace.

Summary: nothing is proven illegal as described. The chain lift is a second storage place, and it changes the most important finding. The design, as built, can hold up to 9 POLLEN at once while the intake runs, and 10 if the grip wheel is pushing a tenth. G407 allows 4, and its example A calls 6 or more picked up and carried "likely strategic" (p.106). The concept's own count (8) leaves out the wrap flight. No software count is possible (no sensor in the kit). Fixing this is a mechanical design change, not a software one. The other open items are the removable side door (R105.C, new), the R105.B door envelope, the Q&A items (start location, power-off removal, Table 12-8), and two low risks (R401 top-sign readability, R202 chain pinch points).

## Status since the previous recheck

| Item | Status now |
|---|---|
| S2 jam-sweep arm (R105.B envelope) | **Closed**: S2 removed from the design. |
| Servo checks R502 (output power, stall current, 5 V range) | **Still pass**, now for S1 only. |
| R601 fuse | **Closed**: stock fuse kept. |
| R609 wire gauges | **Closed as stated**: 18 AWG main and battery leads, 22 AWG servo and PWM, no parallel wires. Labelled wire still to be shown at inspection. |
| R403 sign panel height | **Closed**: panel now 3.0 in tall, so the 2.25 in numerals and about 0.25 in margin fit. |
| G403 servo zeroing at INIT | **Closed as designed**: INIT reads and holds servo positions and sends no servo command. Test it. |
| G404 drive power after TELEOP | **Closed**: software cuts drive power at TELEOP end. |
| G407 fifth ball | **Worse**: the chain lift adds storage. Risk raised to high (see table). |
| R105.C (detaching components) | **New risk**: the side clear door is removable by hand and used in-match. |
| R203, G304.A, G304.D, R601 (Table 12-8) | **Still open**, Q&A items. |
| R501 REV-41-1600 motor | **Still pass** on the inventory evidence; confirm at inspection. |

## Findings

| Rule | Page | Requirement (own words) | Concept does | Verdict |
|---|---|---|---|---|
| R102 [robot-13-17] | 119 | Starting configuration fits an 18 in cube, all parts stationary; pre-loads may stick out. | Declared 17.6 x 16.9 x 17.3 in; layout 17.59 x 16.82 x 17.17 in (`layout.md`). | **pass** |
| R105.A / G416 [robot-20-22; match-66] | 120 | After start, stay within 18 x 24 x 29 in at all times, 29 in vertical. | Every layout pose fits; the lift is inside the envelope. | **pass** |
| R105.B [robot-23, 25, 26] | 120-121 | Expansion physically limited inside the sizing volume, not by software; maximum extension shown at inspection. | S2 removed. The clear door is removable, "nothing hinges or extends" (layout). | **pass** as designed; show the door-off state at inspection |
| R105.C [R105 p.120] | 120 | ROBOTS may not be designed to deliberately detach components. G416 makes it a MAJOR FOUL per instance if strategic. | The side clear door is a removable panel, and the driver removes it in-match for jam clearing (triage order). | **risk**: a part designed to come off in-match is what R105.C forbids. Fix: a hinged or sliding door that stays attached, or clearing by reach through a fixed opening |
| R203 [robot-41] | 123 | Scoring elements can be removed from the robot, and the robot from field elements, while powered off. | Removable door gives power-off access to the lift and column. Power-off removal from a FLOWER not stated. | **can't tell**: need power-off back-out from a FLOWER (Q&A) |
| R503 [robot-93, 94] | 131 | At most 8 motors and 8 servos across all configurations. | 4 motors, 1 servo. | **pass** |
| R501, Table 12-1 [robot-76, 77, 83] | 129 | Only listed motors. Any compatible gearbox allowed with a listed motor. | REV-41-1600 (HD Hex, per `motor_specs.csv`) with REV-41-1603 cartridges; intake REV-41-1300 Core Hex, listed. | **pass** on the inventory evidence; confirm at inspection |
| R501, Table 12-8 [robot-140] | 135 | Core Hex listed as REV-41-1300 (Table 12-1) and REV-14-1300 (Table 12-8). | Concept uses REV-41-1300. | **risk (low)**: confirm in Q&A |
| R502, Table 12-2 [robot-86, 87, 91] | 130 | Servo: mechanical output at most 8 W at 6 V (power = 0.25 x stall torque x no-load speed, rad/s); stall current at most 4 A at 6 V; compatible with its regulator. | S1 REV-41-3334: 6 V output 0.25 x 1.324 x 7.48 = 2.47 W; stall 2.1 A; rated 4.8-7.4 V includes the hub's 5 V (`motor_specs.csv`). | **pass** |
| R505, Table 12-3 [robot-98, 99] | 131 | Control Hub: 2 motors per motor port, 2 servos per servo port. | Drive pair on one motor port pair; launcher and intake on their own ports; S1 on a servo port. | **pass** |
| R601 [robot-105, 106, 111] | 132 | One approved 12 V NiMH battery (REV-31-1302 listed). Stock fuse may be replaced by a 20 A in-line fuse; stock kept here. | REV-31-1302 into hub XT30; stock fuse kept. | **pass** |
| R603, Table 12-5 [robot-119, 122] | 132-133 | Exactly one approved main switch (REV-31-1387 listed). | One REV-31-1387. | **pass** |
| R603 B [robot-126] | 133 | Switch accessible, away from high-speed moving parts and pinch points; may sit behind a removable panel. | Rear panel at Z 7.5 in, away from wheels, intake, lift and flywheel. | **pass** |
| R605 [robot-129-133] | 133 | Frame is not a current path; wiring isolated from frame; no grounding unless by an approved strap. | Isolation stated; no strap. | **pass** as stated |
| R606 [robot-134] | 134 | Power devices, wiring, fuses and hub lights visible for inspection. | Stated for hub, battery and switch. | **pass** as stated |
| R608 [robot-136] | 134 | Control Hub powered only through its XT30 from the main battery. | Battery into hub XT30 per maker instructions. | **pass** |
| R609, Table 12-8 [robot-137, 138] | 135 | 18 AWG for main battery and 11-20 A circuits; 22 AWG for PWM and servo; no parallel wires. Wires attached to a legal COTS device are exempt. | 18 AWG main and battery leads, 22 AWG servo and PWM, no parallel wires. | **pass** as stated; team-made leads must be labelled or sample-proven |
| R610 [robot-142, 143] | 135 | 12 V and 5 V aux buses colour-coded along their full length: positive red, yellow, white, brown or black-striped; negative black or blue. | Stated. | **pass** as stated |
| R401 [robot-53-59] | 126 | At least 2 signs on faces at least 90 degrees apart; top allowed; at least 6.5 in wide and 2.5 in tall; robust; frame-supported; readable from 12 ft. | Top face (on a post) and left face (+Y), 6.5 x 3.0 in. | **pass** on placement; **risk (low)**: top sign readability from 12 ft |
| R402 [robot-60-63] | 127 | Solid opaque alliance rectangle at least 6.5 x 2.5 in. Other markings prohibited except listed. | 6.5 x 3.0 in. | **pass** |
| R403 [robot-64-68] | 127 | White numerals about 2.25 in tall, about 0.25 in background around them, not stacked, unpowered. | 2.25 in numerals on a 3.0 in panel. | **pass** |
| R301-R303 [robot-43-47, 49] | 124 | No COTS major mechanism built for a game task. COTS parts may be modified. COTS parts limited to 1 DoF, listed exceptions. | Mechanisms custom printed; omni wheels are a listed exception; cartridges and servo are 1 DoF. The chain lift is printed, with a COTS chain and sprockets. | **pass** |
| R305 [robot-52] | 125 | Scoring elements or replicas not used in construction. | Test balls for bench work only. | **pass** |
| R504 [robot-95] | 131 | Actuators not modified, except listed items. | Servo horn and crank only. | **pass** |
| R701 [robot-150, 151] | 136 | One controller (Control Hub), plus at most one extra Expansion Hub. | One Control Hub. | **pass** |
| R204 / R506 / R801 [robot-42, 104, 165, 167] | 123, 131, 141 | No downforce by grabbing or suction; no pneumatics; no relays, electromagnets or solenoids. Flywheels handling elements exempt. | None. Launcher is a flywheel. Gate is a servo blade. | **pass** |
| R202 [robot-32] | 123 | Parts must not be unsafe or cause an unsafe condition. | 4241 rpm flywheel under a hood (confirm the hood covers all edges). Exposed chain and sprockets in the lift. | **risk (low)**: guard the chain and sprockets, and the flywheel edges |
| G304 [match-34, 35, 39, 40] | 102 | Setup only: own alliance side, touching the perimeter wall, not touching a FLOWER scoring volume, exactly 4 pre-loads, motionless after INIT. | Wall touch and 4 pre-loads in the column are stated. The lift must be empty at setup, which is not stated. Start location and FLOWER clearance not stated. | **can't tell** (minor): start location and FLOWER clearance; **risk (low)**: lift empty at setup |
| G401 / G402 [no fact ID; manual text] | 104 | No driver input to the robot during AUTO. No navigating into the opposing side in AUTO. | AUTO pre-programmed; stays on own side. | **pass** |
| G403 [match-45, 46] | 105 | No powered movement of robot or mechanisms in the AUTO-to-TELEOP transition. R103B allows pre-positioning at setup only. | INIT reads and holds servo positions and sends none; blade set closed by hand at setup. | **pass** as designed; test on the bench |
| G404 [match-47] | 105 | No powered movement after TELEOP ends until the referee signals. | Software cuts drive power and inhibits launcher, intake and feed at T-minus. | **pass** |
| G405 [match-48] | 105 | No deliberate ejection from the field. Scoring attempts that leave the field are not deliberate. | Launches only at the up CELL; misses are scoring attempts. | **pass** |
| G406 / R201 [match-50, robot-30] | 105-106, 122 | Routine gouging or marking of scoring elements is a violation. | Balls are pushed by flights and wheel, repeatedly. Ball properties unknown. | **risk (low)** |
| G407 / match-98 [match-51, 52, 53] | 106, 167 | At most 4 controlled at once. Momentary 5 quickly reversed is likely not strategic. Repeated control of 5 or more is scrutinized, even with a sorter. Example A: picking up and carrying 6 or more to a scoring location is likely strategic. "Controlled" includes supported by or stuck in the robot. | Column holds 4 by geometry. The lift holds one ball per loaded flight: the wrap flight plus the 3 carry-run flights (s = 1.5, 5.5, 9.5 in), so up to 4. The ramp holds 1, and the grip wheel can hold a tenth. Total up to 9 (10 with the grip). With the column full and intake running, balls stay on the lift and ramp. No ball count or full-column inhibit exists, and the kit has no sensor. | **risk, high**: the design can hold 9 at once; example A applies during a collect-and-launch trip. VERBAL WARNING, then MAJOR FOUL and YELLOW CARD if strategic. Fix needs a mechanical limit on total storage |
| G408 [match-54] | 106 | No control of opponent NECTAR. | Intake is POLLEN-only at the bottom. | **pass** |
| G409 [match-55, 56] | 107 | No catching or deflecting of elements released by a tipped hive, except incidental landings on a flat surface. Open top mechanisms that catch are strategic. | Magazine feed port open at column top; lift top open into the ramp. Route avoids driving under the hive. | **pass**: keep the open top away from a tipping hive |
| G415 [match-64, 65] | 109 | No grabbing, attaching, entangling or suspending from arena elements, except scoring elements. A concave shape partly wrapping a FLOWER for alignment is allowed. | Grip wheel and lift take POLLEN from the FLOWER; no funnel now. Lift bottom reaches Z 4.2 in at the mouth. | **pass** as designed; contact with a FLOWER is allowed (match-72) |
| G417 [match-67, 68, 69] | 109-110 | Hive moves only by launching into an upward CELL. Ramming and contact through a controlled element is strategic. Accidental bumps and missed shots are not. | Launch from about 3 ft at 68 degrees; no ramming planned; re-park avoids the hive. | **pass** |
| G418 [match-71, 72, 73] | 110 | POLLEN only, only from the FLOWER bottom. Contact allowed. Pulling through the side or shaking is strategic. | Bottom retrieval opening; grip wheel and lift pull the ball up. No shake commanded. | **pass** |

## Verdict

**Verdict:** fixable, but only by a mechanical design change. Nothing is proven illegal as described. The lift lets the robot control up to 9 POLLEN at once. Software cannot count them, so the fix is to limit total storage in the hardware, for example by shortening the lift or stopping the intake when the lift is full. The other open items (side door R105.C, power-off removal, start location, Q&A) are small.

**Most likely inspection failure or penalty:** Carrying 6 or more POLLEN at once during a collect-and-launch trip (G407 example A, match-51; p.106), which draws a VERBAL WARNING and then a MAJOR FOUL and YELLOW CARD if strategic.

**Missing information:**
- Total storage limit in the hardware: the lift and ramp capacity once the magazine is full, and whether the intake can be stopped mechanically (G407, match-51).
- Clear door: whether it can stay attached (hinge or slide) and still be opened (R105.C, G416).
- Power-off back-out from a FLOWER and ball removal with power off (R203).
- Start location, FLOWER clearance at setup, and confirmation that the lift is empty at setup (G304.A, G304.D, G304.G).
- Labelled gauges for team-made leads (R609).
- Chain and sprocket guarding (R202).
- Core Hex part number: REV-41-1300 vs REV-14-1300 (Table 12-8, robot-140): Q&A.
- Top-sign readability at 12 ft (R401).
