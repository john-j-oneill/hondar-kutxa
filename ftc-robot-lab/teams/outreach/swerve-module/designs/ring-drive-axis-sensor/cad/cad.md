# ring-drive-axis-sensor: the module in CAD (after the one fix round)

Frame ledge to wheel: 18 printed parts (330 g, 15.5 h: deck 120 g 5.1 h, fork 85 g 3.3 h, tyre 21 g 1.7 h, PrusaSlicer through `scripts/cad.py`), 4 ledge blocks (field parts, ours to invent), every bought part, 14 M3 screws, 10 inserts, 2 nylocks, 2 washers. 99.9 x 99.9 in plan, 145.8 high, 10 under everything but the wheel, no wire below z 10. **The three test prints are assumed to pass, as the coach said. Nothing has been printed.**

Files: `model.py`, `printed.py`, `gears.py`, `layout.py`; checks `check_gears.py`, `check_assembly.py`, `strength.py`. After `cad.py`, `python3 model.py` writes the two spare sleeves (0.9 and 1.3).

## Goes together
1. Cut 5 shafts (core 45, side 27, axle 41.2, jack 68.5, motor 19). Set 10 inserts. Print the ring with a pause at **16.0** (6003 in).
2. **Epoxy (or retaining compound) the steel core into the neck.** Only friction holds it otherwise, 1.2 above the tyre.
3. Fork: 608s; wheel with bearings and two sleeves; axle in from the right, then the M3 x 12 across the bore behind it; crown pinion, side shaft, pod pinion; ring and 1.2 spacer down the neck.
4. Deck: two 6003s and spacer; lower 608, jack spacer, upper 608 from above; jack gear up from below until its three fingers snap; jack shaft, jack pulley, its M3 x 8. Deck down on the neck.
5. Clutch pulley, pinch screw, magnet. **Set the clutch now**, before motor, servo and belts: test piece 2's torque jaws on the pulley, screw head pointing away from the servo (or up to 60 deg toward the back), hold the wheel, tighten until it slips at 1.73 kg at 100 mm.
6. Tighten the motor's own set screw on the bench. Motor, motor pulley, servo, horn, pulley, belts (tension by hand: no stop, no gauge).
7. AS5600 up onto its pins until both fingers snap; bridge, two screws; cables, zip ties at the motor can, the deck's tab and the flange 1 column. Drop into the ledges, four screws.

Repair: tyre = take out the axle screw, push the axle out with a hex key through the left arm (wheel at 0, 45, 90, 180, 225 or 270 deg). The pinch screw key reaches with the wheel at 105, 225 to 285 or 345 deg. Tyre slots open on one face only.

## Gears and fits
| Mesh | Ratio | Profile shift | Backlash at pitch circle (measured in the model) |
|---|---|---|---|
| Jack 19 to ring 34, m1.25 | 1.79 | 0 | `BL_JACK_RING` 0.25 (0.252 to 0.257) |
| Ring 23 to pod pinion 16 | 0.70 | -0.064 / +0.064 | `BL_RING_POD` 0.25 (0.253 to 0.258) |
| Pinion 13 to crown 27 | 2.08 | +0.24 | `BL_CROWN` 0.30 (0.284 to 0.294; 0.16 to 0.38 over the 0.1 float) |

**Play at the wheel 2.16 deg, 1.13 mm at the tyre** (crown 0.98, ring 0.70, jack 0.48). Steering belt play 0.25 (assumed) is 1.5 deg. If the crown drags with the wheel pushed toward its pinion (a 0.2 print error overlaps 0.13), swap both sleeves for 1.3 right and 0.9 left.
Fits: hex 5.08 (core 5.05), 0.8 reliefs, bearing seat +0.15, insert 4.2 x 7, M3 clear 3.4 (assumed), journal 7.9, sleeve bore 5.9, bridge peg 3.0 in 3.1 (last three assumed; no coupon yet).

## Strength (`strength.py`; hand sums on sections cut from the solids; 50 along layers, 30 across, assumed)
| | margin |
|---|---|
| Fork deck, 250 N sideways (x 1.5 for peaks), along layers | 1.45 |
| Web over axle / arms | 2.9 / 6.6 |
| Neck at the lower 6003 (test 1 assumed) | **1.26** |
| Flange columns 0, 1 (main alone), 2, 3 | 1.63, 1.59, 1.45, 1.55 |
| Flange 1's second column alone | **0.82** (the main one carries the load without it) |
| Rib 3, web under column 1 (the review's FEM scaled, not re-run) | 1.8, 2.2 |
| Lugs | 1.46 to 1.55 |
| Axle at 660 N / 1,320 N, hex yield 205 | 1.33 / **0.67** |
| Crown tooth at stall, pod pinion tooth | 1.68, 1.39 |

## Flags from `cad.py` and supports
Full run: **0 problems**. It notes flat undersides on the fork (1083 mm2, printed on its side), deck (2340), ring (737, under the 34T floor) and clutch pulley (207, test piece 2's own notches): these print on support. Its "close" lines are mounted faces, running faces, bearing bores, belts in their grooves and gear meshes.
Deck: the support touches no bearing seat (checked in the G-code, one 63 deg cone under the upper neck seat). It costs about 23 g and 0.9 h (120 g, 5.1 h with; 97 g, 4.2 h without).

## Test pieces that no longer match (not edited)
`test-pieces/model.py`: groove 116.2 to 119.3 becomes 115.95 to 119.55 (3.6 wide). Frame piece 3: flange 2's screw y 94.9 to 95.4, column y 84..92 to 80..91.85, lug now U-shaped. The neck itself is unchanged and still prints lying down (turned a quarter in the fork).

## Measure before printing
HD Hex socket depth (6 assumed), can, face holes, set screw. MG995 case (the window takes 0.5 a side), ears, holes, horn screw. Plugs, cable sizes. Bearing sizes and the 6003's corner chamfer (0.3 assumed). Magnet. Coupons: spur backlash, GT2 groove, 7.9 journal, 5.9 bore, 3.0 peg. Hex yield: a cut length on supports 35 apart must spring back from 47 kg in the middle. Break test of the fork: 25.5 kg sideways at the tyre's bottom, each way.

## Still worries me
- Neck strength and clutch hold are assumed passed; the neck is the lowest printed margin that carries a side hit.
- Every strength figure is a hand sum; the fork and deck changed a lot and no FEM was re-run. No fillets at the corners the review named.
- The axle at a 1,320 N knock if the hex is soft.
- Jack gear's fingers: 0.35 of barb each, untried.
- The clamp insert has 1.06 of wall past 2.5 in and less at its mouth (as test piece 2).
- Flange 1 and frame inserts have about 1.2 to 1.3 of wall.

## Answers to the reviews
**Structures**
1. Fork deck: fixed. Printed on its -x side, deck widened to 27 with a deep rib each side. 0.6 to 0.95 becomes 1.45 (hand).
2. Web over the axle: fixed, top at z 39 (6.5 high), 10 MPa across layers.
3. Flange 1 column and web: main column and web extended, web 4 wide with a 45 deg wedge, bigger lugs. No 2 mm fillet. 1.59 alone.
4. Flange 3 rib: 8 wide with a wedge into the column. No 3 mm fillet.
5. Axle 1,320 N: not changed (no room for the bearings to move). Measure the yield, above.
6. Crown teeth: face 14.6 to 20.6; `check_gears.py` passes; 1.68.
Flange loads and break test: loads used as given (the old "452 N on flange 1" is dropped). Break test kept, above.

**Assembly**
1. Jack gear: fixed without a screw (barbed fingers below the lower bearing, shaft end above); the check finds it stopped both ways.
2. Axle: fixed, push hole in the left arm.
3. Set screws: the axle has a screw across the bore past its end instead; both pulleys' tips reach 1.0 past the flat before the head seats (checked).
4. Wheel hub: fixed, flat at the disc face; no boss.
5. Leg and clips removed; zip ties instead. No support in any seat.
6. Bridge: two pegs (hole and slot) place it; two pins and two snap fingers hold the board; the board's screw and insert are gone. 0.05 a side nominal: within 0.1 only if the pegs print true.
7. Sleeves: one design both sides.
8. Clutch: step 5.
Order, access, fits, repair: motor set screw on the bench (step 6); belts by hand; fork to motor now 0.60; fits as listed; the other notes stand.

**Mechanism**
1. Set screws and axle: as assembly 2 and 3.
2. Jack gear: as assembly 1. The gear's and pulley's bosses are stepped to 11 across to bear on inner rings only.
3. Gaps: pod pinion top cut to 71.0 (face 3.5), short steering travel 46.2 (belt still 0.76 slack there), fork relieved 0.25 under the ring, horn relief in the deck, servo lead moved. All turning gaps 0.50 or more at both belt ends, except the crown pinion's 0.3 to the fork boss it rides on. Ring dropped 0.2 and tilted 0.6 deg: fork 0.39, deck 0.52, bearing 0.57, pinion 0.99; its own jack mesh closes to 0.08.
4. Neck core: epoxy, step 2 (no feature: none fits without changing the tested neck).
5. Groove 3.6; spur backlash 0.25; spare sleeves for the crown. No 7.9 journal coupon exists yet.
6. Sensor: as assembly 6.
