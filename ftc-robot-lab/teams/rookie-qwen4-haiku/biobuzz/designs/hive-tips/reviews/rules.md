# Rules inspection: hive-tips (team rookie, BIOBUZZ), recheck after the sensor count

Scope: `concept.md` (including "Changes after review", newest round, Round 3), `concept.json`, `layout.md`, `layout.json`, `inventory/motor_specs.csv` and `inventory/dimensions.csv`, checked against the manual (TU12, `games/biobuzz/manual/text/`, pages as printed) and the game facts in `games/biobuzz/facts/` (fact IDs in brackets). Every rule cited was read in the manual text. Nothing comes from memory of another game. The official Q&A and the Inspection Quick Reference are not in the workspace.

Summary: nothing is proven illegal as described. The two colour sensors and the count are a real improvement: the intake stops at four, and the hinged door and split parts are legal as designed. But the count, as written, does not meet G407. It counts a ball leaving the column as gone when it lands on the flywheel, yet the robot still controls that ball until it leaves. Every fire therefore makes a momentary five by design, and repeated instances are "likely to be perceived as STRATEGIC" (match-51, p.106). A count error of one also goes uncorrected for the rest of the match. The sensor power source is not stated, so R602 and R613 are can't tell. The main risk is high as written and medium once the out-count moves to launch.

## Status since the previous recheck

| Item | Status now |
|---|---|
| G407 fifth ball / storage | **Changed, still risk**: a sensor count holds the intake at four. As written it misses the flywheel ball (see G407 row). Risk high as written, medium after the fix. |
| R105.C detaching components | **Closed as designed**: the side door is hinged and the pin is captive. Printed split parts use joints that stay fastened. |
| R105.B door envelope | **Conditional**: needs a physical stop at the open angle. |
| R203, G304.A, G304.D, G402 (PARK route), Table 12-8 | **Still open**: Q&A or measurement items. G402 is new (PARK route on own side). |
| R602 / R613 colour sensors | **New, can't tell**: power source not stated. |
| S2 jam-sweep arm (R105.B envelope) | **Closed** (previous round): S2 removed. |
| R502 servo (S1 only) | **Still pass**: 2.47 W, 2.1 A, rated 4.8-7.4 V includes the hub's 5 V. |
| R601 fuse | **Closed**: stock fuse kept. |
| R609 wire gauges | **Closed as stated**: 18 AWG main and battery, 22 AWG servo and PWM, no parallel wires. |
| R403 sign panel | **Closed**: 3.0 in tall panel. |
| G403 servo zeroing at INIT | **Closed as designed**: INIT holds positions, sends no servo command. Test it. |
| G404 drive power after TELEOP | **Closed**: software cuts drive power. |
| R501 REV-41-1600 motor | **Still pass** on inventory evidence; confirm at inspection. |

## Findings

| Rule | Page | Requirement (own words) | Concept does | Verdict |
|---|---|---|---|---|
| R102 [robot-13-17] | 119 | Starting configuration fits an 18 in cube, all parts stationary; pre-loads may stick out. | Declared 17.6 x 16.9 x 17.3 in; layout 17.32 in long (Round 3). | **pass** |
| R105.A / G416 [robot-20-22; match-66] | 120 | After start, stay within 18 x 24 x 29 in at all times, 29 in vertical. | Every layout pose fits, including the open door (Y about 7.8). | **pass** |
| R105.B [robot-23, 25, 26] | 120-121 | Expansion physically limited inside the sizing volume, not by software; maximum extension shown at inspection. | The door "swings out about 90 degrees" and "stays on the robot"; no stop is named. Open reach Y 7.8 is stated inside the 8.8 in half-width. | **can't tell** until a physical stop at the open angle is shown; then **pass** |
| R105.C [R105 p.120; G416 p.109] | 120, 109 | ROBOTS may not be designed to deliberately detach components. | Door hinged on two knuckles with a captive 5 mm pin, swings out and stays attached. Triage says open the door; nothing is removed. | **pass** as designed. Condition: no in-match removal of the pin or any fastener |
| R105.C, printed split parts | 120 | Same rule, for the printed parts split with pin and lap joints (chute, post, tray, front wall, rails). | Joints are fastened for the match. The post has a pin joint. | **pass** as designed; confirm the pins are captive |
| R203 [robot-41] | 123 | Scoring elements can be removed from the robot, and the robot from field elements, while powered off. | Door gives power-off access to the lift and column. Back-out from a FLOWER not stated. | **can't tell**: need power-off back-out from a FLOWER (Q&A) |
| R503 [robot-93, 94] | 131 | At most 8 motors and 8 servos across all configurations. | 4 motors, 1 servo. Sensors and the hinge are not actuators. | **pass** |
| R501, Table 12-1 [robot-76, 77, 83] | 129 | Only listed motors. Any compatible gearbox allowed with a listed motor. | REV-41-1600 (HD Hex, per `motor_specs.csv`) with REV-41-1603 cartridges; intake REV-41-1300, listed. | **pass** on inventory evidence; confirm at inspection |
| R501, Table 12-8 [robot-140] | 135 | Core Hex listed as REV-41-1300 (Table 12-1) and REV-14-1300 (Table 12-8). | Concept uses REV-41-1300. | **risk (low)**: confirm in Q&A |
| R502, Table 12-2 [robot-86, 87, 91] | 130 | Servo: output at most 8 W at 6 V (power = 0.25 x stall torque x no-load speed, rad/s); stall at most 4 A at 6 V; compatible with its regulator. | S1 REV-41-3334: 2.47 W; stall 2.1 A; rated 4.8-7.4 V includes 5 V (`motor_specs.csv`). | **pass** |
| R505, Table 12-3 [robot-98, 99] | 131 | Control Hub: 2 motors per motor port, 2 servos per servo port. | Drive pair on one port pair; launcher and intake on their own ports; S1 on a servo port. | **pass** |
| R602 [robot-118] | 132 | Any device receiving signals from a REV Control or Expansion Hub must be powered by the main ROBOT battery. | Colour sensors (2, REV-31-1557) get signals over I2C from the Control Hub. Power source not stated. | **can't tell**: pass only if powered from the hub's own supply (R613 D), not from a separate battery or regulator |
| R613 A, B, D [R613 p.136] | 136 | A sensor is powered solely by the regulating device it connects to; no cross-wiring of power between ports; the +5 V aux port may power devices not connected to other regulators except via USB. | Same as R602: power route not stated. | **can't tell**: state the power route for both sensors |
| R610 / R609, I2C wiring [robot-142, 143; Table 12-8 signal level] | 135 | 5 V aux bus colour-coded along its full length; I2C signal wires are signal-level circuits (28 AWG in Table 12-8). | Sensor 5 V wire, if from the aux bus, must be colour-coded. Signal wires not sized. | **can't tell** (minor): colour and gauge of sensor wires |
| R601 [robot-105, 106, 111] | 132 | One approved 12 V NiMH battery (REV-31-1302 listed). Stock fuse may be replaced by a 20 A in-line fuse; stock kept. | REV-31-1302 into hub XT30; stock fuse kept. | **pass** |
| R603, Table 12-5 [robot-119, 122] | 132-133 | Exactly one approved main switch (REV-31-1387 listed). | One REV-31-1387. | **pass** |
| R603 B [robot-126] | 133 | Switch accessible, away from high-speed moving parts and pinch points; may sit behind a removable panel. | Rear panel at Z 11.5 in, away from wheels, intake, lift and flywheel. | **pass** |
| R605 [robot-129-133] | 133 | Frame not a current path; wiring isolated from frame; no grounding unless by an approved strap. | Isolation stated; no strap. | **pass** as stated |
| R606 [robot-134] | 134 | Power devices, wiring, fuses and hub lights visible for inspection. | Stated for hub, battery and switch. | **pass** as stated |
| R608 [robot-136] | 134 | Control Hub powered only through its XT30 from the main battery. | Battery into hub XT30 per maker instructions. | **pass** |
| R609, Table 12-8 [robot-137, 138] | 135 | 18 AWG main and battery; 22 AWG servo and PWM; no parallel wires. Wires attached to a legal COTS device are exempt. | 18 AWG main and battery; 22 AWG servo and PWM; no parallel wires; team-made leads labelled. | **pass** as stated |
| R610 [robot-142, 143] | 135 | 12 V and 5 V aux buses colour-coded along their full length. | Stated. | **pass** as stated |
| R401 [robot-53-59] | 126 | At least 2 signs on faces at least 90 degrees apart; top allowed; at least 6.5 in wide and 2.5 in tall; robust; frame-supported; readable from 12 ft. | Top face (on a post, split with a pin joint) and left face (+Y), 6.5 x 3.0 in. | **pass** on placement; **risk (low)**: top sign readability from 12 ft |
| R402 [robot-60-63] | 127 | Solid opaque alliance rectangle at least 6.5 x 2.5 in. Other markings prohibited except listed. | 6.5 x 3.0 in. | **pass** |
| R403 [robot-64-68] | 127 | White numerals about 2.25 in tall, about 0.25 in background around them, not stacked, unpowered. | 2.25 in numerals on a 3.0 in panel. | **pass** |
| R301-R303 [robot-43-47, 49] | 124 | No COTS major mechanism built for a game task. COTS parts may be modified. COTS parts limited to 1 DoF, listed exceptions. | Custom printed mechanisms; omni wheels listed; cartridges and servo 1 DoF. Lift uses COTS chain and sprockets. | **pass** |
| R305 [robot-52] | 125 | Scoring elements or replicas not used in construction. | Test balls for bench work only. | **pass** |
| R504 [robot-95] | 131 | Actuators not modified, except listed items. | Servo horn and crank only. | **pass** |
| R701 [robot-150, 151] | 136 | One controller (Control Hub), plus at most one extra Expansion Hub. | One Control Hub. | **pass** |
| R204 / R506 / R801 [robot-42, 104, 165, 167] | 123, 131, 141 | No downforce by grabbing or suction; no pneumatics; no relays, electromagnets or solenoids. Flywheels handling elements exempt. | None. Launcher is a flywheel. Gate is a servo blade. | **pass** |
| R202 [robot-32] | 123 | Parts must not be unsafe or cause an unsafe condition. | Chain guard over the return run and sprockets (stated); flywheel under a hood. A hinged door is a pinch point. | **risk (low)**: confirm the chain guard and hood cover all edges, and the door's pinch gap |
| G304 [match-34, 35, 37, 39, 40] | 102 | Setup only: own alliance side, touching the perimeter wall, not in the FLOWER scoring volume or LOADING ZONE, exactly 4 pre-loads, motionless after INIT. | Wall touch and 4 pre-loads in the column stated. Lift and ramp empty at setup, checked by the sensors at INIT. Start location and FLOWER clearance not stated. | **can't tell** (minor): start location and FLOWER clearance; lift empty at setup is now checked |
| G401 / G402 [no fact ID; manual text] | 104 | No driver input during AUTO. No navigating into the opposing side in AUTO. | Pre-programmed AUTO on own side. The new PARK route (own LOADING ZONE) is not measured against the own side. | **pass** for LEAVE; **can't tell** for the PARK route until the own side is confirmed |
| G403 [match-45, 46] | 105 | No powered movement of robot or mechanisms in the AUTO-to-TELEOP transition. | INIT reads and holds servo positions and sends none; blade set closed by hand at setup. | **pass** as designed; test on the bench |
| G404 [match-47] | 105 | No powered movement after TELEOP ends until the referee signals. | Software cuts drive power and inhibits launcher, intake and feed at T-minus. | **pass** |
| G405 [match-48] | 105 | No deliberate ejection from the field. Scoring attempts that leave the field are not deliberate. | Launches only at the up CELL; misses are scoring attempts. | **pass** |
| G406 / R201 [match-50, robot-30] | 105-106, 122 | Routine gouging or marking of scoring elements is a violation. | Balls pushed by flights and wheel, repeatedly. Ball properties unknown. | **risk (low)** |
| G407 / match-98 [match-51, 52, 53] | 106, 167 | At most 4 controlled at once. A momentary 5 quickly reversed is likely not strategic (C). Repeated instances of 5 or more are likely to be perceived as strategic, even with a sorter. "Controlled" includes supported by or stuck in the robot. A ball that has been launched and is no longer in contact is not controlled (F). | Count = 4 + in − out. In: nose sensor at the grip contact. Out: pocket sensor sees a ball drop onto the flywheel. Intake runs only while the count is 3 or less. **Defect:** the flywheel ball is still held until it leaves, but the count drops when it lands there. After each fire the count reads 3 with 4 held (3 in column, 1 on the wheel). The intake restarts, and a lift ball brings the count to 4 with 5 held. Each fire makes a momentary 5 by design. The count is not reset in TELEOP, so a miss or double count stays for the rest of the match. | **risk, high as written**: repeated momentary 5 per fire is likely strategic. VERBAL WARNING, then MAJOR FOUL and YELLOW CARD if strategic. Fix: count the wheel ball as held until it exits (a sensor after the wheel, at the hood), so the count reads 4 while the wheel holds one. After that fix, **risk, medium**: any count error is a physical breach |
| G408 [match-54] | 106 | No control of opponent NECTAR. | Intake is POLLEN-only at the bottom. | **pass** |
| G409 [match-55, 56] | 107 | No catching or deflecting of elements released by a tipped hive, except incidental landings on a flat surface. | Open column feed port at the top; lift top open into the ramp. Route avoids driving under the hive. | **pass**: keep the open top away from a tipping hive |
| G415 [match-64, 65] | 109 | No grabbing, attaching, entangling or suspending from arena elements, except scoring elements. A concave shape partly wrapping a FLOWER for alignment is allowed. | Grip wheel and lift take POLLEN from the FLOWER; no funnel now. | **pass** as designed; contact with a FLOWER is allowed (match-72) |
| G417 [match-67, 68, 69] | 109-110 | Hive moves only by launching into an upward CELL. Ramming and contact through a controlled element is strategic. Accidental bumps and missed shots are not. | Launch from about 3 ft at 68 degrees; no ramming; re-park avoids the hive. | **pass** |
| G418 [match-71, 72, 73] | 110 | POLLEN only, only from the FLOWER bottom. Contact allowed. Pulling through the side or shaking is strategic. | Bottom retrieval opening; grip wheel and lift pull the ball up. No shake commanded. | **pass** |

## Verdict

**Verdict:** fixable. Nothing is proven illegal as described. The count does not yet meet G407 as written, because it drops the flywheel ball too early. The fix is a sensor after the wheel, at the hood, so a ball counts until it leaves. Sensor power (R602, R613) and the door stop (R105.B) need a line each in the concept. Rule compliance of the count itself is a physical judgement; the rules inspector and Q&A decide "controlled".

**Most likely inspection failure or penalty:** Repeated momentary control of five POLLEN, once per fire, from the count dropping the flywheel ball early (G407, match-51; p.106). VERBAL WARNING first; MAJOR FOUL and YELLOW CARD if the referee judges it strategic.

**If the count is wrong by one (as written):**
- Undercount (count shows one less than held): the intake keeps pulling, and the robot holds five while the count reads four. That is a G407 breach: VERBAL WARNING, then MAJOR FOUL and YELLOW CARD if repeated and strategic. Nothing corrects it in TELEOP.
- Overcount (count shows one more): the intake stops at three held. No breach, but fewer balls per trip. Also uncorrected for the match.

**Missing information:**
- Count the flywheel ball until it exits (sensor at the hood, or a rule that the count stays at four while the wheel holds a ball) (G407, match-51, match-98 F).
- Power route for both colour sensors, from the hub's own supply, not a separate battery (R602, R613 A/D); colour and gauge of their 5 V and I2C wires (R610, Table 12-8).
- Physical stop for the side door at its open angle, and the open-angle clearance to the half-width (R105.B).
- Confirmation that the pins and fasteners stay in place during the match (R105.C).
- Power-off back-out from a FLOWER (R203).
- Start location and FLOWER clearance at setup (G304.A, G304.D).
- Own-side route for the AUTO PARK, with the alliance side confirmed (G402, G304.A).
- Q&A on "controlled" for a ball held on a stopped lift or the wheel (G407, match-98).
- Table 12-8 Core Hex part number (REV-14-1300 vs REV-41-1300): Q&A (robot-140).
- Top-sign readability at 12 ft (R401).
