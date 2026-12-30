# motor-on-axis: one swerve module

Numbers are **S** sourced (repo files), **C** computed (`gen.py`, `sums.py`, `build.py`, `check_design.py`) or **A** assumed. mm.

## How it works

The drive motor hangs shaft down on the steering axis and turns a hex shaft through the pod's hollow neck; a 24:24 spur pair and a 12:28 pinion and crown turn the wheel. A servo, also shaft down, turns a 22-tooth gear on top of the neck through a 24-tooth pinion. A second 22-tooth gear on the neck gear carries the magnet under the AS5600. The pod is **two fork halves and a one-piece cap with the neck**: the gear stacks go into the cap, the cap's two rails drop into slots in one half, and the other half closes it.

## Drive path

| Part | Held by | Loads taken by |
|---|---|---|
| Motor, one 76:21 cartridge | 3 M3 into its face (S), top plate | Top plate, 3 standoffs, deck |
| Drive shaft, 5 hex, 56.5 | Motor socket and its M3 set screw (S); axis spur's sleeve in a 608 | Motor bearing and 608 |
| Axis spur 24T m1 | Its sleeve in the 608; floor under it | |
| Side shaft, 28.5, 24 off the axis | 608 above and 608 below the second spur (the same print) | Spur and pinion forces: these two 608s |
| 12T pinion m1.25, 5.5 face, 11 below the lower 608 | Sleeve up through the lower 608; **a floor under it** | |
| 28T crown, one print with the wheel, bore 22 | Wheel on two 608s on a 39 hex dead axle, sockets in both legs | Two wheel 608s, axle, legs |

76/21 x 28/12 = **8.44:1**, after-crossing k = 2.33, **1.79 m/s** on tiles (C).

## Steering path

MG995 (ears on the top plate: 2 screws one end, 2 printed pins the other) → **its cross horn, arms trimmed**, in a shaped pocket in the printed pinion, 24T m1.5 → 22T neck gear, 7.5 face, on a flat on the neck → neck → pod. Wheel turns 1.09 times per servo turn.

- The neck gear is taken up on its flat by **one M3x8 countersunk screw** beside the bore: its cone bears on a chamfered notch in the flat. No clamp, nylock or slot through the teeth.
- The pod hangs in two 6003 in the deck. Wheel load up: **neck collar** (a loose ring over the root's 45 degree flare, so there is no step at the bearing face), lower inner ring, deck lip. Weight: neck gear on the upper inner ring.
- Sensor: a 22T gear on an 8 mm stub in its own 608; magnet on top, board 1.5 above. Servo, motor and board sit on the top plate, spigoted on three standoffs. The neck is one piece: it winds up 0.29 deg per Nm between cap and gear (C; split halves were up to 1.4), which the sensor does not see.

## Sizes and figures

| | |
|---|---|
| Plan | **82.5 x 82.5** (C); axis 37.5 from both outer edges; wheel 60 x 25, 5 inside the edges |
| Height | **230** (motor face 115 + motor 100 (S) + plug 15 (A)). S8 is broken by 80; the coach accepts about 230 |
| Floor gap | 10.0 |
| Steering | 90 deg 0.33 s idle, 0.42 s drive opposing; design play 0.69 deg; reading 1.38 deg; pointing 2.55 deg |
| Count | **17 printed**; 19 other bought parts; 19 screws; 15 inserts (70 pieces); **77 steps**; about 290 g (A) |

## What sets the square (C)

82.5 = **37.5** (axis to outer edge) + **45** (axis to inner face).

| Part | Reach from the axis |
|---|---|
| Turning pod: fork halves round the side shaft's 608 (24 off axis + 11 + wall) | 37.4, sets the 37.5 |
| Wheel's own turning circle | 32.5 |
| Sensor gear | 44.7 inward, sets the 45; 37.4 toward an edge |
| Standoff / servo pinion / servo ears | 44.0 / 43.9 / 43.6 |
| Motor 38 AF, servo lead plug, sensor plug | under all of these |

**Smallest possible** from wheel, motor, servo and plugs alone: 32.5 (wheel) + 19 (half the motor) + 20 (servo case flat against it) = **71.5**. The 40 x 20 case, its 54 of ears and its 15 mm lead fit along that side. With this drive the pod needs 37, so **76**; steering through one spur pair moves the servo's spline, pinion and ears out to about 43.3, so **81**. Built: 82.5.

| Square | What it takes | Cost against 82.5 |
|---|---|---|
| 100 (before) | gears 24T/32T/24T | ratio 1.33, 0.30 s, play 0.64 |
| 84 | ratio 1.18 | 0.31 s instead of 0.33 |
| **82.5** | ratio 1.09 | chosen |
| about 81.5 | 20T neck and sensor gears | sensor bearing cuts into the steering bearing's ring |
| about 76 | steering by idler or bevel instead (not designed) | 1 or 2 more printed pieces, more play |
| 71.5 | nothing but motor and servo beside the wheel | not buildable with this drive |

## Assembly order (`build.py` plays it: 61 moves and 15 screws checked, no clashes)

1. Cut three lengths from one 135 hex (S). Solder the REV cable to the sensor. Tread on the wheel.
2. Wheel: 608 in each side, bushings, axle through.
3. Side stack: shaft into the pinion, 608, spur. Two 608 up into the cap; cap onto the stack; second spur up into its 608.
4. Half -x, split face up: 4 inserts. Lay in the wheel, then the cap with its stacks, rails in the slots. Close with half +x, 4 x M3x10.
5. Deck: 7 inserts; lower 6003, spacer, upper 6003; sensor 608, magnet in gear, gear in.
6. Collar down the neck; deck down after it. Neck gear on; wedge screw, pushing the pod up while tightening.
7. Top plate: 3 inserts; motor (3 x M3x8), servo (2 x M3x8, far ear over the pins), horn, pinion (M3x8 countersunk), sensor board (slid in, 1 x M3x6).
8. Drive shaft down the neck. Top plate on, 3 x M3x10. Motor set screw through the key hole. Plug in, frame screws, zero in software.

## Frame

Inner faces x = 82.5 and y = 82.5 each have a 3 x 3 groove and two M3 inserts at mid-height (at 30 and 62 on one, 20 and 60 on the other, clear of the sensor seat). The frame's **tongue in the groove takes the load**, including the lift when a face is pushed; the four screws only hold it in (J3). A frame rail has a different hole spacing at each end. The frame is not designed.

## Printing

| Part | Orientation |
|---|---|
| Cap with neck | **Lying on a rail face, neck horizontal**, so layers run along the neck. 3 mm supports under the cap and more under the neck's flat; its bearing pockets print sideways (coupon) |
| Fork halves | Split face down or up, as before: rail slots and seats from the coupon |
| Deck | Floor down; ring, walls, standoffs and sensor post all stand on it; small ledges chamfered, no supports |
| Top plate | Motor side up, bosses up |
| Gears, collar, spacer, bushings, pinions | Flat, axis up |

## Knocks (C; strengths A: PETG 50 along layers, 30 across; hex yield 205)

**250 N sideways on the wheel at the floor.**

| Place | At 250 N | Breaks at |
|---|---|---|
| **Neck at the lower 6003's face (17 OD, 6.8 bore)** | 43 of 50 MPa nominal | **290 N nominal; 255 N if the flare's stress factor is 1.15** |
| +y struts (two 6.25 x 12) | 37 of 50 | 336 N |
| -y leg (36 x 7) | 37 of 50 | 338 N |
| Lower 6003 (static rating 3250 N, S) | 2.17 kN | about 370 N |
| Cap rails in the fork halves (new joint) | 16 of 30 across layers; slot lip 20 of 50 | about 470 N |
| 2.5 ceiling under the neck root | 19 of 30 shear | about 390 N |

The deck ring round the lower bearing is at 27 of 50 MPa. **The neck has almost no margin**: a stress factor above 1.17 at its root breaks the must.

- **660 N up through the wheel:** axle 185 of 205 MPa, +y struts 14. At the 1,320 N springy peak the axle would yield (371).
- **2000 N at the corner:** unchanged; the deck is the corner, about 11 MPa down each edge strip.
- **Snag, 2.5 Nm:** neck gear tooth about 38 of 50 MPa; the servo's horn, not a printed spline, takes the 2.7 Nm.
- **Crown pinion at motor stall:** 29 of 50 MPa.

## Unproven, worst first

| Risk | Cheap test |
|---|---|
| Neck: 2 % to 17 % margin at 250 N on an assumed strength; the flare and collar are not proven | Print cap and collar; hang 26 kg sideways at the wheel, then load to break |
| Neck windup and the cap rails' fit | Hold the wheel, turn the gear with 1 Nm, measure |
| Half-round bearing seats that must match across the split (square pockets in the model) | Coupon: one seat in two halves, three clearances |
| Cap rails in their slots: any fit play here is steering play the sensor misses | Coupon; aim at a press fit |
| Wedge screw: play taken up, and the pod may float 0.2 down | Print the neck top and gear; dial or feeler |
| Crown and 12T pinion running true; +y struts give 0.3 at 250 N | Run under 1 Nm, set 0.3 wrong each way |
| Servo creep: at 1.09 it must hold 8 rpm or less | One MG995 and the AS5600 on a jig |
| Four motors at grip pass the 20 A fuse; stall push about 21 N a wheel | Current limit in code; push test |
| Horn shape, ear slots for the pins, lead exit, sensor board holes | Buy and measure |
