# drive module (robot/drive/cad)

**What it is:** the chassis that moves the robot and carries the rest. Floor (two pieces and two wings), four side-rail halves with splices, two cross-members, two drive mounts, two REV-41-1600 drive motors (2 cartridges) with hex shafts, two REV-41-1267 grip wheels, four REV-41-1190 omni wheels on REV-41-1348 axles, two front omni blocks and two rear omni arms, the front bar with its posts, a rear cross bar, and the deck in two halves with a splice bar. Stand-ins for the launcher base, hub, battery and sign-post base are in the model as field parts, so the joints to them can be checked.

**Assembly, in order.** (1) Fit the floor's inserts and posts with the floor upside down on the bench: the screw heads under the floor sit 2 mm above the tiles, too little room for a driver. (2) Bolt the posts under the rails and the bar. (3) Rails, splices and rear cross bar; cross-members into the rail ends; drive mounts to the cross-members. (4) Motors to the mounts (two M3 x 12 each); shafts, wheels and collars with grub screws. (5) Rear arms to the rails from below; front omni blocks onto the floor; omni axles, bushes, collars and wheels. (6) Deck halves, splice bar, deck screws. (7) Intake feet onto the floor inserts (J1), the side-plate feet to their nuts (J1b), then the launcher base (J2), hub (J3) and sign-post base (J4).

**Fits (mm).** Clearance hole 3.6 for M3. Insert hole 4.0 (4.2 OD insert). Bush seat 9.4 for the 9.0 REV-41-1326 barrel, so it turns. Block bore 6.4 over the 5.77 hex. Collar and wheel bore 5.9. Wheel recess 70 dia, 12 deep, for the 22 dia motor boss. Screws: M3 x 8, 10, 12, 16, 20, 30, M3 nut and inserts only.

**Ratio and force (computed).** Two cartridges at 68/13 each give 27.4:1. Free speed about 1.0 m/s from 6000 rpm on a 90 mm wheel. Stall gives about 2.9 N m at the wheel, about 64 N per drive wheel before losses (stall 0.105 N m from motor_specs.csv).

**Changes from interfaces.md, and why.**
- Posts are 12 x 12, not 9 x 9: two 4.2 mm inserts do not fit in 9 mm with walls.
- Rails are split at Y -40 and the front halves run to Y 105, not 102, so the post screws (Y 96 and 102) miss the rail end. Rear halves are 163 long, front halves 145.
- The floor is in four pieces (bed). Its front stops at Y 176 for X -165 to -38: the FLOWER ring's walls are there. The outboard foot at Y 213 is held by a floor that runs to Y 217 at X -166 and beyond. The floor extension to Y 215 at X -10 to 172 carries the motor-flange feet.
- J1b is closed: a floor wing under each intake side plate, relieved for the wheel (X -208 to -198.5, Y -46 to 46), with two M3 x 20 screws up into nuts on the plate feet.
- The deck is two halves (236 x 126 and 254 x 169) with a splice bar under the joint. Nothing held the middle of the rear deck, so a rear cross bar (X -118 to 108, Y -186 to -170) ties the rails and the deck.
- Rear omni arms bridge over the collars at Z 52, because the collars reach Z 51.5.
- Hub screws are M3 x 30, not 35: the 35 runs 1.5 mm past the deck insert into the plastic.
- Front omni blocks are printed on their side, so the axle bore is vertical and has no overhang.

**Sizes to measure before printing.** REV-41-1267 hub recess (assumed: 70 dia, 12 deep; check against inventory/library REV-41-1267.STEP). REV-41-1190 bore and hole grid (not checked). REV-41-1600 back-face tapped holes: the motor mounts only through two M3 x 12 screws into its back, and the back's holes are not in dimensions.csv (assumed). REV-41-1600 with 2 cartridges: 110 mm plus 6 boss, the body here is 113.7 (interfaces figure). The insert you buy (4.0 install hole). Side-plate foot top (22.0 measured, nut set at 22.3).

**Still open / worries.**
- **Intake feet with no holes:** the motor-flange feet (X 0 to 40 and 140 to 162, Y 166 to 214) and the inboard bearing-block foot (X -85 to -65, Y 166 to 215) have no holes at the floor in the intake model. Their J1 screws are not fitted. The floor stops at Y 176 under the inboard foot, so its front is unsupported. The intake owner has to add holes inside Y 176, or move the feet.
- Intake holes: CUTS in this module add 3.6 mm clearance holes at the outboard foot (-170, 213) and the lift tall foot (-46, 142). The intake model has no clearance there (the screws hit the foot, 0.6 and 2.2 mm3). The intake owner should add the same holes in the intake file.
- OK entries: only screw-into-insert, grub-screw-into-collar and shaft-into-boss pairs, plus a few screw tips that run 0.5 to 0.9 mm past an insert into the host plastic (rail posts, deck rear, rear bar).
- The floor halves meet at X -40 with no splice; they are held by the posts and the blocks only.
- The motors hang from two screws each: a torque check is not done, and the back-face holes are assumed.
- The deck rear is 254 mm long on a 256 mm bed, so it prints with no margin.
- The rear omni arms print with a 130 mm2 horizontal bore roof (notes only, no problem).
- Launcher base inserts (J2) and the sign-post base insert are in the stand-ins, so their owners must add them to their own parts.
- Printed mass 872 g, 26 h (rough, PrusaSlicer). interfaces.md budgets ~760 g, ~22 h for drive.

**Check output (last lines of `python3 scripts/cad.py .../robot/drive`):**
```
384 parts, 1 poses {'printed_parts': 25, 'grams': 872, 'hours': 26.1}
supports: rear arm left has 130 mm2 of flat underside in the air
supports: rear arm right has 130 mm2 of flat underside in the air
0 problems
```
**Robot join (scripts/robot.py), not yet clean because of other modules:** the intake's S1 crank arm, crank pin and side door are in no robot pose, and the electronics module cuts "drive: deck", which no longer exists (this module's deck is "deck front" and "deck rear"). Against the intake in all 37 intake poses, this module overlaps it only at the outboard foot screw (2.2 mm3), which the CUTS above cover.
