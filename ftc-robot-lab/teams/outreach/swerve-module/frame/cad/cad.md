# The frame: four modules joined, electronics on the inside

400 x 400 mm; frame parts z 15 to 150.5; 432 x 432 with the bumper. Printed: **side** x4 (one solid, turned), **corner key** x4, **battery cradle** x1, **finger guard** x4 (optional to drive), **corner bumper** x4 (TPU). 17 parts, 1,611 g, 67.4 h by PrusaSlicer (bumper set 468 g, 27.7 h at TPU speed; second colour the same again); without bumper and guards 9 parts, about 1,020 g, 34.9 h. Printing and building: `PRINT.md`. Nothing has been printed; the module's three test prints are assumed to pass. `cad.py`: 0 problems.

Files: `frame.py` (sizes, printed parts), `model.py` (bought parts, modules, wiring, poses; `python3 model.py` prints cable runs), `strength.py` (hand sums), `coupons.py`.

**Why 400:** a side is W - 156 = 244 long on a 256 bed, and its 188 bay takes the Control Hub, or battery and switch. 432.2 allowed.

**A side:** a 12 x 103 box wall with a zip fin at its outer edge, and two end plates along the next module's faces to its inner corner, each with a fin. It carries ledges 0, 1 of one module and 2, 3 of the next, made from the module's `printed.ledge(i)`. Ledge 0 is on a hook from the end plate, with a 5 x 5 brace. The end plate on the y face is 12 thick with an 18 top edge. Corners butt; an H key (waist 5, ends 9 x 3, flanks 0.15, shoulders 0.1) drops in over the joint. Every module lifts straight out.

**Which side:** right Control Hub (USB up), back Servo Hub, left battery and switch (rocker leans up and inward), front empty for coils, a face or an intake.

## Fits (mm, all assumed or unmeasured)
Module to end plate 0.2. Insert 4.2 x 7 (the module's), level holes with a 45 degree roof. M3 clear 3.4. Switch cut 27.5 x 10.6 (product page). Battery 0.25 a side. Bumper peg: 1 behind the fin, barb 1 a side. Test pieces for key, switch cut, insert, bumper peg and bumper crush.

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

Against a coarser mesh: within 5 %, knock notches 11 %.

Battery, 20 g bump (113 N), cradle FEM on its two screws: lowest margin 1.6 (across layers, at a screw). The catch lets go at about 13 g (hand sum).

F1: a wheel pushed sideways with 30 N tilts its steering axis 0.35 deg at most (limit 1). One wheel off the floor: about 20 mm up before the frame takes the weight (hand sum).

**Under 1.3**
- The three knock cases above. Also under 1.0 there: end plate at the wall across 0.8, post and hook web shear 0.7 to 0.8.
- 660 N up and 250 N side together (not a required case): ledge 0's post 0.83.
- Ledge 0's screw carries about 435 N at 660 N up and 414 N at 250 N side, on an assumed 500 N preload (1.15, 1.20). Threadlocker, re-tighten. Both at once (not required): 848 N, the joint opens.

**2,000 N on a corner: a miss.** It goes through the module's lugs and ledge notches into the end plates; lug 2 gets about 1,370 N against about 700 it can hold. No fix inside the frame.

## Bumper (TPU 95A, red or blue)
Four identical L pieces meeting mid-side: 16 thick, z 72 to 128, corner radius 16, rounded top, chamfer below, flat face for white vinyl numbers (`TEAM_NUMBER`, blank). No screws or ties: 4 barbed pegs a piece push into fin windows 1, 3, 4, 6. Modules still lift out; nothing of a module passes the 400 square at any steering angle (checked every 3 degrees). Side part and finger guards unchanged. Full wrap rather than corner pieces to 136: 117 g, 6.9 h a piece against 82 g, 4.9 h, but it looks like a bumper and has two pegs a leg.

**Speeds** (`strength.py`, 10 kg, hard wall). Crush force is **assumed** (no source): measure the squash coupon.

| Hit | Limit | No bumper | With |
|---|---|---|---|
| Corner first | 1.03 kN, module's lug 2 (frame 1.34) | 0.37 m/s | about 0.7 (0.6 to 0.9) |
| Flat side | about 3.2 kN at the near corners (hand sum) | 0.6 m/s | 1.4 to 2 |

The 0.5 m/s given before left out the lug. 2 m/s corner first is still a miss.

## Cables (route + 50 slack, mm)
In `PRINT.md`, with part numbers: inboard of the wall fins (behind the peg tips), over the corners behind the arm fins, spare in loops on the front wall. Each sensor has a joiner at its module face.

## Worries
- The knock. Drive with a speed limit near walls.
- Pegs: how hard they are to push in and pull out is unknown (coupon). A hard child's pull may take a piece off; lifting by the bumper will.
- Below z 84 and above z 114 nothing backs the corner: a hard hit folds the bumper's edge inward, up to the pod (1.4 away) or the jack pulley (6 away).
- PETG creeps: ledge 0's hook and screw, the battery catch.
- The H key's fit is untested; the groove walls are 1.4.
- The finger guard closes the top and the two outer edges above z 130 only. A small finger can still reach in from the middle of the robot under the roof.
- Spare cable: 915 extensions on runs of 372 to 854.
- S7 (25 mm band) is missed: hubs and plugs reach about 67 in from the edge.
