# Rules check: stock-the-flowers (BIOBUZZ manual TU12)

**Scope.** Checked from `concept.md`, `concept.json`, `sketch.svg` and the manual text. No CAD or hardware was checked. Page numbers are manual pages.

## The one failure as drawn: length during the lift

The concept gives 23.7 in. at mid-lift. That figure stops at the hopper lip, but the sketch draws the V fork 8 px (0.5 in.) past the lip, fixed to the hopper.

- Rearmost point, deployed roller: x = 196.4 px.
- Lowered fork tip: 514.4 + 8 = 522.4 px. A level four-bar carries it a further 61 px forward mid-swing, to about 583.4 px.
- Length: (583.4 - 196.4) / 16 = **24.2 in.**, over the 24 in. limit (R105.A). Width is 16 in., so the robot cannot be turned to fit the 18 x 24 box.

The concept also states no stop for the deployed intake. From the drawn pivot, a roller that swings down to level with it would reach about 0.35 in. further back (about 24.5 in.). R105.B needs a physical limit.

Possible fix: remove at least 0.2 in., plus a build margin, from the fork, links or intake reach, and give the intake a hard stop. Then recheck that the lip still passes the FLOWER ring's inner edge (drawn margin 0.3 in.).

## Findings

| Rule, page | Requirement | What the concept does | Result |
|---|---|---|---|
| R102, p.119 | Start within 18 x 18 x 18 in.; pre-loads may stick out | 16 x 17.8 x 13.5; 0.2 in. length margin | pass (tight) |
| R103, p.119 | Self-supported in start position | Latch pin holds intake; hard stop on lift | pass |
| R105.A, pp.120-122 | Within 18 x 24 x 29 in. after start | 24.2 in. long mid-lift (above); 27.3 in. high is within 29 | **fail** |
| R105.B, p.120 | Limits held without software | Lift has stops at both ends; no intake stop stated | can't tell |
| R105.C, p.120; R201.E, pp.122-123 | No deliberately detached parts; nothing comes loose | First lift pulls a latch pin; not said that it stays tied on. Rubber bands must be secured | can't tell |
| R201.B, p.122 | No sharp protrusions | TPU rake prongs, printed fork | pass if ends are rounded |
| R203, p.123 | Elements and robot removable unpowered | Open-topped hopper; lift moved by hand (assumed it back-drives) | pass |
| R301, R303, p.124 | No bought task mechanisms; bought parts single DoF | Printed mechanisms; bought motors, gearboxes, omni wheels | pass |
| R401-R403, pp.126-128 | Two signs, 6.5 x 2.5 in. min, 90 degrees or more apart, on structure | "2 sign plates"; size and position not given | can't tell |
| R501, p.129 | Listed motors only | REV-41-1600 kit; the listed motor is HD Hex REV-41-1291, allowed with or without gearbox | pass |
| R502, p.130 | Servo 8 W and 4 A or less at 6 V, works on its supply | REV-41-3334 is not among the manual's examples (REV-41-1097 is); no specs given | can't tell |
| R503, p.131 | 8 motors, 8 servos max | 4 motors, 1 servo | pass |
| R505, p.131 | Actuators run from approved devices | Control Hub, if not owned; 4 motor ports used | pass |
| R601, R603, pp.132-133 | One listed battery, listed main switch | "Battery, switch" with no part numbers | can't tell |
| G304.C, D, G, p.102 | Touch wall, clear of FLOWER, 4 pre-loaded POLLEN | Starts off the wall with 4 in the hopper | pass |
| G402, p.104 | Don't disrupt opponent's AUTO | Leaves wall and parks | pass |
| G407, p.106 | Control no more than 4 elements | Holds 4; a fifth sits on the ramp, which is CONTROL. No sensor or block; driver counts and reverses | **risk** |
| G408, pp.106-107 | No CONTROL of opponent NECTAR | Intake takes either colour; driver must avoid | risk |
| G409, p.107 | Don't catch spill from a TIPPED HIVE | Open-topped hopper, no guard; no plan to wait under the HIVE | risk (low) |
| G410, p.107; 10.5.2 note, p.86 | No NECTAR in a FLOWER before the last 60 s (MAJOR FOUL each) | NECTAR collected and placed after 1:00 | pass |
| 10.5.2 note, p.86, against G410, p.107 | The note says FLOWER scoring cannot begin until one minute remains and earlier achievements are "subject to penalties"; G410 names only NECTAR | Places and stocks POLLEN in the first TELEOP minute | **risk** (manual unclear; ask the Q&A) |
| G415, p.109 | No grabbing or entangling field elements; wrapping partly around a FLOWER is allowed | V fork touches the ring | pass |
| G416, p.109 | R105 holds during the match | Same 24.2 in. as above, on every lift; MAJOR FOUL per instance if STRATEGIC | **fail** |
| G418, p.110 | In at the top only; only POLLEN out, at the bottom | Gate feeds the top ring; rake pulls POLLEN from the bottom opening (p.70). Nothing stops the prongs dragging a low NECTAR out | pass for POLLEN; risk for NECTAR |
| R201, G406, pp.105, 122 | Don't damage elements or field | Flexible flap roller, TPU prongs | pass |

The HIVE is not a target of this design (G417, p.109): accidental frame bumps are the only exposure.

**Verdict:** fixable.

**Most likely inspection failure or penalty:** the robot measures about 24.2 in. long at mid-lift with the intake down, over the 24 in. expansion limit (R105.A).

**Missing information:**

- Exact fork reach past the lip, and the intake's deployed hard stop.
- Whether the latch pin stays attached to the robot.
- Robot sign size and positions.
- Servo specs at 6 V (or its pre-approval), and battery and switch part numbers.
- What prevents a fifth element from staying on the ramp.
- Official answer on POLLEN in a FLOWER before the last 60 s.
