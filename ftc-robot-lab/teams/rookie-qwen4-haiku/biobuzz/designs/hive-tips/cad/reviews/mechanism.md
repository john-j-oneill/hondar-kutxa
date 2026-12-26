# Mechanism review, CAD: hive-tips intake and lift (stage 4)

Checked `cad/model.py` (188 parts, 17 poses) by independent sweeps and a ball simulation in a scratch copy. Coach's instruction: strategy assumed to work. No design file changed. Scratch scripts: `/tmp/claude-0/s/510045132956/scratchpad/qh/mechcad/` (`audit2.py`, `sweep2.py`, `drop.py`, `bounce.py`, `flightsweep.py`).

**Numbers missing (to be looked up before the verdict counts)**
- POLLEN mass: not in `field.md` or `inventory/`. The gate fails above about 1.7 kg per ball (friction 0.3, assumed); the lift fails above about 3.5 kg per ball. Not close to a real ball, but the number is still needed.
- Pull-out force from the FLOWER lower ring (`gaps.md` item 6). The grip gives about 105 N at the assumed 3.8 in/s if the lift takes no load (computed from `motor_specs.csv`). A pull-out force above that stalls the intake.
- Lower ring hole 2.79 in (sourced) against POLLEN 2.8 in (sourced). A ball above 2.79 in must squeeze out sideways.

**Findings, worst first**
1. **S1 crank arm runs into the S1 blade plate (computed, sweep in 5 degree steps).** Arm and plate are 0.03 to 0.04 mm apart from closed to 1.8 in of travel, then overlap: 20 mm3 at 2.0 in, 427 mm3 at 2.9 in, 349 mm3 open at 3.6 in. The pin reaches layout x 3.35 in, but the plate face is near x 4.0. The OK entry "S1 crank arm* / S1 blade*" (meant for the pin in the slot) covers the whole arm, so the checker passes it. Fix: move horn, pin and slot about 1.0 in outboard (+x), so the arm's inner end clears the plate by about 0.3 in. Move the tab notch with them, narrow the OK entry to the pin, and re-run the sweep.
2. **Top hand-over misses the transfer ramp (simulated on the CAD solids).** The ball lane is y 4.0 in. The ramp spans y 1.61 to 3.58. A ball released from the top wrap at 4.6 in/s (computed: 1.2 times the 3.8 in/s grip speed, assumed) meets the ramp's outer top edge at (-2.7, 4.0, 15.1), is thrown back and out, and falls past the ramp near x -1 (restitution 0.3 to 0.6, assumed). The pose `handover_ramp` is a rest position, and no pose checks the path to it. Exit speed does not change the result because the lane is off the ramp. Fix: widen the ramp's outer edge to about y 5.4, check it against the top block and shaft, and re-run the drop.
3. **No mechanical overflow, and grip and lift share one motor.** A fifth ball overlaps the top ball (2.2 in against 2.8 in, the model's own note). The count is software only, and the nose sensor counts entries only. The Core Hex gives 3.2 N m stall and about 1.34 N m at 3.8 in/s (sourced, computed), shared by the grip and chain 2. A jam at the ramp therefore stops the intake too. Fix: a slip link or spring flap before the ramp, so a fifth ball stops the lift without stalling the grip.
4. **Lower runs hit the drive base and the FLOWER (swept; field parts).** Return flight 1, moved 2 to 3 in down its run, overlaps side rail L and the deck plate (250 to 500 mm3). Carry flight 1, moved 2 in down, overlaps the FLOWER lower tube edge (z 3.55, x of 7.0 or more; 261 mm3). The poses never move the chain, so this was not checked. Fix: end the rail and deck at x 3.0 or less near the bottom sprocket, keep the bottom wrap below z 3.5 where x is 6.9 or more, and sweep the flights along the whole loop.
5. **Wrap flights touch the sprocket teeth, with no fastener (computed).** Inner end at radius 0.6 in against tooth tips at 0.66 in (33.68 mm OD), overlap about 1.6 mm (89 mm3 at the bottom and top wraps). Hidden by the OK entries "lift*sprocket*" and "lift flight*". No screws are drawn. Fix: start the wrap flights at radius 0.8 in or more, on a standoff, and draw their screws.
6. **Tolerance and fasteners.** Bearing seats are 9.00 mm, exactly the bearing OD, so there is no press fit: a printed seat will be loose or will not take the bearing. Use about 8.8 to 8.9 mm (PETG tolerance assumed). Screw lengths do not match their names: "M3 x 8" at the intake block is drawn about 110 mm, magazine "M3 x 12" about 105 mm, lift block "M3 x 25" about 148 mm. The kit has M3 8, 10 and 12 only (`prices.md`). Choose lengths from the joint thickness and fix the bill of materials.

**Checked, not limiting**
- Lift: each POLLEN costs about 0.126 N m per kg of ball weight at the 15T pitch radius (0.601 in) on a 57 degree run. Ball weight alone stalls the lift only far above real ball masses.
- Gate: the servo gives 1.32 N m at 6 V (sourced), 14 to 20 N at the pin. Friction is about 0.3 x 27.7 N per kg of POLLEN (computed). No blade guide is drawn, so the friction is assumed.
- Direction: the grip top and the carry run both move the right way. Chain 2 is uncrossed.
- Flight: `flight.py` models shots into an opening, not a landing on a surface, so the top hand-over was checked with the simulation in finding 2. The S1 release drops into the launcher pocket, which is the launcher's job.

**Verdict:** fix

**Most likely failure:** The S1 crank arm hits the blade plate after about 2 in of its 3.6 in travel, so the gate cannot open fully.

**Cheapest test that would settle it:** Cut the crank and blade from card at full size, cycle the arm through its 90 degrees by hand, then roll one POLLEN off a ramp mock-up at the top-wrap position with the lift turned by hand.
