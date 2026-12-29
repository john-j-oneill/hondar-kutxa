# top-belt-crown: swerve module

An upright motor at the module's inner corner drives a 200 mm belt across the top, a hex shaft down the steering axis, a spur pair, a short side shaft and a pinion on a crown gear printed on the wheel's face. A servo, shaft down above the steering gears, turns a 17T gear on the pod's neck, and an AS5600 reads a second 17T gear. The pod's neck runs in one 6003 printed into the middle deck, and two pads on the pod's lid bear on that deck when the wheel is hit sideways.

mm, N, Nm. Figures are **computed** (`figures.json`, `loads.py`); strengths and fits are **assumed**. `gen.py` writes `design.json`; `build.py` plays the build order.

## Drive path

| Step | Ratio | Held by |
|---|---|---|
| Motor (one 5.23 cartridge), 19.5 hex stub in its socket with the motor's set screw, 40T pulley | 5.23 | Motor face, 2 x M3x8 in slots |
| 200 belt, centres 60, to 40T pulley; motor slides 2 in, 0.6 out | 1 | |
| Central hex shaft 76.5 on the steering axis | | 608 in the top deck, 608 in the fork; rests on the fork, capped by the pulley, held down by the guard |
| Spur 20T to 18T (module 1.23) | 0.9 | Side shaft 23.4 off axis, 40 long, two 608s (fork and lid) |
| 12T pinion to 24T crown (module 1.5) | 2 | Pinion sits on a fork shelf |
| Wheel 62 x 25 on two 608s, fixed 39 hex axle | | Fork cheeks, one M3x8 set screw |

Total 9.42:1, 1.66 m/s on tiles. Reduction after the axis 1.8, so steering turns the wheel 0.56 turn per turn (code corrects it).

## Steering and sensing

- MG995, horn screwed into a 19T gear, to the 17T pod gear, module 2, face 8. Ratio 1.12: 90 degrees in 0.32 s idle at 62 rpm (0.39 s at 50), 0.46 s cruising.
- Neck and pod gear are one print. Three M3x20 clamp the 6003's inner ring between neck and lid. The lid's four posts sit 1.5 deep in the fork deck, four M3x18.
- The 6003 is dropped into the middle deck at a print pause (11.2 mm) and lipped both sides (1.2 and 1.5), so it is held both ways.
- Sensor gear on its own 608 with the magnet in its top. The AS5600 board hangs from the top deck by two M3x6, gap 1.5; two pins from the top deck stop the gear lifting. One reading per wheel angle.
- Design play 0.67 degrees (servo's own, assumed 1.5, adds 1.7). Reading error 1.37. Pointing error 2.55.

## Sizes and counts

Square 100.0; axis 35.75 from both outer edges; wheel sweep 33.4; height 153.5 (S8 "about 150": the 43 servo sits above the gears; a 39 body gives 149.5). Lowest non-wheel point 10.0. Levels: fork 63 to 71, spurs 72 to 79, lid 80 to 88, middle deck 88.8 to 101.5, steering gears 102 to 110, top deck 125 to 132, belt 134 to 140, guard 143.5 to 146.5.

**90 pieces** (16 printed, about 253 g and 5 h, and 74 bought), **109 steps**. Bought: HD Hex with one cartridge, its stub, MG995, AS5600, magnet, 7 x 608, 6003, 200 belt, 3 cut shafts from two 90 bars, 3 cables, 26 inserts, screws M3x6 x2, x8 x9, x10 x8 (frame), x18 x4, x20 x5.

## Assembly

`design.json` lists all 109 steps. `build.py` moves 74 parts and screws along their paths, runs a 4 mm key 60 long onto each of the 20 module screws and slides the motor: no problems. Frame screws are not modelled.

1. Cut shafts, solder the sensor cable, glue the magnet, fit the tread.
2. Wheel: two 608s and the sleeve. Fork: inserts, two 608s. Lift the wheel in, push the axle in, set screw.
3. Pinion along the shelf, side spur, side shaft, central spur. Press the upper 608 into the lid; lid on, four screws.
4. Print the middle deck, pause, drop in the 6003. Sensor 608 and gear. Bring the pod up underneath, put the neck down through the 6003, three screws.
5. Top deck on the bench: AS5600, top 608, servo from below (two screws), **then** horn and gear onto the spline, then the motor.
6. Central shaft down the neck; top deck on, four screws. Push on pulleys, belt, tension. Guard, two screws. Plugs.
7. Adjust: pod turns free with no more than a paper's gap at the lid pads; store sensor zero.

**Print:** wheel crown up; fork deck top down; neck gear down; middle deck underside down; top deck top down; lid top down with open support under its plate (under 2 deep); side spur needs open support under its teeth. Chamfer small overhangs.

**Frame:** the two inner faces (x = 100, y = 100) each take 4 x M3x10 from the frame side into inserts at z 93 and 119, with a frame tongue 2 deep in a groove at z 103 to 107. The frame is not designed.

## Loads

PETG 50 along layers, 30 across; hex yield 205; screw preload 500.

**250 N sideways at the floor, either way, any wheel angle.** The force runs along the axle, so it only tips the pod and module about one axis. Capacities, lowest first:

| What gives | N |
|---|---|
| Frame joint opens (one face taking it all) | 387 |
| Lid plate between pads and posts | 391 |
| Axle yields (seats mid-hole; 685 if it bears at the faces) | 447 |
| Neck-to-lid joint opens | 482 |
| Fork legs, +y cheek | 501 |
| 6003 axial, lid pad roots, lower lip, -y cheek | 522 to 546 |
| Lid-to-fork joint opens | 648 |

**This rests on the lid pads.** They sit 0.1 under the deck, 30.5 from the axis, and take the tipping as a push of 780 N at 250 N, leaving the 6003 to hold the pod central. If they did not touch, the neck-to-lid joint would open at about **180 N** (16.5 Nm): a 17 mm printed neck cannot do this alone. They touch after 11 arc minutes of tilt. The bearing's tilt stiffness is not known here, so this is the first thing to test.

- **2,000 N corner:** deck and walls are flush with the outer edges, 2.3 outside the wheel; under 4 MPa in the deck.
- **660 N up:** axle 103 to 166 MPa; at a 1,320 N peak 205 to 331, so it may bend. 6003 top lip 25 MPa at 1,320.
- **2.5 Nm snag:** steering teeth 30 MPa; the servo sees 2.8 Nm, over its stall. At 8 Nm the teeth break (97 MPa).
- **Current:** about 28 A for four motors at wheel slip against a 20 A fuse: limit in code.

## Unproven, worst first

1. **Lid pads against the single 6003** (above). Test: print middle deck, neck, lid and fork; pull sideways at the floor to 250 N with a spring scale, watching the neck joint.
2. **Printed crown and pinion** 10 to 20 above the floor, carrying grit. Test: axle 0.3 off each way, 1 Nm, tile dust, 2 h.
3. **6003 caught mid-print**, and the lips over it. Test: coupon of the seat alone.
4. **Servo speed, play, creep and snag.** Test: MG995 on the Servo Hub, logged with the AS5600.
5. **Magnet centring** rides on two screwed joints (top deck to walls, board to deck) against 0.25 wanted. Test: log the reading over a full turn.
6. **Guessed sizes:** servo ears, horn, height; AS5600 holes.

**Open:** no floor margin for tread squash; no zip-tie points or print coupons; belt guarded on top only and steering gears open at the sides; the axle set screw runs past its insert (J6).
