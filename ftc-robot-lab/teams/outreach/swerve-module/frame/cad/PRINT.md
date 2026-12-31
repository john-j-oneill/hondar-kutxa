# Printing and building the frame

**Nothing here has been printed yet.** The design assumes the module's three test pieces pass. Every size marked "assumed" is a guess: measure it first.

**It does not meet one must:** a 2,000 N knock on a corner (margin about 0.6). Drive it slowly near walls (see "Before kids drive it").

## Measure first
A wrong size here means a part that doesn't fit.
- **Control Hub:** flange thickness at the screw holes (drawn 9.6, assumed), where each plug sits.
- **Servo Hub:** REV's drawing REV-11-1855-DR gives 85.7 x 47.6, holes 76.2 x 38.1, flanges 6.4. Check them, and where the plugs are.
- **Battery:** size (drawn 113.5 x 23 x 90.5, REV's maximum), where the lead leaves it, how big the fuse holder is (drawn 12 x 18 x 45, assumed).
- **Switch:** cut-out 27.5 x 10.6 (REV's product page), how far its wires need behind it.
- **Module:** its top (145.8 in CAD) and its plugs, for the finger guard.
- **Cables:** each run with a piece of string, before buying.

## Test pieces first
In `coupons/` (`python3 coupons.py` writes them). In the zip: `test-pieces/`. PETG, 4 walls.

| Print | Check | If wrong |
|---|---|---|
| coupon-key-half, **twice**, and one corner-key | Turn one half round, butt them on a flat table. The key drops in with a finger push and the joint opens less than 0.3 | Too tight: XY size compensation -0.05, or sand the key. Too loose: the reverse |
| coupon-switch-cut | Switch snaps in and stays | Change `SW_CUT` in `frame.py` |
| coupon-insert | Both inserts go in flush and straight; a screw holds | Change the hole in the module's `layout.py` only if the module's own test says so |

## Print
0.4 nozzle, 0.2 layers, dry filament, PETG. Load each STL as it lies: **don't turn it**.

| File | Count | Walls, infill | Supports | Brim | Lies | Time, weight each |
|---|---|---|---|---|---|---|
| side-front (side-right, -back and -left are the same shape; the zip has one) | 4 | 4, 10 % | no | **5 mm** | standing on its bottom edge | 7 h 21, 221 g |
| corner-key | 4 | 4, 100 % | no | no | flat plate down | 15 min, 5 g |
| battery-cradle | 1 | 3, 15 % | no | no | standing as on the robot | 4 h 27, 117 g |
| finger-guard | 4 | 2, 20 % | no | no | roof down | 1 h 12, 30 g |

13 parts, 1,142 g, 39.6 h (PrusaSlicer). Without the finger guards: 9 parts, about 1,020 g, 34.8 h.

A side with its brim is 254 x 122 on a 256 bed: centre it, clean the bed, keep draughts off, or the ends lift.

## Buy
**Screws for the frame** (the 16 module-to-frame M3 x 12 and their inserts are on the modules' own list):

| Part | Count | For |
|---|---|---|
| M3 x 8 socket head | 8 | corner keys |
| M3 x 8 countersunk | 2 | battery cradle |
| M3 x 16 socket head | 4 | Control Hub |
| M3 x 12 socket head, with M3 washer | 2 | Servo Hub |
| M3 x 5.7 heat-set insert | 16 | (32 to set in all, with the modules' 16) |

Also threadlocker safe for plastic (assumed: a PETG-safe one), about 30 zip ties.

**Electronics:** Control Hub REV-31-1595, Servo Hub REV-11-1855 (needs the Control Hub app 10.0 or later), battery REV-31-1302, switch cable REV-31-1387. For competition also an Expansion Hub REV-31-1153.

**Cables.** Lengths are the drawn routes plus 50 slack (`python3 model.py`); all assumed until you try string.

| Run | mm (FL, FR, BR, BL) | Buy |
|---|---|---|
| motor power | 913, 531, 523, 905 | REV-31-1526 (100 cm) x2; REV-31-1413 (50 cm) x2: reaches with little to spare |
| motor encoder (4 pin) | 900, 518, 510, 892 | REV-31-1409 (100 cm) x2; REV-31-1408 (50 cm) x2 |
| servo to Servo Hub | 854, 754, 372, 472 | REV-11-1130-PK4 (four 915 extensions; the servo's own lead is taken as 300) |
| sensor, AS5600 to joiner | about 110 each | 30 cm 4 pin REV-31-1407 x2, each cut in half; solder the cut end to the AS5600 |
| sensor joiner at each module | - | REV-31-1388 x4 |
| sensor, joiner to Control Hub | 633, 251, 483, 865 | REV-31-1409 x2, REV-31-1407 x1 (FR), REV-31-1408 x1 (BR) |
| Servo Hub data (3 pin, RS485) | 674 | REV-31-1565 (100 cm) |
| switch to Control Hub (switch has 12 cm) | 824 | XT30 extensions REV-31-1394 (50 cm) + REV-31-1392 (30 cm) |
| Servo Hub power | 518 | XT30 extension REV-31-1394 (50 cm), one end cut off |

## Which plug goes where
| Corner | Motor and encoder port (Control Hub) | I2C bus | Servo Hub port |
|---|---|---|---|
| front left | 0 | 0 (shared with the Hub's own IMU: different address) | 0 |
| front right | 1 | 1 | 1 |
| back right | 2 | 2 | 2 |
| back left | 3 | 3 | 3 |

The front is the side with nothing on it but the cable coils. Control Hub on the right (USB up), Servo Hub at the back, battery and switch on the left. In the competition setup the Expansion Hub goes on the front and the coils move beside it.

## Build
1. Melt in the inserts. Every side takes 4 ledge inserts (the modules' list) and 2 under the key screws. Then: the **right** side 4 (Control Hub), the **back** side 2 (two diagonal Servo Hub places: low toward the right end of the robot, high toward the left), the **left** side 2 (cradle: middle row, the holes 200 and 264 from the side's back end).
2. Stand the four sides in a square on a flat table. Drop the four keys in. 8 x M3 x 8 with threadlocker, **finger tight only**.
3. Push the switch into the cradle. Rest the cradle's two tabs on top of the left wall and drive its 2 countersunk screws (before the battery goes in).
4. Control Hub: 4 x M3 x 16. Servo Hub: 2 x M3 x 12 with washers, its wire terminals toward the right side of the robot.
5. Lower each module in: 4 x M3 x 12 each, tight. The module now holds its corner square.
6. **Square it:** measure both diagonals between the outer corners. Within 2 mm of each other (assumed): then tighten the key screws.
7. Wire it (below). Cables run on top of the walls **inboard of the fins**, and over the corners **on the module side of the arm fins**. Zip-tie through the windows, heads inward, never outside the robot. Spare cable: flat loops on the inside of the front wall, tied up through its windows.
8. Put the four finger guards on: roof on the two arm fins, one zip tie through each tab and fin.

## Servo Hub power
The Servo Hub takes bare wire in its push-in (WAGO) terminals, not an XT30 plug.
1. Take a 50 cm XT30 extension. Cut off the end that does not fit the Control Hub's second XT30 socket (the one that does: dry fit first).
2. Strip 8 to 9 mm (the Servo Hub page: 7.9 to 9.0; wire 26 to 14 AWG).
3. **Red goes to the terminal marked +, black to the one marked -.** The marks are printed by the terminals and shown on REV's drawing (order H L H L + -). Check red is + with a multimeter at the plug before the wires go in: reverse polarity protection is listed, don't rely on it.
4. Tie the cable down within 50 mm of the terminals so a tug can't pull a wire out.

Source: docs.revrobotics.com/rev-crossover-products/servo/servo-hub and drawing REV-11-1855-DR. That the Control Hub's second XT30 may supply it is **assumed**: ask REV or an inspector.

## Swapping a module
1. Cut the guard's two ties, lift it off.
2. Unplug at the hubs: motor power, encoder, the servo at the end of its extension. Unplug the sensor at the joiner. Cut that corner's ties.
3. 4 screws, lift the module straight up with its cables.

## Before kids drive it
- Pass the module's tests (`cad/test-pieces/README.md`).
- **Break test:** print the left and front sides' corner ends (cut to 150 long in the slicer), one key, and a 6 mm plywood copy of the module's four flanges with its lugs. Clamp the left wall; hang weight 200 mm out on the front wall. That is the lift by one wall at 4.7 kg. Predicted: it sags about 15 mm there, and nothing cracks below 6 kg; the first crack is expected in the wall of the key groove.
- Lift the whole robot by one wall a few times, then look for white lines at the corners.
- **Limit speed near walls in the code.** A head-on corner hit on a hard wall reaches the frame's limit at about 0.5 m/s (computed, not tested).
- Re-tighten the ledge and key screws after the first runs, and each event.

## Unproven
Nothing is printed. Assumed: PETG strength (50 along layers, 30 across) and stiffness, screw preload, insert pull-out (a second-hand figure), the H key's fit, the battery catch, every bought part's plug positions and all cable lengths, the Servo Hub's supply, the finger guard's stiffness, knock loads and heights. The strength figures come from a computer model with a rigid module.
