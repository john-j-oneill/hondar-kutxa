# Rules review — `flower-claim` (stage 3 kill round, recheck after v2.4)

Game biobuzz, team rookie-qwen4-haiku. Reviewed as the concept now stands: `concept.md` (v2.4, "Changes after review (v2.3 → v2.4)"), `layout.md` (v2.4), `layout.json`, `concept.json`, `flight.json`. Checked against `games/biobuzz/facts/*.jsonl`, `manual/rules.csv`, `teams/rookie-qwen4-haiku/brief.jsonl`, `parts.csv` (empty) and `inventory/motor_specs.csv`. Legality only. Numbers are the designer's, taken as stated unless marked as re-computed. "Silent" is never turned into a pass.

## Earlier problems and the v2.4 changes

| Earlier problem | Now |
|---|---|
| No ROBOT SIGNS (R401), fail | **Fixed on the layout.** Two signs on opposite faces, 6.5 × 2.5 in, outside the rails. Still open: artwork, team number (R402/403), sign bracket. |
| Gas spring part number (R801) | **Fixed.** No gas spring, no pressure parts. |
| REV-41-3334 torque and speed missing (R502) | **Fixed.** 1.324 N·m, 71.4 rpm, 2.1 A at 6 V (`motor_specs.csv`). Power by robot-86 = 0.25 × 1.324 × 7.48 rad/s = 2.5 W (limit 8 W); stall 2.1 A (limit 4 A). Pass. Supply question open (problem 4). |
| Driver offload of preload A (match-85) | **Fixed.** Removed in v2.4. One NECTAR per trip. Pass. |
| Start footprint (match-34/35/37) | **Fixed on the numbers.** Now X [−72, −58.8] (13.2 across) × Y [3.5, 20.4] (16.9 along), matching the layout's start box. Wall contact and LZ clearance check out on the numbers. Column boundary still needs a field figure (match-34). |
| Stop wall too low for a seated NECTAR | **Fixed.** Wall 2.1 in tall; PLACE height unchanged at 28.08 in. |
| Upper arm and forearm overlap at STOW | **Fixed.** Forearm outboard at y ±5.0; the "elbow joint" exemption is gone. |
| Rack balls past the rear deck edge | **Fixed.** Printed rear shelf, bolted to the deck plate, 1 in past the edge. Inside the start box. |
| Switch under the head (robot-126) | **Moved** to (3.5, −3.6, 2.5), 0.9 in below the head at STOW. Access panel and route not drawn. Still open. |
| Hard stops not placed (robot-18/23) | **Partly.** Shoulder stop drawn at STOW only. No stop at SCOOP, PLACE or the elbow (problems 1 and 2). |
| Gas-spring/servo supply, fuse | Servos cut to 2. Fuse total now 21.8 A (4 × 4.4 + 2 × 2.1) against 20 A. Supply still on 5 V. |
| Wire schedule, electrical layout, Core HEX part number, prices | **Still open.** |
| Registration by head against FLOWER backstop | **New**, see problem 3. |

## New problems

1. **No physical limit at SCOOP or PLACE (robot-23, robot-20/21/22).** `concept.md` says the SCOOP hold is the motor's and no stop is designed there. PLACE has no stop "by design", because the arm passes through vertical on the way from DROP. Expansion at those poses is bounded by software targets and motor torque. The rule says a robot that can mechanically exceed the limit is in violation even if software limits it. **Fail as drawn.** Fixable: a physical limit at SCOOP and PLACE that does not block the sweep, or a geometry that cannot exceed 24 in or 29 in.
2. **Elbow hold at STOW (robot-18).** The STOW elbow hold (3.93 N·m) is the motor's; no elbow stop is drawn. robot-18 allows an OpMode that holds motors for several minutes, but the concept does not describe one. **Can't tell.**
3. **Registration against the backstop (match-64/65/72/73).** The head is driven into the FLOWER backstop before release. Contact during an allowed scoring attempt is not a violation (match-72). A concave shape may align (match-65); this head is flat, so match-65 does not cover it. Holding the robot on the flower would be attaching (match-64). Pushing NECTAR or ramming to dislodge is likely strategic (match-73). Timing: the rules bar NECTAR entry before the last 60 s (match-57); the rules do not say whether parked contact before then is an attempt. **Risk**, and the concept itself says it is a rules question for the coach.
4. **Servo supply (robot-91/92).** Legal on the 6 V spec; the hub gives 5 V, and robot-91 warns that some servos fail on 5 V. Function **risk**.
5. **Fuse (robot-105/128).** 21.8 A at full stall against a stock 20 A fuse. Not a rule breach, but a blown fuse stops the robot in a match. **Risk.**
6. **Dropped preload D (match-98).** D falls 4.45 in. A bounce toward the robot re-opens control. The route past D has 0.8 in clearance at the corner, with yaw not sampled. **Risk**, unchanged.
7. **Switch access (robot-126).** Located, not accessible in the drawing. **Can't tell.**
8. **Unpowered removal (robot-41).** The arm is held by 72:1 gearboxes; whether it backs out by hand is not shown. **Can't tell.**

Not rule items, left out: the acetal gear strength (vendor publishes none) is a function risk the concept already flags; the flight `nearest_x` is an assumption, which the concept already calls one.

## Findings

| Rule (id, page) | Requirement (my words) | Concept does | Verdict |
|---|---|---|---|
| robot-13/14/15, R102, p.119 | Self-contained in 18 in cube at start; preloads may stick out (robot-17) | STOW 16.88 × 13.20 × 16.26 in; rack balls inside the start box | **pass** |
| robot-18, R103, p.119 | Self-supported at start by unpowered means, or an OpMode holding for minutes | Shoulder stop drawn; elbow hold is the motor's; no OpMode described | **can't tell** (problem 2) |
| robot-20/21/22, R105 (G416), p.120 | After start: 18 × 24 in horizontal, 29 in vertical, at all times | Max 13.2 × 23.9 × 28.1 in at six poses; SCOOP and PLACE not physically bounded; path between poses not swept | **fail** at SCOOP and PLACE as drawn (problem 1); path **can't tell** |
| robot-23, R105, p.120 | Expansion limits enforced physically, not by software | Stop at STOW only | **fail** (problem 1) |
| robot-24, R105, p.120 | No deliberate detachment | None described | **pass** |
| robot-25, R105, p.121 | Sizing in stable configurations, all wheels on tiles | CoM inside axles at every pose; margins 1.84 in (SCOOP) to 2.91 in (PLACE); masses assumed | **risk** |
| robot-30, R201, p.122 | No gouging or marking of elements | Gravity handling only | **pass** |
| robot-31–40, R201/R202, pp.122–123 | No hazards, unsafe condition, distraction or sensing interference | Nothing triggers them | **pass** |
| robot-41, R203, p.123 | Elements and robot removable while powered off | Blade and panels by hand; arm back-drive not shown | **can't tell** (problem 8) |
| robot-42, R204, p.123 | No downforce by gripping or suction | None | **pass** |
| robot-43/44/45, R301, p.124 | No COTS major mechanisms for a game task | Arm, lane and head are printed and custom | **pass** |
| robot-46, R302, p.124 | COTS parts may be cut and painted | 400 mm hex shaft trimmed | **pass** |
| robot-47–50, R303, pp.124–125 | COTS parts ≤ 1 DoF | Motors, gears, shafts, wheels, extrusions | **pass** |
| robot-52, R305, p.125 | No scoring elements or replicas as construction | Rings are test rig only | **pass** |
| robot-53, R401, p.126 | ≥ 2 signs on opposite or adjacent faces ≥ 90° apart, ≥ 6.5 × 2.5 in, frame-supported | Two signs on opposite faces, rail-mounted; no bracket drawn | **pass** on layout |
| robot-60–63, R402, p.127 | Solid opaque red or blue rectangle, alliance colour | No artwork | **can't tell** |
| robot-64–68, R403, p.127 | Team number in solid opaque white numerals | Team number not in brief; no artwork | **can't tell** |
| robot-77, R501 Table 12-1, p.129 | REV-41-1300 is a legal motor | Four REV-41-1300 | **pass** |
| robot-140, R609 Table 12-8, p.135 | Table 12-8 prints REV-14-1300 | Not resolved | **can't tell** |
| robot-86/87, R502 Table 12-2, p.130 | Servo ≤ 8 W and ≤ 4 A stall at 6 V; power = 0.25 × stall torque (N·m) × no-load speed (rad/s) | REV-41-3334: 2.5 W, 2.1 A | **pass** |
| robot-91/92, R502, p.130 | Hub servo ports give 5 V; 6 V only from approved servo devices | Runs on hub 5 V; 6 V source not chosen | **pass** on legality; function **risk** (problem 4) |
| robot-93/94, R503, p.131 | ≤ 8 motors and ≤ 8 servos | 4 motors, 2 servos | **pass** (also within brief-05/06) |
| robot-95, R504, p.131 | Actuators unmodified except mounting and output interface | Gears on output shafts; servo travel by maker setting | **pass** |
| robot-96/98/99, R505 Table 12-3, p.131 | Approved regulator; 2 servos per hub port | One Control Hub; 4 motors, 2 servos | **pass** |
| robot-104, R506, p.131 | No relays or solenoids | None | **pass** |
| robot-105/106/107, R601, p.132 | One approved 12 V battery; stock 20 A fuse | One REV-31-1302; 21.8 A stall vs 20 A fuse | **pass** on legality; **risk** on margin (problem 5) |
| robot-111, R601 Table 12-4, p.132 | Battery REV-31-1302 is legal | Named | **pass** |
| robot-119/127, R603, p.132–133 | One main switch; secondaries downstream only | One switch | **pass** |
| robot-122, R603 Table 12-5, p.133 | REV-31-1387 is an approved switch | Named | **pass** |
| robot-126, R603, p.133 | Switch accessible to the team, away from moving parts and pinch points | At (3.5, −3.6, 2.5); access not drawn | **can't tell** (problem 7) |
| robot-128, R604, p.133 | Fuse kept stock | Stock 20 A fuse | **pass** |
| robot-129, R605, p.133 | Frame not a current path; wiring isolated | No electrical layout | **can't tell** |
| robot-134, R606, p.134 | Power devices, wiring and fuses visible for inspection | Not addressed | **can't tell** |
| robot-137/138/139, R609 Table 12-8, p.135 | Minimum wire gauges by circuit | No wire schedule | **can't tell** |
| robot-141, R609, p.135 | Parallel small wires do not make a larger one | Not used | **pass** |
| robot-142/143, R610, p.135 | Power bus wire colours | No wiring plan | **can't tell** |
| robot-145/146, R612, pp.135–136 | No custom circuits or converters on power or signal paths | Battery, switch, hub, servos and motors as supplied | **pass** |
| robot-150, R701, p.136 | One robot controller | One Control Hub | **pass** |
| robot-165/166, R801, p.141 | No pressure parts; sealed COTS gas springs only | None | **pass** |
| robot-167, R801, p.141 | Flywheels and rollers are not airflow devices | None | **pass** |
| match-33, G303, p.101 | Robot is the only team item left in the field | Test rings are a rig; nothing says they stay out | **can't tell** (process) |
| match-34, G304, p.102 | Start fully on own side (columns A–C red, D–F blue) | Column A given as X < −48; no field figure in the game facts | **can't tell** |
| match-35, G304, p.102 | Touching the perimeter wall, no overhang | Touches wall at X −72; footprint inside the start box | **pass** on numbers |
| match-36, G304, p.102 | Not in a FLOWER scoring volume at setup | 34.1 in from start to left bore; volume about 2.4 in around the bore (field-66) | **pass** on numbers |
| match-37, G304, p.102 | Not in the LOADING ZONE at setup | Footprint ends at Y 20.4; LZ starts at Y 24.5 | **pass** on numbers |
| match-38, G304, p.102 | No attachment to field elements | None at setup | **pass** |
| match-39 + score-11, G304, pp.81–82, 102 | Exactly 4 preloads contacted, all on robot or own tiles | A, B, C in rack; D in closed lane | **pass** |
| match-40, G304, p.102 | Motionless after initialisation | No start motion planned; init routine not described | **pass** |
| match-42, G401, p.104 | No drive-team interaction with robot in AUTO | Offload removed | **pass** |
| match-51, G407, p.106 | No more than 4 controlled at once | 3 after staging drop; 4 at capture peak | **pass** |
| match-54, G408, p.106 | No control of opponent NECTAR | Scoop takes whatever is on the LZ tile; no colour check | **risk** (unchanged) |
| match-55, G409, p.107 | No catching or deflecting an element released by a tipped hive | Lane has no top cover in the layout | **risk** (unchanged) |
| match-57/58, G410, p.107 | No NECTAR in a flower before the last 60 s; MAJOR FOUL per NECTAR | Judged by the driver against the visual timer | **risk** (unchanged) |
| match-59, G411, p.108 | No denial of more than 8 elements | Single flower claim | **pass** |
| match-64/65, G415, p.109 | No attaching or hanging on arena elements; concave alignment shape allowed | Flat head registered on backstop (problem 3) | **risk** |
| match-66, G416, p.109 | Expansion limits, strategic excess is MAJOR FOUL | No physical limit at SCOOP or PLACE (problem 1) | **fail** (see robot-23) |
| match-70, G418.A, p.110 | Enter only through the top | Gravity drop from the lane into the bore | **pass** |
| match-71, G418.B, p.110 | Remove only POLLEN, from the bottom | Nothing removed | **pass** |
| match-72, G418, p.110 | Contact with a flower during an allowed attempt is not a violation | Head contact at PLACE and registration | **pass** |
| match-73, G418.C, p.110 | No forcing, shaking, ramming to dislodge or holding NECTAR to the pipes | Registration press is not forcing if NECTAR is not pushed | **risk** (problem 3) |
| match-85, G425, p.114 | Drive team may not contact a robot or an element touching it, except for safety | No drive-team contact after start in the plan | **pass** (was fail) |
| match-87/88, G426, p.114 | Entry limits and timing for NECTAR | One NECTAR per trip; timing as match-57 | **pass** by plan |
| match-90, G427, p.115 | Human NECTAR touches LZ tile before any robot | Human places N1 first | **pass** |
| match-98, glossary, p.167 | Control means supported, stuck or intentionally pushed | D on tiles is not controlled; bounce or route could re-open control | **risk** (problem 6) |
| score-36 vs G410, pp.86, 107 | Manual conflicts on when flower scoring may start | Strict reading adopted | **pass** |
| score-39, p.86 | Ownership by top-most qualifying NECTAR | Release order by position | **pass** |
| brief-04 (team) | Motors, servos and filament together ≤ $450 | No prices | **can't tell** |
| robot-19, R104, p.119 | Weight | No weight limit | **pass** |

## Verdict

- **Verdict:** fixable. One rule fails as drawn: no physical limit at SCOOP or PLACE (robot-23, match-66). The fix is a physical limit that does not block the PLACE sweep, or a geometry that cannot exceed 24 in or 29 in. Earlier failures are fixed: signs, gas spring, servo data, driver offload.
- **Most likely inspection failure or penalty:** robot-23 (R105): the arm can exceed the 24 in and 29 in volume at SCOOP and PLACE with only software and motor torque holding it, and the inspector will check physical limits; match-66 then makes a strategic excess a MAJOR FOUL.
- **Missing information:**
  - A physical limit at SCOOP and PLACE, or proof that the motors cannot exceed the limits (robot-23/20/21/22).
  - An OpMode that holds motors at start, or an elbow stop at STOW (robot-18).
  - A ruling on registration: whether pressing the head into the backstop is alignment or forcing, and whether it can happen before the last 60 s (match-64/65/73, match-57).
  - A field figure for the column boundary (match-34).
  - The switch access panel and route (robot-126).
  - Whether the arm back-drives with power off (robot-41).
  - 5 V servo function, a 6 V source or acceptance of 5 V (robot-91/92); a fuse budget at 21.8 A (robot-105).
  - Wire schedule, electrical layout, sign artwork and team number, Core HEX part number (robot-140), prices against brief-04.
