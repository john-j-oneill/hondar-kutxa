# Mechanism review (CAD): ring-drive-axis-sensor

Measured on the model's solids unless marked **computed** or **assumed**. Neck, clutch and flange 2 test prints are taken as passed (coach).

## Findings, worst first

1. **The three set screws may clamp nothing, and the axle can walk out.** Axle, jack pulley and motor pulley screws: M3x6 whose tip reaches the shaft flat exactly when the head seats on PETG (0.00 mm preload; bore adds 0.04 play; screw length and print vary about 0.2). The axle is stopped toward -y by its blind socket, toward +y only by this screw. It has 2.8 mm in the left arm and hits nothing when moved 10 mm, so the wheel can drop. **Fix:** move each head seat 0.5 nearer the shaft (insert mouth with it), so the tip lands first.
2. **The jack gear has nothing under it.** It slides down the shaft (+0.08 fit) onto the pod pinion after 2.25 mm, or the fork after 3.75, while still in mesh and driving. "Held between shaft end and bearing" stops it going up only. The jack 608s' outer races are also press fit only on one side. **Fix:** put back the radial M3 screw and insert in the gear's boss (with finding 1's seat).
3. **Two moving gaps of 0.05.** (a) Ring to pod pinion: 0.25 axial, but the ring rests on its lip and drops 0.2, leaving 0.05. The inner race is loose on the neck (0.1 on diameter over 10, up to 0.6 deg, 0.2 at the 34T rim) and the ring/pod force (about 40 N, 8.5 below the bearing's middle, 0.34 Nm, computed, assumed losses) tips it that way. The jack mesh has no lever arm. The side shaft can also lift the pinion about 0.25. (b) Servo case to pod pinion at the short belt end: **0.053 at pod 267 deg**. **Fix:** take 0.5 off the pinion's top face; raise the short travel end from 45.5 to 46.2 or relieve the pinion tips.
4. **The neck core rests on friction 1.2 above the tyre.** Bore open downward, core bottom z 61.2, tyre top 60. Dropped 2 mm it cuts into the tyre, and nothing else holds it. The neck test does not test this. **Fix:** epoxy or retaining compound, stated as a step.
5. **0.2 print or part error jams several fits.** Pinch screw in the neck groove has 0.05 a side, at the end of a stack of three bearings and two spacers (widen groove 3.1 to 3.6). Crown: 0.3 wheel float toward the pinion (0.1 + 0.2) overlaps 0.13 on all 41 steps; the limit is 0.166 (backlash 0.30 does not cover this; tighten the float with a shim or longer sleeve after measuring). Ring/pod and jack/ring centres are fixed: 0.2 close removes 0.146 of 0.15 backlash (computed; use 0.25). 7.9 journals in 8 bores have no coupon (add one).
6. **The sensor board is located only by screw clearances.** Bridge on two M3 in 3.4 holes (±0.2), board on 3.4 pins in 3.6 holes (±0.1), no tongue between bridge and deck (J3). Worst case passes D11's 1 mm but not the 0.25 the AS5600 wants. **Fix:** a spigot and socket between each post and its pad.

## Checked and fine

- **Path and ratios:** motor, 40:40, 19:34, 23:16, 13:27 to wheel: 9.36, directions right, 1.61 m/s at 80 % (computed). Servo 36 to 30: wheel 1.2 x servo.
- **Belts:** 200 at 40/40 gives 60.00; 160 at 30/36 gives 46.96 (computed). Travels cover both. At nominal, short and long nothing but pulleys within 1.4; flanges guide each belt.
- **Full turn (2 deg steps, sampled surfaces), both ends:** fork to motor 0.27 (exact 0.26), servo as in 3; jack gear 2.25.
- **Sensor:** gap 2.0; nearest moving steel (pinch screw, about 15 mm, computed) turns with the magnet; bridge screws at 22 mm small (estimate). Motor leakage not known.
- **Pod retention:** up through ring bearing and lower 6003 to the deck lip; down through the pinch screw. Wheel float 0.2.
- **Torque (assumed efficiency 0.59):** stall 0.58 Nm a wheel, 77 N for four against 20 N needed for 2 m/s2 at 10 kg. Full stall drive puts about 0.65 Nm on the servo, under 0.83. Four stalled motors draw 34 A: limit current in code.
- **Bearing faces:** spacers and pinion shoulders stay on inner races. The jack gear and pulley bosses (r9) and clutch hub (r13) lie over the seals: fine if recessed, else step them down to the inner ring.

**Verdict:** fix

**Most likely failure:** a set screw or the loose jack gear lets drive parts slide, and the module stops driving or loses its wheel.

**Cheapest test that would settle it:** fit one set screw as drawn and pull the shaft by hand; let the assembled jackshaft run a minute and look at the gear's height.
