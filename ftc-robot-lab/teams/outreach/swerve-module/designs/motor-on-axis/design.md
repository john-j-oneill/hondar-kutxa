# motor-on-axis: one swerve module

Numbers are **S** sourced (repo files), **C** computed (`gen.py`, `sums.py`, `build.py`, `check_design.py`) or **A** assumed. mm.

## How it works

The drive motor hangs shaft down on the steering axis and turns a hex shaft through the pod's hollow neck; a 24:24 spur pair and a 12:28 pinion and crown turn the wheel. A servo, also shaft down, turns a 24-tooth gear on top of the neck through a 32-tooth pinion. A second 24-tooth gear on that neck gear carries the magnet under the AS5600. The whole pod (both legs, gear housing and neck) is **two printed halves** split along the wheel's plane: everything inside is laid into one and the other closes it.

## Drive path

| Part | Held by | Loads taken by |
|---|---|---|
| Motor, one 76:21 cartridge | 3 M3 into its face (S), top plate | Top plate, 3 standoffs, deck |
| Drive shaft, 5 hex, 56.5 | Motor socket and its M3 set screw (S); axis spur's sleeve in a 608 | Motor bearing and 608 |
| Axis spur 24T m1 | Its sleeve in the 608; floor under it | |
| Side shaft, 29.5, 24 off the axis | 608 above and 608 below the second spur (the same print) | Spur and pinion forces: these two 608s |
| 12T pinion m1.25, 5.5 face, 11 below the lower 608 | Sleeve up through the lower 608; **a floor under it** | |
| 28T crown, one print with the wheel, bore 22 | Wheel on two 608s on a 39 hex dead axle, sockets in both legs | Two wheel 608s, axle, legs |

76/21 x 28/12 = **8.44:1**, after-crossing k = 2.33, **1.79 m/s** on tiles (C).

## Steering path

MG995 (ears on the top plate) → **its own horn**, sunk into the top of the printed pinion, 32T m1.5 → 24T neck gear, 7.5 face, on a flat on the neck → neck → pod. Wheel turns 1.33 times per servo turn.

- The neck gear is taken up on its flat by **one M3x8 countersunk screw** beside the bore: its cone bears on a chamfered notch in the flat. No clamp, nylock or slot through the teeth.
- The pod hangs in two 6003 in the deck. Wheel load up: 22 boss on the neck root, lower inner ring, deck lip. Weight: neck gear on the upper inner ring.
- Sensor: a 24T gear on an 8 mm stub in its own 608; magnet on top, board 1.5 above. Servo, sensor and motor centres are all set by the top plate, spigoted on three standoffs.

## Sizes and figures

| | |
|---|---|
| Plan | 100 x 100 (C); axis 37.5 from both outer edges; wheel 60 x 25, 5 inside the edges |
| Height | **230** (motor face 115 + motor 100 (S) + plug 15 (A)). S8 is broken by 80 |
| Floor gap | 10.0 |
| Steering | 90 deg 0.30 s idle, 0.41 s drive opposing; design play 0.64 deg; reading 1.36 deg; pointing 2.67 deg |
| Count | 16 printed + 61 bought = **77 pieces**, 13 lines; 23 screws, 19 inserts; **84 steps**; about 290 g (A) |

## Assembly order (`build.py` plays it: 68 moves and 19 screws, no clashes)

1. Cut three lengths from one 135 hex (S). Solder the REV cable to the sensor. Tread on the wheel.
2. Wheel: 608 in each side, bushings, axle through.
3. Side stack on the bench: shaft into the pinion, 608, spur, 608. A 608 on the other spur.
4. Half -x, split face up: 4 inserts. Lay in wheel, side stack, axis spur. Close with half +x, 4 x M3x10.
5. Deck: 7 inserts; lower 6003, spacer, upper 6003; sensor 608, gear, washer, M3x6, magnet.
6. Deck down over the neck. Neck gear on; wedge screw, pushing the pod up while tightening.
7. Top plate: 6 inserts; motor (3 x M3x8), servo (4 x M3x8), horn, pinion (M3x8 countersunk), sensor board (2 x M3x6).
8. Drive shaft down the neck. Top plate on, 3 x M3x10. Motor set screw through the key hole. Plug in, frame screws, zero in software.

## Frame

Faces x = 100 and y = 100 each have a 3 x 3 groove and two M3 inserts at 25 and 75. Four frame screws. Modules are identical and turn 90 deg per corner.

## Knocks (C; strengths A: PETG 50 along layers, 30 across; hex yield 205)

**250 N sideways on the wheel at the floor.** The halves print with the neck lying down, so its layers run along it, and the split face lies in the bending plane, so no joint is asked to open.

| Place | At 250 N | Breaks at |
|---|---|---|
| **Neck at the lower 6003 (17 OD, 6.8 bore)** | 45 of 50 MPa | **280 N, first** |
| +y struts (two 6.25 x 12) | 37 of 50 | 336 N |
| -y leg (36 x 7) | 37 of 50 | 338 N |
| Lower 6003 (static rating 3250 N, S) | 2.08 kN | about 390 N |
| 3 thick ceiling under the neck root | 17 of 30 shear | about 440 N |

The deck ring round the lower bearing is at 26 of 50 MPa. The frame joint has about 440 N on a groove tongue; the frame is not designed.

- **660 N up through the wheel:** axle 185 of 205 MPa, +y struts 14. At the 1,320 N springy peak the axle would yield (371).
- **2000 N at the corner:** unchanged; the deck is the corner, about 11 MPa down each edge strip.
- **Snag, 2.5 Nm:** neck gear tooth about 37 of 50 MPa; the metal or plastic servo horn replaces the printed spline socket.
- **Crown pinion at motor stall:** 29 of 50 MPa.

## Unproven, worst first

| Risk | Cheap test |
|---|---|
| Height 230 against about 150 | Ask the coach before any CAD |
| Neck: 12 % margin at 250 N, on an assumed strength, round a split with a flat and a notch | Print both halves; hang 25 kg sideways at the wheel |
| Half-round bearing seats that must match across the split (square pockets in the model) | Coupon: one seat in two halves, three clearances |
| Wedge screw: play taken up, and the pod may float 0.2 down | Print the neck top and gear; dial or feeler |
| Crown and 12T pinion running true; +y struts give 0.3 at 250 N | Run under 1 Nm, set 0.3 wrong each way |
| Servo creep: at 1.33 it must hold 8 rpm or less | One MG995 and the AS5600 on a jig |
| Four motors at grip pass the 20 A fuse; stall push about 21 N a wheel | Current limit in code; push test |
| Horn, ear holes, lead exit, sensor board holes | Buy and measure |
