# upright-motor-bevel: one swerve module

Numbers are **S** sourced (repo files), **C** computed (`gen.py`, `check_design.py`) or **A** assumed. mm.

## How it works

The drive motor stands upright beside the steering axis, output up. A GT2 belt on top of the module turns a hex shaft on the axis, and a bevel pinion at its foot turns a gear on a split wheel. The servo sits beside the module, output up, at 90 degrees to the motor. A second GT2 belt turns a pulley printed onto the fork's swivel tube. The AS5600 reads a magnet in the servo pulley. The steering part is a **fork top with two bolt-on arms**, each holding one wheel half.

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

5.23 x 1 x 2 = **10.46:1**, after-crossing k = 2, **1.39 m/s** on tiles (C). The wheel is 58 x 25.2, two TPU treads of 8 with a 9.2 gap that the pinion spacer passes through.

## Steering path

MG995 (4 M3x12 and nylocks through its tabs into a sliding bracket) -> round horn -> **36T pulley** on 4 self-tappers, its top in a 608 -> GT2 160 belt -> **36T pulley on the swivel tube** -> fork. Ratio 1:1.

- The fork turns on two 6003 round a 17 tube: the lower in the lower plate (locating; inner ring between a ring on the fork and the pulley hub, both printed around it), the upper in a boss under the top plate (floating).
- Belt tension: the bracket with servo, pulley, 608 cap and sensor slides 1.5 each way on two M3x16, guided by two keys in grooves.
- Sensor: 4 x 2 magnet printed into the servo pulley's top, 1.0 gap plus a 0.6 skin under the chip; the board sits chip down on four pins on the bearing cap, held by a plate and two M3x20 countersunk. Read by its analog output.

## Sizes and figures

| | |
|---|---|
| Plan | Top plate **100 x 100**, axis 30 from both outer edges. Frame dovetails reach 80 from the axis inward: **110 x 110** (C). S4 is broken by 10 |
| Wheel over the edge | 1.6 counting the treads as square (C); 0.55 with their 3 chamfer. S2 |
| Height | **144.85** (top of the clamp hubs) |
| Floor gap | Motor's encoder cap 13; its two plugs, straight out 15, reach **-2**. S6 is broken. Arms 15.5 |
| Steering | 90 deg 0.35 s idle, 0.45 s drive opposing; design play 1.0 deg; reading 1.56 deg; pointing 2.81 deg |
| Count | **16 printed**; 76 bought pieces (19 inserts, fasteners and cables included); **100 steps**; about 300 g PETG and 20 g TPU |

Clearances from the wheel's swept circle (radius 31.6): motor 1.4, servo 3.0 (C).

## Assembly order

1. Cut the shaft (106, from a 135 hex) and the stub (24, from the kit's shaft). Solder a REV cable to the sensor. Two print pauses: lower 6003 into the fork top, magnet into the servo pulley.
2. All inserts: arms, posts, bracket, clamp hubs, dovetails, one axle cap.
3. 608 into the fork top from below; push the pinion's sleeve into it.
4. Each wheel half into its arm, 608 pressed over the journal. Slide arm -y in (2 x M3x8), then arm +y (2 x M3x8), tabs into notches. Caps and axle bolt, threadlocker, snug.
5. Lower plate over the fork onto the 6003. Steering belt over the fork's pulley.
6. Motor gearbox up into the top plate, 6 x M3x6 finger tight. Upper 6003 and drive-shaft 608 into the plate.
7. Horn on servo, pulley on horn. Servo into bracket. 608 into cap, cap over pulley, sensor, clamp plate, two screws into the shelves. Hang the bracket under the plate, finger tight.
8. Top plate onto the posts, tube into the 6003, belt onto the servo pulley; 4 x M3x16.
9. Drive belt on both pulleys, set them down together, stub into the output, shaft down into the pinion; clamp both.
10. Tension both belts (slide bracket, slide motor) and tighten. Plug in. Frame screws. Zero in software.

## Frame

The top plate's two inner faces (70 from the axis) each carry **two vertical dovetail tails** on blocks standing 6 off the face: neck 6, tip 9, 4 deep, 42 tall, top sloped 45 degrees. A frame member with matching slots, open at the bottom, drops over them and hangs on the slopes, which pull it in; the two tails on a face are mirror images, so either end fits. One M3x10 per tail through a 3 wall into an insert keeps it snug (J3). A pillar (10 x 7) runs under the plate beside each block, down to the lower plate. Only the joint is part of the module.

## Knocks

- **250 N sideways on the wheel at the floor:** not worked out.
- **660 N up through the wheel:** not worked out.
- **2000 N at the corner:** not worked out.

## Unproven

| Risk | Cheap test |
|---|---|
| Nothing printed or fitted yet | Fit coupons (hex bore, bearing seats, pulley grooves, insert holes, dovetail), then one module |
| Motor plugs point straight down below the floor; a cap or wire guide that turns them back up is not designed | Measure a real motor with its plugs |
| Lower 6003's outer ring held only by press fit when lifted; upper floats in a press fit | Lift and shake a built module; watch for walking |
| Lower plate's lip may rub the lower 6003's seal | Spin it |
| 6003 dropped in mid-print over the tube; hub printed onto it | First print |
| Bevel backlash; extended gear teeth may touch the pinion; pinion tips about 0.5 wide | Turn by hand, interference check |
| Thin walls round the hex: about 0.6 at the pinion toe and sleeve | Print and load the pinion |
| Pinion sits about 17 below its bearing (about 0.05 deflection at motor stall) | Stall test |
| Drive belt about 60 N at stall; 0.8 of motor slide each way is little range | Stall and watch for skipping |
| Hex shaft held down only by the pulley clamp | Run it; watch for walking |
| Depth of the gearbox's 5 hex socket (6 A) and servo and sensor sizes | Measure the parts |
