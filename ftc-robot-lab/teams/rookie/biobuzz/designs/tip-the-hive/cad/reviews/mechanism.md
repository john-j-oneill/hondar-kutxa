# Mechanism review (CAD): tip-the-hive intake and ramp

Measured from `model.py`. S = sourced, C = computed, A = assumed. Balls 67.3 (S) and 74.9 mm (L). Strategy assumed to work. Gear and belt directions check out: flaps and belt both carry the ball up (C).

1. **Lower roller will melt its holes.** Bare 8 mm rod in blind PETG holes, 6 mm deep, no bearing or bushing; rod surface about 0.55 m/s (C). Printed belt, 76 x 2, stretched 1.5% (cad.md) with E 12 to 50 MPa (A): 27 to 115 N per run, so PV 0.3 to 1.3 MPa·m/s against about 0.1 for dry PETG (A), and 9 to 38 W of heat at friction 0.3 (A). It also costs 0.07 to 0.28 N·m of motor torque (C; needs the 5:1 stall torque). No tensioner, so tension cannot be turned down. **Fix:** an MR128 bearing (8x12x3.5) in each wall (2 mm of wall left below), and slots or a shim so belt tension can be set.

2. **Mouth has no funnel.** 85 mm channel, 4 mm chamfer: the ball must be within 9 mm (L) or 13 mm (S) of centre (C). Further out it meets an 8 mm wall end, and the flaps push it against that face. The machine holds balls well once inside, but getting hold is the hard part. **Fix:** chamfer the full 8 mm wall over about 30 mm (±13 L, ±17 S), or flare thin guides from further back; nose length has only 9 mm spare.

3. **Sprung plate has a square front edge.** The lip sits on top of the plate, so the ball meets the lower corner of the 3 mm end face, 46 deg from the belt normal (L) or 27 deg (S) (C). L must lift the plate 11.4 mm against rubber bands of unstated force. With 2 N of lift (A) it needs friction of about 0.35 to 0.47 on that corner; PETG on POLLEN may give less (A), leaving L spinning at the entry, the flaps letting go about 30 mm later. No pose shows this step. **Fix:** turn the plate's front up as a ramp of 20 deg or less (about 75 mm high at the entry, 63.5 after 30 mm), and name the band and its tension.

4. **Flap pulley hits the FLOWER middle ring if the robot is 3 mm off.** Ring moved 3 mm toward the pulley side: contact; 10 mm: round belt too (C, ring radius 61 A). Intake alignment allows ±9 to 13 mm, so this will happen. Below the ring, spacers clear by 2.2 mm and the rod by 4 mm, against a ±25 mm field tolerance (S). **Fix:** move the round-belt plane about 15 mm outboard (motor with it), or lower PR_F and add the lost ratio elsewhere; check pickup with the ring ±10 mm sideways.

5. **Gate barely holds a small ball.** The finger tip stops at x = -22, leaving 64.5 mm to the right wall for a 67.3 ball: 1.4 mm per side (C). A small ball resting right is wedged at about 67 deg, pushing 2.3 times the queue force into the wall; an undersize or soft one passes. **Fix:** tip to x = -12, open 75 deg, slot 13 mm longer.

6. **Small ball is lightly gripped at the flywheel.** Against the assumed wheel and hood, S is squeezed 2.0 mm (belt side) and 3.4 mm (hood), L 9.6 and 11 mm; the concept wants 6.35 (C). Belt ends at s = 282, wheel first touches S at s = 278: the fourth ball has only about 4 mm of driven overlap. **Fix:** before the launcher is drawn, bring hood and wheel about 3 mm closer and carry the belt side a few mm further, then test both sizes.

Also: nothing yet joins these side plates to a drive base, and frame braces and axle holes are open (cad.md). Flap clearance over the 4th ball is adequate (rod 4.7 mm, L).

- **Verdict:** fix
- **Most likely failure:** the lower roller's plain PETG holes heat, drag and wallow out under belt tension, so the belt slips or stalls.
- **Cheapest test that would settle it:** print the two lower-roller ends and the upper roller, stretch a belt (or strip joined into a loop) over them as designed, run it with a drill at about 600 rpm for 3 minutes, and feel the holes; in the same rig, push a large ball under the printed plate end with the chosen bands.
