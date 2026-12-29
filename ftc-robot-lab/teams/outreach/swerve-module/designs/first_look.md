# First look: the four layouts

The same checks and inputs for all four. Not ranked. Details and fixes are in each `<layout>/reviews/first_look.md`.

**Inputs.** Sourced: motor 0.105 Nm stall, cartridge ratios, 608 and 6003 ratings. Assumed: PETG 50 MPa along layers and 30 across; 303 hex yield 205 MPa (low end); insert pull-out 1,170 N (second-hand); screw preload 500 N; servo stall 0.98 Nm; no gearbox losses; wheel slip at friction 1.2 and 25 N a wheel; belt 26 N working, 75 N maximum. Computed from simple solids, not CAD: holes and counterbores that are not drawn were not counted as blocks, and flexible belts and leads were ignored.

| Case | top-belt-crown | two-belt-bevel | ring-drive-axis-sensor | motor-on-axis |
|---|---|---|---|---|
| 1 Build | 2 servo screws under the servo gear; reorder | Stops at wheel 608 (step 29), pod idler screw (45), mid plate over 6003 (65) | Spacer 2 out of order; 2 screws under belts need a tilted ball-end | +y wheel 608 stops at 16 mm crown bore; clamp bolt needs a channel through gear teeth |
| 2 Held / missing | Central shaft free upward; motor set screw step; gear 0.5 into motor, belt travel 0.6 mm | Sensor gear rubs 6003; pod belt cannot be tensioned | Neck pulley key not drawn; pod pinion lifts 2.6 mm; frame flanges 1.3 mm, no tongue | Crown pinion and side shaft can slide down |
| 3 Sideways, first failure | Lid-fork joint opens about 110 N | Plate-head joint opens about 120 N; neck 125 N | Neck about 135 N | -y leg joint opens about 150 N |
| 3 Tilt at 30 N (play only) | 0.8 deg, one 6003 | 0.8 deg, one 6003 | 0.5 deg, two 6003 | 0.6 deg, two 6003 |
| 4a 660 N up (1,320 peak) | Holds: axle 188 MPa (377) | Holds: axle 165 (330), plate 34 (68) | Holds: axle 165 (330) | **Fails:** strut about 103 MPa; axle 228 (457) |
| 4b 2,000 N corner, direct stress | Holds, 6 MPa | Holds, 13 MPa | 6 MPa; bearing housing squash not checked | Holds, 4 MPa |
| 5 Snag 2.5 Nm: gives first | Servo, at 0.80 Nm | Servo, at 0.85 | Servo, at 0.82 | Servo, at 0.74 |
| 5 Next, in a jolt | Pod gear teeth 44 MPa | Belt 300 N; spline pulley 2.9 Nm | Unkeyed-as-drawn neck pulley; horn screws 3.0 Nm | Neck gear teeth 46 MPa; printed spline 3.3 Nm |
| 6 Belt pull, stall / slip (26 work, 75 max) | 43 / 41 N | top 24 / 21; **pod 80 / 71 N** | 60 / 58 N | no belt |
| 6 Worst tooth, stall / slip (50) | crown pinion 25 / 23 MPa | bevel pinion 20 / 18 | crown pinion 36 / 35 | crown pinion 33 / 31 |
| 7 Pieces, claimed to corrected | 90 to 94 | 95 to 102 | 86 to 90 | 76 to 82 |
| 7 Steps, claimed to corrected | 99 to 103 | 106 to 110 (+1 pause if fixed that way) | 95 to 103 | 84 to 88 |

Counting rule for case 7: each cut shaft, each cable (sensor, motor power, encoder) and the frame screws and their inserts are pieces; a servo's own horn and screws are not. Steps: one for each part placed, screw, insert, cut, solder job, plug, pause and adjustment.

## What all four share

- **A sideways hit at the floor breaks or opens something at about 110 to 150 N.** None reaches the 250 N low case in `gaps.md`, which the coach's two knocks do not cover. Kind of change: a wider or lower pod support, joints with screws spread along the axle direction, or a frame guard that takes the hit before the wheel.
- **The 5 mm hex axle has little margin at 660 N** (165 to 228 MPa) and passes 205 MPa at the 1,320 N peak in all four. Kind of change: arm seats closer to the wheel bearings, or a stronger or larger axle; first find the real yield of the shaft bought.
- **A snag has no planned give.** The servo's gearbox is the give, and its real back-drive torque is unknown; the steering parts behind it have little or no margin in a jolt. Kind of change: a slip part or a stop between pod and servo that keeps the sensor on the pod side. Cheapest test: clamp an MG995 and twist the horn with a spring scale.
- **Printed teeth and belts carry drive near their limits** (25 to 36 MPa in the last mesh, or 60 to 80 N of belt). Kind of change: more reduction at the wheel end with larger parts, or a current limit, which also lowers push.
- **Counts were low in all four,** mostly motor leads, cut shafts and frame hardware.
- **Frame joints are only partly drawn,** so the corner knock holds only if the frame bears on the module faces.
