# Printing and building one swerve module

**Nothing here has been printed yet.** The design assumes the three test pieces pass. Print the test pieces and `sensor bridge`, gears and pulleys first; print the fork and deck once the tests and the measurements below agree.

## Measure first
A wrong size here means a part that doesn't fit.
- **HD Hex motor and 4:1 cartridge:** how deep the hex socket is (drawn 6), the can and end cap across, the face holes, where the set screw is.
- **MG995:** case (its window has 0.5 a side), ears, ear holes, centre screw.
- **6003 and 608 bearings:** outside, bore, and the 6003's corner chamfer (drawn 0.3).
- **Hex shaft:** is it strong enough? Rest a cut piece on supports 35 apart and hang 47 kg in the middle. It must spring back straight.
- Motor and sensor plugs, the magnet (6 x 2.5), the AS5600 board (drawn 23 x 23).

## Print
0.4 nozzle, 0.2 layers, dry filament. Load each STL as it lies: **don't turn it**, the strength depends on it. Times are PrusaSlicer's.

| File | Material | Walls, infill | Supports | Time, weight |
|---|---|---|---|---|
| pod-fork (on its side) | PETG | 6, 100 % | yes | 3 h 18, 85 g |
| fixed-deck (top down) | PETG | 4, 100 % | yes | 5 h 06, 120 g |
| ring-gear | PETG | 4, 100 % | yes. **Pause at 16.0** and put its 6003 in | 55 min, 12 g |
| neck-clutch-pulley-30t | PETG | 4, 100 % | yes | 16 min, 5 g |
| wheel-hub-with-crown | PETG | 4, 40 % | no | 1 h 13, 36 g |
| sensor-bridge | PETG | 4, 60 % | no | 53 min, 14 g |
| jack-pulley-40t, motor-pulley-40t, servo-pulley-36t | PETG | 4, 100 % | no | 64 min, 21 g |
| jack-gear-19t, pod-pinion, crown-pinion | PETG | 4, 100 % | no | 48 min, 10 g |
| spacer-1-2, spacer-10, jack-spacer, both wheel sleeves | PETG | 4, 100 % | no | 20 min, 5 g |
| tpu-tyre | TPU | 4, 20 % | no | 1 h 40, 21 g |

18 parts, 330 g, 15.6 h. `spare-sleeve-0.9` and `spare-sleeve-1.3` are only for a crown gear that drags (see step 3).

## Buy, for one module
- **Fasteners (28):** M3 screws 8 x4, 12 x5, 16 x3, 30 x2; 10 heat-set inserts M3 x 5.7; 2 M3 nylocks; 2 M3 washers. Four of the screws and four of the inserts join it to the frame, which isn't designed yet. The servo's own horn screws aren't counted.
- **Bearings:** 6 x 608-2RS, 3 x 6003-2RS.
- **5 mm hex shaft** (REV-41-1347), cut to 45, 27, 41.2, 68.5 and 19.
- **Belts:** GT2, 6 wide, closed loop: one 200 mm, one 160 mm.
- REV HD Hex motor with a 4:1 cartridge, MG995 continuous servo, AS5600 board, 6 x 2.5 magnet, epoxy or retaining compound, zip ties.

## Build
1. Melt in the inserts. File the shaft ends smooth.
2. **Glue the 45 shaft into the neck** from below, and let it cure. Only friction holds it otherwise, and it would drop on the tyre.
3. Fork: two 608s in the side housing; the wheel with its tyre, two 608s and two sleeves; the 41.2 axle from the right, then the M3 x 12 across the hole behind it; crown pinion, 27 shaft, pod pinion. Spin the wheel: if the crown gear drags, use the 1.3 sleeve on the right and the 0.9 on the left. Then the ring gear and the 1.2 spacer down the neck.
4. Deck: 6003, spacer 10, 6003 in the neck housing. Lower 608, jack spacer, upper 608 from above. Push the jack gear up from below until its three fingers snap. Then the 68.5 shaft, the jack pulley and its M3 x 8. Lower the deck onto the neck.
5. Clutch pulley, M3 x 16, magnet. **Set the clutch now,** with the test pieces' torque jaws: hold the wheel and tighten until it slips at 1.73 kg on the 100 mm arm.
6. Tighten the motor's own set screw on the bench with the 19 shaft in. Then motor, motor pulley, servo, horn, servo pulley, belts. Tension the belts by hand.
7. Snap the AS5600 board into the bridge, fit the bridge with the two M3 x 30, plug in and zip-tie the cables. Re-tighten the frame screws after the first runs.

**To change a tyre:** turn the wheel to 0, 45, 90, 180, 225 or 270 degrees, take out the axle's M3 x 12 and push the axle out with a hex key through the left arm.

## Before kids drive it
- Pass the neck, clutch and frame tests (`cad/test-pieces/README.md`).
- Pull sideways at the bottom of the tyre with 25.5 kg, each way: no crack in the fork.
- Limit the drive motor's current in the code: four stalled motors draw about 34 A.
