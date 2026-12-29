# Duty model: one swerve module of four (no design assumed)

All sums are in `duty.py` (inputs with low/mid/high, each tagged sourced or assumed); results in `duty.json`. Coach's working numbers: 4 h event, about 10 kg, kids at full speed. **Most inputs are assumed. Nothing here is measured.**

## First: where requirements and parts collide

1. **Fast steering (D12) against little play (D5), with an unmeasured servo.** At mid load a 62 rpm servo turning the wheel 1:1 takes 0.37 s for 90 deg; 0.3 s needs a step-up of **1.47 wheel turns per servo turn**. A step-up multiplies servo play: with 1.5 deg at the servo and one 0.2 mm mesh, D5 (2 deg total) allows only **1.08**. At 50 rpm no step-up reaches 0.3 s; at the coach's 100 rpm 1:1 does (0.25 s). Under the worst load none does. It works only if the real servo is fast (about 80 rpm or more at 1:1 under mid load) or has little play (1.1 deg or less at 1.47). **Measure both on a bought servo before fixing the ratio.**
2. **Holding angle (D13) with a continuous servo.** Overshoot is roughly creep speed x (loop + dead time). For 2 deg at step-up 1.25 the slowest steady servo speed must be **4.4 rpm or less** (mid timing; 2.4 slow, 8.9 fast). The mid assumption of 8 rpm gives 3.6 deg. Deadband is not in any source.
3. **Magnet centring.** D11 allows about 1 mm; the AS5600 figure in `allowed_parts.csv` is **0.25 mm** radial. Design to 0.25.
4. **Battery fuse.** Four motors at the grip limit draw about 33 A at 15.2:1 against a 20 A fuse. Staying under needs about 26:1, too slow for D2. So the code must limit current (about 5 A per motor still gives some 15 N per wheel at 13:1 on an 80 mm wheel, plenty to accelerate).

## The numbers (low / mid / high)

| What | Low | Mid | High | How |
|---|---|---|---|---|
| Load on one wheel, N | 20 | 33 | 59 | weight x 1/4, 1/3, 1/2 |
| Grip limit, drive or side, N | 12 | 29 | 65 | mu 0.6 / 0.9 / 1.1 |
| Wheel torque at grip limit, Nm | 0.35 | 1.18 | 3.08 | 60 / 80 / 95 mm wheel |
| Steering torque at the wheel axis, Nm | 0.05 | 0.19 | 0.58 | patch scrub + drag; spin-up adds 0.04 to 0.28 |
| Crash, corner stops the robot, N | 450 | 2000 | 4800 | m v^2 / 2d, d = 20 / 10 / 5 mm |
| Module's own inertia on its mount, N | 39 | 200 | 560 | same, module 0.7 to 1.4 kg |
| Drop onto one wheel, N | 160 | 660 | 6000 | mg(h/d+1); half robot, high all of it |
| Kick: torque about steering axis, Nm | 0.5 | 2.5 | 8 | 50 to 200 N at 10 to 40 mm |
| Mean robot power moving, W | 9 | 39 | 143 | rolling, drag, stop-starts |
| Batteries per 4 h | 0.8 | 4 | 22 | 36 Wh, 60 to 85 % usable |

**Knocks.** The wheel is inside the perimeter (S2), so wall hits go to the frame, or to the module if it forms the corner: design the corner for **2 kN** and the module mounting for **200 N** (both mid) in any horizontal direction, and the wheel support for **660 N** upward, surviving more by giving (TPU, flex). A kick of 2.5 Nm, through a 1:1.5 step-up, is 3.75 Nm at a servo that stalls at 0.83 to 1.47: the steering train needs a slip, give or stop-proof path that keeps D11. Printed tooth strength must be checked against this, not against scrub.

**Drive motor.** It gives 0.105 Nm and 6000 rpm (sourced), 8.5 A stall. Cartridges alone give 2.90, 3.62, 5.23, 8.4, 10.5, 15.2, 18.9 ... (B9; one of each per kit).

| Overall motor:wheel | 60 mm | 80 mm | 95 mm |
|---|---|---|---|
| For 2.0 to 1.5 m/s (see `duty.json` for readings) | 8.2 to 12.6 | 10.9 to 16.8 | 13 to 19.9 |
| Loaded speed at 10.5 / 15.2 / 18.9, m/s | 1.56 / 1.08 / 0.87 | 2.08 / 1.44 / 1.16 | 2.47 / 1.71 / 1.37 |

- Spinning the wheel against grip needs 4 / 14 / 42:1. Accelerating at 1 / 2 / 3 m/s2 on half stall needs 2 / 6.6 / 16:1.
- **So about 10.5 to 19:1 overall works**, matched to the wheel. It fails above about 20:1 (under 1.5 m/s even at 95 mm) and below about 7:1 (weak). At the high grip case no in-speed gearing can slip the wheel; it stalls instead.
- D2 read as free speed rather than loaded allows about 13 % more gearing.

**Steering servo.** It gives 0.83 to 1.47 Nm, 50 to 62 rpm published (100 coach, high case only), stall 1.2 to 2.5 A. Half-stall limits the step-up to 0.53 (worst load) / 1.8 / 7.7. Stall power at 5 V is 6 to 12.5 W: the top of that is over R1's 8 W, so check the bought servo.

**Envelope.** Wheel diameter up to about 97 to 99 mm inside the 100 mm sweep. Motor plus gearbox is 96 / 106 / 126 mm long (0 / 1 / 3 cartridges, with boss): with one cartridge or more it cannot lie flat inside a 100 mm square, even diagonally (38 mm wide).

## Error budget (deg at the wheel)

| D4 reading (limit 2) | Low | Mid | High |
|---|---|---|---|
| Sensor non-linearity | 0.5 | 1.0 | 1.5 |
| Magnet off-centre or tilt | 0.2 | 0.5 | 2.0 |
| Analog/PWM noise | 0.1 | 0.3 | 0.8 |
| Zero calibration | 0.2 | 0.3 | 0.8 |
| Play or runout, sensor to wheel | 0 | 0.3 | 1.0 |
| **Straight sum / root-sum-square** | 1.0 / 0.6 | 2.4 / 1.2 | 6.1 / 2.9 |

- **D4:** passes mid only if errors add as RSS. A design may spend about 1 deg on its own parts (magnet seat, sensor-to-wheel path). If the sensor turns slower than the wheel, its errors grow by that ratio; if faster than one turn per wheel turn, the reading is ambiguous (not allowed).
- **D5:** total play = servo play x step-up + each mesh or belt (backlash mm / pitch radius; 0.2 on 30 mm is 0.38 deg). Read as 2 deg total; "plus or minus 2" would double the allowance. Budget: 1.5 to printed stages and horn, only if the servo is good.
- **D13:** read as control error against the reading (2 deg). If instead the **true wheel direction** must be within 2 deg, D4 + D13 + half the play = 6 deg mid (1.6 best case): that reading is not practical with these parts.
- D1: each 1 mm between steering axis and contact centre adds 0.03 Nm at grip (0.065 high).

## Life

Per event (low / mid / high): driving 1 / 2 / 3 h; 2 / 7 / 16 km; wheel 7k / 29k / 86k turns; motor at 15.2:1 0.11 / 0.44 / 1.3 million turns; stop-starts 450 / 1800 / 5400; 90 deg steers 600 / 2400 / 7200. Season (4 / 8 / 16 events): 4 / 16 / 48 h, 2.4k / 19k / 115k steers.

Wears, likely first (judgement, no life data): TPU tread; printed gear teeth and their play; servo gears, servo motor and horn joint; printed bearing seats and screw joints under knocks; belts. Bearings do not wear out by rotation at these loads, but **one 608 taking the drop alone is at 2.1 x static rating mid and 0.23 high** (SKF figure; cheap ones are unrated). Share it between two. A 5 mm hex axle (yield assumed 150 to 350 MPa; aluminium strength not sourced) survives the mid drop only with bearing span **20 mm or less** (12 to 28) for a centred load, about 5 mm or less of overhang. Battery changes: about 4 per event, so A3 matters.

## Measuring the scorecard from CAD (same for every layout)

- **Plan size:** side of the smallest axis-aligned square at the robot corner holding the whole module, with the wheel swept 360 deg. Include motor, servo, sensor board, screw heads, pulleys; exclude loose wires (plugs: add the plug body if modelled, else state it is not). Gate at 100 mm; also report the area of the plan outline.
- **Height:** floor (Z = 0, unloaded wheel) to highest solid point of the module, parts as above. **Clearance:** lowest non-wheel point.
- **Part count:** (a) printed solids in the print layout, each copy counted, treads counted, coupons and supports not; (b) bought pieces: every motor kit, cartridge fitted, servo, board, magnet, bearing, belt, shaft, screw, nut, washer, insert; (c) distinct line items. Report all three. Cables and frame parts not counted.
- **Assembly steps:** one step per part placed or fastener driven (a screw with its washer and nut is one), plus one per insert set, shaft cut, mid-print pause, tension or calibration adjustment. Identical repeats each count. Also report the number of distinct tools. Prying apart or an impossible order fails A1.
- **Print time:** slice every printed part of one module with one fixed profile (PETG, 0.4 nozzle, 0.2 layer, 3 walls, 25 % infill; TPU for treads) in one named slicer and version; sum, supports included, plate heating excluded. With no slicer: solid volume / 12 mm3/s (assumed; same for all), labelled an estimate.
- **Cost:** bought pieces x unit price from `allowed_parts.csv` (pack price / pack qty), plus filament mass at one assumed price per kg. Motor kit $50, servo $6.95, sensor $3.80. Screws, washers and the 200 mm belt have no USD price: report them as counts, not zero. Controller, battery, hubs and frame excluded.
- **Accuracy:** D5 and D4 from the sums above with the design's ratios and radii; also count meshes between servo and wheel, and between wheel and sensor.

## Most sensitive to

Servo speed, play and deadband (all decide D5/D12/D13, none measured); drive-train drag and the driving share (batteries 1 to 22); give in a crash or drop (forces change 10 to 40 times); wheel diameter (gearing, torque); tread grip.

**Test first:** one bought MG995: speed at hub voltage under 0.2 Nm, play at the spline, slowest steady speed.
