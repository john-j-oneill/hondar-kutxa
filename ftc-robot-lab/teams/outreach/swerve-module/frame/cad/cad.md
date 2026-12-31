# The frame: four modules joined, electronics on the inside

400 x 400 mm; frame parts z 15 to 150.5. Printed: **side** x4 (one solid, turned), **corner key** x4, **battery cradle** x1, **finger guard** x4 (optional to drive). 13 parts, 1,142 g, 39.6 h by PrusaSlicer; without guards 9 parts, about 1,020 g, 34.8 h. Printing and building: `PRINT.md`. Nothing has been printed; the module's three test prints are assumed to pass. `cad.py`: 0 problems.

Files: `frame.py` (sizes, printed parts), `model.py` (bought parts, modules, wiring, poses; `python3 model.py` prints cable runs), `strength.py` (hand sums), `coupons.py`.

**Why 400:** a side is W - 156 = 244 long on a 256 bed, and its 188 bay takes the Control Hub, or battery and switch. 432.2 allowed.

**A side:** a 12 x 103 box wall with a zip fin at its outer edge, and two end plates along the next module's faces to its inner corner, each with a fin. It carries ledges 0, 1 of one module and 2, 3 of the next, made from the module's `printed.ledge(i)`. Ledge 0 is on a hook from the end plate, with a 5 x 5 brace. The end plate on the y face is 12 thick with an 18 top edge. Corners butt; an H key (waist 5, ends 9 x 3, flanks 0.15, shoulders 0.1) drops in over the joint. Every module lifts straight out.

**Which side:** right Control Hub (USB up), back Servo Hub, left battery and switch (rocker leans up and inward), front empty for coils, a face or an intake.

## Fits (mm, all assumed or unmeasured)
Module to end plate 0.2. Insert 4.2 x 7 (the module's), level holes with a 45 degree roof. M3 clear 3.4. Switch cut 27.5 x 10.6 (product page). Battery 0.25 a side. Test pieces for key, switch cut and insert.

## Strength
FEM (ccx, tet10, reviewer's method, `reviews/structures.md`) on the final side part: 173k and 199k nodes, 1 mm at the ledges, 4 walls, 10 % infill (skin 1.6, core E 100), module rigid. PETG 50 along layers, 30 across, 18 shear between layers (all assumed). Margin = strength / stress; aim 1.3.

| Load | Lowest margin | Where |
|---|---|---|
| 250 N sideways, any direction | 1.36 | ledge 0's post, across layers |
| 660 N up through one wheel | 1.8 | ledge 0's post, across |
| Lift by one wall, 10 kg | 1.36 | the key groove's wall at the corner |
| 2,000 N corner, along x | **0.76** | ledge 1's notch, shear |
| 2,000 N corner, along y | **0.63** | ledge 3's notch, shear |
| 2,000 N corner, diagonal | **0.67** | ledge 1's notch, shear |

The last mesh is settled: against a 68k node mesh (same part, thinner skin) within 5 % except the knock notches (to 11 %). One load step of the last solve came out corrupt (stress where none can be) and was solved again alone.

Battery, 20 g bump (113 N), cradle FEM on its two screws: lowest margin 1.6 (across layers, at a screw). The catch lets go at about 13 g (hand sum).

F1: a wheel pushed sideways with 30 N tilts its steering axis 0.35 deg at most (limit 1). One wheel off the floor: about 20 mm up before the frame takes the weight (hand sum).

**Under 1.3**
- The three knock cases above. Also under 1.0 there: end plate at the wall across 0.8, post and hook web shear 0.7 to 0.8.
- 660 N up and 250 N side together (not a required case): ledge 0's post 0.83.
- Ledge 0's screw carries about 435 N at 660 N up and 414 N at 250 N side, on an assumed 500 N preload (1.15, 1.20). Threadlocker, re-tighten. Both at once (not required): 848 N, the joint opens.

**2,000 N on a corner: a miss.** The load goes through the module's lugs and ledge notches into the end plates; lug 2 gets about 1,300 N against about 700 it can hold (the module's own sum). No fix inside the frame. At 10 kg, head on into a hard wall, the weakest place reaches its strength at about **0.5 m/s** (computed with the 2.5 mm the frame gives at 2,000 N; a real wall and deck give more).

**Bumper: not added.** Within 432.2 it may be 16 thick. It cannot keep the load off the module: the frame's wall starts 100 from the corner, and a 16 thick beam over that either touches the module or stores about 1 J. A soft TPU pad on the corners (8 mm of crush, assumed) would lift the speed to about 1.1 m/s, through the same lugs; 2 m/s needs 28 mm. It would cost four parts and their fixings for a speed still well short.

## Cables (route + 50 slack, mm)
In `PRINT.md`, with part numbers. They run inboard of the wall fins, over the corners behind the arm fins, spare in loops on the front wall. Each sensor has a joiner at its module face.

## Worries
- The knock. Drive with a speed limit near walls.
- PETG creeps: ledge 0's hook and screw, the battery catch.
- The H key's fit is untested; the groove walls are 1.4.
- The finger guard closes the top and the two outer edges above z 130 only. A small finger can still reach in from the middle of the robot under the roof.
- Spare cable: 915 extensions on runs of 372 to 854.
- S7 (25 mm band) is missed: hubs and plugs reach about 67 in from the edge.
