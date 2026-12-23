# Mechanism review: one-tip-flowers

Inputs are sourced (field, limits), computed (my script, from concept and sketch coordinates) or assumed (marked). Launch speed (208 in/s, window +/-4.8 %, drag ignored), start box, 29 in. height, 24 in. length (about 0.8 spare) and motor count all check out. Nothing here kills it. Worst first.

1. **FLOWER bottom intake does not reach.** A POLLEN passes into the 2.79 lower ring and rests on the TILE, centre z 1.4 (computed). With the axle at its lowest (z 3.5), over the ring's front edge 2.4 from the ball (sourced), 1.5 fins miss it by 0.29 (0.02 if it sits on the ring, z 1.83). The concept's "1.47 reach at z 3.2" is above the top of the ball (2.8). **Fix:** centre fins radius 2.0 and axle stop z 2.8 (overlap 0.6), hub under the 3.55 opening.

2. **The sprung floor hits the FLOWER while placing.** Raised, the flywheel contact is at z 21.4, level with the ring top (21.5). NECTAR pushes the floor back 1.0, which is 0.9 toward the FLOWER: face 17.0 becomes 17.9, ring front is at 17.5 (computed). The open V does not help, as the ring itself is in the way. The robot is shoved off the seat or NECTAR wedges. **Fix:** make the floor rigid at the wheel and spring the flywheel away from it instead, or add 1.0 of stand-off.

3. **Flywheel grip is wrong for both sizes.** POLLEN gets 0.2 squeeze, so +/-0.15 diameter (assumed, gaps.md 5) gives 0.05 to 0.35, against a +/-4.8 % speed window. NECTAR gets 1.0 squeeze, yet placing needs roughly 6 % of motor speed (380 rpm, computed from about 35 in/s exit, assumed). A direct HD Hex has about 0.105 Nm stall (assumed, check datasheet), or 2.3 N at the rim: it stalls if NECTAR needs more than about 2 N. A 3:1 cartridge (2000 rpm) is too slow for the 2240 rpm launch. **Fix:** the sprung flywheel from 2, set for about 0.35 squeeze on each size if the travel allows.

4. **One flap surface places the two sizes in different spots.** A surface giving POLLEN a 2.0 centre radius gives NECTAR 1.6, so NECTAR leaves about 0.4 nearer the robot, with 0.2 a side in the ring (computed). Sideways, the 3.9 channel lets POLLEN wander +/-0.55 against 0.6 ring clearance, before slider play. The ring may funnel some of this in (unproven). **Fix:** V-section flap floor to centre balls, and set the seat distance from drop tests with both sizes.

5. **Lift may not come down on gravity.** At 50 deg with a 3.5 slider span, it hangs if the carriage's mass is more than 3.3 in. off the rails at friction 0.3, or 2.2 in. at 0.4 (assumed friction). Flywheel and two motors sit high and forward. Rail use is 16.2 of 16.5. **Fix:** add a pull-down cord on the same spool.

6. **Floor-to-channel hand-over is not drawn.** The fins lose a POLLEN about 2.6 up the ramp, and do not touch it on the ramp at all if the arm rides at z 4.6. No flap-wheel shaft positions are given. The sketch draws balls 2.0 across (not 2.8 and 3.6), so channel fit and the 4-ball queue are not shown. The chassis front at z 1 to 2.8 must also be open for the channel. **Fix:** draw true-size balls with the first shaft reaching the ball before 2.5 up the ramp.

**Verdict:** fix

**Most likely failure:** The fin roller cannot drag POLLEN out of a FLOWER bottom, cutting the robot's main supply for filling FLOWERS.

**Cheapest test that would settle it:** Print the FLOWER lower ring and middle-ring underside, load 4 real POLLEN, and pull with a TPU fin wheel on a drill at axle heights 2.8 and 3.5 and fin radii 1.5 and 2.0.
