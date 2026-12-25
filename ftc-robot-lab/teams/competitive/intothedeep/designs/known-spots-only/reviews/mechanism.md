# Mechanism review: known-spots-only

Marks: S sourced, C computed, A assumed. `geometry.py` and `scripts/flight.py` rerun: the listed poses and drop rates reproduce. They check end poses, not the moves between them.

1. **LEVEL 3 step 4 drives the slide hook up into the HIGH RUNG.** At tilt +46, extending on the chassis hooks, the hook rises almost vertically and passes 0.45 in from the rung centre (C; rung radius 0.5, S). A mouth-down hook hits it from below. Fix (path only): extend at tilt +43 to e=21 (hook 3 to 4 in to the robot side of the rung, about 2.5 above), tilt to +46, then retract onto it.
2. **Step 2 pulls the rung down through the top of the chassis hook.** At tilt +32 the rung's line, in the robot's frame, passes 0.05 in from the chassis hook seat (C), coming from above, where the hook is closed. Fix: retract at tilt +44 or more (rung passes 1.6 in behind the seat), tilt to +32 fully retracted (1.55 in clear), extend 1.6. The hook must stick out rearward from its post so its mouth is open below; the sketch and `geometry.py` disagree on where the post is.
3. **Step 5 is a contact move that was never calculated.** The free-hang poses put the LOW RUNG inside the robot (u +6, z +6 at tilt +10). In fact the rung pushes the robot out: up to 27 degrees of swing and about 49 N on the rear face (C, mass A). The rung must slide past the post hooks, rear wheels (as far back as the rear face) and bottom corner without catching. The push can add about 4 Nm at the tilt pivot (C, rough) to the quoted 5.7, plus 1.8 from the lift shaft, against 12.8 stall. Fix: smooth skids from hook to underside, proud of the wheels.
4. **The hanging load path is unproven.** 94 N (A) on hooks 3.5 in behind the slides is about 8 Nm on two 4-stage slides, with belts holding it until the ratchet engages (no rating found). The tilt pivot is also the lift shaft, so the same load goes through a 5 mm hex shaft and printed blocks. Fix if the test sags: a separate dead axle for the pivot.
5. **Start height has 0.15 in spare** (17.85 of 18) with no slide datasheet dimension for how far the slide, pulleys or screws extend past the pivot. Fix: lower the pivot from 6.5 to 6.0 and recheck.
6. **Stubs alone cover only part of the basket range.** With the claw at u 15.86, the 18 in box allows a basket centre 4.5 to 6.7 in from the walls; `gaps.md` says 4 to 9. Fix: add arm angle presets (about 22 to 67 degrees covers it, lift re-set to match). Separately, the stubs reach 0.9 in past the CHAMBER pipe at 1.5 in high; check them against the submersible's feet and barrier.

**Fine on the numbers:** lift at 31% of stall (C); arm holds 57 N; upright tower does not tip on a chamber push; drops into the basket 0.98 with stubs, but 0.60 at 1 in off, so the stubs matter. Chain slack of 2 degrees would be 1.5 in at the basket (A), though gravity takes it up one way. Battery, hubs and motors look packable (not laid out).

**Verdict:** fix

**Most likely failure:** LEVEL 3 jams or stalls in one of the hook handovers or while the LOW RUNG drags along the back of the robot.

**Cheapest test that would settle it:** plywood side plates with the two slides, both hook pairs and skids, ballasted to 9.6 kg, run by hand-held power through steps 1 to 5 (with the changed tilts) on braced 1 in bars at 20 and 36 in.
