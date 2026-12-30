# upright-motor-bevel: one swerve module

Numbers are **S** sourced (repo files), **C** computed (`gen.py`, `check_design.py`) or **A** assumed. mm.

## How it works
An upright motor beside the steering axis drives a hex shaft on the axis through a GT2 belt on top; a bevel pinion at its foot turns a gear on a split wheel. An upright servo at 90 degrees to the motor turns a **fork top with two bolt-on arms** through a second GT2 belt. The AS5600 reads a magnet in the servo's pulley.

## Drive path

| Part | Held by | Loads taken by |
|---|---|---|
| Motor, one 5:1 (5.23) cartridge | 6 M3x6 down into its face; holes are slots, 0.8 each way, to tension | Top plate (3 thick over the gearbox) |
| Motor pulley 28T, clamp hub | 5 hex stub in the output socket | Gearbox output |
| Belt GT2 160, 28T:28T, centres 52 | | |
| Shaft pulley 28T, clamp hub | Sleeve in a 608 in the top plate; rests on its inner ring | That 608 |
| Drive shaft, 5 hex, 106 | Hung from the shaft pulley's clamp; runs down the swivel tube | |
| Bevel pinion 12T m1.25, one print with spacer and sleeve | On the hex; sleeve in a 608 in the fork top | That 608 (bevel push goes through the spacer) |
| Bevel gear 24T, part of the -y wheel half | Printed 8 journals in a 608 in each arm | Two axle 608s |
| +y wheel half | Three printed dog tabs from the -y half; one M3x50 through both and two printed caps | |

5.23 x 1 x 2 = **10.46:1**, after-crossing k = 2, **1.39 m/s** on tiles (C). Wheel 58 x 25.2: two 8 treads with a 9.2 gap for the pinion spacer.

## Steering path

MG995 (4 M3x12 and nylocks through its tabs into a sliding bracket) -> round horn -> **36T pulley** on 4 self-tappers, its top in a 608 -> GT2 160 belt -> **36T pulley on the swivel tube** -> fork. Ratio 1:1.

- The fork turns on two 6003 round a 17 tube: the lower in the lower plate (locating; inner ring between a ring on the fork and the pulley hub, both printed around it), the upper in a boss under the top plate (floating).
- A collar on top of the pulley stops 0.3 under the upper 6003's inner ring, so that bearing cannot slide out of its seat. Axle 608s: a lip in each arm, the cap's flange on the inner ring.
- Each arm's tongue sits in a 2 deep slot under the fork top (0.15 fit), open outward and closed inward, which sets the bevel mesh; 2 x M3x8 from above.
- Belt tension: the bracket with servo, pulley, 608 cap and sensor slides 1.5 each way on two M3x16, guided by two keys (3 x 1.5, 0.2 a side) in grooves; its slots take a 158 to 164 belt. The motor's 0.8 slide takes about 158.4 to 161.6.
- Sensor: 4 x 2 magnet printed into the servo pulley's top, 1.0 gap plus a 0.6 skin under the chip; the board sits chip down on four pins on the bearing cap, held by a plate and two M3x20 countersunk. Read by its analog output (its I2C address is fixed, so four modules cannot share one bus).
- **Zero:** the sensor's zero is whatever angle the magnet landed at; the steering calibration in the robot code sets it.

## Sizes and figures

| | |
|---|---|
| Plan | Top plate **100 x 100**, axis 30 from both outer edges. Frame dovetails reach 80 from the axis inward: **110 x 110** (C). S4 is broken by 10 |
| Wheel over the edge | 1.6 counting the treads as square (C); 0.55 with their 3 chamfer. S2 |
| Height | **144.85** (top of the clamp hubs) |
| Floor gap | Motor's encoder cap 13; its two plugs, straight out 15, reach **-2**. S6 is broken. Arms 15.5 |
| Steering | 90 deg 0.35 s idle, 0.45 s drive opposing; design play 1.0 deg; reading 1.56 deg; pointing 2.81 deg |
| Count | **16 printed**; 76 bought pieces (19 inserts, fasteners and cables included); **100 steps**; about 300 g PETG and 20 g TPU |

Clear of the wheel's swept circle (radius 31.6): motor by 1.4, servo by 3.0 (C).

## Assembly order

1. Cut the shaft (from a 135 hex) and the stub (24, from the kit's shaft). Solder a REV cable to the sensor. Print, with its two pauses.
2. All inserts: arms, posts, bracket, clamp hubs, dovetails, one axle cap.
3. 608 into the fork top from below; push the pinion's sleeve into it.
4. Each wheel half into its arm, 608 pressed over the journal. Slide arm -y in (2 x M3x8), then arm +y (2 x M3x8), tabs into notches. Caps and axle bolt, threadlocker, snug.
5. Lower plate over the fork onto the 6003. Steering belt over the fork's pulley.
6. Motor gearbox up into the top plate, 6 x M3x6 finger tight. Upper 6003 and drive-shaft 608 into the plate.
7. Horn on servo, pulley on horn. Servo into bracket. 608 into cap, cap over pulley, sensor, clamp plate, two screws into the shelves. Hang the bracket under the plate, finger tight.
8. Top plate onto the posts, tube into the 6003, belt onto the servo pulley; 4 x M3x16.
9. Drive belt on both pulleys, set them down together, stub into the output, shaft down into the pinion; clamp both.
10. Tension both belts (slide bracket, slide motor) and tighten. Plug in. Frame screws. Run the steering calibration.

Inserts are M3 x 5.7 (4.6 OD) in 4.2 holes, 7 deep where blind. Thread in the insert (C): arm screws 3.2, clamps 3.4, posts and bracket 4.0, cap screws 4.9, axle bolt about 5, frame screws about 6. Threadlocker on the axle bolt and frame screws.

**Wires:** the plate's inner corner is cut away as the way out for stock REV cables, with a zip-tie slot (3.5 x 1.8) beside each of its two faces; a tie goes down the slot and round the plate's edge. The sensor's wires lead out sideways under its clamp plate. No guide at the motor's end yet: 3 of room is kept under the encoder cap for one, down to 10 off the floor.

## Frame

The top plate's two inner faces (70 from the axis) each carry **two vertical dovetail tails** on blocks standing 6 off the face: neck 6, tip 9, 4 deep, 42 tall, top sloped 45 degrees. A frame member with matching slots, open at the bottom, drops over them and hangs on the slopes, which pull it in; the two tails on a face are mirror images, so either end fits. One M3x10 per tail through a 3 wall into an insert keeps it snug (J3). A 10 x 7 pillar runs under each block down to the lower plate. A module comes off with its plugs and these four screws. Slot clearance 0.2 a side.

## Printing

PETG, TPU treads; 0.4 nozzle, 0.2 layers. Pause heights are above the bed (C).

| Part | Orientation, supports, pauses |
|---|---|
| Fork top with steering pulley | Upright, as used. **Pause at 21.3:** check the 6003 sits flat on the raised ring, resume; the pulley hub prints 0.3 over its inner ring. No supports under the hub (use a support blocker there: the slicer can't see the bearing); supports under the plate between the arms (PLA interface) are fine |
| Fork arms | Inner face down, bearing seat up; no supports |
| Wheel halves | On their sides, axle vertical, journal down (-y: gear teeth up); supports under the side |
| Treads | TPU, printed onto the halves on a multi-material printer. Without one: part of each half in PETG, 24 lugs 2.5 wide x 1.5 deep |
| Axle caps | Flange down, 100 % infill. Insert melted in flush from the flange side |
| Pinion with spacer and sleeve | Toe down with a brim; no supports |
| Lower plate with posts | As used |
| Top plate | Upside down: gearbox pocket and 6003 seat open upward, pillars and dovetails stand straight; no supports. Dovetail insert holes print sideways |
| Servo bracket | On its back wall; the keys print as upright fins |
| Bearing cap | On its back; the 608 seat is a teardrop pointing up, the board's pins sideways |
| Sensor clamp plate | Flat, countersinks up |
| Servo pulley | Top up, brim or glue stick. **Pause at 20.6:** press the magnet in (light press). No supports |
| Shaft pulley / motor pulley | Clamp hub down, sleeve up / flat flange down; no supports |

- **Bridges:** one-layer "floating hole" steps over the holes at the fork top's 608 seat and arm slots, the lower plate's 6003 lip, the top plate's 608 seat and the servo pulley's horn pocket; no supports painted there. The horn screw holes start two layers above the pocket ceiling and the screws pierce the skin.
- **Slopes and steps:** no overhang shallower than 30 degrees (pulley cones, the lip under the pinion spacer). 45 degree chamfers where the axle tube (1.5) and journal collars (1) meet the wheel sides. Corner reliefs 0.8 dia in the hex bores. Fork and arms trimmed to a circle that leaves 1.5 wall round the axle bearing seats.
- **Coupon results (printed):** hex bore clearance 0.05 needed coaxing, 0.10 was a little loose (0.08 used); a bearing seat 0.1 oversize pressed in snugly on a thin ring, stiffer real seats grip harder (0.15 used); insert holes up to 4.1 were too tight, 4.2 takes the insert and pushes a little plastic up at the mouth; dovetail 0.1 a side fits but barely (0.2 used).
- **Not yet set by test:** pulley groove (0.05 oversize), overhang and bridge coupons, bevel backlash (0.1; checked on the first module).
- **If the axle insert pulls through:** reprint that cap for a 3 to 5 insert on a shoulder.

## Knocks

- **250 N sideways on the wheel at the floor:** not worked out.
- **660 N up through the wheel:** not worked out.
- **2000 N at the corner:** not worked out.

## Unproven

| Risk | Cheap test |
|---|---|
| The module itself is not printed or fitted | Coupons, then one module |
| Motor plugs point straight down below the floor; a cap or wire guide that turns them back up is not designed | Measure a real motor with its plugs |
| Lower 6003's outer ring held only by press fit when lifted; upper floats in a press fit | Lift and shake a built module; watch for walking |
| Lower plate's lip may rub the lower 6003's seal | Spin it |
| 6003 dropped in mid-print over the tube; hub printed onto it | First print |
| Bevel backlash; extended gear teeth may touch the pinion; pinion tips about 0.5 wide | Turn by hand, interference check |
| Thin walls round the hex: about 0.6 at the pinion toe and sleeve | Print and load the pinion |
| Pinion sits about 17 below its bearing (about 0.05 deflection at motor stall) | Stall test |
| Drive belt about 60 N at stall; 0.8 of motor slide each way is little range | Stall and watch for skipping |
| Hex shaft held down only by the pulley clamp | Run it; watch for walking |
| Depth of the gearbox's 5 hex socket (6, a guess), motor body diameter. Servo horn, gearbox length and sensor board holes are measured | Measure the parts |
