# Rules inspection: baskets-then-specimens (second pass, changed concept)

Checked against `games/intothedeep/manual`, `concept.md`, `concept.json`, `layout.md`, `layout.json` and `clashes.json`. There is no real CAD; the layout has 95 assumed sizes among 169 parts. Legality only.

## What happened to the first-pass findings

| First finding | Now |
|---|---|
| 1. Start length, intake claw (R101) | Claw pose is now stated, so that part is fixed. **The robot still does not fit: the layout finds 20.09 in** (below) |
| 2. Slide tops past the wall at the HIGH BASKET (G413) | **Fixed at the basket** (vertical lift; hooks inside the corner). A smaller version appears at the wall pickup |
| 3. OBSERVATION ZONE (G419, G432) | Stated as a driver habit. Acceptable; it depends on the drivers |
| 4. CHASSIS outside at the hang (G420) | **Mostly fixed**: rear face 16.15. With the RUNG at its low estimate the rear bumpers are 0.1 in inside (concept says 0.05) |
| Start hold (R102), battery, switch, signs, wiring, sharp edges, power-off removal, servo | Mostly answered; see the table |

## Open problems

1. **Start length (R101, p93): fails as drawn.** The concept starts with the intake run out 2.8 in (pitch axis u 9.7). The layout puts the slide front at u 17.64 and the hooks at u -2.45: 20.09 in against 18. It does not depend on the hooks: from the rear bumpers (u -1.5) it is still 19.14. It rests on the 11.3 in retracted slide (the concept's own sourced length; its section and mount are assumed) and on the start position the concept chose. `concept.json` still says 17.5.
   - A likely fix, from my arithmetic and not a modeled pose: start with the slide fully retracted (axis u 6.9). The front is then the frame at u 15.0, giving 17.45 in, a 0.55 in margin. A rough box check of the claw parts against the tray, arm boxes and gears showed only a jaw grazing a tray wall. It needs modeling as a pose.
2. **Hooks past the wall at the wall pickup (G413, p81).** Hooks reach 0.95 in behind the bumpers. Backed flush to the wall at pivot 7 they overhang the wall face at about z 19.5. "Nothing crosses the wall plane" is checked only at the basket. Nothing is contacted if the wall is lower than the hooks (12 in assumed) and the rail is wider than the overhang (not given).
3. **Tray and second piece (G410, p80).** A piece in the tray counts as held. The lock is stated only for "while the arm holds", and nothing senses the tray. After an Undo or a missed pickup from the tray, Collect could take a second piece. Keep the intake locked until the tray is known empty.
4. **Main switch above a wheel (R609, p108-109).** The layout puts it about 0.2 in above the front left wheel. The manual's note gives "immediately adjacent to moving COMPONENTS" as not quickly accessible. The switch size and place are assumed; move it.

## Findings

| Rule | Page | Requires | Concept now | Result |
|---|---|---|---|---|
| R101, G303.H | 93, 77 | Start within 18 in cube; preload may stick out | 17 wide, 17.4 high; 20.09 long in the layout | **fail** (item 1) |
| R102, G303.K | 93, 77 | Holds itself, powered off or by INIT; motionless | Gravity, friction, INIT servo | **pass** on description |
| R104, G418 | 94-95, 83 | Within 20 x 42 in after start; software limits allowed; no height limit | 38.89 long in the layout (concept 36.3); 55.5 high | **pass**, on software: the bought slide's full 27.4 in would exceed 42. The intake has no home switch stated; demonstrate the limit |
| R501, R503 | 104, 105 | Listed motors; 8 motors, 12 servos at most | 8 HD Hex, 6 servos | **pass**; no motor spare to add |
| R502 | 104-105 | 8 W, 4 A at 6 V | REV-41-3334 | **pass** (settled in `inventory_check.md`; bring REV's spec page) |
| R505, R506, R701 | 106, 113 | Approved ports; one Control Hub, one added Expansion Hub | As required | **pass** |
| R306, R307, R301 | 98-99 | Bought mechanisms single-DoF, not game-specific | Three linear slide kits, cut plate | **pass** |
| R601, R610 | 107, 109 | Approved battery with 20 A fuse | REV-31-1302; spare holder | **pass** |
| R606 | 108 | Secured; protected from robots | Low at rear, strapped | **can't tell**: rear cover not drawn |
| R609 | 108-109 | Approved switch, accessible, labelled | REV-31-1387, left side | **risk** (item 4); label not drawn |
| R611, R612, R615, R616 | 109-111 | Frame isolated, inspectable, wire size and colour | Stated; arm motor and sensor cables have no part number | **can't tell** until the cables are chosen |
| R711, R612 | 115, 110 | Controller lights visible for inspection | Layout stacks the Expansion Hub 0.1 in above the Control Hub, webcam on top | **risk**: show the lights can be seen |
| R714, R715, R901, R904 | 117-119 | UVC webcam; approved Driver Hub and gamepads | C270, REV-31-1596, REV-31-2983 | **pass** |
| R401-R403 | 100-103 | Two 6.5 x 2.5 in signs, visible, solid red or blue with white numbers | Both sides, outside the lift, z 2.5 to 5 (assumed) | **pass** on size and place; colour and numbers not stated (white sheet bought) |
| R202, R206 | 97-98 | No sharp edges or damage | Rounded hooks | **pass** (fixed) |
| R204 | 98 | Removable with power off | Two people lift 14 kg about 1 in | **pass** (hook lip about 0.8 in, assumed) |
| R207, R608, R801 | 98, 108, 118 | No air; limited stored energy | None | **pass** |
| G303.E, F, I | 77 | Outside both zones, touching the alliance wall, one preload | Stated | **pass** |
| G403, G405 | 78-79 | AUTO ends; nothing moves under power in transition | Stated; INIT moves nothing | **pass** |
| G406 | 79 | No driver control after buzzer | Hold-to-run pull, pawl | **pass** |
| G404 | 78 | No AUTO interference across the field | Own basket, marks, RUNG | **pass** if the path stays on our half |
| G410 | 80 | One piece at a time | Tray hand-over, intake lock | **risk** (item 3, and picking from the pile) |
| G411 | 81 | Momentary control of opponent pieces only | Claw opens automatically | **pass** |
| G408, G412, G417 | 79-82 | No ejecting, de-scoring, launching | Drops only | **pass** |
| G413 | 81 | No contact outside the FIELD | Basket clear; hooks at wall pickup | **risk** (item 2) |
| G416 | 82 | No grabbing field parts except own RUNGS and pieces | Pads push the CHAMBER; hooks rest on own RUNGS | **pass**; hooks stick out rearward, keep them off other field parts |
| G419, G430-G432 | 83, 88-89 | Keep apart from the HUMAN PLAYER; SPECIMENS may hang on the zone's adjacent wall (p55) | As stated | **pass** if the drivers do it; whether an extension alone is "in" the zone is not given |
| G420, 10.5.3 B | 83, 65 | Ascent starts with CHASSIS outside the zone | Rear face 16.15 | **pass**, small risk; measure the RUNG |
| 10.5.3 LEVEL 1, 2 | 65-66 | Touch LOW RUNG; supported only by RUNGS | Hooks rest; 3.8 to 4.1 in up | **pass** as modeled (2D, untested) |
| G427 and contact rules | 85-86 | Stay off protected opponents | Nothing forces contact | **pass**; driver's job |

**Verdict:** fixable. As drawn it is illegal at the start (R101); retracting the intake at the start appears to cure it.

**Most likely inspection failure or penalty:** the robot measures about 20 in long at the start because the intake slide is run out to u 17.64 (R101).

**Missing information:**
- A legal start pose modeled with the intake retracted, including jaws, signs and wires
- How the tray is known to be empty
- Wall height and rail width; hook height at the wall
- Intake slide section and mounting (the sketch's 2.35 in section does not fit under the crossbar)
- Cable part numbers, switch label, battery cover, Control Hub light visibility, sign colours
