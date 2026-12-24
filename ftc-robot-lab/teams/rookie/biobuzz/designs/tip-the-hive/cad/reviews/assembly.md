# Assembly review: tip-the-hive intake and ramp

Team: rookie. Judged from the CAD: 34 printed parts, 55 M3 screws (23 x8, 16 x10, 14 x12, 2 x30), 52 inserts.

## Order that works

1. Press inserts in everything, and the four 608s into their pockets.
2. Each wall: join front and rear with the splice, then fit both braces (screws from inside the channel; do this before the bed, which covers the upper low-brace screw).
3. Left wall: lower rod, upper rod with sleeve, floor lip, bed, belt round all of it, plate tabs.
4. Close with the right wall. Screw the bed (6, from outside). Glue the plate lip. Band peg screws and bands.
5. Servo into bracket, bracket on left wall, finger on spline. (After the bed: the servo covers a bed screw.)
6. Motor to mount plate (2 screws), then shaft, gear-pulley and upper gear, then the 2 x M3x30 posts.
7. Both rear side plates onto the high braces (right one slides over the motor).
8. Flap rod into the left front plate. Thread spacer, roller, spacer, pulley, spacer. Loop the round belt. Cap with the right front plate.
9. Both front plates, with the rod, onto the low braces and the laps. Feet. Screw to a board.

## Findings, worst first

1. **Nothing holds the flap rod in (measured).** It is 330 mm long, ends at X = +/-165, and both plates have a 12 mm hole straight through beyond the 608. It is held only by friction and can slide out until one end leaves its bearing and the roller drops. **Fix:** close that hole on both plates (leave a shallow 12 mm recess and about 2 mm of wall), so the rod is captive.
2. **The written order for the flap rod is very hard (measured parts, judgment on handling).** cad.md step 6 puts on three loose spacers, roller, pulley, belt and both whole side plates, with the rear plates still to lap. **Fix:** text only, steps 7 to 9 above.
3. **Flats filed by hand on long rods (measured).** The model flats the 330 mm flap rod and 122 mm upper rod end to end, with 0.05 mm between flat and bore. Students with a file won't hold that; parts will jam or need forcing. **Fix:** flat only under the roller, pulley and gear (mark those lengths, give the D bores 0.15 to 0.2 mm, test on a coupon), and make the sleeve and roller bores long lead-in so the rod can pass.
4. **Fits are untested and no coupon exists (measured values, judgment).** 608 pocket 22.1 (press, printed holes come out small; the wall behind the left upper one is only 1 mm), rod 8.3, D bore 8.1, hex +0.15, sliding plate tabs 0.2 per side, insert hole 4.0. model.py says "print a test coupon first" but there is none in the print files. **Fix:** add one coupon with all these holes and a tab slot; print it before any wall.
5. **Bed inserts have 1.2 mm of plastic each side (measured).** 4.6 mm insert in the edge of a 7 mm bed. Heat-setting six of them will bulge or split it, under the belt. **Fix:** make the bed 9 mm thick (downward), checking the lower belt run.
6. **Changing the belt or motor means stripping a side (measured).** Belt (no tensioner, "print at 98.5% and try", so expect more than one go): right plates off (4 screws), mount (2), right bed screws (3), rods and round belt loose, then the right wall. Motor: right plate off (4; the mount cannot pass its 39.5 hex hole), 2 posts, gear-pulley off, 2 face screws. The face screws sit behind the pulley, 1.6 mm from its end. **Fix:** prove belt length on the walls and rollers alone before step 5; write both procedures into cad.md.
7. **No cable path (judgment).** The motor's back end is at X = 180, 12 mm outside the right plate where it can be hit, and the Control Hub keep-out is on the left. No clip, slot or route for motor or servo leads past the belts, flaps and flywheel. **Fix:** tie-wrap holes along the high brace and a short guard over the motor end. Battery and switch are only keep-outs here, so access to them is unchecked.
8. **Easy to get wrong (measured/judgment).** cad.md gives four screw lengths but not which goes where. Three spacers (119, 84, 22 mm) and mirrored plates and walls are unlabelled. Band pegs must go in before the round belt, which crosses one. **Fix:** a screw table by step, and L/R and spacer names embossed on the parts.

**Verdict:** fixable. All fixes are small edits or text.

**Worst step:** step 8 and 9, the flap rod going in with both front plates.

**Shopping list:** motor and servo are in the kit (1 of 3 each used). Buy: 608 x4 (20-pack), 8 mm rod (the 2 x 407 mm pack is enough), 5 mm PU round belt (about 780 mm, plus welding it), M3 heat-set inserts x52, M3 screws (check the assortment really has 2 x M3x30), PETG (prices.csv lists only PLA and TPU for this concept), TPU 95A, rubber bands, glue, a file.

**Print time:** not sliced (hours in report.json are being recalculated).
