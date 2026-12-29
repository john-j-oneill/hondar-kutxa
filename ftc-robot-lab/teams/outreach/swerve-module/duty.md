# Duty model: one swerve module of four (no design assumed)

Sums in `duty.py`, results in `duty.json`. **Most inputs are assumed; nothing is measured.** Mid values unless said. Servo: MG995 continuous at 6 V (published 62 / 77 rpm); the REV Smart Robot Servo (71 rpm, 1.32 Nm) is the only alternative. Step-up = wheel turns per servo turn, 1 to 2 (coach).

## How D5 and D12 are judged (coach, `gaps.md`; the readings await the scorecard)

- **D12:** 90 deg with no drive load, MG995 at **62 rpm**: passes at 1:1, about 0.35 s. (Here 0.98 Nm, 0.19 Nm scrub and drag, 40 ms delay, stop 2 deg short.)
- **D5:** the play **the design adds** between servo and wheel, 2 deg total: each mesh or belt is backlash / pitch radius, referred to the wheel. Three 0.2 mm meshes on 22 mm fit (0.52 deg each).
- **Reported beside D5, not gated:** servo play x step-up, 1.5 deg at 1:1 and 3 deg at 1:2 (assumed; measure). With one mesh the real wheel slop is about 2.0 and 3.5 deg.
- **Everything under drive load (section 1) is reported and compared, not gated.**

**Does this make a requirement impossible? No.**

- A strict 0.3 s also passes at 62 rpm, with a step-up of 1.31 or more.
- D5 passes as read. Read literally (all play at the wheel), 1:2 would fail with this assumed servo play.
- **Watch D13 at high step-up.** The slowest steady servo speed must be at most **11 rpm at 1:1 and 5.6 rpm at 1:2** (command stops on entering the 2 deg window). At the assumed 8 rpm, 1:2 fails.
- Above about 1.4 the servo stalls on a standing wheel at the worst friction (0.58 Nm). At 1:1 it still turns, in 0.83 s.

## 1. Drive torque reacts on the steering (report, not a gate)

The motor does not steer, so drive crosses the steering axis in a rotating member. The servo takes **wheel torque / (k x efficiency)** at the axis: k = drive reduction after the crossing (at most the overall gearing), efficiency 0.85 assumed. It helps one steering direction and opposes the other. Code can cancel the wheel motion steering causes, not this torque.

| Drive state (65 mm wheel) | Wheel torque | Added at the axis, k = 1 / 2 / 3 / 4 |
|---|---|---|
| Cruise | 0.13 Nm | 0.15 / 0.08 / 0.05 / 0.04 |
| Accelerate 2 m/s2 | 0.29 | 0.34 / 0.17 / 0.11 / 0.09 |
| Push at grip (1/3 of weight) | 0.96 | 1.13 / 0.56 / 0.38 / 0.28 |

**90 deg time, s, drive opposing, MG995 at 62 / 77 rpm.** "no" = stalls.

| Step-up, state | k=1 | k=2 | k=3 | k=4 |
|---|---|---|---|---|
| 1 cruise | 0.44 / 0.34 | 0.39 / 0.31 | 0.37 / 0.30 | 0.37 / 0.29 |
| 1 accelerate | 0.70 / 0.50 | 0.46 / 0.36 | 0.41 / 0.33 | 0.40 / 0.31 |
| 1 push | no / no | 2.6 / 1.1 | 0.78 / 0.54 | 0.59 / 0.43 |
| 2 cruise | 0.71 / 0.42 | 0.37 / 0.27 | 0.32 / 0.24 | 0.30 / 0.23 |
| 2 accelerate | no / no | 0.97 / 0.50 | 0.49 / 0.33 | 0.40 / 0.28 |
| 2 push | no / no | no / no | no / no | no / no |

- Helping, times are no longer than without drive torque (0.35 / 0.28 s at 1:1, 0.26 / 0.20 at 1:2); at 1:2 with k=1 a push overruns the servo.
- To hold, not move, against a full push: k at least **1.15 / 1.04 at 1:1 and 2.3 / 2.1 at 1:2** (REV 0.85 and 1.7). A design below this turns under a hard push, against D13.
- A higher step-up is faster when lightly loaded and worse when loaded.

## 2. Steering speed and angle

| Servo, no drive load | 90 deg at 1:1 / 1.31 / 1:2 | Smallest step-up for 0.3 s |
|---|---|---|
| MG995, 62 rpm | 0.35 / 0.30 / 0.26 s | 1.31 |
| MG995, 77 rpm | 0.28 / 0.24 / 0.20 s | 0.91 |
| REV | 0.29 / 0.24 / 0.20 s | 0.95 |

**Does the REV servo change a verdict?** No gate under the coach's reading. It would meet a strict 0.3 s at 1:1 where a 62 rpm MG995 does not, and it needs 18 to 26 % less k to hold a push than the MG995. Its play is unmeasured too. Both pass R502 (1.6 to 2.5 W of 8; 1.2 to 2.5 A of 4). On a hub's 5 V an MG995 takes 0.41 s at 1:1: use the Servo Hub.

**Sensor (D4, 2 deg).** Non-linearity 1.0, magnet 0.5, noise 0.3, zero 0.3, sensor-to-wheel 0.3: **1.2 deg root-sum-square, 2.4 straight sum** (0.6 to 2.9 RSS). A sensed part turning slower than the wheel multiplies its errors; faster is not allowed. Keep the magnet within 0.25 mm (the sensor's figure; D11's 1 mm is too loose). True wheel direction (D4 + window + half the play) is about 4.2 deg, so do not read D13 that way.

## 3. Drive, size and knocks

**Wheel and gearing.** With the motor upright beside it, the largest 25 mm wide wheel is **70.6 mm** with the axis at the sweep radius from both edges, **66.9 mm** with 3 mm margin; 3 cartridges are too tall. A motor above the wheel breaks S8 (not checked). Plan 60 to 65 mm.

| Wheel | Overall motor:wheel, 2.0 to 1.5 m/s on tiles (80 % of free) | D2 read as free speed |
|---|---|---|
| 50 mm | 6.3 to 8.4 | 7.9 to 10.5 |
| 60 mm | 7.5 to 10.1 | 9.4 to 12.6 |
| 65 mm | 8.2 to 10.9 | 10.2 to 13.6 |
| 70 mm | 8.8 to 11.7 | 11.0 to 14.7 |

One kit makes 1, 2.90, 3.62, 5.23, 10.5, 15.2, 18.9 (one cartridge of each). The rest comes from outside stages. Accelerating at 2 m/s2 on half stall needs 5.4:1. Four motors at the grip limit draw **29 A at 10.5:1** against a 20 A fuse; staying under needs 16:1, so limit current in code.

**Knocks.** Design to steady loads of **2,000 N at the corner and 660 N up through a wheel. A springy stop peaks at about twice that (4,000 and 1,320 N).** The module forms the robot's corner, so its own structure takes the 2 kN unless the frame wraps it; keep the wheel a few mm inside. Its mounting alone sees 200 N from its own mass. A snag gives 2.5 Nm about the steering axis (8 high), times the step-up at the servo (5 Nm at 1:2): provide give or a stop that keeps D11.

**Shaft and bearings.** Stainless 303 hex (yield 205 to 415 MPa, **assumed**: seen only in search summaries; REV's temper unknown): a centred load needs bearing span at most **24 mm at 660 N, 12 mm at 1,320 N**. One 608 alone is at 2.1 x static rating at 660 N and **1.04 at peak**: share the load.

**Belts, frame, wiring.**

- B4, 20-tooth driver to 20 / 30 / 40 / 60 teeth: centres 60 / 55 / 50 / 38 mm (160 belt), 80 / 75 / 70 / 59 mm (200), plus tensioner travel. A listed rating of 1.5 Nm on 20 teeth is second-hand.
- F1: 29 N side load on a joint 90 mm above the floor is 2.7 Nm; tilt under 1 deg (assumed limit) needs 150 Nm/rad.
- E3: servo wire 22 AWG or heavier, sensor 28 or heavier, one port per sensor; bend radius 10 mm (assumed). Check the gauge of the servo's own lead.

**Per event:** 2 h driving, 35k wheel turns, 2,400 steers, about 5 batteries (1 to 27).

## Waits for CAD

S1, S3 (with spare zeroing), S6, S7, S9, B1, B3, B5 to B8, D7, D10, A1, A2, A5, A6, A8, P1 to P12, J1 to J8, C1 to C6, E5, E7, F1 stiffness, F6.

## Measuring from CAD (same for every layout)

- **Plan size (S4):** side of the smallest square cornered at the robot corner holding the whole module: wheel swept 360 deg, **every plug with its bend** (15 mm straight out, assumed). Pass at 100 mm.
- **S9:** steering axis to the two outer edges, dx and dy: differ by 0.5 mm or less (assumed), each at least the swept wheel radius (S2). Report the gap.
- **Height, clearance:** floor to highest point; lowest non-wheel point.
- **Part count:** printed pieces; bought pieces, fasteners and inserts included; distinct lines. Coupons excluded.
- **Assembly steps:** one per part placed, fastener driven, insert, cut, solder job, pause or adjustment.
- **Print time:** one slicer and profile (PETG, 0.4 nozzle, 0.2 layer, 3 walls, 25 %), else volume / 12 mm3/s, labelled an estimate.
- **Cost:** pieces x price in `allowed_parts.csv` plus filament; unpriced items as counts.

**Test first:** one MG995 on the Servo Hub: speed under 0.2 and 0.5 Nm, spline play, slowest steady speed.
