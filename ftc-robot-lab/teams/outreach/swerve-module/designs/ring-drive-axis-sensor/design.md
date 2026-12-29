# ring-drive-axis-sensor

Number marks: S sourced, C computed, A assumed. Sizes in mm.

## How it works

An upright HD Hex (one 4:1 cartridge) turns a jackshaft by a 160 belt, and the jackshaft's gear turns a ring gear that spins about the steering axis on the pod's neck. The ring drives a pod pinion, a 5 mm hex side shaft and a crown gear on the wheel's face. The pod's neck rises through the ring into two 6003s in the fixed deck and carries the steering pulley and the magnet, so the AS5600 reads the pod's own angle on the axis, and an MG995 turns that pulley through a second 160 belt.

## Drive path

| Stage | Ratio (C) | Held by | Load taken by |
|---|---|---|---|
| Motor, 76:21 cartridge | 3.62 (S) | Deck top plate, 4 x M3x8, slotted | Motor's own bearings, including belt pull |
| Belt 20T:20T, 60 centres | 1 | 5 hex stub in the motor socket, boss set screw | |
| Jackshaft (metal, 51 mm) | - | Two 608s in the deck, inner races trapped between gear and pulley, both set-screwed | Lower 608: gear force. Upper: belt pull |
| Jack 22T to ring 40T, m1.25 | 1.82 | | |
| Ring (40T + 24T, one print) | - | One 6003 on the neck, dropped in mid-print, held by printed lips both ways | Ring's radial and tilting loads |
| Ring 24T to pod pinion 15T | 0.625 | | |
| Side shaft (metal, 51 mm) | - | 608 A in the pod deck, 608 C in the right fork arm, either side of the crown pinion | A and C share the pinion forces; pod pinion overhangs A by 9 mm |
| Crown pinion 14T to crown 32T | 2.29 | Set screw on the shaft | Separating force into the wheel's 608s |
| Wheel axle (5 hex, 40) | - | Blind sockets in both fork arms; two 608s in the wheel | Weight and knocks |

Overall 9.4:1 (C); 1.71 m/s at 80 % of free speed (C). Reduction after the crossing k = 1.43 (C); holding a full push needs 1.38 at this steering ratio (C).

Steering the pod with the motor held turns the wheel 0.70 rev per pod rev (C). Code must add 6.6 motor revs per pod rev.

## Steering path

MG995 spline, horn, 36T pulley, 160 belt (47.0 centres), 30T pulley keyed to the neck (D flat) and clamped by one M3x50 that goes up the neck from below into an insert in the pulley. Ratio 1:1.2 (C). The neck runs in two 6003s 13.5 mm apart (C). Wheel load goes up: arms, pod deck, neck shoulder, ring-bearing inner race, printed spacer, lower 6003, deck lip. The servo screws to two deck ledges through slots (tension).

Sensor: a printed bridge on the deck holds the board over the magnet, gap 2.45 mm (C). Nothing geared sits between wheel fork and magnet.

## Main sizes

- Wheel 64 x 25 (PETG hub, TPU tyre), sweep radius 34.4; axis 38 from both outer edges; edge gap 3.6 (C).
- Plan 100.0 x 100.0 (C), no spare: motor hex and its corner set it. Height 151.6 (C). Floor gap 10.0 (C), set by the crown teeth and motor plugs: no spare.
- Turning parts stay within 36.4 of the axis; closest to a fixed part 0.93 mm (right arm to motor corner), swept every 4 degrees (C).
- Belt tension travel: motor about +/-0.7, servo about +/-1 (A).

## Assembly order

1. Print. Pause the ring for its 6003. Set 13 inserts. Cut 4 shafts from three 75 mm (S). Solder the sensor lead.
2. Right arm: 608 C, crown pinion. Press 608 A into the pod deck from below. Push the arm up into the deck (journal into A, lip under A), 2 screws. Drop the side shaft through, set screw the crown pinion, put the pod pinion on top.
3. Slide the ring down the neck into the pod pinion; spacer.
4. Deck: 6003s from below and above; jack 608s, jack gear, shaft, set screw. Lower the deck onto the neck (second spacer between the 6003s) and into the ring gear. Jack pulley. Neck pulley, then the M3x50 from below. Magnet.
5. Wheel (two 608s, tyre) and axle onto the right arm; slide the left arm in; 2 screws from above at 29 mm radius (turn the pod so the driver misses the deck ribs).
6. Motor stub and set screw first, then motor, pulley, servo, belts, tension, sensor bridge.

## Bolting to the frame

Four flanges under the inner faces at (x, y) = (97.2, 3), (97, 57.2), (3, 97), (50, 97), tops at z 101. The module goes up into the frame from below; four M3x12 from below into inserts in a frame ledge over the flanges. Wheel loads push the flanges into the ledge, not against the screws. Pads on the x = 100 and y = 100 faces (z 107 to 129) bear on the frame for corner knocks.

## Knock loads (A: PETG 50 MPa in plane, 30 across layers; 303 hex yield 205 to 415)

| Case | Sum (C) | Result |
|---|---|---|
| 660 N up, axle, each side | 330 N x 4 mm = 1.3 Nm; hex Z 13 mm3 = 102 MPa, 204 at peak | Holds, little margin if the steel is soft |
| 660 N, neck shoulder (19 on 16.9) | 59 mm2 = 11 MPa, 22 peak | Holds |
| 660 N, lower 6003 axial | 1.3 kN peak against about 1.6 kN (A) | Holds |
| 2000 N corner | diagonal rib 9 x 23.5 = 9.5 MPa; to the frame by the two face pads | Holds on paper if the frame bears on both pads |
| Side force at the floor (not a coach load) | neck Z 473 mm3, arm 110 mm: 30 MPa at about 130 N | **A kick of 250 N on the wheel would break the neck** |
| Snag, 2.5 Nm about the axis (duty.md) | 2.1 Nm at the servo against about 1 Nm stall | **No give or stop: servo takes it** |

## Unproven, worst first

1. **Crown teeth.** 4 mm of contact, m1.25 PETG. At motor stall about 49 N, 39 MPa (Lewis, A); at wheel slip about 29 MPa. Test: print crown and pinion, run on the motor against a brake, 10 minutes at 8.5 A limit and at a lower limit.
2. **Sensor centring.** D4 passes only with the magnet within 0.25 of the chip; it passes through pulley, neck, two bearings, deck, bridge and board (about 0.3 RSS, A). Test: log the AS5600 while turning the pod by hand against a printed protractor.
3. **Ring on one 6003.** Its two meshes are 20 mm apart and can tilt it. Test: print ring, neck and both pinions; load by hand and look at the mesh.
4. **Neck in bending**, printed upright across layers. Test: pull sideways at the axle with a spring scale to 100 N.
5. **Belts.** Drive belt sees about 60 N at motor stall (C) against about 26 N working (S); short tensioner travel. Test: stall the wheel with the current limit set.
6. **MG995.** Speed, play and slowest steady speed. Steering: 90 degrees in 0.31 s idle, 0.55 s against drive (C); design play 1.5 degrees plus servo play x 1.2.
7. **Thin walls.** Right arm's C seat (1 mm), frame flanges (about 1 mm round the hole), motor corner gap 0.9, jack set-screw head 0.15 from a bearing: print and check before the full module.

## Figures (check_design.py: 0 problems)

17 printed pieces (15 designs), 69 bought, 19 lines, 95 steps, about 196 g and 3.6 h of printing (A, volume at 12 mm3/s). Priced parts about $85 (S prices); sensor board, shafts, inserts, screws and cable unpriced. Reading error 1.2 degrees, pointing error 2.85 degrees (C from A inputs).

Not modelled: gear teeth above pitch diameter, printed tongues and D flats, zip-tie points, wires beyond the plug stubs. Set screws run past the insert's end to the shaft flat. The deck prints top face down, with removable supports under the servo ledges.
