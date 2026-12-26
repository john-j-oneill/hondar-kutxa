# hive-tips: intake and lift (stage 4 CAD)

**What it is.** The path of one POLLEN from the FLOWER opening to the S1 gate: grip wheel, intake shaft and chain drive, 57° chain lift with flights, transfer ramp, magazine column with side port, S1 blade, nose colour sensor. Launcher, drive, deck and electronics are field parts where they meet it. Source: `model.py`, 89 parts, 16 poses.

**How it goes together, in order.**
1. Intake: Core Hex (REV-41-1300) drives a 5 mm hex shaft (REV-41-1362, 7.7 in). Bearing block at y 0.9 in is the second support. 1 in grip wheel (REV-41-2150) on the chute centre plane y 4.0. 15T sprocket at y 5.75, outboard of the POLLEN path.
2. Chain 2 (15T to 15T, 3.175 in centres) drives the lift bottom shaft. That shaft has a bearing block each side (y 1.2 and 6.6).
3. Lift: #25 chain between 15T sprockets 12.8 in apart at 56.9°. Carry flights 1 to 3 at 4 in pitch, in a 3.6 in channel between the floor rails and the inner wall. Side door outboard, hinged on two knuckles.
4. Ramp at 26.6° into a side port (t 9.1 to 12.1). Column 3.15 x 3.15 in, 12 in long, at 45°. Top shaft: both bearings outboard, in one block.
5. S1: blade plate across the outlet with a slotted side tab. Crank pin on a printed 2.55 in crank arm, on a REV-41-1820 horn on a REV-41-3334 servo. The pin sweeps +/-45 deg, so the blade moves 3.6 in.

**Key fits and ratios.** Shaft bore 5.9 mm for a 5.77 mm hex (bore assumed); bearing seat 9.2 mm for a 9.0 mm bearing; door pin bore 6.0 mm for a 5.77 mm pin; other clearances 0.1 mm a side. Grip surface 3.8 in/s, chain 4.5 in/s: 1.2x, from pitch radius 0.6 in against grip radius 0.5 in (both 15T). Crank: 2 x 2.55 x sin 45 = 3.6 in. Column: four nominal POLLEN span 11.3 in of 12.1 in; four largest span 11.9 in.

**Smallest and largest POLLEN** (2.65 and 2.95 in, assumed from the concept's flight range; field.md gives ~2.8): column stacks, lift carry and ramp rest all pass the overlap check. The largest on the ramp needed a port-side relief in the ceiling and cap.

**Changed from the concept, and why.**
- Pocket out-sensor removed (coordinator: moved to the launcher hood). Nose sensor kept.
- Intake and chain-2 sprockets moved from y 4.6 to 5.75: at 4.6 the sprocket cut into the POLLEN on the grip.
- Hinge knuckles moved from layout y 4.0 (inside the channel) to the door plane, y 5.9.
- Servo moved to (5.9, -3.6, 6.1): the layout horn could not drive the blade. The crank pin rides a slot in the blade's side tab, 1.8 in outboard of the blade centre, so it reaches the tab at blade y 0 and -3.6.
- The tab runs through a notch in side wall R at t 0 to 1.2 (the slot is in the tab only).
- Column stack now rests on the blade and against the rear wall (layout had it mid-channel, ball 1 0.2 in off the blade).
- Top shaft has no inboard support: column and ramp occupy that side. Two bearings outboard instead.
- Door: 1.2 in pins cut from the 75 mm stock, knuckles bored. Stop block at 90 deg; open swing reaches y 7.55, inside the 8.8 in half-width.
- Port relief: corner of ceiling and cap, y 0.4 to 1.9 in.
- Horn REV-41-1820 (40 x 13 x 7 mm, 25T) over REV-41-1828: a straight arm the crank bolts to on its centre line. The 40 mm horn is shorter than the crank, so the printed crank arm is the lever.

**Sizes to measure before printing.**
- #25 chain width: not in the files, 6.35 mm assumed. Measure the kit chain.
- REV-41-1326 bore: 5.9 mm assumed.
- Horn-to-crank screw holes: taken from the library STEP; check on the real horn.
- POLLEN diameter per ball: weigh and measure the am-5851 test balls.
- FLOWER: middle ring underside and thickness, lower ring outer diameter (5.0 in assumed), opening depth 3.57 in, pipe layout. Measure at T405.
- Servo ears (REV-41-3334) and the door stop's chassis mount: not drawn.

**What still worries me.**
1. Storage over four. Carry flights 1 to 3 each carry a ball; the return flights run below the floor, 2 in from the carry strand, and cannot. With four in the column, a fifth POLLEN on the ramp overlaps the top ball (centre distance 2.17 in, 2.8 in needed). The count, not the geometry, has to stop the intake.
2. The lower FLOWER ring (hole 2.79 in) is smaller than POLLEN (2.8 in), so it cannot carry the ball. The grip holds the ball alone, at contact. The concept's ring support is wrong.
3. Hand-over 2 is not a positive contact yet: the ball touches only the grip wheel in that pose. Hand-over 3 is posed as the push by carry flight 3, but the top wrap flight that releases the ball is not in the layout.
4. The FLOWER is a 5.0 in tube around the grip, not the real opening. The concept's flight sweep to z 4.2 in at the mouth is not reproduced; the layout wrap paddle tops out near z 2.6. Unproven #7 stands.
5. The door stop floats in this model: its bracket to the chassis is not drawn. The top shaft's two outboard bearings are 0.6 in apart on a cantilevered sprocket.
6. Intake and lift share one motor: a stalled chain stops the grip too (driving review, not changed here).

Script, full run: `89 parts, 16 poses {printed 30, grams 888, hours 32.8}`; close: magazine side wall L to S1 tab, 0.0 mm; close: magazine rear wall to S1 tab, 0.0 mm; close: magazine front wall (1 of 2) to S1 tab, 0.25 mm; `0 problems`.
