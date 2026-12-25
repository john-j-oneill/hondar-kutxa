# Rules inspection: baskets-then-specimens

Checked against `games/intothedeep/manual`. There is no CAD, so sizes are the concept's own numbers. Legality only.

No rule is failed outright. Four things need fixing or proving:

1. **Start length with the intake claw (R101).** The intake pitch axis is at u 14 and the grip 4.75 in beyond it. If the claw points forward at the start, the grip is at about u 18.75 and the jaws go further, which is over 18 in from the rear face. The concept claims 17 in but does not give the start pitch. State it, and hold it with a servo set at INIT (R102) or a hard stop.
2. **Slide tops at the HIGH BASKET (G413).** At carriage 41 the slide tops are at z 49.1 and the 13 degree lean puts their rear face about 2.4 in behind the robot's rear face. With the rear corners on both walls, the field there is about 6.1 to 6.8 in either side of the centre line, and the slides are 7.0 in out (my arithmetic from `geometry.py`: corner 8.5 in behind the rear edge). The tops would cross the wall plane by up to about 1 in. Contact with anything outside the FIELD is a violation. Wall height, rail width and the basket post position are not given.
3. **OBSERVATION ZONE (G419, G432).** The intake reaches into the zone to drop and pick up. The robot must not enter while the HUMAN PLAYER is in it, and the HUMAN PLAYER may not reach in while the robot is in it. The manual does not say whether an extension alone counts. This is a driver habit.
4. **Chassis outside at the start of the hang (G420).** The claimed 1.65 in clearance (15.4 against 13.75) rests on a RUNG position read off a picture.

## Findings

| Rule | Page | Requires | Concept | Result |
|---|---|---|---|---|
| R101, G303.H | 93, 77 | Start inside 18 x 18 x 18 in; a preload may stick out | 17 x 17 x 17.5; intake claw start pitch and signs not drawn | **can't tell** (item 1); height margin 0.5 in |
| R102 | 93 | Holds start shape itself, powered off or by INIT | Servos and a resting lift; not stated | **can't tell** |
| R104, G418 | 94-95, 83 | After start, stays within 20 x 42 in; software limits allowed; no height limit | 17 wide, about 30.5 long (arm rearward adds a few in); 49.5 high | **pass** on paper; show soft limits or end stops at inspection |
| R501 | 104 | Listed motors; any compatible gearbox | 7 HD Hex with UltraPlanetary (REV-41-1600) | **pass** |
| R502 | 104-105 | Servo at most 8 W and 4 A stall at 6 V | 8 REV-41-3334 | **can't tell**: need no-load speed and stall current from the maker (not in the files; only examples are listed in the manual) |
| R503 | 105 | At most 8 motors, 12 servos | 7 and 8 | **pass**. The note on servo current limits applies to the paired arm servos |
| R505, R701 | 106, 113 | Actuators on approved ports; Control Hub plus at most one Expansion Hub | Control Hub and one Expansion Hub | **pass** |
| R504, R506, R207, R801 | 106, 98, 118 | No modified actuators, solenoids or air | None described | **pass** |
| R601 | 107 | One approved 12 V battery, 20 A fuse | REV-31-1302, 20 A in-line fuse | **pass** |
| R606, R609 | 108-109 | Battery secured; approved switch, reachable, labelled | REV-31-1387; mounting places and label not given | **can't tell** |
| R611, R612, R615, R616, R711 | 109-115 | Frame isolated; hubs and wiring visible; wire size and colour | No wiring drawn | **can't tell** |
| R715, R901, R904 | 117-119 | UVC webcam; approved Driver Hub and gamepads | Logitech webcam, REV-31-1596, "approved gamepads" | **pass** |
| R301, R306, R307 | 98-99 | Raw stock may be cut; bought mechanisms single-DoF, not game-specific | Belt slide kits, intake slides, cut hook plate, printed parts | **pass** (intake slide part not chosen) |
| R401-R403 | 100-103 | Two 6.5 x 2.5 in signs, at least 90 degrees apart | "Side panels" | **can't tell**: size, visibility past the lift |
| R202, R206 | 97-98 | No sharp edges; do not damage pieces | Aluminium hooks, printed claws | **risk**: round the hook plate |
| R204 | 98 | Pieces and robot removable with power off | Claws, arm, pawl move by hand | **risk**: a hanging 12.5 kg robot loads the pawl; show it lifts straight off the hooks |
| R608 | 108 | Stored energy only from height or elastic parts | None described | **pass** |
| G303.E, F, I | 77 | Inside FIELD, outside NET and OBSERVATION ZONES, touching the alliance wall, one preload | Side wall, outside NET ZONE, one yellow preload | **pass**; also keep out of the OBSERVATION ZONE (not stated) |
| G403, G405 | 78-79 | AUTO ends in 30 s; no powered motion in transition | OpMode ends; nothing driven | **pass**; TELEOP INIT must not twitch the arm |
| G406, 10.5 | 79, 63 | No driver control after the buzzer | Ratchet holds, motors stop | **pass** |
| G404 | 78 | No AUTO interference on the opposing half | Own basket, marks, RUNG | **pass** if the path stays on our half |
| G410 | 80 | One SAMPLE or SPECIMEN; brief excess only while collecting in the SUBMERSIBLE | Intake locked while arm holds; no raking | **pass** (hand-over is one piece); **risk** of dragging a second from the pile |
| G411 | 81 | Only momentary control of opponent pieces | Colour sensor rejects | **pass** if rejection takes under about 3 s |
| G408, G417 | 79-82 | No ejecting or launching | Drops only | **pass** |
| G412 | 81 | No de-scoring the opponent | Own BASKETS and CHAMBERS | **pass** |
| G413 | 81 | Nothing contacts outside the FIELD | Basket deposit from the corner | **risk** (item 2) |
| G416 | 82 | No grabbing or hanging on field parts except own RUNGS and pieces | Wall and barrier contact, own RUNGS, chamber pushes | **pass**; hooks must never catch a CHAMBER or frame |
| G419, G431, G432 | 83, 88-89 | Keep apart from the HUMAN PLAYER and their pieces | Uses the zone | **risk** (item 3) |
| G420, 10.5.3 B | 83, 65 | Ascent starts with CHASSIS outside the SUBMERSIBLE ZONE | Rear face 15.4 from centre | **pass**, small risk (item 4) |
| 10.5.3, LEVEL 1 | 65 | Touching the LOW RUNG at period end | Claw rests on it, servos off | **pass** if it stays resting (untested) |
| 10.5.3, LEVEL 2 | 65-66 | Supported only by RUNGS; side contact with frame allowed | Hooks on HIGH, rear on LOW, 6.4 in up | **pass** as modelled; 2D, untested |
| G427 and other contact rules | 85-86 | Stay off protected opponents | Nothing in the design forces contact | **pass**; driver's job |

**Verdict:** legal (no rule failed as described; items 1 and 2 need checking in CAD).

**Most likely inspection failure or penalty:** the robot measures over 18 in at the start because of the intake claw or the signs, against a 17 x 17 x 17.5 in claim with no CAD (R101).

**Missing information:**
- Intake claw, wrist and arm angles at the start, and what holds each
- CAD envelope including jaws, signs and wires
- REV-41-3334 no-load speed and stall current
- Sign, battery, switch, hub and wiring positions
- Wall height, rail width and BASKET post position
- How the hung robot is taken down with power off
