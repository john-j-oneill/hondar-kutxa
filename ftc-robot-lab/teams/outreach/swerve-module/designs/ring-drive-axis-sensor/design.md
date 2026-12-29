# ring-drive-axis-sensor

Number marks: S sourced, C computed, A assumed. Sizes in mm. Strengths as the review assumed them (A): PETG 50 MPa along the layers, 30 across; hex yield 205 MPa; M3 preload 500 N.

## How it works

An upright HD Hex (one 4:1 cartridge) turns a metal jackshaft by a 200 belt, and the jackshaft's gear turns a ring gear that spins about the steering axis around the pod's neck. The ring drives a pod pinion, a 5 hex side shaft and a crown gear on the wheel's face. The neck rises through the ring into two 6003s in the fixed deck and ends in the steering pulley and magnet, so the AS5600 reads the pod's own angle on the axis, while an MG995 turns the pulley through a 160 belt.

## Drive path

| Stage | Ratio (C) | Held by | Load taken by |
|---|---|---|---|
| Motor, 76:21 cartridge | 3.62 (S) | Deck top plate, 4 x M3x8 in slots | Motor's own bearings |
| Belt 200, 40T:40T | 1 | 5 hex stub in the motor socket, boss set screw | 30 N at stall |
| Jackshaft (metal, 67) | - | Two 608s in the deck, both pulley and gear set-screwed | Lower: gear force. Upper: belt pull |
| Jack 19T to ring 34T, m1.25 | 1.79 | | |
| Ring, 34T + 23T, one print | - | One 6003 on the neck, pressed in from above | Ring's radial and tilting load; can sag 0.5 onto the pod pinion's cap |
| Ring 23T to pod pinion 16T | 0.70 | | |
| Side shaft (metal, 30) | - | Pod pinion in 608 A, crown pinion under 608 B, both in the fork deck | B takes about 120 N, A 70 N; no screws, both pinions are captive |
| Crown pinion 13T to crown 27T, 6 face | 2.08 | Turns on a post of the right arm | Separating force into the wheel's 608s |
| Wheel axle (5 hex, 48) | - | Sockets in both arms, set screw; two 608s in the wheel | The right 608 sits 4.5 further out, inside the crown, to shorten the axle's lever |

Overall 9.4:1; 1.61 m/s at 80 % of free speed (C). Reduction after the crossing k = 1.45; a full push needs 1.38 (C). Steering with the motor held turns the wheel 0.69 rev per pod rev: code adds 6.5 motor revs per pod rev (C).

## Steering path

MG995, horn (four screws), 36T pulley, 160 belt (47.0 centres), 30T pulley in which a 10 x 10 socket, 5 deep, sits on the neck's square. A set screw in a groove holds it down. Ratio 1:1.2 (C). The neck runs in two 6003s, 20 between centres. Upward wheel load: arms, fork deck, neck shoulder, ring bearing's inner race, spacer, lower 6003, deck lip. The pod's own weight hangs on the pulley's set screw. A printed bridge holds the AS5600 2.0 above the magnet.

## Main sizes (C)

- Wheel 60 x 25, sweep radius 32.5; axis 38 from both outer edges; edge gap 5.5.
- Plan 99.98 x 99.98 (no spare), height 144.4, floor gap 10.0 (no spare).
- Smallest running gap of a turning part to the motor: 1 or more.

## Assembly order (92 steps, listed in design.json; paths checked by build.py)

1. Cut 4 shafts (from three 75), solder the sensor lead, set 13 inserts (4 in the frame ledge).
2. Fork: 608 A from above, 608 B in from the right and up. Wheel (two 608s, sleeves, tyre) up between the arms, axle from the right, set screw.
3. Crown pinion from the right onto its post, side shaft down through A and B into it, pod pinion on top. 6003 into the ring; ring down the neck into the pinion; thin spacer.
4. Deck on the bench: 6003 from below, 10 spacer from above, 6003 from above, two jack 608s, jack gear and shaft, set screw. Lower the deck onto the neck and ring.
5. Jack pulley, neck pulley, magnet. Motor (stub and boss screw first) up under the plate, pulley. Servo from above, both belts, tension, sensor bridge, plugs.

## Bolting to the frame

The module drops in from above. Four flanges, tops at z 126, sit on a frame ledge (top z 118) at (x, y) = (68, 6), (94.5, 58), (5, 94.9), (49, 94.9); four M3x12 go down into inserts in the ledge, so the top stays open. A 3 x 3 lug under each flange and face pads at x = 100 and y = 100 locate it. Walls round each hole are 2.2 or more. The ledge itself is not designed.

## Knock loads (loads.py; all on assumed strengths)

| Case | Result (C) |
|---|---|
| **250 N sideways, neck** (weakest) | 46 MPa just under the lower 6003 (z 87), 48 at its middle: **breaks at about 260 to 270 N**, printed lying down. Printed upright it would break at 164 N |
| 250 N, axle / right arm / left arm | yield or break at about 500 / 425 / 550 N |
| 250 N, bearings | neck 6003s 1.4 and 1.15 kN radial (static about 3.2); wheel 608s 0.33 kN radial, one takes 250 N axial (C0 1.37) |
| 250 N, frame | worst screw 432 N of 500 preload: stays shut. Friction 600 N against 250 N shear. Flange columns up to 29 MPa |
| 660 N up through the wheel | axle 160 MPa; screw 451 N; neck shoulder 10 MPa. At a 1320 N springy peak the axle sees 321 MPa (yield 205 to 415) |
| 2000 N at the corner | walls 11 MPa, corner rib 7; the face pads bear on the frame. Ring squash of the bearing housing not analysed |
| Gear teeth, motor stall | 10 to 30 MPa |
| Snag, 2.5 Nm about the axis | 2.1 Nm at a servo that stalls near 1: **no give or stop** |

## Print orientation

Fork lying on its left side face, so the neck and arms have their layers along them. It needs supports under the neck, which is a bearing seat: clean it up. Deck top face down, supports under the servo ledges. Gears and pulleys flat. Overhangs are not checked.

## Unproven, worst first

1. **Neck in sideways bending**, only 4 to 9 % over 250 N. Test: print the fork, hold the neck in two 6003s, pull at floor height with a luggage scale to 300 N.
2. **Frame joint**, only 10 to 14 % under an assumed preload. Test: flange and ledge coupon, pull to 450 N, watch for lifting.
3. **Gears and ring on one 6003**: tilt between two meshes. Test: print ring and both pinions, run against a brake.
4. **Sensor centring** within 0.25 through pulley, neck, bearings, deck and bridge. Test: log the AS5600 while turning the pod by hand. Under 250 N the magnet shifts about 0.4, then returns.
5. **Belts**: drive 30 N at stall against 26 working; tension travel about +/-1 (A, slots not modelled).
6. **MG995**: speed, play, slowest speed. 90 degrees in 0.31 s idle, 0.53 s against drive (C).

## Figures (check_design.py: 0 problems; build.py: 0 problems)

76 pieces (17 printed, 59 others, 18 lines), 92 steps, about 192 g and 3.5 h of printing (A). Priced parts about $85. Design play 1.5 deg, reading error 1.2, pointing error 2.85 (C from A inputs).
