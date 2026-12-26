# Rules review — `flower-claim` (stage 3 kill round, recheck after v2.5)

Game biobuzz, team rookie-qwen4-haiku. Reviewed as the concept now stands: `concept.md` (v2.5, "Changes after review (v2.4 → v2.5)"), `layout.md` (v2.5), `layout.json`, `concept.json`, `flight.json`, and `analysis/excess.py`, which I ran (its output is re-used below as "re-run"). Checked against `games/biobuzz/facts/*.jsonl`, `manual/rules.csv`, `teams/rookie-qwen4-haiku/brief.jsonl`, `parts.csv` (empty) and `inventory/motor_specs.csv`. Legality only. Numbers are the designer's, taken as stated unless marked "re-run". "Silent" is never turned into a pass.

## Verdict on the arm's size (R105), plainly

**The concept as drawn fails R105.** The arm can exceed the 24 in length in two ways, and no stop is drawn for either.

1. **Length at SCOOP, elbow over-travel.** The shoulder is on its SCOOP stop, but the elbow has no stop there. Re-run: 0.5° of elbow over-travel gives 23.99 in (the design's 23.89 plus that); 2° gives 24.29 in. The margin is 0.11 in, so it is a 1° fail at most.
2. **Forward reach, shoulder forward of the drop angle.** The elbow is on its PLACE tab. The shoulder has no forward stop. Re-run: at the DROP angle (77.07°) the length is 26.65 in; at 84° it is 24.73 in; at about 87° it crosses 24 in. Nothing stops the shoulder going below that.

**A small change will not fix both.** A forward shoulder stop cannot sit at 87° without blocking the sweep from DROP (77°) to PLACE (95°), since the arm passes through it on the way. A fix needs a different DROP pose (shoulder at or above about 87°), a forward stop there, and an elbow stop or a shorter SCOOP for item 1. Each needs its own geometry check. This is a design change, not a tweak, and the coach should decide on it (the concept already lists it as unproven item 5).

Height (28 in limit) is **not** the failure: with the elbow on its tab, re-run gives a highest top of 28.44 in as the shoulder moves from 90° to 140°, under 29 in. The elbow beyond its tab was not tested.

## Earlier problems and the v2.5 changes

| Earlier problem | Now |
|---|---|
| No ROBOT SIGNS (R401), fail | Still fixed on the layout (two signs, opposite faces, 6.5 × 2.5 in). Artwork, team number, bracket still open. |
| Gas spring (R801) | Still fixed. No gas spring, no pressure parts. |
| REV-41-3334 data (R502) | Still fixed. 2.5 W, 2.1 A at 6 V. Supply question open. |
| Driver offload of A (match-85) | Still removed. Pass. |
| Start footprint (match-34/35/37) | Still matches the layout on the numbers. Column boundary still needs a field figure. |
| Head passed over the backstop | **Fixed.** PLACE lowered (wrist 27.00 → 25.80 in); plate underside 22.22 in, inside the backstop height band. |
| Registration did not touch the backstop | **Fixed.** Fins and plate front contact the backstop face at 0.00 in (`analysis/contacts.py`, per layout.md). |
| Shoulder stop blocked SCOOP | **Fixed.** Stop moved to SCOOP; STOW held by motors in an OpMode. |
| Length beyond 24 in | **Not fixed.** See the verdict above. Fail. |
| Hard stops not placed (robot-18/23) | Shoulder stop at SCOOP and elbow tab at PLACE drawn. No forward shoulder stop, no SCOOP elbow stop. |
| Switch (robot-126) | At (3.5, −3.6, 2.5). Access not drawn. Still open. |
| Wire schedule, electrical layout, Core HEX part number, prices | Still open. |

## New problems

1. **Length and forward reach (robot-23, robot-20/21/22, match-66).** Fail as drawn, see the verdict.
2. **Elbow tab at PLACE (robot-23).** The tab is a physical limit on the elbow's opening, so this part is good. It does not limit the shoulder forward, so it does not fix item 1.
3. **Registration against the backstop (match-64/65/72/73, match-57).** The fins and prongs wrap the backstop's front and both ends. match-65 allows a concave shape that partly wraps a flower for alignment; the designer's reading is that this shape meets it. I agree on the shape, if the coach judges the wrap concave. Contact during an allowed attempt is not a violation (match-72). Holding the robot on the flower would be attaching (match-64): the design does not latch, so pass, but the drive must not hold it there. Timing against the last-60 s rule (match-57) is still a coach question, since the rules do not say whether parked contact before then is an attempt. **Pass on shape; risk on timing.**
4. **Start hold (robot-18).** STOW is held by the motors in an OpMode. robot-18 allows an OpMode that holds motors and servos for several minutes. The OpMode must be written (code stage). **Pass by OpMode, not yet built.** Power loss drops the arm to the SCOOP stop, which is inside the 24 in sizing volume, so that is not an expansion breach.
5. **Servo supply (robot-91/92).** Legal on the 6 V spec; the hub gives 5 V. **Risk** on function.
6. **Fuse (robot-105/128).** 21.8 A stall against a stock 20 A fuse. **Risk** on margin.
7. **Dropped preload D (match-98).** D falls 4.45 in; a bounce toward the robot re-opens control. **Risk**, unchanged.
8. **Unpowered removal (robot-41).** Power-off drops the arm to SCOOP; back-drive of the 72:1 gearboxes is not shown. **Can't tell.**

## Findings

| Rule (id, page) | Requirement (my words) | Concept does | Verdict |
|---|---|---|---|
| robot-13/14/15, R102, p.119 | Self-contained in 18 in cube at start | STOW 16.88 × 13.20 × 16.26 in | **pass** |
| robot-17, R102, p.119 | Preloads may stick out | Inside the start box anyway | **pass** |
| robot-18, R103, p.119 | Self-supported at start by unpowered means or an OpMode holding for minutes | OpMode hold at STOW; not yet written | **pass** by OpMode (item 4) |
| robot-20/21/22, R105 (G416), p.120 | After start: 18 × 24 in horizontal, 29 in vertical, at all times | Length fails at SCOOP and forward reach (verdict); height passes at 28.44 with elbow on tab | **fail** (length); height **pass** on tested range |
| robot-23, R105, p.120 | Expansion limits enforced physically, not by software | Length not stopped at SCOOP (elbow) or forward (shoulder) | **fail** |
| robot-24, R105, p.120 | No deliberate detachment | None described | **pass** |
| robot-25, R105, p.121 | Sizing in stable configurations, all wheels on tiles | CoM inside axles at every pose; masses assumed | **risk** |
| robot-30, R201, p.122 | No gouging or marking | Gravity handling only | **pass** |
| robot-31–40, R201/R202, pp.122–123 | No hazards, unsafe condition, distraction or sensing interference | Nothing triggers them | **pass** |
| robot-41, R203, p.123 | Elements and robot removable while powered off | Power-off drops arm to SCOOP; back-drive not shown | **can't tell** |
| robot-42, R204, p.123 | No downforce by gripping or suction | None | **pass** |
| robot-43/44/45, R301, p.124 | No COTS major mechanisms for a game task | Printed and custom | **pass** |
| robot-46, R302, p.124 | COTS parts may be cut and painted | 400 mm hex shaft trimmed | **pass** |
| robot-47–50, R303, pp.124–125 | COTS parts ≤ 1 DoF | Motors, gears, shafts, wheels, extrusions | **pass** |
| robot-52, R305, p.125 | No scoring elements or replicas as construction | Rings are test rig only | **pass** |
| robot-53, R401, p.126 | ≥ 2 signs on opposite or adjacent faces ≥ 90° apart, ≥ 6.5 × 2.5 in, frame-supported | Two signs on opposite faces, rail-mounted; no bracket drawn | **pass** on layout |
| robot-60–63, R402, p.127 | Solid opaque red or blue rectangle, alliance colour | No artwork | **can't tell** |
| robot-64–68, R403, p.127 | Team number in solid opaque white numerals | No artwork; number not in brief | **can't tell** |
| robot-77, R501 Table 12-1, p.129 | REV-41-1300 is legal | Four REV-41-1300 | **pass** |
| robot-140, R609 Table 12-8, p.135 | Table 12-8 prints REV-14-1300 | Not resolved | **can't tell** |
| robot-86/87, R502 Table 12-2, p.130 | Servo ≤ 8 W and ≤ 4 A stall at 6 V | REV-41-3334: 2.5 W, 2.1 A | **pass** |
| robot-91/92, R502, p.130 | Hub 5 V; 6 V only from approved servo devices | Runs on hub 5 V | **pass** on legality; function **risk** |
| robot-93/94, R503, p.131 | ≤ 8 motors and ≤ 8 servos | 4 motors, 2 servos | **pass** |
| robot-95, R504, p.131 | Actuators unmodified except mounting and output interface | Gears on output shafts | **pass** |
| robot-96/98/99, R505 Table 12-3, p.131 | Approved regulator; 2 servos per port | One Control Hub | **pass** |
| robot-104, R506, p.131 | No relays or solenoids | None | **pass** |
| robot-105/106/107, R601, p.132 | One approved 12 V battery; stock 20 A fuse | 21.8 A stall vs 20 A | **pass** on legality; **risk** on margin |
| robot-111, R601 Table 12-4, p.132 | REV-31-1302 legal | Named | **pass** |
| robot-119/127, R603, p.132–133 | One main switch | One switch | **pass** |
| robot-122, R603 Table 12-5, p.133 | REV-31-1387 approved | Named | **pass** |
| robot-126, R603, p.133 | Switch accessible, away from moving parts and pinch points | At (3.5, −3.6, 2.5); access not drawn | **can't tell** |
| robot-128, R604, p.133 | Fuse kept stock | Stock 20 A | **pass** |
| robot-129, R605, p.133 | Frame not a current path | No electrical layout | **can't tell** |
| robot-134, R606, p.134 | Power devices and wiring visible for inspection | Not addressed | **can't tell** |
| robot-137/138/139, R609 Table 12-8, p.135 | Minimum wire gauges | No wire schedule | **can't tell** |
| robot-141, R609, p.135 | Parallel small wires do not make a larger one | Not used | **pass** |
| robot-142/143, R610, p.135 | Power bus wire colours | No wiring plan | **can't tell** |
| robot-145/146, R612, pp.135–136 | No custom circuits or converters on power or signal paths | As supplied | **pass** |
| robot-150, R701, p.136 | One robot controller | One Control Hub | **pass** |
| robot-165/166, R801, p.141 | No pressure parts | None | **pass** |
| robot-167, R801, p.141 | Flywheels and rollers not airflow devices | None | **pass** |
| match-33, G303, p.101 | Robot is the only team item left in the field | Rings are a rig; nothing says they stay out | **can't tell** (process) |
| match-34, G304, p.102 | Start fully on own side | Column A given as X < −48; no field figure in the game facts | **can't tell** |
| match-35, G304, p.102 | Touching the perimeter wall, no overhang | Touches wall at X −72 | **pass** on numbers |
| match-36, G304, p.102 | Not in a FLOWER scoring volume at setup | 34.1 in to left bore | **pass** on numbers |
| match-37, G304, p.102 | Not in the LOADING ZONE at setup | Footprint ends at Y 20.4; LZ starts at Y 24.5 | **pass** on numbers |
| match-38, G304, p.102 | No attachment to field elements | None at setup | **pass** |
| match-39 + score-11, G304, pp.81–82, 102 | Exactly 4 preloads on robot or own tiles | A, B, C in rack; D in closed lane | **pass** |
| match-40, G304, p.102 | Motionless after initialisation | Motors hold start pose in OpMode | **pass** |
| match-42, G401, p.104 | No drive-team interaction with robot in AUTO | Offload removed | **pass** |
| match-51, G407, p.106 | No more than 4 controlled at once | 3 after drop; 4 at capture peak | **pass** |
| match-54, G408, p.106 | No control of opponent NECTAR | Scoop takes whatever is on the LZ tile | **risk** (unchanged) |
| match-55, G409, p.107 | No catching or deflecting a hive-released element | Lane has no top cover | **risk** (unchanged) |
| match-57/58, G410, p.107 | No NECTAR in a flower before the last 60 s | Judged by the driver | **risk** (unchanged) |
| match-59, G411, p.108 | No denial of more than 8 elements | Single claim | **pass** |
| match-64, G415, p.109 | No grabbing, attaching, entangling or hanging on arena elements | Registration fins wrap the backstop, not latched | **pass** (drive must not hold) |
| match-65, G415, p.109 | Concave shape partly wrapping a flower for alignment is allowed | Fins and prongs wrap the front and both ends | **pass** on shape (coach to judge concavity) |
| match-66, G416, p.109 | Strategic excess of expansion limits is a MAJOR FOUL | Length fails (verdict) | **fail** |
| match-70, G418.A, p.110 | Enter only through the top | Gravity drop | **pass** |
| match-71, G418.B, p.110 | Remove only POLLEN, from the bottom | Nothing removed | **pass** |
| match-72, G418, p.110 | Contact with a flower during an allowed attempt is not a violation | Registration contact at PLACE | **pass** |
| match-73, G418.C, p.110 | No forcing, shaking, ramming to dislodge or holding NECTAR to the pipes | No NECTAR pushed; registration is not ramming | **pass** (drive must not push NECTAR) |
| match-85, G425, p.114 | Drive team may not contact a robot or element touching it | No drive-team contact after start | **pass** |
| match-87/88, G426, p.114 | Entry limits and timing | One NECTAR per trip; timing as match-57 | **pass** by plan |
| match-90, G427, p.115 | Human NECTAR touches LZ tile before any robot | Human places N1 first | **pass** |
| match-98, glossary, p.167 | Control means supported, stuck or intentionally pushed | D on tiles; bounce or route could re-open control | **risk** |
| score-36 vs G410, pp.86, 107 | Manual conflicts on flower-scoring start | Strict reading | **pass** |
| score-39, p.86 | Ownership by top-most qualifying NECTAR | Release order by position | **pass** |
| brief-04 (team) | Motors, servos and filament ≤ $450 | No prices | **can't tell** |
| robot-19, R104, p.119 | Weight | No limit | **pass** |

## Verdict

- **Verdict:** fixable. As drawn, R105 fails in length (SCOOP elbow over-travel, and forward shoulder reach with the elbow on its tab). The fix is a design change, not a small one: a new DROP pose with a forward shoulder stop, and a stop or shorter SCOOP for the elbow. Registration and the head-over-backstop problem are fixed on shape. Height passes.
- **Most likely inspection failure or penalty:** robot-23 (R105): the inspector finds the arm can exceed 24 in at SCOOP and forward of the drop angle, with only software and motor torque holding it. match-66 makes a strategic excess a MAJOR FOUL.
- **Missing information:**
  - A coach ruling on geometry: where the forward limit sits and whether the DROP pose can move to shoulder ≥ about 87° (robot-23).
  - An elbow limit at SCOOP that does not block the sweep, or a shorter SCOOP pose (robot-23).
  - Elbow over-travel beyond its PLACE tab, not yet re-run for height (robot-20/22).
  - A coach ruling on whether parked registration contact before the last 60 s is an attempt (match-57/72).
  - A field figure for the column boundary (match-34).
  - The switch access route (robot-126).
  - Whether the arm back-drives unpowered (robot-41).
  - Servo function at 5 V and a fuse budget at 21.8 A (robot-91/92, robot-105).
  - Wire schedule, electrical layout, sign artwork, Core HEX part number, prices.
