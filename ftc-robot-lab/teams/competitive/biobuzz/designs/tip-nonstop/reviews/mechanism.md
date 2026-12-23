# Mechanism review: tip-nonstop

S sourced, C computed, A assumed. Positions are scaled from `sketch.svg`; x is from the rear face, z from the TILE.

**Holds up:** speed window at one distance is about +/-5% for both sizes (C, 65 degrees). 213 in./s scores both sizes at d = 32 to 38 (C; only 213-219 works for every case, so tune by distance). Drag shifts the speeds up to about 17% (A: k = 0.005 /in.), which tuning covers. Four NECTAR fit behind a gate 13.8 in. up the ramp, with about 1 in. spare (C).

## Findings, worst first

1. **Front drive motors have no place (not drawn).** The front axle (x 15.3, z 2) is in the mouth, under the intake roller. Only 1.9 in. is free between funnel wall and wheel plate on each side (C), so a transverse motor there crosses the path of a ball (z 0 to 3.6). *Fix:* motors under the ramp at about x 9 to 11 (ramp floor z 3.7 to 5.7, C), chain to the front wheels with owned #25 parts (10 or 20 tooth sprockets). Each motor with gearbox must be under 6.7 in. if side by side (C), and about 2 in. tall (A). Neither size is in our files.
2. **The hood wraps only 20 degrees** (45 degree ramp to 65 degree exit). Arc contact is 1.06 in. (C). Reaching 213 in./s in that length takes about 540 m/s2, or 11 N of wheel friction on a POLLEN and 20 N on a NECTAR (A: 25 g, 45 g, rolling hollow ball). A holed ball squeezed 0.25 in. may slip and leave slow or uneven. At 3.5 in. of contact it is 3 to 6 N. *Fix:* bend the ramp top toward level so the hood wraps about 60 degrees or more, then recheck the 17 in. height (18 limit). The sketch also leaves 2.8 in. undrawn between ramp floor and hood.
3. **One wheel speed, two sizes, unknown order.** NECTAR must push the banded hood about 0.8 in. (C), and its speed must land within about 5% of POLLEN's (C). The driver's NECTAR/POLLEN button cannot work on a mixed queue of 4: nothing senses which ball is next. *Fix:* tune bands and hood mass on the bench until both match; if they will not, add a size sensor at the gate.
4. **POLLEN can zigzag in the 4.4 in. channel.** Two 2.8 balls can offset 1.6 in. sideways, so they sit 2.3 apart along the ramp, not 2.8 (C). Six fit instead of five, and offset pairs can wedge under the rollers. *Fix:* narrow to 3.9 in. (NECTAR 3.6 + 0.15 A still passes) and keep the reverse-on-count.
5. **FLOWER pickup (AUTO extra) is doubtful.** Fingers get below a POLLEN's top (z 3.23) only 0.4 in. behind the front face (C). The ball's near surface is about 1.0 in. inside the ring edge (C, lower ring assumed like the top one). So the roller must overhang the ring by about 1.4 in., with the roller core (z about 3.85, A) just above the middle ring's underside (3.55 S, thickness not given). *Fix:* longer soft fingers on a higher axle, or drop the FLOWER step. Test first.
6. **Build gaps.** Ramp rollers, drive motors and wiring are not drawn. The drawn ramp balls float about 3.6 in. above the floor line, so roller heights are unset. The 16 in. ramp and 17.8 in. side plates exceed an H2D bed of about 13 in. (A): split them with bolted joints. The flywheel's two wheels, ring, two side plates and two gears on a 135 mm (5.3 in.) shaft around a 4.4 in. channel is very tight (A); cut a 400 mm shaft instead.

**Verdict:** fix

**Most likely failure:** the launcher throws inconsistently, or at different speeds for NECTAR and POLLEN, because the short hood gives too little contact.

**Cheapest test that would settle it:** bench launcher (two owned 90 mm wheels, two motors, cardboard or printed hood adjustable from 20 to 70 degrees of wrap), 40 shots of each ball size at one wheel speed, filmed for exit speed.
