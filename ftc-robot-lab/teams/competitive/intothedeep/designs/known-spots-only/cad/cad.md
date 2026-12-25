# known-spots-only: arm, wrist and claw

**What it is.** A 3 mm aluminium cross plate (425 g, computed) on the two slide carriages; two printed cheeks holding a Core Hex, 10T:40T #25 chain and a 5 mm hex pivot; an arm of owned 15 mm extrusion (cut 222 mm); a one-servo wrist with two end stops; a claw with two geared jaws on one servo. 14 printed parts, 244 g, 9.4 h (PrusaSlicer). M3 everywhere, M4 x 5 into the carriages. On a bench, screw the plate upright to a board through its carriage holes.

**Presets** (computed; lift in inches). Wrist stop A: claw down at FLOOR, level at BASKET. Stop B: claw level at WALL and CHAMBER.

| Pose | Start | FLOOR, zone | WALL (lifted) | CHAMBER (snapped) | BASKET | HANG UP |
|---|---|---|---|---|---|---|
| Arm, wrist | -41, A | -41, A | -46.6, B | -46.6, B | +50, A | +90, A |
| Lift | 1.2 | 0.3 | 6.2 (10.2) | 22.9 (19.9) | 27.1 of 27.4 | 15 |

**Assembly**
1. Fit all inserts. Motor on the right cheek (2 M3 x 10, from inside), then the tensioner. Sensor on the left cheek's shelf.
2. Nuts into the extrusion slots (2 top and 2 left at the root; 2 top, 1 bottom at the wrist). Fit the arm hub and wrist bracket. 40T to the hub (3 M3 x 16).
3. Wrist servo into its frame, frame onto the bracket.
4. Claw: servo under the base, horn on the spline, driven jaw on the horn, then the idle jaw (gears closed, servo at its closed position), then the lips. Wrist horn onto the right ear; horn onto the wrist servo (centre screw through the ear); left pivot screw; stop screw.
5. Pivot shaft through bearing, cheek, hub, 40T, spacer, cheek; collar outside each cheek. Drive shaft through collar, left cheek bearing, collar, spacer, 10T, spacer, into the motor. Chain on. Cheeks to the plate (4 M3 x 8 from behind).
6. Plate to carriages (8 M4 x 5). Set the tensioner. Run the cables.

**Fits and ratios.** Chain 54 links, centres 86.8 mm, 4:1, stall 12.8 Nm; holds about 43 N at the claw at CHAMBER (computed). Gears module 1.5, 16T:16T; jaws swing 17 degrees (2.5 in opening), squeeze 0.45 mm a side. M3 clearance 3.4, insert hole 4.0 x 4, hex bore 5.1, bearing seat 9.1. The sprocket screws to the hub, so the shaft carries no drive torque. The wrist pivot and idle jaw turn on M3 screws: about 0.02 W, so no bearing.

**Cables.** Servo leads go through the claw base tie holes, round the wrist with slack, along the extrusion slot, through a loop at the pivot, the left cheek and plate tie holes, then down. Each servo needs **two** 36 in extensions (the whole 4-pack). The motor and sensor need leads of about 1.2 m.

**Changed from the concept**
- **CHAMBER is arm down, lift 22.9**, not arm up at 9.6. The pipe pushes the claw up. Arm up, only the servo would resist it; arm down, the end stop does. No arm swing between WALL and CHAMBER; about 17 in more lift travel.
- **SPECIMEN hangs upright, CLIP on the end face** (Figure 9-13, 9-14), gripped below the CLIP, lips on the 0.25 in beside it. The layout's CLIP-underneath cannot hook a pipe. The HUMAN PLAYER must build it this way and hang it loosely on the wall, not snap it on.
- Arm 276 mm to a wrist axis 72 mm behind the claw centre, not 15 in to the claw. Level claw still at u = 15.3. FLOOR is now at u = 13.3, just inside the front opening.
- Lips stand 45.5 mm above the grip centre, so they clear a SAMPLE picked at its middle.
- Start lift 1.2: claw clear of the tiles, 17.3 in high. BASKET arm 50 degrees, claw at u = 14.8.

**Needed from other modules.** Hooks stay at 75 to 78 mm off centre on the plate's back; latch room 100 to 134 mm left, z 192 to 222 (the carriage screws are at 144). Open jaws hit the side decks between lift 2 and 3.5: give 47 mm each side of centre, or software opens only below 2. Stubs: tips at u = 16.2 for WALL; CHAMBER needs the pipe 0.5 in beyond the face they touch. A second aluminium plate is needed for hooks and brackets. Horns REV-41-1820 and 1828 are not in parts.csv or prices.csv.

**Measure before printing.** CLIP on a SAMPLE (my outline is read off the figure); wall height (12.25) and top shape (1 in round), both assumed; pipe-to-barrier; horn holes; carriage holes; chain width (8, assumed); inserts.

**Worries.** CLIP force is unknown: at 30 N the wrist stop screw takes about 230 N in PETG, at 49 N about 375 N. Wrist and claw servo torque is not on file. BASKET drive-in passes the claw servo about 4 mm over the near lip. Jaw and ear gaps are 0.35 mm. Slides, hooks and chassis are drawn roughly. The slides' true depth (60 mm) has not been checked against the climb.

**Neighbours left out:** lift couplers, motor plugs, pulleys, idlers and base brackets; drive axles; signs; switch; lift sensor; latch parts (a room box instead); barrier and RUNGS.
