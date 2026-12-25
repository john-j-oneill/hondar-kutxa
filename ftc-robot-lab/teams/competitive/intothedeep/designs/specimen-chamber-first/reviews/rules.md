# Rules inspection: specimen-chamber-first (INTO THE DEEP)

Checked `concept.md`, `concept.json` and `sketch.svg` against the manual. Nothing fails outright. Most passes rest on assumed, undrawn dimensions.

## Fix before building

1. **Second SAMPLE in the intake (G410, p80).** The mouth is 4.2 wide and a SAMPLE is 1.5 wide, so two lying lengthwise fit side by side. Momentary excess is excused only while collecting in the SUBMERSIBLE. Add a physical one-piece stop or a way to detect and eject the second.
2. **Starting length (R101, p93).** The table says 17 (13 chassis + 4 claw). The sketch draws the claw 5 ahead of the front face, 18.0 in all. That is the limit with no margin. Draw the true length and keep spare.
3. **Getting it off the RUNG unpowered (R204, p98).** The tongues cannot rotate up. Show how two people lift the hanging robot off the HIGH RUNG, past tongues and hooks, with power off.
4. **Climb start (G420, p83).** "Rear wheels touching the barrier" must leave the whole CHASSIS outside the SUBMERSIBLE ZONE while the hooks still reach the RUNG. Both depend on unmeasured positions.

## Findings

| Rule, page | Requirement | Concept | Result |
|---|---|---|---|
| R101, p93 | Start inside 18 x 18 x 18; preload may stick out | 16 x 17 x 16.5 stated; sketch gives 18.0 long | risk |
| R102, p93 | Self-supported, by mechanics or an initialized OpMode | Holding of lift, arm, intake and links at start not stated; powered holding is allowed | pass |
| R103, p94 | No weight limit | 11 to 12 kg | pass |
| R104 p94, G418 p83 | 20 x 42 horizontal limit, also while tilted | 29.7 x 16; intake limited by slide travel plus soft limit | pass |
| R201-R203, p97 | No floor damage, sharp edges or entanglement | Mecanum; hooks, tongues, strings and cut plates not detailed | can't tell |
| R204, p98 | Pieces and FIELD removable unpowered | Pieces pull free (assumed); removal from RUNG not described | risk |
| R206 p98, G409 p80 | No damage to SCORING ELEMENTS | Flap roller, TPU pads, claw | pass |
| R207, p98 | No pneumatics | None | pass |
| R304, p99 | No SCORING ELEMENTS or replicas as parts | None | pass |
| R306, R307, p99 | No COTS task mechanisms; COTS is single DoF | Slide kits (a listed example), mecanum set; claw and climber team-built | pass |
| R401-R403, pp100-102 | Two signs, 6.5 x 2.5, 90 degrees or more apart, visible | "Sign faces" on side plates; size, position and blocking by slides not shown | can't tell |
| R501, p104 | Listed motors | HD Hex (REV-41-1600 kit; the manual lists the motor as REV-41-1291) | pass |
| R502, p104 | Servo at most 8 W and 4 A at 6 V | REV-41-3334 is not among the examples; 2.5 W, 2.1 A from the concept; keep the datasheet | pass |
| R503, p105 | 8 motors, 12 servos | 7 and 5 | pass |
| R504 C, p106 | Manufacturer's servo programming allowed | Continuous mode by programmer | pass |
| R505 p106, R701 p113 | Approved regulators; one controller, at most one added Expansion Hub | Control Hub and Expansion Hub. The p105 note gives 2 A per servo port pair: put the two hook servos on separate pairs | pass |
| R601 p107, R609 p108 | One approved battery, 20 A fuse, approved switch, labelled and reachable | REV-31-1302 is owned (parts.csv); switch part and location not given | can't tell |
| R608, p108 | Stored energy only from gravity or deformation | Elastic link stops, sprung tongues | pass |
| R612 p110, R711 p115 | Electronics and controller viewable | "Under the rear ramp line"; access not shown | can't tell |
| R615, R616, p111 | Wire size and colour | Not drawn | can't tell |
| R715, p117 | UVC webcam or allowed vision device | "USB webcam", no part | can't tell |
| G303, p77 | Legal start: on the wall, outside NET and OBSERVATION ZONES, one preload | Preload SPECIMEN in claw; start spot not given | pass |
| G403 p78, G405 p79 | AUTO OpMode ends; no powered motion in transition | Not stated; watch servos twitching at TeleOp INIT | can't tell |
| G404, p78 | No interference on the opponent half in AUTO | Hang own preload, park | pass |
| G406, p79 | Drivers stop at the end | Rests on tongues without power | pass |
| G410, p80 | One SAMPLE or SPECIMEN | 4.2 mouth; claw interlock relies on one sensor; intake is also used as a feeler while the claw holds a SPECIMEN, so the roller must be off | risk |
| G411, p81 | Opponent pieces only momentarily (under about 3 s, p67) | Colour check and auto-eject | pass |
| G412, p81 | No de-scoring opponent pieces | Works from own CHAMBER side; intake reaches 16.7 | pass |
| G413 A, p81 | Robot and held pieces touch nothing outside the FIELD | Wall pickup: a hung CLIP may lie over the wall's outer side; wall and claw path not measured | risk |
| G416, p82 | No grabbing or attaching except SCORING ELEMENTS and own RUNGS; hanging SPECIMENS is allowed | Hooks on RUNGS; contact only with barrier. Claw or arm must not catch the CHAMBER on pull-down | pass |
| G417 p82, G408 p79 | No launching or ejecting from the FIELD | Sets pieces down; short reverse eject | pass |
| G419 p83, G432 p89 | Robot and HUMAN PLAYER not in the zone together | Plans work between visits; depends on drive team timing, AUTO park included | risk |
| G420, p83 | Start ASCENT with CHASSIS outside the ZONE (later swinging in is allowed, p66) | Stated outside; clearance not shown | risk |
| G427, p86 | No contact with opponents in their ASCENT ZONE, last 30 s | Climbs on own face, intake retracted | pass |
| 10.5.3 C, p65 (credit, not a foul) | For LEVEL 3, no HIGH RUNG contact while on the TILES | Hooks reach the HIGH RUNG only after leaving the floor | pass |
| G431, p88; p59 | HUMAN PLAYER handles pieces in the zone; robots return SAMPLES there | Robot delivers to the floor; HUMAN PLAYER clips and hangs | pass |

**Verdict:** fixable. No rule is failed as described, but the intake and starting length need design margin and several items are undrawn.

**Most likely inspection failure or penalty:** the roller intake carries two SAMPLES out of the SUBMERSIBLE and draws a MINOR FOUL (G410).

**Missing information:**
- Dimensioned starting configuration, including claw and arm
- Intake tray width and depth, and what stops a second SAMPLE
- How the hanging robot is removed unpowered
- Measured RUNG, barrier and wall positions against hooks and claw
- ROBOT SIGN placement
- Switch, fuse, wiring, hub access and webcam part
