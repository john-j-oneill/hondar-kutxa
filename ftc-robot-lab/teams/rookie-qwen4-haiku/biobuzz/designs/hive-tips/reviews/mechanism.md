# Mechanism review — hive-tips (stage 3, recheck after "Changes after review")

Numbers redone by hand and in scratch scripts (launcher speed-torque, flight sensitivity, layout reading); not the concept's own results. **[S]** sourced · **[C]** computed · **[A]** assumed.

**Missing inputs (looked up in `inventory/` first, not found):**
- POLLEN mass **[gaps #5]**. Fails if the real ball is over ~61 g at 0.3 efficiency (disc wheel; 122 g if the wheel mass is all at the rim). Concept uses 8–30 g **[A]**; 30 g is not a bound.
- Wheel inertia with hub (REV-41-1267, vendor CAD only). Bounded here as solid disc and all-rim **[C]**.
- Servo torque, no-load speed and stall current at 5 V (inventory has 6 V only). Fails if 5 V stall < ~0.2 N·m or no-load < ~57 rpm.
- Robot mass and centre of mass. Not in the concept; tipping stays open.

## Earlier problems

1. **Launcher mass / depletion: partly fixed.** Mass is now an assumed range, not a sourced one. Depletion is still not in the concept's check, which uses free speed, not the motor's torque at speed.
2. **Magazine holds 3: partly fixed.** The sin/cos error is corrected, but the layout's column interior is 11.6 in, not 12.0 (finding 3).
3. **Chute too big for the bed: fixed** (two sections). **Climb: open** (unproven #5). Layout incline is 55.9°, not the 47–52° of the old review.
4. **Nose-in tolerance: not fixed.** Deferred to the T405 measurement. Under-ring worst case (−1.83 in) is not addressed (finding 6).
5. **S1 torque: fixed on the numbers** (need ≈ 0.10–0.19 N·m; stall ≈ 1.1 N·m at 5 V, linear scaling **[C]**). Crank geometry is wrong (finding 4). The 6 V legality numbers now pass (stall current 2.1 A ≤ 4 A; power 0.25·T·ω ≈ 2.5 W ≤ 8 W **[S, C]**). The 5 V rail question is still open.
6. **Window, grazing, bounce: partly fixed.** Drag and errors are modelled, and the min-velocity claim is removed. Open: the most-drag ball misses at 236 in/s, the mid-case hit rate is 0.59, the entry is about 41° from the opening normal **[C]**, and rim and roof are not modelled (gaps #8).

## Findings, worst first

1. **The chute does not meet the column or the intake.** Layout chute channel is centred at Y = 3.6 in (2.0 to 5.2). The column and the pickup are at Y ≈ 0 (column walls |Y| ≤ 1.8). The chute's top end (X −1.9, Z 14.3) lies outside the column walls, and its bottom end (X 6.5, Z 1.9) is behind the grip wheel (X 7.6) while the ball is at X 9.5 **[C from layout.json]**. No part carries the ball across. The layout's clash check passes because it tests overlap, not hand-over. **Fix:** move the chute to Y ≈ 0 at both ends, or design a printed jog, then add a hand-over pose to the layout. Bench-test the climb at 56° with wheel drive (sliding needs μ > 1.5).
2. **Shot release point is 1.2–1.8 in too far from the wall, and the setpoint is not pinned.** Concept uses 17.5 in (nose). Layout hood lip is at X 7.2 and the hood top at X 7.8; with the tail at X −8.5 on the wall, that is 15.7 and 16.3 in from the wall **[C from layout.json]**. With the lip at 5.5 in high and release at 16.0 in, 236 in/s misses least drag (flight.py, rerun). With release at 15.7 in and 7.2 in high (wheel-top ball), the setpoint moves to 232 in/s and the mid-case hit rate is 0.68 **[flight.py rerun]**. Mid-case hit rate at 17.5 in is 0.59, with the most-drag ball missing at every speed. **Fix:** re-run flight.json with layout release points, set the stands from the layout, and choose the setpoint on the bench.
3. **Magazine: 4 balls fit only up to about 2.9 in.** Interior 11.6 in (blade top to cap inner face, layout). Four nominal balls need 11.2 in (0.4 spare). Four worst-case balls need 11.8 in (0.2 short) **[C]**. The concept's "0.2 spare" assumes 12.0 in. **Fix:** lengthen the column by 0.4 in along its axis. The cap then rises about 0.28 in, top about 17.2 in: change the declared height from 17.0 to ~17.3, still inside the 18 in start cube.
4. **S1 gate crank cannot give 3.6 in in 90°.** With a 2.3 in crank, 90° gives 2 × 2.3 × sin 45° = 3.25 in. 3.6 in needs about 103°. At 0.3 s that is 57 rpm, against about 60 rpm no-load at 5 V (71.4 rpm at 6 V, sourced, scaled linearly **[C]**). Zero margin under load. **Fix:** crank 2.55 in (gives 3.6 in at 90°, 50 rpm as the concept assumes), or allow a longer pulse.
5. **Launcher check uses free speed, not torque at speed.** 30 g at 0.3 efficiency needs 5,107 rpm pre-shot on a disc wheel. Available torque there is 0.016 N·m. Recovery between balls is 0.36 s, against 0.25 s in `needs.py` **[C, linear motor curve, 12 V, stall 0.105 N·m sourced]**. Break mass is 61 g (disc), 122 g (rim). The 8–30 g range is assumed. **Fix:** weigh the six am-5851 balls before printing; if the real ball is over ~40 g, add rim inertia or change the efficiency target.
6. **Intake mouth is taller than the cubby at worst tolerance.** Mouth 3.3 in against cubby 3.55 − 1 = 2.55 in worst case (±1 general tolerance **[field-01]**). Insertion 3.4 in against worst depth 2.57 in. Nominal ball 2.8 in in a 2.55 in opening **[C]**. The concept defers this to a T405 measurement. **Fix:** mouth ≤ 2.5 in, or confirm the cubby height first, then print the funnel; test with a printed FLOWER section at the Figure 9-12 sizes.

**Passes:** drive gearing reproduces (27.36:1, 219 rpm no-load **[C]**). Motor count 4 and servo count 2 are within limits. Layout is 17.0 × 17.6 × 16.9 in, inside the 18 in start cube and the after-start envelope. Hub ports fit (4 motors, 2 servos).

**Verdict:** fix

**Most likely failure:** the exit-speed map is unknown (efficiency could be anywhere from 0.3 to 0.8 by the concept's own range, a 2.7× spread in wheel rpm), so at the planned 236 in/s the shot misses until the map is measured, and even then only about 6 in 10 mid-case shots go in.

**Cheapest test:** weigh the six am-5851 balls. Then fire 10 at each of three wheel setpoints into a mock CELL at about 3 ft, filming exit speed. Compute efficiency and count landings in the opening. Separately, hand-feed 10 balls from the pickup point through a printed chute section at the layout's Y, to see whether the hand-over works at all.
