# ring-drive-axis-sensor: structures, FEM of the fixed parts
The fork fix holds. The deck has two places under 1.3 that the hand sums miss; one 3-line change clears both.
**Method and assumptions.** Linear FEM (ccx, tet10) on the solids from `model.py`; 50 MPa along layers, 30 across. Assumed: E 2,000 MPa, frame ledges rigid, lugs and friction hold the flanges sideways, no screw preload modelled, steel core left out of the fork. Deck loaded through the 6003 seats, side force every 45 deg; arm loads by statics as in `strength.py`. Meshes 3 and 2 mm (fork 85k / 202k nodes, deck 68k / 131k).
p99 / p90 = percentile of the nodes in the named region. "Point" = one sharp corner, where the peak depends on the mesh.

## 1. Pod fork (layers normal to x)
| Place, load | Along layers | Across layers | Margin |
|---|---|---|---|
| Deck by neck, 250 N toward right arm (+y) | p99 23-24 | p99 26, p90 17, point 35-36 | along 2.1, across **1.15** (p90 1.75) |
| Deck by neck, 250 N toward left arm (-y) | p99 29-30 | p99 15-16, p90 12-13 | along 1.65, across 1.9 |
| Deck by neck, 660 N up | p99 6 | p99 8 | 3.7 or more |
| Side ribs, 250 N | p99 29-30 | p99 7-8 | along 1.7, across 3.7 |
| Web over axle, 660 N up (250 N is lower) | point 20-25 | point 13 | 2.0 or more |
- Both meshes agree within about 10% on p99, p90 and the section means. The **34 MPa hand figure is confirmed, slightly conservative**: p99 is 30 or less, and the bottom-face section means are 22 or less (p90 31).
- The one local spot is on the deck's bottom face at |y| = 13, where bearing B's pocket ring begins. Trimming the 0.6 lip under the ring there (to z 61) did not help (p99 29).
- A point at the left rib's end (x 19, y 56, z 55 in module coordinates) rises 81 to 99 with mesh; not real as a number. A 2 mm chamfer would be cheap.

## 2. Fixed deck (layers normal to z)
| Screw tension, N (2 mm mesh) | flange 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| 660 N up | 310 | 84 | 266 | 0 |
| 250 N side, worst of 8 | 364 | 275 | 411 | 377 |
All under the assumed 500 N preload (1.22 at flange 2). Flange 1 takes 275, not the 201 in `strength.py`. FEM flange shear is 430 N or less, so the lugs (about 670 N by your sum) hold at 1.5 or more. Meshes agree within 20 N.
| Place (worst load) | FEM, MPa | Margin |
|---|---|---|
| **Web's end at the neck housing**, (52, 55-57, 101) | in plane p90 76-89, across p90 32-33, points 180-315 | **0.6** / 0.9 |
| **Web stub's end**, (66, 55.6, 103), force +x | across p90 56-57, point 94-105 | **0.5** |
| Flange 1 main column, z 101.5 (root notch at x 74) | across p90 25-27, point 66-83 | **1.15** (point under 0.5) |
| Flange 1 main column, z 103 / 105 and up | across 33-35 / 21 or less (p90 16) | 0.9 point, 1.9 p90 / 1.4 or more |
| Flange 1 second column | across 14 or less | 2 or more |
| Web itself, x 70-73, in plane | 33-39 | 1.3-1.5 |
| Flange 3 rib (sections) / its joint to the column | in plane 28 or less / point 45-46 | 1.8 / 1.1 point, stable with mesh |
| Columns of flanges 0, 2, 3 at z 101-110 | 35 in plane, 16 across, or less | 1.4 or more |
The web starts at x = 52, where the neck housing (radius 20.5) only touches it along a line. That was so before the fix round; my first review missed it.
**Corners with no fillet** (in plane / across):
- Flange 0 under its flange, (64, 9, 118): point 132-147 / 60-77, rising. Real risk is local: hand nominal across is about 16.
- Neck to jack housing, (30, 57, 114): point 74-151, erratic; p90 35-39. No action.
- Same pair at z 96: point 55-59, p90 43 (1.15, in plane).
- Wall to corner post, (13, 3, 114): point 48-51, p90 41-47 (about 1.1, in plane).
- Flange 2 and 3 undersides at z 118, 660 N up: point 80-83 / 29-32, p90 17. Column 1's top at z 118: point 33-42 across, p90 17 or less. No action.
**Does the second column matter if it cracks? No.** With it cut through at z 106.5 (3 mm mesh), flange tensions change by 2 N or less and the main column by 3 MPa or less. It carries almost nothing, so it will not crack first. The 0.82 hand figure assumes it carries flange 1 alone.

## 3. Smallest fixes (`printed.py`, deck)
1. Start the web at x 46, not 52: `b((46, 91.7), (53, 57), (92.6, 100.6))`, unioned before the 6003 seat is cut.
2. Fill between the stub and column 1: add `b((65.9, 74.1), (55.65, 57), (100.5, 118.1))`.
Run together: web end p90 about 42 in plane, 16 across (1.2 / 1.9; 3 mm mesh); stub and column root across 18 or less (1.7); web in plane 22 at x 72. Flange 1's tension rises to **421 N** (1.19 on preload). The same pair with the block stopping at z 112 agrees between 3 and 2 mm, but leaves a new notch at its top (across 42-44), so take it to 118.1 (3 mm only). Clearance to the motor is 0.35 and to the lower neck 6003 about 0.07 (seat face); `cad.py` not re-run.
**Still under 1.3, no verified fix**
- Fork deck spot (1.15 at p99): there is wheel below and ring above. Leave it; the 25.5 kg break test, toward +y especially, decides it.
- Corner (64, 9, 118): put back a 1.5 mm 45 deg gusset under the flange at x = 64 and chamfer ledge 0 to match (untested).
- Corner (13, 3, 114): 2 mm chamfer (untested).
- Flange screws at 1.2 on an assumed preload: no change; PETG creep lowers it, so re-tighten after the first runs.
FEM says nothing about fatigue, creep, loose screws or a poor print. The neck, clutch and flange test prints are still taken as passing.
