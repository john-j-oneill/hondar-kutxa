# Rules review — `flower-claim` (stage 3 kill round, team rookie, game biobuzz)

Reviewed against the BIOBUZZ manual facts in `games/biobuzz/facts/`, `field.md`, `limits.json`,
`gaps.md`, and `teams/rookie-qwen4-haiku/brief.jsonl`. This is a legality check only: no opinion on strategy,
style or build quality. Nothing here is a claim about geometry — the concept's dimensions are the
designer's own computed numbers, taken as stated. `parts.csv` is empty, so every part is bought.

**Method.** Each item below gives the rule id and manual page, the requirement in my words, what the
concept does, and a verdict. "Silent" means the manual says nothing about that point; I do not turn
silence into a pass or a fail. "Can't tell" means the concept lacks a detail needed to judge; the
missing detail is named.

## Starting size and expansion

The concept declares `start_in` [13.2, 16.7, 17.0] in and `max_in` [13.2, 19.5, 28.4] in, and claims
the STOW bounding box is 16.70 × 13.2 × 16.94 in with the structure alone inside the 18 in cube.
That fits R102 (robot-13/14/15, p.119) and R105 (robot-20/21/22, p.120) on the numbers given, and it
does not need the preloaded-element exemption of robot-17. Expansion is enforced by printed hard stops
at shoulder, elbow and wrist rather than by software, which is what R105 requires (robot-23, p.120);
a robot that can mechanically exceed the limit is in violation even if software limits it. The
concept also keeps the head top at 28.40 in against a 28.5 design line, i.e. it holds 0.5 in of margin
below the 29 in vertical cap for field and measurement tolerance (field-01/02 allow ±1 in on CAD
dimensions, so this margin matters).

## Actuation, power and control

Four Core HEX motors and two servos are inside both the manual caps (robot-93/94: 8 and 8, p.131) and
the team's stricter brief caps (brief-05 ≤4 motors, brief-06 ≤4 servos). Control Hub REV-31-1595 is the
single approved controller (robot-150/R701, p.136), it is an approved power regulating device at
2 motors and 2 servos per port (robot-98/99/R505 Table 12-3, p.131), and battery REV-31-1302 plus main
switch REV-31-1387 are both on their legal lists (robot-111/R601 Table 12-4 p.132; robot-122/R603
Table 12-5 p.133). Two items cannot be cleared from the concept: the servo candidate REV-41-3334 has no
torque or speed figures anywhere in the workspace, and R502 is a spec rule; and the gas spring has no
part number, so I cannot confirm it is a sealed, factory pre-charged COTS unit as R801 requires.

## Game pieces: how many, which ones, what may be done to them

Peak control is declared at 4 (3 in the hopper plus 1 in the nest), which is the cap of G407
(match-51, p.106); the concept states a momentary 5th is not planned. Setup uses 3 hand-loaded POLLEN
plus a 4th resting on a tile touching the chassis, matching "exactly 4 preloads" (match-39/G304,
p.102) and the preload location rules (score-11/12, pp.81–82). The piece path is legal in kind:
elements enter only through the top of the FLOWER by gravity (match-70/G418.A, p.110), nothing is ever
removed from a flower bottom (the concept drops its collection leg), and contact with the flower during
an allowed scoring attempt is not a violation (match-72). The NECTAR comes from the LOADING ZONE tile by
human hand, which is the sequence G427 requires — the human's element must touch the LZ tile before any
robot (match-90, p.115). No NECTAR enters a flower before the last 60 s (match-57/G410, p.107); the
concept adopts the stricter reading of score-36 (p.86) and holds POLLEN back too, which sidesteps the
G410/score-36 contradiction recorded in `gaps.md`. Ownership is played for by release order set by
position, not timing: POLLEN dribble out first, then a nose-down dump tilt so the NECTAR enters last and
is top-most (score-39, p.86).

## In-match penalties the design tends to cause

These are execution risks, not design violations, and they are listed because the rules punish them:

1. **Early NECTAR entry — MAJOR FOUL per NECTAR** (match-58/G410, p.107; also match-88/G426 MINOR FOUL
   per NECTAR for early entry, p.114). The 60 s gate is held by the driver and the human reading the
   visual FIELD timer (match-01/02, p.77); there is no software gate, so a mistimed dump is a foul.
2. **Controlling opponent NECTAR** (match-54/G408, p.106). The scoop takes whatever sits on the LZ tile;
   if an opponent's NECTAR is there the robot would control it. Repeated instances are likely strategic.
3. **Catching a hive-release element** (match-55/G409, p.107). The hopper is open-topped, so a ball
   released by a tipped HIVE could land in it before touching anything else. Low likelihood, but the
   geometry invites it.
4. **Forcing or shaking at a flower** (match-73/G418.C, p.110). The wedge recovery rocks the dump tilt
   deeper and back; the concept states the rock happens before contact depth and that the head cannot be
   pressed against the flower, which is what keeps this on the legal side.
5. **Fifth element during a double capture** (match-51/G407, p.106) — declared not planned.
6. **Test props left on the field.** Printed rings are used to quantify the backstop stack; the robot must
   be the only team-provided item left in the FIELD (match-33/G303, p.101). If rings go to the field they
   must not remain.

## Not addressed by the concept

No ROBOT SIGNS appear anywhere in the concept, and R401–R403 make them mandatory at inspection
(robot-53–69, pp.126–128). No wire gauge plan (R609 Table 12-8), no main switch location (robot-126), no
statement of the start pose relative to a FLOWER scoring volume (match-36/G304) or of which field column
the robot starts in (match-34), and no stability statement at full reach (robot-25). The concept does flag
its own Core HEX part-number collision (REV-41-1300 in Table 12-1 vs REV-14-1300 in Table 12-8, robot-77
p.129 / robot-140 p.135) as an inspection question, which is the right call.

## Findings

| Rule (id, page) | Requirement | Concept does | Verdict |
|---|---|---|---|
| robot-13/14/15, R102, p.119 | Self-contained in an 18 × 18 × 18 in cube at start; all parts stationary; preloads may stick out | STOW bbox 16.70 × 13.2 × 16.94, structure alone inside, margins L 1.30 / W 4.80 / H 1.06; hard stops hold it still with no current | **pass** (designer's computed numbers) |
| robot-17, R102, p.119 | Preloaded elements may extend outside the start cube | Not needed — balls under the rim by 0.85 in | **pass** |
| robot-18, R103, p.119 | Self-support without pushing on the sizing tool, by unpowered means or a holding OpMode | Printed hard stops carry gravity at rest; gas spring sized to carry ~70% of structure moment | **pass** (verify by cube fit at build) |
| robot-20/21/22, R105, p.120 | After start: 18 × 24 in horizontal, 29 in vertical above the field surface, always | `max_in` [13.2, 19.5, 28.4]; head top 28.40 vs a 28.5 design line | **pass** |
| robot-23, R105, p.120 | Expansion limits enforced physically, not by software | Printed hard stops at shoulder, elbow and wrist bound every joint | **pass** |
| robot-24, R105, p.120 | No deliberate detachment of components | No detachable mechanism described; axle is a fixed trimmed shaft | **pass** |
| robot-25, R105, p.121 | Sizing measured in stable configurations, all wheels on tiles | Silent on stability at full PLACE reach (R = 20.94 with balls) | **can't tell** — needs a stable-pose/stability check |
| robot-30, R201/G406, p.122 | No gouging, tearing or repeated marking of scoring elements | Gravity dribble only; no sweeping, shaking or prying | **pass** |
| robot-31–40, R201/R202, pp.122–123 | No mess, hazardous material, unsafe condition, distraction or sensing interference | No lubricant excess, liquids, lights, sound or AprilTag-like imagery in the BOM | **pass** (nothing triggers it) |
| robot-41, R203, p.123 | Elements and robot removable while powered off | Hard stops hold without power; open-top hopper gives access | **pass** |
| robot-42, R204, p.123 | No downforce by gripping the field or airflow suction | No such mechanism | **pass** |
| robot-43/44/45, R301, p.124 | COTS major mechanisms built for a game task are banned; COTS chassis allowed | Arm, hopper, nest and gate are all printed and custom | **pass** |
| robot-46, R302, p.124 | Legal COTS parts and raw materials may be cut, drilled, painted | 400 mm hex shaft trimmed to ~13.5 in; printed brackets | **pass** |
| robot-47/48/49/50, R303, p.124–125 | Bought components and mechanisms ≤1 DoF; no parts made only to build multi-DoF COTS units | Only motors, gears, bushings, collars, shafts, wheels, extrusions — all single-DoF or exempt; no COTS slide or gripper kit | **pass** |
| robot-52, R305, p.125 | Season scoring elements or replicas may not be construction material | Printed rings used for geometry tests only, never as structure | **pass** |
| robot-53–58, R401, p.126 | ≥2 signs on separate faces ≥90° apart, robust, ≥6.5 × 2.5 in, supported by the frame | No signs anywhere in the concept | **fail** — must be added before inspection |
| robot-60–63, R402, p.127 | Solid opaque red or blue rectangle per alliance; no unlisted markings; not powered; opposite colour not visible | Not addressed (follows from adding signs) | **can't tell** — needs sign artwork |
| robot-64–68, R403, p.127 | Team number in solid opaque white Arabic numerals ~2.25 in tall, ~0.25 in background, not stacked, unpowered | Not addressed | **can't tell** — needs sign artwork |
| robot-77, R501 Table 12-1, p.129 | REV Core Hex 12 V DC REV-41-1300 is a legal motor | 4× Core HEX for drive (2) and shoulder + elbow (2) | **pass**; PN also printed as REV-14-1300 in Table 12-8 (robot-140, p.135) — clarification worth asking |
| robot-83, R501, p.129 | Legal motors may use any compatible gearbox or none | Direct hex drive to wheels; printed 2:1 gear pair on the elbow | **pass** |
| robot-86/87/88/89, R502 Table 12-2, p.130 | Servo ≤8 W output and ≤4 A stall at 6 V; power = 0.25 × stall torque × no-load speed; higher-voltage specs allowed if no 6 V data | Candidate REV-41-3334 has dimensions only in the workspace; no torque or speed figures anywhere | **can't tell** — needs the datasheet to compute power and stall current |
| robot-91/92, R502, p.130 | Hub servo ports are 5 V; 6 V comes only from approved servo power devices | Concept notes the hub gives 5 V and flags a 6 V device as the alternative | **pass** on legality; function of a 6 V-spec servo on 5 V is unverified |
| robot-93/94, R503, p.131 | ≤8 motors and ≤8 servos on the robot | 4 motors, 2 servos | **pass**; also inside brief-05/brief-06 (≤4 each) |
| robot-95, R504, p.131 | Actuators unmodified except mounting, output interface, leads, maker settings, labels, insulation, repair | No modification stated; gears are external to the motors | **pass** |
| robot-96/98/99, R505 Table 12-3, p.131 | Actuator control from an approved power regulating device; hub ports allow 2 motors and 2 servos each | One Control Hub REV-31-1595 with 4 motor and 6 servo ports; 4 motors and 2 servos fit | **pass** |
| robot-104, R506, p.131 | Relays, electromagnets and electrical solenoid actuators prohibited | None in the BOM | **pass** |
| robot-105/106/107, R601, p.132 | Exactly one approved 12 V NiMH main battery; only a COTS 20 A ATM mini blade inline fuse and comparable connectors may change | 1× REV slim battery with its stock inline 20 A fuse | **pass**; worst-case 4-motor stall 17.6 A vs the 20 A fuse is a bench item, not a rule breach |
| robot-111, R601 Table 12-4, p.132 | REV 12 V Slim Battery REV-31-1302 is legal | Named as the battery | **pass** |
| robot-119/127, R603, p.132–133 | Exactly one main switch on all battery power; secondary switches allowed downstream | 1× switch cited for exactly one approved main switch | **pass** |
| robot-122, R603 Table 12-5, p.133 | REV Switch Cable and Bracket REV-31-1387 is an approved main switch | Named | **pass** |
| robot-126, R603, p.133 | Switch accessible to the team, away from high-speed moving parts and pinch hazards | Assembly order places "hub, battery, switch" but gives no location | **can't tell** — needs a switch position on the frame |
| robot-128, R604, p.133 | No fuse modification, higher trip point or self-resetting replacement | Stock fuse kept as supplied | **pass** |
| robot-129, R605, p.133 | Frame must not carry current; wiring isolated from frame | No electrical layout given | **can't tell** — needs a wiring/electrical plan |
| robot-134, R606, p.134 | Power devices, wiring and fuses must be able to be shown for inspection | Not addressed | **can't tell** — needs an access/visibility statement |
| robot-137/138/139, R609 Table 12-8, p.135 | ≥18 AWG battery and general motor power; ≥22 AWG for Core Hex motor, servo and fused circuits; ≥28 AWG signal; COTS-supplied wires exempt | No wire gauge plan | **can't tell** — needs a wire schedule |
| robot-141, R609, p.135 | Paralleling small wires does not make a larger one | Not applicable / not addressed | **silent** in the concept |
| robot-142/143, R610, p.135 | Power bus wire colours: positive red/yellow/white/brown/black-with-stripe; negative black or blue; device wires exempt | Not addressed | **can't tell** — needs a wiring plan |
| robot-145/146, R612, p.135–136 | No custom circuits altering battery–switch–regulator–actuator paths; no boost/buck on power paths or signal modification | Power path is battery → switch → hub → actuators as supplied | **pass** (no converters described) |
| robot-150, R701, p.136 | One programmable robot controller, the only source of actuator control | 1× Control Hub REV-31-1595 | **pass** |
| robot-165/166, R801, p.141 | No pressure generation or user-adjustable gas vessels; sealed factory pre-charged COTS gas springs and dampers allowed | Shoulder uses a sealed COTS gas spring to carry ~70% of the moment; no part number given | **can't tell** — needs the part number proving sealed, factory pre-charged COTS |
| robot-167, R801, p.141 | Flywheels and rollers moving scoring elements are not airflow devices | None used — gravity handling only | **pass** |
| match-33, G303, p.101 | Robot is the only team-provided item left in the field | Printed drop-rig rings are test props; nothing says they stay on the field | **can't tell** — needs a field-entry policy for test props |
| match-34, G304, p.102 | Start fully contained on own alliance side (columns A–C red, D–F blue) | "Starts at the wall"; column not stated | **can't tell** — needs the start column and position |
| match-35, G304, p.102 | Touching the perimeter wall at setup, no overhang | Starts at the wall; PLACE clearance to the wall is computed (+1.05 head plane) | **pass** |
| match-36, G304, p.102 | Not contacting or inside a FLOWER scoring volume at setup | Not addressed for the start pose | **can't tell** — needs start-pose distance to the nearest flower scoring volume |
| match-37, G304, p.102 | Not in the LOADING ZONE at setup | A staging leg "beside the LZ tile" is planned pre-chime; whether that pose is inside the LZ is not stated | **can't tell** — needs LZ position vs start pose |
| match-38, G304, p.102 | Not attached to, entangled with or suspended from any field element | No such interaction | **pass** |
| match-39 + score-11/12, G304, pp.81–82, 102 | Contact with exactly 4 preloads; ones on tiles fully on own side and touching the robot | 3 hand-loaded in the hopper (in/on robot) + 1 on a tile touching the chassis; extra staged balls touched do not count | **pass** |
| match-40, G304, p.102 | Fully motionless after OpMode initialisation | Hard stops hold the arm with no current; no auto motion planned at start | **pass** |
| match-51/52/53, G407, p.106 | May not CONTROL more than 4 elements at once; bulldozing is not control; repeated over-limit is likely strategic | Peak declared 4 (3 hopper + 1 nest); momentary 5 not planned; end of match 0 controlled | **pass** |
| match-54, G408, p.106 | May not CONTROL the opponent's NECTAR | Scoop captures whatever is on the LZ tile without checking colour | **risk** — opponent NECTAR left on the tile would be taken; penalty is a verbal warning, yellow card if strategic |
| match-55/56, G409, p.107 | May not catch or deflect an element released by a tipped HIVE until it touches something else | Open-top hopper could receive a released ball; 1–2 landing on a flat surface while driving under is likely not strategic | **risk** — low likelihood, but the open top invites it |
| match-57/58, G410, p.107 | No NECTAR into a FLOWER scoring volume until the last 60 s; MAJOR FOUL per NECTAR | Plan puts nothing in any flower before the last 60 s, judged by the driver against the visual timer | **risk** — no software gate; mistiming is a MAJOR FOUL per NECTAR |
| match-59, G411, p.108 | Alliance may not deny the opponent more than 8 elements | Single flower claim, no denial play | **pass** |
| match-64/65, G415, p.109 | No grabbing, attaching or hanging on arena elements; a concave shape partly wrapping a flower for alignment is allowed | No attachment; the crescent nest is on the robot, not around a flower | **pass** |
| match-66 + robot-23, G416, pp.109, 120 | Expansion limits enforced without software; strategic excess is a MAJOR FOUL | Hard stops | **pass** |
| match-70, G418.A, p.110 | POLLEN and NECTAR may only enter through the top of a FLOWER | Gravity drop from 2.30 in above into the Ø4.0 bore, head over the bore | **pass** |
| match-71, G418.B, p.110 | May remove only POLLEN, and only from the bottom; never NECTAR | Collection leg dropped entirely; nothing is removed from any flower | **pass** |
| match-72, G418, p.110 | Contact with a FLOWER or its scored elements during an allowed attempt is not a violation | Head passes +0.06 past the backstop inner-face plane but 0.50 above its top; balls land beside the backstop | **pass** |
| match-73, G418.C, p.110 | Forcing NECTAR out, shaking the flower or holding NECTAR to the pipes is likely strategic | Wedge recovery rocks the dump tilt before contact depth; head cannot be pressed against the flower | **pass** (rock depth is an execution limit worth stating in the code) |
| match-85, G425, p.114 | Drive team may not contact the robot, elements touching it or the tile, except for safety | Hand-off and hand-loading happen before the chime/AUTO; none during TELEOP is described | **pass** (AUTO-phase hand-off must stay outside the drive-team contact ban) |
| match-87/88, G426, p.114 | One extra NECTAR entry per hive tip; at ≤60 s all remaining may be entered; early entry is a MINOR FOUL per NECTAR | One NECTAR per scoring trip from the LZ tile; nothing early | **pass** by plan, same timing risk as match-57 |
| match-90, G427, p.115 | Drive team must place NECTAR so it touches the LOADING ZONE tile before any robot or field element | Human puts the NECTAR on the LZ tile; robot scoops from there with gate open | **pass** |
| score-36 vs G410, pp.86, 107 | Manual is contradictory: G410 restricts NECTAR only, score-36 says FLOWER scoring cannot begin until 1 minute remains | Concept adopts the strict reading and holds POLLEN back too; `gaps.md` records the contradiction as a Q&A item | **pass** (strict reading is safe under either text) |
| score-39, p.86 | Flower ownership goes to the alliance with the top-most qualifying NECTAR of its colour | Release order set by position: POLLEN first, NECTAR last via dump tilt | **pass** |
| brief-04 (team) | ≤$450 for motors, servos and filament | No prices exist in the workspace; concept marks every part "needs price" | **can't tell** — needs prices |
| Weight limit (robot-19, R104, p.119) | No weight limit for this game | Not constrained | **pass** |

Manual silence worth recording: no rule sets a robot weight limit, no rule states how many POLLEN may sit
in a flower at once beyond the assumed capacity in `gaps.md`, and nothing protects the LOADING ZONE tile
itself once a match starts. None of those silences is treated as a pass above.

- **Verdict:** fixable — no illegal item found, but ROBOT SIGNS are missing outright (R401–R403) and three
  bought items cannot be cleared from the concept as written.
- **Most likely inspection failure or penalty:** the robot has no ROBOT SIGNS at all, which R401 (p.126)
  requires in at least two locations before it may pass inspection (match-32/G303, p.102, gives a RED CARD
  for a non-compliant robot taking part).
- **Missing information:**
  - REV-41-3334 datasheet: stall torque and no-load speed at 6 V, to compute R502 power and stall current.
  - Gas spring part number, to confirm it is a sealed factory pre-charged COTS unit (robot-166/R801).
  - Wire schedule and gauges for battery, motor, servo and signal circuits (R609 Table 12-8).
  - Main switch location on the frame (robot-126) and an electrical layout (R605, R606).
  - Sign artwork: alliance rectangle, team number size and background (R402/R403).
  - Start pose: field column and its distance to the nearest FLOWER scoring volume and LOADING ZONE
    (match-34/36/37).
  - Stability at full PLACE reach with balls aboard (robot-25).
  - Prices for motors, servos and filament against brief-04.
  - Core HEX part-number clarification, REV-41-1300 (Table 12-1) vs REV-14-1300 (Table 12-8).