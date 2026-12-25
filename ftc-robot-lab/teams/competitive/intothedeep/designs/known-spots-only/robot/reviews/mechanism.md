# Mechanism review: whole robot

**S** sourced, **C** computed by me from the CAD, **A** assumed. **Method (C):** the side outline of all parts, solved for its resting pose against rung, tiles and barrier as the lift comes down from 381 to 0 in 3 mm steps (no friction or swing). Mass 9.1 kg, centre Y -75, Z 164 at lift 0 (A masses). `figures.json`'s 11 kg counts aluminium and plastic parts as steel. Rung and barrier from `field.md`.

**The LEVEL 2 motion works on nominal numbers, if the hooks catch.** Hooks load at lift 317. The robot then sits on the barrier with its front up to 31 mm off the tiles, drops back at about 260, leaves them again near 150 and ends at 84 degrees, 61 mm up, centre under the rung, touching nothing else (C). It still works with the centre 25 mm forward or back. HIGH RUNG stays 98 mm away. The lift needs about 70 N plus friction against 301 N stall (C from S motor data).

## Findings, worst first

**1. At the CHAMBER the robot rears up at about 21 N.** The CAD scores with the arm down, so the pipe pushes the claw up, 227 mm forward of centre and 387 mm ahead of the rear axle. The front wheels lift at 21 N (24 to 29 N at 10 to 12 kg), well before the arm stalls (about 46 N, arm review). The lift then tips the robot instead of seating the CLIP. The concept's "rear wheels keep 70%" (`geometry.py`) is for the opposite push. The CLIP force is unknown.
*Fix:* measure it first. Above about 20 N, snap upward from under the pipe (the front axle then takes it, about 90 N, C); this changes the CHAMBER pose and the claw's end stop.

**2. The hooks catch the rung in only a 0.5 in window.** Backing until the rear face meets the barrier, the rung enters the mouth only if the barrier face is 4 mm inside to 9 mm outside the rung's centre line (C; sliding on the lips judged by slope). `field.md` gives 9 mm, at the very edge, from positions good to about 1 in. Further out, the rear lip lands on the rung and the driver cannot back farther. Much further in, the front lip lands; stopping short by eye can cure only that side.
*Fix:* measure rung to barrier on a field, then cut the J plates so the seat suits it (move the seat back by the measured value minus about 2 mm). Add a flare to the rear lip's tip, like the front one (untested).

**3. The stub noses nearly hold the robot on the barrier.** From lift 88 down to 4 they drag on the barrier, carrying about 6 N, and clear its top only in the last few mm. At the end they are 10 mm above it. With the stubs at +8 (inside their -25 to +8 adjustment), or the centre of mass 25 mm lower, the robot ends resting on them: not fully supported by the RUNG, so no LEVEL 2 (Table 10-2). The swing as they come free (71 to 84 degrees) may also set them back on it.
*Fix:* set the stubs at -13 or shorter: they clear by 23 mm and are free from lift 40. The claw is still 11 mm behind the tips; recheck CHAMBER and BASKET distances. Weigh and balance the robot.

**4. The latch pin will rarely find its hole.** The tab's hole is 6.0 mm and the 5 mm hex is 5.77 across corners: 0.11 mm radial play. One encoder count is about 0.16 mm of lift (C, 28 counts per motor turn, A), before print and screw play. Nose-down, gravity pulls the slides out with only about 9 N, so the hang may hold on gear friction, but that is untested; if they creep, the robot sags toward the tiles.
*Fix:* make the hole a slot 7 wide in Y and 9 in Z, long side below the pin, and chamfer the pin's tip. Test with power off.

**5. With the lift up, gentle braking tips it.** Backward tipping starts at 0.29 g at BASKET height and 0.34 g at CHAMBER and HANG UP (C, arm pose by pose). That is a stop while reversing, or a start forward. Backing into the barrier at HANG UP faster than about 0.5 m/s (of 1.26 free) also rocks it over (C, energy estimate).
*Fix:* limit acceleration to 0.2 g whenever the lift is above 150 mm, including when the stick is released, and creep the last few inches to the rung.

**Verdict:** fix

**Most likely failure:** the climb misses the rung, or the CLIP doesn't seat because the front of the robot lifts.

**Cheapest test that would settle it:** push a clipped SPECIMEN onto a 1.05 in pipe on a spring scale (finding 1), and tape-measure rung centre to barrier face on a real or built SUBMERSIBLE (finding 2). Then hang the ballasted chassis, slides, hooks and stubs.
