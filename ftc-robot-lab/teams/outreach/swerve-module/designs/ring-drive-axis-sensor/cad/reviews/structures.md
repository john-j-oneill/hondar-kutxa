# ring-drive-axis-sensor: structures

The pod fork's deck does not hold the 250 N sideways hit. Sections are from the CAD solids. Strengths (assumed): PETG 50 MPa along layers, 30 across; 5 hex yield 205 to 415. The neck, clutch and flange 2 test prints are taken as passing, as the coach said.

**Layers** (from `PRINTED`): pod fork, wheel hub and sleeves lie normal to **y** (pod axle), so y stress is across layers. Deck, bridge, ring, pinions and pulleys lie normal to **z**, so z stress is across layers.

**Loads.** Side hit: 250 N at the floor under the steering axis, any direction. Up: 660 N (1,320 N peak for steel and bearings). Motor stall: 0.105 Nm x 3.62, giving 0.98 Nm at the wheel. Snag: 8 Nm about the axis, limited by the clutch to 1.2 to 2.2 Nm. Wrong-part lift: about 100 N on a wheel, motor or bridge; the pinch screw, motor screws and bridge inserts are far from failing (judged, not calculated in detail).

**Method.** Hand sums, then linear FEM (ccx, tet10, E 2,000 MPa assumed) of the deck (mesh 3 and 2 mm, supports on the four flanges, side force every 45 deg) and the fork (3 and 2 mm, held at the two 6003 lands and the clamp face, steel core left out). Peaks at sharp inside corners rise with mesh and are not quoted as real.

## Findings, worst first (none of the first six is covered by the three tests)

**1. Pod fork deck, between neck and either arm (side hit).** The 6 mm plate plus side bars at 12 mm from the axis has Z = 246 (top) and 419 mm3 (bottom) and takes 10.2 Nm: 24 MPa nominal over the full width. FEM puts the bottom face at y = 11 to 14 mm at **31 to 41 MPa mean, 36 to 49 at the 90th percentile, across layers, against 30** (3 and 2 mm meshes agree). Margin **0.6 to 0.95**; cracks at about 190 N. 660 N up is fine (14 MPa or less). The neck test's solid bar below the foot does not test this.
*Fix:* print the fork on a side face (layers normal to x), so deck and neck both get 50, and widen the deck to x = +-26 over 9 < |y| < 16 (30.5 mm radius, inside the wheel's sweep). Estimated margin 1.4. It cannot get thicker (wheel 1 mm below, ring 0.5 above). Supports, the neck flat and the neck test's print direction change with it; not re-run.

**2. Web over the axle, right arm (660 N up).** Only 1.1 to 1.5 mm of PETG between the hex bore (top z 32.5 to 32.9) and the web top (z 34) at y = 18.2 to 21.7. Top fibre 37 MPa mean, 68 peak, against 50: margin **0.7 to 1.35**. After fix 1 this stress is across layers (30), so it then fails.
*Fix:* web top z 34 to 37. Nothing is there.

**3. Deck: flange 1's inner column and the thin web under it (side hit).** Column x 84 to 91.7 carries **32 to 40 MPa across layers** just above the ledge (z 101 to 105): margin **0.75 to 0.95**. The web at y 55.65 to 57 (1.35 x 8 mm) reaches 44 in plane at x = 70 (margin 1.15), with a sharp step at (66, 57, 101). Both depend on the frame holding the flanges sideways. The FEM wants up to 460 N of self-balanced shear per flange; friction gives about 150, and the lugs are only 4.8 to 7.8 mm2. With flanges 1 and 3 free to spread, the column reaches about 69 across and the web 80.
*Fix:* web 1.35 to 4 mm (toward -y), 2 mm fillet at the step and column root, and lugs 3 mm longer along their flange edge. Re-run; not checked for clearance.

**4. Deck: flange 3's arm, rib x 48 to 53 (side hit).** Flange 3 takes 421 N, almost as much as flange 2. The rib runs 31 to 44 MPa in plane (y 68 to 81), and 54 to 78 at the offset step into the column (y 82.5, rises with mesh). Margin **about 1.1** nominal.
*Fix:* rib x 46 to 54 and a 3 mm fillet into the column.

**5. Wheel axle, 1,320 N peak (steel).** 4.0 Nm beside the bearings, Z = 15 mm3 (flats level): **266 MPa** against 205 to 415, margin 0.77 to 1.56. At low yield it starts to set at about 1,000 N; it should not fold. At 660 N: 133. 608s 700 N against C0 1,370.
*Fix:* confirm the hex's yield is over 270 (load a cut length). The bearings have no room to move outward.

**6. Crown teeth, motor stall.** 58 N at r 16.9 on one tooth about 2.3 x 5 mm, bending **across layers**: about 26 MPa against 30, margin **1.15** (hand sum, no load sharing). A jolt on a jammed wheel adds to it.
*Fix:* 1 mm more face (`CROWN_RHO` to 20.6); rerun `check_gears.py`.

## Flange loads (FEM, ledges rigid)

| Screw tension, N | flange 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| 660 N up | 336 | 55 | 263 | 6 |
| 250 N side, worst direction | 357 | 201 | 429 | 421 |
| Ledge contact, worst | 338 | 164 | 379 | 383 |

- All stay under the assumed 500 N preload (margin 1.17 at flange 2; PETG creep lowers it). At 1,320 N up the screws see about 670 against 1,170 pull-out (second-hand).
- Columns of flanges 0, 2 and 3 are 34 MPa or less in their plain lengths. Corners at (64, 9, 118) and (30, 57, 114) peak high and rise with mesh: fillet them.
- `cad.md` puts flange 1 at 452 N and 34 MPa. Here it takes far less, but its supports are still the weak ones (finding 3).
- Ledges are field parts: ledge 1 has only a 0.9 to 1.2 mm wall round its insert; its load is small (201 N).

## Covered by the three tests (assumed pass)

- **Neck:** 21.1 Nm at the lower 6003; about 38 MPa in the PETG with the core yielding, margin 1.3. 6003s 1.4 and 1.1 kN against C0 3.25.
- **Clutch:** slips at 1.7 Nm (1.2 to 2.2) against 8 Nm snag and 1.41 servo. Creep untested beyond a week.
- **Flange 2:** 429 N here against the test's 452.

**Weakest part:** pod fork deck, 250 N sideways, safety factor about **0.75** (0.6 to 0.95).

**How sure:** fairly sure the deck is short; less sure by how much. The across-layer strength (30, assumed) matters most: it would need to be 41 or more just to pass. Deck-frame figures (3, 4) depend on how stiffly the unbuilt frame holds the flanges. FEM does not cover fatigue, creep, loose screws or a poor print. The 2,000 N corner knock was not checked.

**Break test:** print the pod fork as drawn, clamp the neck in the vise pads on two 6003s, fit the axle and wheel, and pull sideways along the axle at the bottom of the tyre, each way. Predicted crack in the deck beside the neck at 15 to 24 kg; 25.5 kg is the 250 N pass.
