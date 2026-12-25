# known-spots-only: lift

**What it is.** Two goBILDA 240 mm Viper slides on a 15 mm extrusion beam, both pulleys on one 5 hex cross shaft, two HD Hex (two 5:1 cartridges, 27.4:1) each geared 45:45 to the shaft, an aluminium bulkhead and side plates to the drive, two hang hooks and a latch tab on the arm's cross plate, a servo latch and the lift home sensor. 7 printed parts, 203 g PETG, 7.5 h (PrusaSlicer). About 3.6 kg (computed, from part masses that are mostly assumed). M3 and M4 only.

**Module check:** 0 problems (498 parts, 22 poses). `robot.py --fast --only "lift:"` against the arm and drive as they stood: no overlaps.

**Assembly**
1. Cube of each slide to the beam (J6, M3 x 8 from inside the cube into slot nuts).
2. Bearing blocks into the cubes' outer sides; 4 M4 x 12 each from behind, through the cube's own rear-wall holes.
3. Outer motor plate to the left channel (2 M4 and nuts) and the beam (foot screw).
4. Hubs to pulleys (4 M4 x 12 each). Gears into place; slide the cross shaft in from the left through pulley, hub, block, outer plate, gear, inner plate, pulley, hub, block. Tighten the hubs' pinch screws.
5. Inner plate: 3 M3 x 8 into the outer plate's bosses, foot screw. Stubs (31 mm) in the motor sockets, through the gears into the outer plate's blind seats. Motors: 4 M3 x 8 each, heads sunk under the gears, so fit them to the plate before the gears if a key will not reach.
6. Side plates (J4, J5), bulkhead (J2). Bench test: square, full travel by hand.
7. Onto the drive (J1: short L key from underneath; J3). Sensor post. Latch bracket, servo (3 screws), pin and carrier, horn (centre the servo first), pin grub screw.
8. Arm on carriages, hooks and tab through the plate slots (M4 and M3 cross screws with nuts).

**Fits and ratios.** Gears 1:1, centres 33.82 (0.07 over nominal). Pulley 120 mm a turn (sourced): about 440 mm/s free; hanging 10 kg needs a third of the two motors' stall. Cross shaft: flanged bearing in each cube block and in both motor plates; each stub: motor output and a blind bearing seat. Latch pin travel 11.3 (servo +/-45 deg, crank radius 8); pin in only in `hang_end`. Lifts are read from the arm's `MOVES`; `hang_partway` (190) is this module's own extra pose.

**Changed from interfaces.md**
- **Stages move 1/4, 1/2, 3/4 and the carriage 1**, not 1/3, 2/3, 1: the vendor model has four moving members.
- Bearing blocks are screwed through the cube's **rear** wall. Screws through the top or bottom walls would have their heads in the rails and the beam.
- Plate bearings are short (REV-41-1326), flanges on the faces; stubs 31, not 32. Cross shaft X -188..148.
- Latch: servo upright, outer ears to X -176 (1 past the space; nothing is there). Pin axis Z 208. Ears and bracket are printed.
- Right J3 screws have a washer under the head.
- M3 x 12 (J3 left, J5), M4 x 12 throughout. Motor plate has a window for the slide's end bracket.

**For other modules.** Arm: add the three `CUTS` slots to `cross_plate()` and its DXF. The arm's lift stand-ins were right about its M4 carriage holes (checked). Drive: nothing.

**What the CAD does not show.** The RUNG is drawn where the hooks seat it, in the robot's frame, at `hang_up`, `hang_partway` and `hang_end`. With the robot flat on the tiles the real rung (top 508) meets the seat at lift 317.5; the pitched hang, barrier and SUBMERSIBLE are not drawn. Belts and idlers are boxes of assumed shape. Slide kit screws, hub pinch screws and cables are not drawn.

**Measure before printing:** cube inside (43 x 45.5) and its rear holes; carriage holes; channel flange holes; HD Hex face holes; 45T gear width and outside diameter (assumed 15 and 35.3); REV horn; latch servo ears; M4 insert size.

**Worries**
- Slides have no load rating: hang 20 kg on the hooks first.
- At full stall a 45T plastic gear carries about 170 N (computed; roughly its limit, assumed tooth form). Cap lift power and stop at both ends in software; the sensor covers only the bottom.
- Latch: screw pull on two M3 in one slot row is fine at the 10 N expected nose-down, about 200 N a screw at 50 N (rough estimate). Ears are PETG, so the latch is not a metal load path.
- Rear hook lip carries the hanging weight: about 60 MPa at 50 N with the R10 corner ignored (computed).
- The latch wall covers the left bearing block screws: take the latch off to reach them.
- Motor B clears the left hook tab by about 1.5 mm at lift 0.
