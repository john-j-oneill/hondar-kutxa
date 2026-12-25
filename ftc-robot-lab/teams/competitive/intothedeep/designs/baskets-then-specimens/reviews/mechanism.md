# Mechanism review: baskets-then-specimens

S = sourced, C = computed, A = assumed. u = inches forward of the rear face.

**Holds up (C):** the drop from a well-placed robot (hit rate 0.98); the LEVEL 2 sweep (6.4 in up, no jam, with slide half-depth 0.75 to 2.4 in and the low rung moved 1 in); lift motors at 51% of stall (A: 12.5 kg, 0.8 efficiency, no friction). 120 mm of carriage travel per motor turn checks out (S: goBILDA page).

## Findings, worst first

**1. The hand-over as dimensioned cannot happen.**
- Arm grip is at u 17.0, z 10.5; intake grip at u 17.0, z 10.25 (C). The claws occupy one spot but must hold opposite ends of a SAMPLE, about 2.5 in apart.
- Pitching 180 degrees swaps the piece's ends, so gripping "near the far end" at pickup puts the intake where the arm wants to be.
- A SPECIMEN has a CLIP on the far end, leaving the intake only the middle (A: CLIP covers about 1 in).
- Fix: hand over with the slide at about u 19.5; set which end is gripped (or yaw 180 degrees); redraw with jaw widths and CLIP.

**2. The lift drive does not fit as listed** (motor, coupler and pulley each side, joined by one cross shaft).
- Each motor is 116 mm with its boss (S). Outboard of the pulleys, the robot is about 23.5 in wide (C). Inboard, about 1.5 in is left between the motor backs and no shaft can get through (C).
- Fix: motors beside a through shaft, driving it by 1:1 gears (owned). The kit pulley takes goBILDA's Sonic Hub, so use the 5 mm hex one instead of couplers. The shaft carries 2.35 Nm, so give the ratchet wheel a bought hub or gear core, not a printed hex bore.

**3. Little margin at the BASKET.**
- 1 in short of the walls, the hit rate is 0.60, or 0.40 in the bad case (C).
- 0.5 to 1.5 degrees of play in the slide stages moves the claw 0.3 to 1.0 in (A play).
- A piece hanging below the claw reaches down to about z 43.8, barely over the 43 in lip while backing in (C; hang length A).
- Fix: carriage to 43 instead of 41 (travel allows it); calibrate the stop with the lift raised.

**4. Pushing the CLIP by driving may load the lift far more than hanging.**
- At carriage z 25.5, a 20 to 100 N push is 12 to 60 Nm on the slide bases (C; force unknown), against about 9 Nm for the hang. Only a printed bracket at each base is described.
- Fix: brace each base channel with extrusion at two points well apart; measure the CLIP force first.

**5. The slides are not what the drawing assumes.**
- With the pulley axis across the robot, the four lift stages stack fore and aft, about 60 mm deep (scaled from goBILDA's assembly PDF, figure 13-B), not 1.5 in. The hang still works, but crossbar, hooks and base brackets need redrawing.
- 16 in of intake travel from 13 in retracted is more than an ordinary 3-section drawer slide gives (A). It needs another stage; with 13 in of travel, reach past the barrier falls from 13.5 to about 10.5 in.

**6. Wiring and electronics have no place yet.**
- Five servos ride about 33 in of lift travel on 300 mm leads (S) and three ride the intake: extensions and a guided cable path are needed, clear of hooks and RUNG.
- Two hubs (29.5 mm thick, S) and the battery are not drawn. Outside each lift there is only about 33 mm to the side face (C).
- Fix: a block layout before committing to 17 in width.

## Conclusion

- **Verdict:** fix
- **Most likely failure:** the claw-to-claw hand-over jams, because two grips and a CLIP compete for a 3.5 in piece.
- **Cheapest test that would settle it:** two cardboard or printed claws with real servo bodies on a bench jig, grips 2.5 in apart; 50 hand-overs each with a SAMPLE block and with a mock CLIP.
