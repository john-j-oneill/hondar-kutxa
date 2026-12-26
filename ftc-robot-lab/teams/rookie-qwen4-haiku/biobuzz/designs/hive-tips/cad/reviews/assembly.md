# Assembly review: hive-tips intake and lift (stage 4 CAD)

Checked the CAD in `cad/model.py` (run in a scratch copy; no design file changed). Measured: stacks, head and nut gaps, shaft ranges and tool clearance from the solids. Assumed: the access tool is a 3.5 mm radius, 60 mm long straight shaft (a 2.5 mm key with its handle) and a 10 mm radius hand envelope. Stack lengths are to about 1 mm.

## Sequence (empty bench to intake and lift, as drawn)

1. Board, then base plates A and B with the M3 x 25 screws from above.
2. Intake cradle to base, then motor on cradle. Its two screws come up from under the board (step 2 is blocked, see 2).
3. Inboard bearing block to motor face (two screws, see 1 and 2).
4. Intake shaft in from the outboard end through the sprocket, grip wheel, collars and bearing, into the motor.
5. Outboard intake block to base (slot for chain tension), chain 2.
6. Lift bottom block (tall), shaft from the outboard end; top block and shaft from the inboard end.
7. Side plates, door and pins, magazine, S1 servo and crank. Battery, switch and wiring are not in the CAD.

## Findings, worst first

1. **Screw names do not match the stacks they clamp (measured).** The BOM says M3 x 8, 10, 12 or 25. The material along each screw is: intake inboard block 70 mm (its screws are 108 mm long and go 36 mm into the motor); lift tall block 143 mm (named M3 x 25); intake outboard block 71 mm (M3 x 25); magazine wall joints 89 mm and standoff screws 35 mm (both named M3 x 12). Only the base-to-board screws (about 21 mm) and the flange screws (16 to 28 mm) match their names.
   *Smallest fix:* give each tall block a 6 mm foot flange and bolt the flange, not the full height. Pick each length from its stack in `cad/` (re-measure after the fix).

2. **Intake motor and inboard block: the worst step (measured, with judgment on access).** The two cradle screws have heads just under the board (1 mm below its underside, measured), so they can only be driven from under the board. Once the robot is on tiles nobody can reach them. The inboard block is 71 mm long on the shaft, and the grip-inboard collar touches the tool line from its outboard head.
   *Smallest fix:* drive the cradle screws from the top, through the motor's own mounting holes into inserts in the cradle (check the REV-41-1300 drawing). Make the inboard block a 6 mm flange on the motor face and carry its bearing on a bracket from the base.

3. **Intake and lift-bottom shafts do not reach their outboard bearings (measured).** The intake shaft ends at y 6.2 in and its outboard bearing starts at 6.58 in (gap 0.38 in). The lift-bottom shaft ends at 6.36 in against 6.58 in (gap 0.22 in). The intake shaft has 5.2 in of overhang on one bearing, carrying two wheels and the chain 2 pull.
   *Smallest fix:* extend the intake shaft to y 6.8 in (cut 8.4 in, not 7.8 in) and the lift-bottom shaft to 6.8 in (cut 5.85 in, not 5.4 in), moving the outboard collars with them.

4. **Fits are nominal, so parts will not press (measured sizes, judgment on the effect).** Bearing seats are 9.0 mm, the same as the bearing OD, so the bearing is a slip fit at best. Heat-set insert holes are 3.6 mm for a 4.6 mm insert, with no pocket: 37 of 54 mm³ of one insert sits in plastic.
   *Smallest fix:* seat 8.8 mm for the bearings. Pocket the inserts to about 4.0 mm (typical heat-set size; confirm on the insert's datasheet).

5. **Top block nuts sit behind the top sprocket (measured).** The two M3 x 12 nuts for the top block (x -2.76 and -1.76 in) are on the sprocket side. A straight tool from each nut hits the top sprocket within 60 mm.
   *Smallest fix:* put inserts in the block and drive the screws from the side plate. Drop the two nuts.

6. **Two -Y flange screws miss the flange (measured from the model's numbers).** The -Y flange spans y -6.4 to -6.0 in (model.py line 350); the screws at y -6.6 in (line 355) pass 0.2 in outside it, into the board only.
   *Smallest fix:* move the two screws to y -6.2 in, the centre of the flange.

7. **Screw heads and nuts float (measured).** Base-to-board heads float 20 mm above the base; the standoff nuts float 3.8 mm off the +Y plate; the magazine wall nuts float 1.4 to 1.9 mm; the door-stop heads float 6 mm. A floating nut has to be held by hand while it is tightened.
   *Smallest fix:* start each screw at its part face in `screw()`, and add a nut trap or insert where a nut is held by hand. Base screw lengths stay M3 x 25 (6.35 + 19 mm = 25.4 mm).

8. **Wiring, battery and switch are not in the CAD (not checked, judgment).** There is no cable path, no battery or switch position, and no hub position. The servo lead (300 mm) and the sensor cable could meet the chain or the S1 crank.
   *Smallest fix:* place the battery, switch and hub in the layout, then check the cable paths against the chain and crank.

## Verdict

**Fixable.** The mechanism can be built once the screw lengths are corrected (finding 1), the cradle screws are moved (2) and the two shafts are extended (3). Nothing blocks the assembly outright.

## Worst step

Step 2: the intake motor and inboard block. The cradle screws come from under the bench, and the block screws are about 108 mm long but named M3 x 8.

## Shopping list (not in the team's inventory or prices)

- **M3 x 25 screws: 15** (base 4, cradle 2, intake outboard 2, lift block 2, side flanges 4, servo ear 1). The FIT0224 kit has none. Lengths for findings 1 and 2 are still to be chosen.
- **Longer M3 screws** for the joints in finding 1 (about 35 to 100 mm as drawn). Not in FIT0224. Buy after the fixes.
- **Heat-set M3 inserts: 7.** None in the kit or prices.
- **REV-41-1820 horn: 1.** Modelled and in the library, but with no price row. Confirm whether the kit includes it.
- **Sprockets:** the model uses four 15T (intake, chain 2, lift bottom, lift top). `prices.csv` buys three REV-41-1339 (15T) and one REV-41-1338 (10T) for the intake. Buy one more 15T, or change the intake sprocket to 10T and check the grip speed.
- **REV-31-1557 colour sensor:** no price in the file.

## Print time

**61 h, 1759 g, 44 printed parts** (PrusaSlicer, rough, from `report.json` and `cad.md`). Per-part times are not in the report, so the longest single print is unknown. `report.json` lists overhang areas up to 91 mm² (lift tall block) without flagging them. Check the slicer's support preview before printing.
