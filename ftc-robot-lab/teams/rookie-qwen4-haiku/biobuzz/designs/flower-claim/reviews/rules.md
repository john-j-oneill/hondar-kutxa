# Rules review — `flower-claim` (stage 3 kill round, recheck after v2.3 layout round)

Game biobuzz, team rookie-qwen4-haiku. Reviewed as the concept now stands: `concept.md` (v2.3), `layout.md`, `layout.json`, `concept.json`, `flight.json`. Checked against `games/biobuzz/facts/*.jsonl`, `manual/rules.csv`, `teams/rookie-qwen4-haiku/brief.jsonl`, `parts.csv` (empty) and `inventory/motor_specs.csv`. Legality only. Numbers are the designer's, taken as stated unless marked as re-computed. "Silent" is never turned into a pass.

## Earlier problems: where they stand

| Earlier problem | Now |
|---|---|
| No ROBOT SIGNS (R401), fail | **Fixed on the layout.** Two signs on opposite faces (y ±6.03 in), 6.5 × 2.5 in, outside the rails. Still open: sign artwork, team number (R402/R403), and the sign bracket, which is not drawn. |
| Gas spring part number (R801), can't tell | **Fixed.** The gas spring is removed. No pressure or stored-gas part is on the robot. |
| REV-41-3334 torque and speed missing (R502), can't tell | **Fixed.** `motor_specs.csv` gives 1.324 N·m, 71.4 rpm, 2.1 A at 6 V. Power by robot-86 = 0.25 × 1.324 × 7.48 rad/s = 2.5 W (limit 8 W); stall 2.1 A (limit 4 A). Pass. The supply-voltage question is still open (new problem 4). |
| Core HEX part number, REV-41-1300 vs REV-14-1300 (robot-77/140) | **Still open.** The concept flags it; not resolved. |
| Wire schedule (R609) | **Still open.** No wire plan in the concept or layout. |
| Main switch location (robot-126) | **Partly.** Placed at (3.5, 0, 3.12) in `layout.json`. Access and pinch clearance are not shown (new problem 7). |
| Electrical layout and visibility (R605, R606) | **Still open.** |
| Start column and distance to flower and LOADING ZONE (match-34/36/37) | **Partly.** Drive leg from start to the left bore is 34.1 in (concept), which settles match-36 on the concept's numbers. Column is not stated, and the start footprint does not match the layout (new problem 2). |
| Stability at full PLACE reach (robot-25) | **Partly.** Centre of mass sits between the axles at every pose (rear margin 1.84 in at SCOOP, front 2.91 in at PLACE), but the masses are assumed (ball masses unknown). |
| Prices against brief-04 | **Still open.** Every part is "needs price". |
| Head top 28.40 in vs 28.5 in design line | **Changed.** PLACE height is now 28.08 in against the 29 in limit (0.92 in margin). Pass. |
| Start size 16.70 × 13.2 × 16.94 in | **Changed.** STOW is 16.88 × 13.20 × 16.26 in, inside the 18 in cube. Pass. |

## New problems from the changes

1. **Staging offload of preload A (match-85).** The driver hand-places A from the rack onto a tile during staging. A touches the robot when the driver handles it, and the rule has no time window. As written this is a **fail**. The concept's fallback (skip the offload and the second capture) avoids it, at 2 points instead of 4.
2. **Start footprint (match-34/35/37).** `concept.md` gives the start footprint as X [−72, −60], which is 12 in long. The start box is 16.88 in long. My re-computation from `layout.json` (unrotated parts) gives an x extent of −9.11 to +7.77 in about the origin, with the rear wheels at −8.77. The wall contact, own-side and LZ clearances all rest on the footprint, so they cannot be checked.
3. **Fuse budget (robot-105, robot-128).** The concept's worst stall is four Core HEX at 4.4 A = 17.6 A. It leaves out the three servos at 2.1 A each at 6 V (6.3 A). All seven at stall: 23.9 A against the 20 A fuse. This is not a rule breach, since the fuse must stay stock, but a blown fuse stops the robot in a match.
4. **Servo supply (robot-86/87, robot-91/92).** Legal spec is at 6 V. The hub gives 5 V (robot-91), and the REV-41-3334 is rated 4.8 to 7.4 V. Legality holds on the 6 V spec. robot-91 warns that some 6 to 8.4 V servos may not work on 5 V, so function is unverified. **Risk.**
5. **Hard stops not placed (robot-18, robot-23).** Holding at STOW now depends on printed hard stops (`concept.md`, `concept.json`), but none is in `layout.json`. Moments at the start pose, from `layout.md`: shoulder −1.19 N·m, elbow 3.93 N·m.
6. **Sizing between poses (robot-20/21/22).** Six poses are checked. The path between them is not swept (`layout.md` says so). The limits apply at all times.
7. **Switch access (robot-126).** At STOW the switch top is about 0.33 in under the trap panels and front head plates, with no access panel or route shown. The head and wrist move over it.
8. **Unpowered removal (robot-41).** The concept says the arm comes free by hand with power off. The shoulder and elbow run through 72:1 Core HEX gearboxes and printed stages. Whether they back-drive is not in the files.
9. **Dropped preload D (match-98).** D now falls 4.45 in (v2.2: 1.80 in). A bounce toward the robot re-opens control. The concept flags this itself.

## Findings

| Rule (id, page) | Requirement (my words) | Concept does | Verdict |
|---|---|---|---|
| robot-13/14/15, R102, p.119 | Self-contained in 18 in cube at start; preloads may stick out (robot-17) | STOW 16.88 × 13.20 × 16.26 in; held by stops (see robot-18) | **pass** (was pass) |
| robot-18, R103, p.119 | Self-supported at start by unpowered means or an OpMode holding for minutes | Gas spring gone; relies on hard stops that are not placed in the layout | **can't tell** (was pass). Needed: stop positions, and that the stops hold the arm at STOW with power off |
| robot-20/21/22, R105 (G416), p.120 | After start: 18 × 24 in horizontal, 29 in vertical, at all times | Max 13.2 × 23.9 × 28.1 in; SCOOP 23.89 vs 24; PLACE 28.08 vs 29 | **pass** at the six poses (was pass). Path between poses: **can't tell** |
| robot-23, R105, p.120 | Expansion limits enforced physically, not by software | Stops listed in `concept.json`, none in `layout.json` | **can't tell** (was pass) |
| robot-24, R105, p.120 | No deliberate detachment | None described | **pass** |
| robot-25, R105, p.121 | Sizing in stable configurations, all wheels on tiles | CoM inside axles at every pose; margins 1.84 (SCOOP) to 2.91 in (PLACE), masses assumed | **risk** (was can't tell) |
| robot-30, R201, p.122 | No gouging or marking of elements | Gravity handling only | **pass** |
| robot-31–40, R201/R202, pp.122–123 | No mess, hazards, distraction or sensing interference | Nothing in the BOM triggers them | **pass** |
| robot-41, R203, p.123 | Elements and robot removable while powered off | Claimed by hand; back-drive of 72:1 gearboxes not shown | **can't tell** (was pass) |
| robot-42, R204, p.123 | No grip or suction downforce | None | **pass** |
| robot-43/44/45, R301, p.124 | No COTS major mechanisms for a game task | Arm, lane and head are printed and custom | **pass** |
| robot-46, R302, p.124 | COTS parts may be cut and painted | 400 mm hex shaft trimmed | **pass** |
| robot-47–50, R303, pp.124–125 | COTS parts ≤ 1 DoF | Motors, gears, shafts, wheels, extrusions | **pass** |
| robot-52, R305, p.125 | No scoring elements or replicas as construction | Rings are test rig only | **pass** |
| robot-53, R401, p.126 | ≥ 2 signs on opposite or adjacent faces ≥ 90° apart, ≥ 6.5 × 2.5 in, frame-supported | Two signs on opposite faces, rail-mounted in the layout; no bracket drawn | **pass** on layout (was fail) |
| robot-60–63, R402, p.127 | Solid opaque red or blue rectangle, alliance colour, no other markings | No artwork | **can't tell** (unchanged) |
| robot-64–68, R403, p.127 | Team number in solid opaque white numerals | Team number not in brief; no artwork | **can't tell** (unchanged) |
| robot-77, R501 Table 12-1, p.129 | REV-41-1300 is a legal motor | Four REV-41-1300 | **pass** |
| robot-140, R609 Table 12-8, p.135 | Table 12-8 prints REV-14-1300 | Not resolved | **can't tell** (unchanged) |
| robot-86/87, R502 Table 12-2, p.130 | Servo ≤ 8 W and ≤ 4 A stall at 6 V; power = 0.25 × stall torque (N·m) × no-load speed (rad/s) | REV-41-3334: 2.5 W, 2.1 A (from `motor_specs.csv`) | **pass** (was can't tell) |
| robot-91/92, R502, p.130 | Hub servo ports give 5 V; 6 V only from approved servo devices | Runs on hub 5 V; 6 V source not chosen | **pass** on legality; function on 5 V **risk** (new problem 4) |
| robot-93/94, R503, p.131 | ≤ 8 motors and ≤ 8 servos | 4 motors, 3 servos | **pass** (also within brief-05/06) |
| robot-95, R504, p.131 | Actuators unmodified except mounting and output interface | Gears on output shafts | **pass** |
| robot-96/98/99, R505 Table 12-3, p.131 | Approved regulator; 2 servos per hub port | One Control Hub, 4 motors, 3 servos | **pass** |
| robot-104, R506, p.131 | No relays or solenoids | None | **pass** |
| robot-105/106/107, R601, p.132 | One approved 12 V battery; stock 20 A fuse | One REV-31-1302; fuse total 23.9 A (new problem 3) | **pass** on legality; **risk** on fuse margin |
| robot-111, R601 Table 12-4, p.132 | Battery REV-31-1302 is legal | Named | **pass** |
| robot-119/127, R603, p.132–133 | One main switch; secondaries downstream only | One switch | **pass** |
| robot-122, R603 Table 12-5, p.133 | REV-31-1387 is an approved switch | Named | **pass** |
| robot-126, R603, p.133 | Switch accessible to the team, away from moving parts and pinch points | At (3.5, 0, 3.12), under the head at STOW; no access shown | **can't tell** (was can't tell; now located) |
| robot-128, R604, p.133 | Fuse kept stock | Stock 20 A fuse | **pass** |
| robot-129, R605, p.133 | Frame not a current path; wiring isolated | No electrical layout | **can't tell** (unchanged) |
| robot-134, R606, p.134 | Power devices, wiring and fuses visible for inspection | Not addressed | **can't tell** (unchanged) |
| robot-137/138/139, R609 Table 12-8, p.135 | Minimum wire gauges by circuit | No wire schedule | **can't tell** (unchanged) |
| robot-141, R609, p.135 | Parallel small wires do not make a larger one | Not used | **pass** |
| robot-142/143, R610, p.135 | Power bus wire colours | No wiring plan | **can't tell** (unchanged) |
| robot-145/146, R612, pp.135–136 | No custom circuits or converters on power or signal paths | Battery, switch, hub, servos and motors as supplied | **pass** |
| robot-150, R701, p.136 | One robot controller | One Control Hub | **pass** |
| robot-165/166, R801, p.141 | No pressure parts; sealed COTS gas springs only | No gas spring, no pressure parts | **pass** (was can't tell) |
| robot-167, R801, p.141 | Flywheels and rollers are not airflow devices | None | **pass** |
| match-33, G303, p.101 | Robot is the only team item left in the field | Test rings are a rig; nothing says they stay out | **can't tell** (unchanged; process item) |
| match-34, G304, p.102 | Start fully on own side (columns A–C red, D–F blue) | Column not stated; footprint inconsistent | **can't tell** (new problem 2) |
| match-35, G304, p.102 | Touching the perimeter wall, no overhang | Footprint X [−72, −60] is 12 in; start length 16.88 in | **can't tell** (new problem 2) |
| match-36, G304, p.102 | Not in a FLOWER scoring volume at setup | 34.1 in from start to left bore; volume is about 2.4 in around the bore (field-66) | **pass** on the concept's numbers (was can't tell) |
| match-37, G304, p.102 | Not in the LOADING ZONE at setup | 8.0 in clear of LZ tape, from the footprint | **can't tell** (new problem 2; LZ is 11 in deep, field-18) |
| match-38, G304, p.102 | No attachment to field elements | None | **pass** |
| match-39 + score-11, G304, pp.81–82, 102 | Exactly 4 preloads contacted, all on robot or own tiles | A, B, C in rack; D in closed lane | **pass** |
| match-40, G304, p.102 | Motionless after initialisation | No start motion planned; init routine not described | **pass** |
| match-51, G407, p.106 | No more than 4 controlled at once | 2 at rest, 4 at peak during capture | **pass** |
| match-54, G408, p.106 | No control of opponent NECTAR | Scoop takes whatever is on the LZ tile; no colour check | **risk** (unchanged, not addressed) |
| match-55, G409, p.107 | No catching or deflecting a hive-released element | Lane has no top cover in the layout | **risk** (unchanged) |
| match-57/58, G410, p.107 | No NECTAR in a flower before the last 60 s; MAJOR FOUL per NECTAR | Judged by the driver against the visual timer; no software gate | **risk** (unchanged) |
| match-59, G411, p.108 | No denial of more than 8 elements | Single flower claim | **pass** |
| match-64/65, G415, p.109 | No grabbing or hanging on arena elements | None | **pass** |
| match-66, G416, p.109 | Expansion limits enforced without software | Hard stops, not placed (robot-23) | **can't tell** (see robot-23) |
| match-70, G418.A, p.110 | Enter only through the top | Gravity drop from the lane into the bore | **pass** |
| match-71, G418.B, p.110 | Remove only POLLEN, from the bottom | Nothing removed | **pass** |
| match-72, G418, p.110 | Contact with a flower during an allowed attempt is not a violation | Head contact planned at PLACE | **pass** |
| match-73, G418.C, p.110 | No forcing, shaking or holding NECTAR to the pipes | Wedge recovery and blade re-push are execution points | **pass** (as described) |
| match-85, G425, p.114 | Drive team may not contact a robot, an element touching a robot, or a tile, except for safety | Driver hand-places A from the rack during staging (new problem 1) | **fail** as written (was pass) |
| match-87/88, G426, p.114 | Entry limits and timing for NECTAR | One NECTAR per trip; timing as match-57 | **pass** by plan |
| match-90, G427, p.115 | Human NECTAR touches LZ tile before any robot | Human places N1 and N2 first | **pass** |
| match-98, glossary, p.167 | Control means supported, stuck or intentionally pushed | D on tiles is not controlled; a bounce could re-open control | **risk** (new problem 9) |
| score-36 vs G410, pp.86, 107 | Manual conflicts on when flower scoring may start | Strict reading adopted | **pass** |
| score-39, p.86 | Ownership by top-most qualifying NECTAR | Release order by position | **pass** |
| brief-04 (team) | Motors, servos and filament together ≤ $450 | No prices | **can't tell** (unchanged) |
| robot-19, R104, p.119 | Weight | No weight limit | **pass** |

## Verdict

- **Verdict:** fixable. One rule is broken as written (match-85, the offload), and the concept has a no-new-facts fallback for it. Most of the earlier failures are now fixed or partly fixed.
- **Most likely inspection failure or penalty:** the driver's hand-placement of preload A during staging, which match-85 (G425) bars as a MAJOR FOUL and YELLOW CARD if strategic.
- **Missing information:**
  - Start footprint with its origin in field coordinates, the own-side column, and the LZ position (match-34/35/37).
  - Positions and sizes of the hard stops at STOW, SCOOP and PLACE, and whether they hold with power off (robot-18/23).
  - Whether the shoulder and elbow back-drive with power off (robot-41).
  - Path sweep between poses (robot-20/21/22).
  - Switch access route and panel (robot-126).
  - Wire schedule, electrical layout and visibility plan (R605, R606, R609).
  - Sign artwork, team number and sign bracket (R402, R403).
  - Core HEX part number clarification, REV-41-1300 vs REV-14-1300 (robot-140).
  - 6 V servo source, or acceptance of 5 V (robot-91/92).
  - Current budget with all seven actuators, against the 20 A fuse.
  - Ball masses and structure masses for the stability margins (robot-25).
  - Prices against brief-04.
