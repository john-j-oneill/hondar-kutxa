# two-belt-bevel

A motor standing beside the wheel turns a metal shaft down the steering axis through a 200 mm belt; in the pod a printed 12:20 bevel turns a cross spool, and a 160 mm belt takes the drive down to the wheel. An MG995 turns the pod with a second 160 mm belt, and an AS5600 reads a 30T follower geared 1:1 to the pod. Sideways hits are carried by a wide disc on the pod that bears on the underside of the mid plate, not by the pod's neck.

Sizes are **computed** by `gen.py` unless marked **sourced** or **assumed**. `assemble.py` checks the build order, `loads.py` gives every load figure here, `sketch.py` draws the sketch.

## Drive, motor to wheel

| Step | Parts | Held by | Loads taken by |
|---|---|---|---|
| Motor | HD Hex + 3:1 cartridge (2.90, sourced) | Four M3x8 through the deck | Deck |
| Top belt 200, 40:40, centres 60 | 40T pulleys on a 21 mm motor stub and the centre shaft, each clamped by an M3x6; idler on M3x20 | 608 in the deck, motor output | Deck 608, pod 608 |
| Centre shaft, 63 mm of 5 hex | 12T pinion at the bottom, spigot in the pod 608 | Turntable | Pod 608 |
| Bevel 12:20, module 1.5 | Crown, hub and 22T pulley in one print (cross spool) | On a 51 mm hex axle; hex bushes in two 608s in the yoke | Cross 608s |
| Pod belt 160, 22:44, centres 46.5 | 44T pulley part of the wheel; idler pin above the tyre, clamped from outside | | Cross and wheel 608s |
| Wheel 60 x 25, TPU tread | 608 in the wheel, 608 inside the pulley (22 bore), sleeve on a fixed 48 mm hex axle | Both inner rings held between the sleeve collar and a boss on each plate | 608s, axle, yoke |

9.66:1, 1.56 m/s on tiles, k = 3.33. Both pod axles go in through plate A and are kept in by one cover, held by the two tie screws.

## Steering, servo to wheel

MG995 (four M3x20 in slots) -> its horn -> 34T pulley (two self-tappers and the centre screw) -> 160 belt, centres 47 -> 32T pulley, three M3x20 into the pod's neck -> turntable -> yoke -> wheel. Ratio 1:1.06.

- **Turntable** (one print): disc r 35.7, 8 thick; 30T sensor gear; 17 mm neck. Four countersunk M3x12 into the yoke's top.
- **6003:** inner ring clamped between a boss on the gear (above the gear face, so the gear touches only the inner ring) and the pulley's collar. Outer ring between a lip in the mid plate and the top ring.
- **Disc:** runs 0.25 under the mid plate and does not touch in normal driving. A side hit tips the pod until it does; the disc pushes down on the pod and the 6003 pushes up.
- **Sensor:** follower gear, 608, magnet cap (one M3x10) and magnet in the mid plate. The top ring holds that 608 too and carries the AS5600 on two screws and two printed pins.

## Sizes (mm)

Axis 36, 36; motor axis 78.4, 78.4; servo shaft 83, 36; cross axle 76.5 up; top 152; lowest non-wheel part 14.5. Square 100.0 (mid plate to 100, motor corner 99.6).

## Check figures

| | |
|---|---|
| check_design.py / assemble.py | 0 problems / 0 problems |
| Printed + bought = pieces; steps | 21 + 92 = 113; 133 |
| Play / reading / pointing (deg) | 1.12 / 1.42 / 2.78 |
| 90 deg idle / driving (s) | 0.33 / 0.39 |
| Filament | about 227 g (from simplified solids) |

## Assembly, in order (133 steps in design.json)

1. 26 inserts, four cut shafts, sensor lead soldered.
2. Wheel: tread, 608 A, sleeve, 608 B from the pulley face, belt over the pulley.
3. Yoke: cross 608s and bushes in from the sides; spool and wheel slide in together with the belt round both; both axles through plate A; idler pin and screw, tension; cover and two tie screws.
4. Turntable: 608 and pinion from below, shaft from above, tighten the pinion screw; lower onto the yoke; four screws.
5. Mid plate, on the bench: 6003, sensor 608, follower, magnet cap, top ring, three screws, board. Lower it over the neck.
6. Steering pulley, three screws. Servo from below, horn, pulley, belt, tension.
7. Motor under the deck, stub, deck 608; lower onto the mid plate; three posts screws.
8. Top pulleys, belt, idler. Cables, frame screws, sensor zero.

`assemble.py` moves each part along a straight path past what is there and puts a 3 mm x 45 key on each screw head: 1,546 positions. It does not move belts or cables or check spanner room.

## Frame

Four M3x10 into the y = 100 face: two in a skirt on the mid plate (x 8, 30; z 84), two in a tab on the deck (x 14, 34; z 136), with a printed tongue on the frame (J3; not modelled). Nothing on the x = 100 face, where the servo and motor are.

## Knocks

PETG 50 MPa along layers, 30 across; hex yield 205; preload 500 N (all assumed, from the first look).

**Sideways at the floor (must hold 250 N). First limits, weakest first:**

| Force | What gives |
|---|---|
| 349 N | Yoke plate root at the bridge, with a 1.5 corner factor (523 without) |
| 350 N | Frame joint, force along x, on screw friction alone (tongue ignored) |
| 359 N | Three pulley screws: the collar joint opens (worst heading) |
| 385 N | Yoke plate through the cross bearing pocket |
| 389 N | 6003 axial (static taken as 1,625 N) |
| 396 N | Frame joint, force along y |

The disc joint opens at 475 N; wheel axle 614; wheel 608 1,200. The neck reaches 12 MPa before the disc touches (25 with a 0.5 gap). **Without the disc touching it would be 69 MPa, so the gap matters.** The wheel moves roughly 4 to 5 mm at 250 N (plate bending, assumed modulus 2,000 MPa).

**660 N up:** wheel 608s 440 and 220 N; axle 173 MPa; 6003 and three top ring screws, about 220 N each. **2,000 N at the corner:** into the mid plate and frame, not through the pod. **2.5 Nm snag:** 245 N in the steering belt; the three pulley screws hold 2.5 Nm by friction, no margin.

## Unproven, worst first, with a cheap test

1. **Pod belt:** 72 N at motor stall against about 26 N working, 75 quoted maximum (43 N with a 5 A limit in code, which the 20 A fuse needs anyway). Test: hang 75 N on the wheel pulley and watch for a jump.
2. **The disc.** Needs the 0.25 gap, and its figures assume a rigid mid plate. Test: print turntable, yoke and mid plate; pull 25 kg sideways at the tread; measure tilt and look for marks.
3. **Screw preload in PETG** creeps. Test: mark the pulley screws and collar, run 200 reversals, recheck torque a week later.
4. **Printed bevel**, no shim; about 16 MPa at motor stall (rough). Test: 30 min against a braked wheel.
5. **Servo fit:** horn, ear holes, shaft position and heights are assumed. Test: measure one before printing.
6. **Printing:** top ring and deck have features on both faces and need outside supports; bores in the yoke print sideways.
