# Rules inspection: known-spots-only (second pass, fixed tower and LEVEL 2)

Legality only. Checked `concept.md`, `concept.json`, `layout.md`, `layout.json`, `clashes.json`, `geometry.py` (re-run), `flight.json`, the manual text and the servo ruling in `inventory_check.md`. Page numbers are manual pages. "Modeled size" means a size the modeler assumed, so the result rests on it.

## What happened to the first-pass findings

| Finding | Now |
|---|---|
| Wall stubs on the tiles voided LEVEL 3 (10.5.3 C i) | **Gone.** LEVEL 3 is dropped. Stubs end well clear of the tiles. They now clip the barrier during the lift (below) |
| Size limit held by software only (R104) | **Fixed.** Fixed tower and fixed arm length limit reach physically |
| No release with power off (R204) | **Fixed.** Open hooks lift off the rung by raising the robot 1.2 in; no latch release needed |
| Servo unproven (R502) | **Fixed.** Settled legal; bring the REV page |
| Sign places missing (R401) | **Fixed** for size and place; colour and number still not shown |
| Start height margin 0.15 (R101) | **Not fixed; the drawn start pose is now impossible** (below) |
| Claw past the wall (G413 A) | **Partly.** Jaws stop short; a held SPECIMEN does not in the model |
| HUMAN PLAYER protected only by the driver (G419, G432) | **Open.** An "out" call was added; nothing on the robot enforces it |
| Edges, switch, battery (R202, R601-R616) | **Mostly stated or placed**; label and wiring still to check |

## New since the change

**Start pose (R101, p93).** At the concept's arm -44 and lift 0.25 the jaws are 0.37 below the floor and the preload 0.42. Turning the arm to -42 instead makes the robot 18.27 long (fails). Raising the lift to 0.62 to 0.66 at -44 works in my run on `layout.json`: 17.89 long and 17.96 to 18.00 high, jaws on or above the floor. That leaves at most 0.04 of height and 0.11 of length. The preload must also be gripped a little higher. `concept.json` still says 17.6 x 17.6. The claw shape and so these margins are modeled sizes; a claw servo moved on top of the claw gives 18.69 (fails).

**LEVEL 2 against the barrier (10.5.3, p65).** In the rigid model the rear wheels reach 1.5 into the barrier (the concept says up to 1), the rear drive motors 0.95, and the stubs 0.24 late in the lift. The end pose is clear. If anything snags, the robot is not fully supported by the rung and scores no LEVEL 2. The barrier face position and motor mounting are modeled or picture-read.

## Findings

| Rule | Page | Requires | Concept does | Result |
|---|---|---|---|---|
| R101 | 93 | Start inside an 18 in cube; preload may stick out | As above; width 16.5. Wires and bolt heads not modeled | **fail** as written; **risk** after the lift change |
| R102 | 93 | Self-supported; powered holding allowed | Motors hold arm and lift | **pass** |
| R104, G418 | 94-95, 83 | All extension inside 20 x 42 in | My run: at most 22.9 long while scoring, 29 mid-climb | **pass** |
| R201, R207 | 97, 98 | Floor-safe traction; no air | Mecanum, no air | **pass** |
| R202, R203 | 97 | No sharp edges or hazards | "Cut edges filed and capped"; aluminium J hooks stick out 1.15 behind the chassis | **can't tell** until seen |
| R204 | 98 | Removable from FIELD quickly with power off | Lift off the rung by hand | **pass** |
| R206, G409 | 98, 80 | Don't damage pieces | Modeled claw lips overlap a centred SAMPLE by 0.07 | **pass**, if the lips don't gouge |
| R306, R307 | 99 | No bought game mechanisms; bought parts one degree of freedom | Slide kits, mecanum, couplers | **pass** |
| R401 | 100 | Two signs 6.5 x 2.5 in, 90 degrees or more apart, on the frame | Both side plates, between the wheels (in the layout) | **pass** |
| R402, R403 | 101-102 | Alliance colour and team number format | Only a sign sheet listed | **can't tell** |
| R501 | 104 | Listed motors only | HD Hex (label to be checked for REV-41-1291), Core Hex | **pass** |
| R502 | 104-105 | Servo power and current limits | 3 x REV-41-3334 | **pass** |
| R503, R505 | 105, 106 | 8 motors, 12 servos at most; approved power | 7 motors, 3 servos, two hubs | **pass** |
| R601, R610 | 107, 109 | One legal battery with fuse | REV-31-1302 | **pass** |
| R606 | 108 | Battery secure in any attitude, shielded | Strapped in a rear tray; rear guard not shown | **can't tell** |
| R609 | 108-109 | Listed switch, accessible, labelled | REV-31-1387 on left deck, about 1.2 from the wrist sweep at floor; label not shown | **pass** place; label **can't tell** |
| R611-R616 | 109-111 | Insulated, inspectable, sized, coloured wiring | Hubs visible on side decks; 18 AWG bought; no runs | **can't tell** |
| R701 | 113 | Control Hub plus at most one Expansion Hub | Both listed | **pass** |
| G303, p61 | 77, 61 | Legal preload, touching own wall, out of zones | One yellow preload; needs the start change above | **pass** |
| G405, G406 | 79 | No powered movement in transition or after the end | Latch pin holds the hang | **pass**, if the lift finishes before the buzzer |
| G410, G411 | 80-81 | One piece; no opponent colours | Single claw, known spots | **pass** |
| G413 A | 81 | Robot and held piece touch nothing outside the FIELD | Jaws stop 0.19 short. A SPECIMEN held long axis forward is 0.81 past the stub tips, over the wall if it is lower than the piece (12.25 modeled) | **risk** |
| G416 | 82 | No damage; grab or hang only from own RUNGS | Hangs on own LOW RUNG; wheels roll up the barrier; stubs lean on walls | **pass** |
| G417, G408 | 82, 79 | No launching or ejecting | Drops and placements | **pass** |
| G419, G431, G432 | 83, 88, 89 | Stay out while the HUMAN PLAYER is in the zone; player waits while a robot is in | Zone drop and wall pickup need the robot at or in the zone; driver only | **risk** |
| G420, 10.5.3 B | 83, 65 | CHASSIS outside the SUBMERSIBLE ZONE at the start of ascent | Rear face 0.5 beyond the rung, about 1.1 outside the zone (picture-read) | **pass** |
| 10.5.3 LEVEL 2 | 65 | Fully supported by the RUNGS at the end | End pose 3.1 up (2.6 in the layout), clear of the barrier; snag risk on the way | **risk** |
| G404 | 78 | No opponent interference in AUTO | Own half only | **pass** |

- **Verdict:** fixable
- **Most likely inspection failure or penalty:** the robot does not fit the 18 in cube, because the written start pose puts the claw through the floor and the legal one has almost no margin (R101, p93).
- **Missing information:** a corrected start pose with real claw and preload, checked for height and length with wires and fasteners; field wall height and how a SPECIMEN hangs on it; real barrier position against the climbing rear wheels, motors and stubs; a place for the claw servo; sign colour and number, switch label, battery guard and wiring.
