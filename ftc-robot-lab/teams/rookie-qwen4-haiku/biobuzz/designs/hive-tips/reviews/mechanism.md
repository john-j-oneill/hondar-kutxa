# Mechanism review — hive-tips (stage 3, recheck after chain-lift redesign)

Numbers redone in scratch scripts (`/tmp/claude-0/s/510045132956/scratchpad/qh/r1b/`: `launcher2.py`, `flight_r2.json`, `flight_r2_out.txt`) and read from `layout.json` poses; not the concept's own results. **[S]** sourced · **[C]** computed · **[A]** assumed.

**Missing inputs (not in `inventory/` or the workspace):**
- POLLEN mass **[gaps #5]**. Fails if over ~68 g at 0.3 efficiency (disc wheel; 136 g if all wheel mass is at the rim) **[C]**. Concept uses 8–30 g **[A]**.
- Friction of POLLEN on the lift chain and on the grip wheel. Concept uses μ 0.3 **[A]**; the roll-over and the bunching depend on it.
- FLOWER opening width, middle-ring height and pipe layout **[gaps #6, #7]**. Fails if the ring's underside is under 3.6 in at the wrap, or if the pipes on the +Y side are within the lift's width.
- Servo no-load speed at 4.8 V (only 6 V measured). Fails if below ~56 rpm **[C, linear scaling, assumed]**.

## Status of last round's findings

1. **Chute/column/intake hand-overs: fixed in the layout.** Transfer ramp and side port close hand-over 3; the lift closes hand-over 2 geometrically. Roll-over is still untested (finding 2).
2. **Release point and setpoint: fixed.** Release is now X 15.7 in, Z 7.2 in; setpoint 228 in/s. Least and middle drag go in at both stands. Most drag still misses (mid-case hit rate 0.68 tail to wall, 0.59 at the 3-in gap) **[flight.py rerun]**.
3. **Magazine length: fixed.** Interior 12.0 in; four worst-case balls (11.8 in) fit **[layout, C]**.
4. **S1 crank: fixed.** 2.55 in gives 3.61 in in 90° **[C]**. Speed margin is now the issue (finding 4).
5. **Launcher torque and depletion: partly fixed.** Torque at speed is now checked: 0.033 N·m at the setpoint, 0.019 N·m at pre-shot for 30 g, recovery 0.31 s for 30 g and 0.13 s for 15 g **[C]**. Break mass at 228 in/s is 68 g (disc). Mass is still unsourced.
6. **Intake mouth at worst case: open.** Funnel removed, grip wheel is the mouth. Ball top at the pickup is 3.23 in (ball on the 0.43 in lower ring, centre 1.83 in **[C]**), against a 3.55 in opening (0.32 in nominal clearance) and 2.55 in worst case (−0.68 in). The layout still puts the pickup ball at Z 1.5, which assumes it rests on the tiles.

## Findings, worst first

1. **The robot can hold more than 4 balls, and nothing stops the intake.** The lift has 6 flights (3 carry, 2 return, 1 wrap) that can each hold a ball, the ramp holds a 5th, and the magazine holds 4. The layout's ramp pose overlaps ball 4 (centre distance 2.07 in against 2.8 in needed) and the port pose overlaps it too (1.03 in), so the layout cannot show that the ramp is clear with 4 in the column. A ball can wait on the ramp beside the stack **[C]**. Result: G407/match-51 is no longer enforced by geometry; it depends on software with no count. **Fix:** cut the lift to 4 flights and add a touch stop or sensor at the magazine top (check it is a legal part); add a 5-ball pose to the layout.
2. **Hand-over 2 (grip wheel onto the first flight) is untested and under-driven.** The ball must ride a ~90° arc on the 1-in wheel's front and top (radius 1.9 in from the axle), with friction as its only guide, then drop into the bucket at (7.05, 4.0, 3.77). Wheel surface is 3.8 in/s and the lift chain 3.0 in/s, so the grip feeds 25% faster than the lift takes, and balls bunch at the entry **[C]**. **Fix:** add a printed guide along the arc, or match speeds (10T → 12T); test 20 balls.
3. **FLOWER interface not modelled.** The lift's wrap reaches Z 4.2 in, above the middle ring's underside (3.55 in nominal) **[C from concept]**. The lift and intake sit at Y +4, off the robot centreline, so the FLOWER's pipes on that side decide clearance (gaps #6, unknown). The layout draws the FLOWER as a plain cylinder. **Fix:** draw the middle ring and pipes at the field's sizes; measure a real FLOWER at T405 before printing the lift.
4. **Gate servo has no speed margin at 4.8 V under load.** 90° in 0.3 s needs 50 rpm. At 4.8 V no-load is ~57 rpm; under the 0.11 N·m gate load it is ~51 rpm, and at 0.20 N·m (μ 1.0) ~46 rpm **[C, linear scaling]**. Torque is fine (stall ~1.06 N·m at 4.8 V **[C]**). **Fix:** lengthen the pulse to 0.45 s (33 rpm for 90°); this is a software change.
5. **Launcher mass unsourced (carried).** Break mass is 68 g at 0.3 efficiency (disc) **[C]**; the 30 g upper range is assumed. **Fix:** weigh the six am-5851 balls before printing; if over ~40 g, add rim inertia to the wheel.
6. **Most-drag shot still misses (carried).** At 228 in/s the lightest, draggiest ball misses at both stands; the concept reports no angle that covers it, and I did not rerun that scan. The 6 V legality numbers (stall 2.1 A, ~2.5 W) pass and the servo is rated 4.8–7.4 V, so the 5 V rail is no longer a legality issue.

**Passes:** lift speed and chain ratio reproduce (48 rpm on the 15T, 3.0 in/s **[C]**). Intake torque at 4 balls is ~0.018 N·m against a 3.2 N·m stall **[C, S]**. Size 16.8 × 17.6 × 17.2 in in the 18 in start cube **[layout]**. Motors 4 and servo 1 within the brief.

**Verdict:** fix

**Most likely failure:** the grip wheel feeds faster than the lift takes, so the first hand-over bunches or drops balls, and the lift runs with more than 4 on it.

**Cheapest test:** 20 balls from a mock FLOWER (3.55 in opening) through the grip wheel onto the lift at 72 rpm: count clean hand-overs, bunches and drops. Then fill the robot to full with the intake on and count the balls held (G407); ask the coach/rules inspector to confirm the count rule.
