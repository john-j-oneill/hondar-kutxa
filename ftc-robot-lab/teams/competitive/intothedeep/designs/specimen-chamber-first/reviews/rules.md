# Rules inspection, second pass: specimen-chamber-first (INTO THE DEEP)

Checked the revised `concept.md` and `concept.json` with `layout.md`, `layout.json`, `clashes.json`, `geometry.py`, the sketch labels and `prices.csv`. Layout sizes are mostly the modeler's assumptions. A layout result is evidence, not a measurement.

## What the changes fixed

| Earlier finding | Now |
|---|---|
| Two SAMPLES side by side in the roller (G410) | **Fixed.** Jaws open 2.4; two need 3.0. The layout's 0.8-tall jaws would not take a stacked pair either |
| Start length with no margin (R101) | **Partly.** Jaws and hook tip are now counted (17.1; layout 17.5), but the new intake claw raises a bigger problem, below |
| Removal from the RUNG (R204) | **Fixed on paper.** No HIGH RUNG; lift about 2 and draw away, past a 1.2 hook tip. Not posed in the layout |
| Climb start (G420) | **Fixed on paper.** The barrier stops the rear wheels, leaving the CHASSIS about 1 outside (barrier width is derived, not measured) |
| Roller running while used as a feeler (G410) | **Fixed.** Servo prongs replace it |
| Signs, switch, webcam, hubs, TeleOp INIT, power wire | **Placed or stated.** See the sign width below |
| Servo (R502) | **Settled** as legal (`inventory_check.md`); bring REV's specification page |

## Fix before building

1. **Start box, intake claw (R101, p93).** To reach the floor, the layout needs 5.3 from pitch axis to jaw tips (the sketch's 2.8 stops 2.6 high). Level, that makes the robot **19.0 long**, over the limit. Tipped at least 36 degrees down it fits (17.5 at 60). The concept states no start angle and commands no servo at INIT. State the angle and hold it by a rest stop, or command it at AUTO INIT (R102 B allows this). This rests on the modeler's pivot height (5.4) and slide placement.
2. **Intake slide travel (R104 p94, G418 p83).** The chosen slide travels 696 mm, 27.4 (`prices.csv`); software stops it at 20. Extended length is 39.0 in the layout, not 36.1, so full travel would be about 46, over 42. A software limit is allowed, but this slide has no switch to re-zero on. Add a physical stop at 20.
3. **Sign width (R401 B, p100).** The layout draws the signs 6.0 x 2.5; the minimum is 6.5 x 2.5. The concept gives no width. The 12.5 side plate has room.
4. **Pull-down into the CHAMBER (G416, p82; G409, p80).** At "pull to 25" the layout drives the SAMPLE (1.3 cu in) and both jaws into the HIGH pipe; it stops near 27.75. A powered claw forced onto HIPS pipe risks damage or a claw caught on it. This rests on an unknown CLIP shape and the assumed upright SAMPLE. Test with a real CLIP before fixing the preset.

## Findings on the concept as it is now

| Rule, page | Requirement | Concept | Result |
|---|---|---|---|
| R101, p93 | Start inside 18 cube; preload may stick out | 16 x 17.5 x 16.3 only with the intake claw tipped down | risk (fails if level) |
| R102, p93 | Self-supported, mechanically or by an initialized OpMode | Holding of intake pitch and leaning prongs not stated | risk |
| R103, p94 | No weight limit | 12.2 kg | pass |
| R104 p94, G418 p83 | 20 x 42 horizontal, also while tilted | 39.0 x 16 with software limit; see fix 2 | risk |
| R201-R203, p97 | No floor damage, sharp edges, entanglement | Hook edges filed; prongs project 3.5; prong gears and lift chain runs exposed or undrawn | can't tell |
| R204, p98 | Pieces and FIELD removable unpowered | Claws pull open (assumed); hooks lift off | pass |
| R206, p98 | No damage to SCORING ELEMENTS | V faces, TPU pads; see fix 4 | pass |
| R207 p98, R304 p99 | No pneumatics; no SCORING ELEMENTS as parts | None | pass |
| R306, R307, p99 | No COTS task mechanisms; COTS single DoF | Slide kits, mecanum; claws and hooks team-built | pass |
| R401-R403, pp100-102 | Two signs, 6.5 x 2.5 minimum, visible, correct colour and number | Opposite side plates above the wheels; width not stated (layout 6.0); colour swap not stated | risk |
| R501-R503, pp104-105 | Listed motors and servos; 8 and 12 | 7 HD Hex (kit REV-41-1600; manual lists motor REV-41-1291), 5 servos | pass |
| R505 p106, R701 p113 | Approved regulators and controller | Control and Expansion Hub. p105 note: 2 A per servo port pair, so put the two jaw servos (which may stall on a piece) on separate pairs | pass |
| R601 p107, R608 p108 | One approved battery with 20 A fuse; legal stored energy | REV-31-1302; sprung tongues | pass |
| R609, p108-109 | Approved switch, reachable, labelled, clear of moving parts | REV-31-1387; layout puts it about 1 above a rear wheel; label not mentioned | risk |
| R612 p110, R711 p115 | Electronics viewable | Hubs upright, visible from above | pass |
| R615, R616, p111 | Wire size and colour | 18 AWG; signal leads come with parts (assumed); colours not stated | pass |
| R715, p117 | UVC webcam | Logitech C270 (`prices.csv`), named in the rule | pass |
| G303, p77 | Legal start, one preload | On the wall, outside both zones, preload in lift claw | pass |
| G403 p78, G405 p79 | AUTO ends; no powered motion in transition | No actuator commanded at TeleOp INIT | pass |
| G404, p78 | No interference on opponent half in AUTO | Own preload, then park | pass |
| G406, p79 | No driving after the end | Pull runs only while held; tongues hold unpowered | pass |
| G410, p80 | One SAMPLE or SPECIMEN | One-piece jaws. Software blocks the lift claw while the intake is closed, **not the reverse**: block the intake grab while a SPECIMEN is held | risk (small) |
| G411, p81 | Opponent pieces only momentarily | Wrong colour: jaws reopen | pass |
| G412, p81 | No de-scoring opponent pieces | Works from own CHAMBER side; opponent CHAMBERS out of reach | pass |
| G413 A, p81 | Nothing touches outside the FIELD | Prongs set the distance and the claw stops inside the wall (improved); a hung CLIP may still lie outside until raised. Wall 11 high is assumed | risk |
| G416, p82 | No grabbing or attaching except own RUNGS and SCORING ELEMENTS | Hooks on RUNG; wheels roll on the barrier (leaning not addressed by the rule); CHAMBER, see fix 4 | risk |
| G417 p82, G408 p79 | No launching or ejecting | Set down, jaws open | pass |
| G419 p83, G432 p89 | Robot and HUMAN PLAYER not in the zone together | Player works only between visits and stays out for the AUTO park; relies on the drive team | risk |
| G420, p83 | CHASSIS wholly outside the ZONE at ASCENT start | Barrier sets the position | pass |
| G427, p86 (protection, not a foul by us) | An opponent reaching more than about 7 into the ZONE is not penalised for contact | Hanging, the robot reaches about 4 to 8 past the zone edge (`geometry.py`, assumed layout), so may lose protection unless both have LEVEL 2 or 3 | note |
| 10.5.3, pp65-66 (credit) | LEVEL 2: fully supported by RUNGS | 2.5 or more off the floor, 1.8 from barrier; a tall SAMPLE pile could touch | pass |

**Verdict:** fixable. The first pass's main faults are dealt with. The new intake claw breaks the 18 limit unless its start angle is set and held.

**Most likely inspection failure or penalty:** the robot fails sizing because the intake claw sits level or droops to the wrong angle at the start (R101, p93).

**Missing information:**
- Intake claw length, pitch angle at start and what holds it
- Physical end stop and re-zero method for the intake slide
- Sign width, switch label and clearance
- CLIP shape and how far the lift can pull down
- Wall height, RUNG and barrier positions
