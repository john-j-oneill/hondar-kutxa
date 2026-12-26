# drive module (robot/drive/cad)

**What it is:** the chassis that moves the robot and carries the rest. Floor (two halves, a splice across their seam, two wings), four side-rail halves with splices, two cross-members, two drive mounts, two REV-41-1600 drive motors (2 cartridges) with hex shafts, two REV-41-1267 grip wheels, four REV-41-1190 omni wheels on REV-41-1348 axles, two front omni blocks and two rear omni arms, the front bar with its posts, a rear cross bar, and the deck in two halves with a splice bar. Stand-ins for the launcher base, hub, battery and sign-post base are field parts, so the joints to them can be checked. The hub screws, sign-post screws and sign-post base inserts belong to electronics, which draws them; this module keeps the four hub inserts in the deck (tubes, 3.1 mm bore).

**Extent (own parts, no stand-ins):** X -226 to 226, Y -209 to 217, Z 0 to 90 (wheels on the tiles at Z 0; grip wheels top at 90). Starting limit 457.2 mm wide is met (452 mm).

**Assembly, in order.** (1) Floor halves, splice and inserts, with the floor upside down on the bench: the floor screws' heads sit 2 mm above the tiles, too little room for a driver. (2) Posts under the rails and the bar. (3) Rails, splices and rear cross bar; cross-members into the rail ends; drive mounts to the cross-members. (4) Motors to the mounts (two M3 x 12 each); hex shafts; grip wheels; printed caps pressed on the hex ends. (5) Rear arms to the rails from below; front omni blocks onto the floor; omni axles, bushes, inboard collars, omni wheels, outboard caps. (6) Deck halves, splice bar, deck screws. (7) Intake feet onto the floor inserts (J1) and the side-plate feet to their nuts (J1b); then electronics (hub, sign post) and the launcher base (J2).

**Fits (mm).** Clearance hole 3.6 for M3. Insert hole 4.0 (4.2 OD insert). Bush seat 9.4 for the 9.0 REV-41-1326 barrel, so it turns. Block bore 6.4 over the 5.77 hex; bush flange counterbore 13.4. Collar and wheel bore 5.9. Cap press-fit bore 4.8 on the hex (interference at the corners). Wheel recess 70 dia, 12 deep, for the 22 dia motor boss.

**Ratio and force (computed).** Two cartridges at 68/13 each give 27.4:1. Free speed about 1.0 m/s from 6000 rpm on a 90 mm wheel. Stall gives about 2.9 N m at the wheel, about 64 N per drive wheel before losses (stall 0.105 N m, motor_specs.csv).

**Changes from interfaces.md, and why.**
- Width: the wheel shafts and omni axles end at X 226, not 234. Wheel collars (8 mm) do not fit outboard of the wheel inside X 226, and a grub screw in a 2.5 mm cap would poke into the wheel face. So the wheels and the omni outboard ends take a printed 2.5 mm cap, pressed on the hex (press fit, allowed). Omni wheels move in to X 208.5 to 223.5 and the outboard bush sits inside its block, with the flange in a counterbore. Inboard omni collars stay bought.
- Floor: four printed pieces for the bed, plus a splice across the X -40 seam: a 10 x 16 x 4 printed bar at X -45 to -35, Y 160 to 176, on top of the floor, with four M3 x 8 screws down into floor inserts (two per half). It is clear of the lift foot (Y 89 to 152). Its front stops at Y 176 for X -165 to -38: the FLOWER ring's walls are there. The outboard foot at Y 213 is held by a floor that runs to Y 217 at X -166 and beyond.
- Posts are 12 x 12, not 9 x 9: two 4.2 mm inserts do not fit in 9 mm with walls. Rails are split at Y -40 (bed); the front halves run to Y 105.
- J1b closed: floor wings under the intake side plates, relieved for the wheels, with two M3 x 20 screws into nuts on the plate feet.
- The deck is two halves (236 x 126 and 254 x 169) with a splice bar under the joint. A rear cross bar (X -118 to 108, Y -186 to -170) ties the rails and the rear deck.
- Rear omni arms bridge over the inboard collars at Z 52.
- Hub and sign post: their screws and inserts are electronics'. The four hub inserts stay in this deck as tubes (3.1 bore). The sign-post clearance holes are removed from the deck.
- Front omni blocks and rear arms are printed so the axle bores are vertical (no overhang on the bores).

**Sizes to measure before printing.** REV-41-1267 hub recess (assumed: 70 dia, 12 deep; check against inventory/library REV-41-1267.STEP). REV-41-1190 bore and hole grid (not checked). REV-41-1600 back-face tapped holes: the motor mounts only through two M3 x 12 screws into its back, which is assumed. REV-41-1600 with 2 cartridges: 110 plus 6 boss in dimensions.csv; the body here is 113.7 (interfaces figure). The insert you buy (4.0 install hole). Side-plate foot top (22.0 measured, nut set at 22.3).

**Still open / worries.**
- **Intake feet with no holes:** the motor-flange feet (X 0 to 40 and 140 to 162, Y 166 to 214) and the inboard bearing-block foot (X -85 to -65, Y 166 to 215) have no holes at the floor in the intake model. Their J1 screws are not fitted. The floor stops at Y 176 under the inboard foot, so its front is unsupported. The intake owner has to add holes inside Y 176, or move the feet.
- Intake holes: CUTS in this module add 3.6 mm clearance holes at the outboard foot (-170, 213) and the lift tall foot (-46, 142). The intake model has no clearance there (the screws hit the foot, 0.6 and 2.2 mm3). The intake owner should add the same holes in the intake file.
- Press-fit caps on the hex: the retention depends on the press fit; check the grip by hand. A grub screw would need room this module does not have.
- The motors hang from two screws each: torque not checked, and the back-face holes are assumed.
- The deck rear is 254 mm long on a 256 mm bed, so it prints with no margin.
- OK entries: screw-into-insert, grub-into-shaft (the caps have none), shaft-into-boss, the cap press fits, and a few screw tips 0.5 to 0.9 mm past an insert into the host plastic (rail posts, deck rear, rear bar).
- The rear omni arms and front omni blocks print with a 137 and 144 mm2 horizontal roof at the bore (notes only).
- Printed mass 876 g, 26.3 h (rough, PrusaSlicer). interfaces.md budgets about 760 g and 22 h.

**Check output (last lines of `python3 scripts/cad.py .../robot/drive`):**
```
379 parts, 1 poses {'printed_parts': 32, 'grams': 876, 'hours': 26.3}
supports: rear arm left has 137 mm2 of flat underside in the air
supports: rear arm right has 137 mm2 of flat underside in the air
0 problems
```
**Intake cross-check (all 37 intake poses, cuts not applied):** one overlap, the outboard foot screw (2.2 mm3), covered by the CUTS above.
**Robot join (scripts/robot.py), not yet clean because of other modules:** the intake's S1 crank arm, crank pin and side door are in no robot pose (intake's). Electronics cuts "drive: deck", which no longer exists; this module's deck is "deck front" and "deck rear". Electronics owner should cut both.
