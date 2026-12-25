# Mechanism review: yellow-basket-runner

Own side-view statics. **S** sourced, **C** computed, **A** assumed. A: 11.7 kg, centre of mass (CoM) 5.5 in ahead of the rear face and 4.9 up (the concept's), moving lift 2 kg, wheels roll freely, gearing 80 % efficient, hook saddle taken as the concept's hook point.

**Checks out:** `flight.py` reproduces the hit rates (0.50 / 0.82 / 0.99 by odometry, 0.99 on a tag; 0 problems; bounce-out not modelled). Start size and hook positions reproduce. 120 mm of travel per turn agrees with retail figures for the kit (976 mm, about 8.1 turns), so lift force and speed stand. Braking tip limit 0.34 g (C; concept 0.36).

## Findings, worst first

1. **The tilt motor is near stall at the start of the climb.** Step 2: the front wheels are on the floor and the hooks are 12.5 in behind the pivot. The hooks carry 57 N and the tilt needs **15.4 Nm** (C), not "at most about 5". Stall is about 19 Nm (C from 0.105 Nm S, 228:1, 80 % A), so this is 80 % of stall; with the CoM 1 in farther back it is 17.6 Nm, 92 %. The final hang presses the stop with about 9 Nm. Fix: add a third cartridge stage (for example 3:1, leaving about 27 % of stall; check the parts and the UltraPlanetary output limit), or redo the step 2 path with a shorter lever.

2. **The tilt gear teeth are overloaded.** REV 15T and 125T are module 0.75, 11 mm face (S, `inventory/dimensions.csv`). At 15.4 Nm the tooth force is 330 N and the Lewis bending stress on the pinion about **140 MPa** (C, form factor 0.29 A). That is about twice what an acetal-class plastic takes (about 65 MPa, A; REV's material and rating are needed). One gear driving both slides also puts half the torque, about 8 Nm, through a 5 mm hex shaft. Fix: a 15:125 pair at **each** tower (both 125T gears are owned), bolted to the slide, not driving it through the hex: about 70 MPa, still to be tested. If it fails, use chain or a wider, larger sector.

3. **The hooks arrive level with the HIGH RUNG, not above it.** Step 3 at 19.6 in gives a saddle height of 35.4 to 36.3 in (C, CoM varied 1 in) against a rung top of 36 (S). A hook lip hanging below the saddle hits the rung. With the CoM 1 in higher, 45 deg also leaves the hook 0.9 in short of crossing it. Fix: extend about 2 in more plus the lip depth (travel is available, 38.4 in S) and allow a few degrees more tilt; set both on the built robot.

4. **The latches need more than a gate.** Hanging tilted about 50 deg, the rung's force on the robot points about 77 % rearward and 64 % up in robot axes (C). A top gate on an open-bottomed plate does not hold that: there must be a wall on the outboard side of the rung. Gate and wall carry the whole robot (115 N, plus swing), on printed parts. Clearance to the tiles is **0.7 to 1.1 in** (C; concept 1.4), and latch play, flex and rung sag come out of it. Fix: draw a hooked channel open downward, pivot the gate on a metal shaft, and move the latches up 1 in if the trial scrapes (then recheck step 2).

5. **Picking from the pile is unproven.** The claw has no vertical axis: it reaches the floor only by pitching from about 5 to 6 in up, so it swings in an arc among neighbouring pieces. Jaws opening 2.2 in on a 1.5 in piece (S) leave 0.35 in a side. The claw length from the pitch axis is not given. Fix if the trial fails: a short powered drop, or a roller.

The hooks and slides carrying the robot 4 in off the slide line also remain unproven (no rating), as the concept says.

**Verdict:** fix

**Most likely failure:** The tilt stage stalls or strips its teeth as the hooks first take load on the LOW RUNG, so the climb fails at LEVEL 2 and LEVEL 3.

**Cheapest test that would settle it:** Bolt one motor, its cartridges and the 15:125 pair to a braced frame with a lever on the big gear, and lift 8 kg at 20 cm (about 16 Nm) through 10 degrees, 20 times, with one pair and then two; watch for stall, skipping, tooth marks and motor heat.
