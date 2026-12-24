# Structures: tip-the-hive, whole robot

Geometry is from the joined CAD. PETG strength 50 MPa, E 2000 MPa, SUS303 shaft yield 240 to 400 MPa and all impact g levels are **assumed**. Robot 5.45 kg (figures.json, partly guessed). Top speed 1.49 m/s (computed, 19:1).

## Findings, worst first

**1. The main switch is the back of the robot (drive).**
The switch bracket reaches Y -214 and the drive tyres Y -210 (measured), so a flat wall behind hits the switch first. Tipping backward (1.01 g in figures.json) also lands on it first, at about 71 degrees of tip, with about 0.9 J (computed). From the side it sits 1 mm inside the tyre face, and the lever (not modelled) sticks out further. The bracket is a 3 to 4 mm shelf on 2 M3, its foot overhanging the end of the side plate (Y -175) by 37 mm. Expect a cracked bracket or broken switch, and a dead robot.
**Fix:** move switch and bracket 30 mm forward (rearmost about Y -184; move its two inserts to match), and add a side lip that stands proud of the lever.

**2. Nothing but strap friction stops the battery leaving backward (drive).**
The battery is 567 g (sourced) and has a stop at the front only. A 20 g hit while reversing needs 110 N of holding force. A strap at about 15 N tension gives roughly 25 N, or 4 g (assumed tension and friction). It slides out over the rear motors and pulls on its lead.
**Fix:** hook-and-loop pads between the battery and both beams. It still comes out rearward.

**3. Wheel shafts bend in a table fall (drive).**
5 mm hex, section modulus 13 to 15 mm3. Rear wheel middle is 18.5 mm outside the bearing, so the shaft yields at 170 to 325 N per wheel. Standing load is 15 N, so that is 11 to 22 g landing flat, half that on one wheel. A 0.75 m fall is of the order of 50 g or more. Front omnis: 14.5 mm overhang, 215 to 415 N.
**Fix:** move the rear bearing out into the hub: hub web to the outer end, rail boss to about X 175. Overhang drops to about 11 mm and capacity rises about 1.7 times. At least pack two spare shafts.

**4. The strap slots nearly cut the rear beam in two (drive).**
At X +/-46.9 the 16 x 10 beam is left as two strips 3 and 2 mm wide (measured section), right beside the battery load. The rear beam carries 56% of the battery. At 30 g: 5.0 Nm on a 5 mm total width gives 60 MPa, against 23 MPa (solid; about 35 at its real infill) in an uncut beam (simply supported, computed). It breaks at about 25 g. Printed flat, so the stress runs along the layers.
**Fix:** delete both slots and run the strap under the beam (no motor is there).

**5. A blocked gate servo can snap the finger (intake).**
The arm is 6 mm in the swing direction and 5 mm the other way (measured, Z = 30 mm3). With the servo stalled at 2 Nm (**assumed**, not in the inventory) and a ball 48 mm from the pivot, the root sees about 1.5 Nm, or 50 MPa: safety factor about 1.0. At 1.3 Nm it is 1.5. Solid, printed in the swing plane.
**Fix:** widen the arm to 8 mm in the swing direction (30 MPa at 2 Nm). Check it still clears the wall slot.

**6. All three heavy motors hang on two screws in one line (drive, launcher).**
The screws cannot resist the motor drooping; only the face edge 19 mm away can. At 30 g: about 170 N per screw on each drive motor (400 g assumed) and 120 N on the flywheel motor (340 g assumed). That will not break anything, but 3 to 4 mm of PETG under each head creeps and the motor starts to rock. The flywheel motor also vibrates.
**Fix:** add two screws per motor in the face holes at 60 degrees, (+/-8, +/-13.9) from the axis. Counterbores clear the bearing boss. Threadlocker only where the screw goes into metal, never near printed parts.

**7. The tie bar looks like a handle (launcher).**
An 8 x 6 bar spanning 105 mm at the top, held by 3.8 mm in each pocket with no screw. Lifting the robot by its middle: 29 MPa and about 4 mm sag; a jerk at 2 g reaches 58 MPa.
**Fix:** make it 10 x 8 with bigger pockets (13 MPa). Or emboss "do not lift" on it.

## Checked and holding

- **Drive against a wall:** tyres slip at about 0.66 Nm per wheel. At 2.0 Nm stall (wheel caught) the printed hex bore sees about 34 MPa, which is acceptable.
- **Tower to wall screws:** about 250 N shear on the worst at 20 g fore and aft.
- **Left tower, sideways:** FEM (CalculiX, quadratic tets at 2.5, 1.8, 1.5 mm; fixed at the three screw holes; 132 N at the launcher's mass, which is 30 g; solid) gives 61 to 63 MPa at 99.7th percentile, at the neck by the finger window (Z 196). Hand figure 46 MPa. The corner peak is ignored. This leaves out the hood tying the towers and the wall backing one of them, so it is high. Motor alone at 30 g downward: 32 MPa. The single tower is soft (27 mm at that load), so expect side wobble; watch it in the first test.
- **Wall splices and braces:** the deep walls take the launcher's pitching easily.
- Front hits land on the two wall noses (Y 232), ahead of the flap pulley and rod.

**Weakest part:** switch bracket and switch, rear hit or backward tip. Safety factor below 1 is likely, but the switch's own strength and size are unknown.

**How sure:** high on the geometry (findings 1, 4, 6). Lower on every g level and on the shaft yield strength, which matters most for finding 3. FEM and these sums say nothing about creep, loose screws or a poor print.

**Break test:** print the rear beam as drawn. Rest its ends 307 mm apart and hang weight on two points 90 mm apart in the middle. Prediction: it breaks at a slot at about 8 to 10 kg total. Without slots it should hold about twice that.
