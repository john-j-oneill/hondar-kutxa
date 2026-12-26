# hive-tips: intake and lift (stage 4 CAD, round 4)

**What it is.** The path of one POLLEN from the FLOWER opening to the S1 gate, on a bench stand: grip wheel and intake shaft, #25 chain lift with six flights, transfer ramp, magazine column with side port, S1 blade, nose colour sensor, the side door and its stop. Launcher, drive, deck and electronics are field parts where they meet it. Source: `model.py`.

**Status.** Fast run and full run (with slicing) both report `0 problems`: 202 parts, 37 poses, 56 printed parts, 2001 g, 67 h (PrusaSlicer, rough). Open items are listed below. Not all of them are closed, so this is not a finished mechanism.

**How it goes together, in order.**
1. Bench: board (stand-in), base plates A and B on posts, bolted to the board with M3 into the board. Base B has a relief under the bottom flight's lowest swing.
2. Intake: Core Hex with an inboard and outboard bearing block; motor flanges clamp both faces of the motor, two M3 tapped into each face. Grip wheel and sprocket on the 5 mm shaft between collars.
3. Lift bottom: tall inboard block (four M3 into the board, with feet), outboard block with a standoff to the +Y plate. Chain 2 from the intake sprocket; the intake outboard block is slotted for tension.
4. Lift top: inboard block (bearing and ramp) and outboard block with bearings at y 4.9 and 6.9; six M3 from the +Y plate into inserts.
5. Side plates: +Y and -Y, each two halves with a splice bar on the +Y side; feet bolted to the board.
6. Magazine: side walls, rear and front walls, bracket from wall R into the -Y plate (two inserts).
7. S1: servo on a shelf bar bolted to the -Y plate, its ears on bosses (two M3 each); horn; crank arm on the horn with a boss and one screw; pin rides in the blade tab's slot.
8. Floor: two rails each side of the chain slot, joined by a bridge under the slot with two M3 x 20.

**Key fits and ratios.** Bearing seat 8.8 mm (bearing OD 9.0; seat as long as the bearing); shaft clearance bore 5.9 mm through each block; M3 clearance 3.6 mm; insert hole 4.2 mm (insert OD assumed); collar bore = shaft. Chain pitch radius 0.6 in on 15T (1.2 in pitch dia). Grip 3.8 in/s, lift 1.2x. Crank radius 2.55 in: 3.6 in of blade travel between 135 and 225 deg.

**Changes from the concept, and what the rest of the robot must follow.**
- **Chassis edge moved from x 3.0 to x 1.2** (deck plate and side rail L, field parts). The return flights and bottom wrap sweep down past x 1.2 at z 3.0 to 3.3. The rest of the robot must leave that corner clear.
- **Servo and crank moved outboard**: hub at (8.0, -3.6, z 6.1) in layout, 1.1 in further out than round 3 (6.9), so the arm clears the blade.
- **Flights have no screws.** Each foot is press-fitted 0.03 in onto the chain's outer face. A nut on the inside of the chain would hit the sprocket on the wrap. The bottom wrap flight rides on a bought chain ring (half a ring, radius 0.5 to 0.7 in) on each sprocket.
- **Floor bridge and rail tabs**: the right-hand rails are held by knuckle tabs and a bridge to the left-hand rails, so the door, hinge pins and rails are one assembly.
- **Ball positions** are set on the carry strand's face (strand top, normal 0.7 in) and the flight it's pushed by, not at fixed points.
- **Print orientations** (`up`) for eight parts were searched over the 64 axis-aligned turns, taking the one with least flat underside in the air.

**Review answers (one line each).**

*structures.md*
1. Top block to +Y plate, two M3 weakest: fixed in part: six M3 into inserts (was two), and the top shaft is also carried by an inboard bearing. The load case is not re-run; open.
2. Top shaft cantilever: fixed in CAD: bearings at y 3.175 (inboard of the sprocket), 4.9 and 6.9. The 1 N m current cap is software, not coded; open.
3. Intake shaft under grip pinch: fixed in CAD: inboard bearing moved to y 2.875. The current cap is software; open.
4. Lift bottom shaft SF 0.44: open. Needs the 1 N m current cap in software; no CAD fix here.
5. Inboard tall block pull-out: fixed (four M3 into the board, each with a foot).
6. Parts that only touch: servo shelf now screwed to the -Y plate (two inserts) and the servo ears on bosses (two M3); magazine bracket screwed (two inserts); outboard standoff has two screws in x and z (not stacked); the ramp is part of the inboard top block, which has no separate fastener (open).

*assembly.md*
1. Screw names vs stacks: fixed. Each length is computed from its stack; `wrong_screws` passes.
2. Intake motor cradle from under the board: fixed. Flanges on both motor faces, tapped into the motor. No screw comes from under the board.
3. Intake and lift-bottom shafts vs outboard bearings: fixed. Both shafts end at y 7.315, past the bearing.
4. Bearing seats 9.0 mm and insert holes 3.6 mm: fixed. Seats 8.8 mm; insert holes 4.2 mm (insert OD assumed; measure).
5. Top block nuts behind the sprocket: fixed. Inserts in the outboard block, screws from the +Y plate, no nuts.
6. -Y flange screws miss the flange: fixed. The foot is outboard of the plate and the screws sit in it (y -6.55).
7. Screw heads and nuts floating: fixed in `fasten()` (heads on the outer face, nuts on the far face). Flights no longer have screws.
8. Wiring, battery and switch not in CAD: open. Not modelled; cable paths not checked.

*mechanism.md*
1. S1 crank arm hits blade plate: fixed. Hub, horn and pin moved 1.1 in outboard (6.9 to 8.0); arm raised 0.2 in over the horn screw; slot 1.2 in long. Swept 135 to 225 deg in 3-deg steps: clear. The blade grazes the rear wall (0.46 mm3, sliding contact).
2. Top hand-over misses the transfer ramp: open. The ramp sits at about 168 deg and 2.1 in from the top sprocket, inside the flight sweep, so it cannot be widened into the flight band (y 3.55 to 4.45). The ball lane (y 4.0) lies outside the ramp (y 1.5 to 3.6). Needs a re-layout of the ramp or the lane, and a drop test.
3. Fifth ball and shared Core Hex stall: open. Count stays in software; no slip link or spring flap added yet.
4. Lower runs hitting chassis, deck and FLOWER: fixed in CAD: chassis edge moved to x 1.2 (see changes). Flights swept at 0.5 in steps (all six): clear. Carry flight 1 is 0.44 mm from the FLOWER tube.
5. Wrap flights touching sprocket teeth, no fastener: fixed by design: no inward nut; the wrap flight is press-fitted to a chain ring. The press fit is the weakest joint in the mechanism; open until tested.
6. Bearing seats and screw lengths: fixed (8.8 mm seats; lengths computed from stacks).

**Still open (plain).**
- The top hand-over (ramp) fails the drop check by design (finding 2 above). The ball is not carried onto the ramp, so the ball path breaks at that step.
- Every flight is press-fitted, not screwed: the joint is not a buyable fastener. Needs an attachment link or a clip that the chain's rollers can take.
- The top inboard block with its ramp has 119 mm2 of flat underside in the air (the only support note). Split the ramp off with a screw joint.
- The top inboard block is held only by its press-fit bearing; no bracket to the lift rail.
- The ramp bracket has no fastener of its own.
- Current caps (1 N m) for lift and intake are assumed and not coded; SF on the lift bottom shaft is 0.44 without them.
- Fifth ball, wiring, battery and switch: open.
- The rail-to-deck clash is fixed in the field-part drawing only; the chassis itself must be checked.
- Screws drawn in clearance holes (3.6 mm) and tapped into plastic: the printed holes for tapping are not drawn at 2.5 mm; the model shows the screw in clearance, not threaded.

**Sizes to measure before printing.** #25 chain width (6.35 mm assumed) and roller diameter (ring radius 0.5 to 0.7 in assumed). POLLEN diameter per ball (2.65 to 2.95 in assumed). Heat-set insert OD and length (4.2 mm and 6 mm assumed). REV-41-1326 bore (5.9 mm assumed). Servo ear holes and horn hole positions (library STEP).

**Buy (not in the kit).** M3 x 16: 2 (splice bar); M3 x 20: 2 (floor bridge); M3 x 35: 10 (board feet, bench only); heat-set M3 inserts: 18. The FIT0224 kit covers M3 x 8 (38), x 10 (2), x 12 (1) and the two splice-bar nuts.

**Bench stand.** 13 printed parts (base plates A and B and 11 posts): 242 g, 12% of the print, 410 min of 4014 min (10%). The board is a field part, not printed. The posts and base plates have no fasteners and sit on the board by contact only (bench only; open).

Script, full run, last lines: `202 parts, 37 poses {'printed_parts': 56, 'grams': 2001, 'hours': 66.9}`; `an OK entry excuses 61 mm3 between parts that move apart: lift return strand (#25 chain) / lift flight wrap, sweep 11` (the press fit of the wrap flight, sliding along the return run); `supports: top inboard block with transfer ramp has 119 mm2 of flat underside in the air`; `0 problems`.
