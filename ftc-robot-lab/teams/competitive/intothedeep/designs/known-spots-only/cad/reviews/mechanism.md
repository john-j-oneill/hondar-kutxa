# Mechanism review: arm, wrist and claw CAD

Numbers are **S** (sourced), **C** (computed from the CAD or by my scripts) or **A** (assumed). CLIP force is unknown; 30 N is the CAD's own case.

**Passed (C):** jaws through 0 to 17.3 degrees, wrist stop to stop, and arm swings at lifts 6, 12 and 22.9 show no new collisions (the chain's overlap with its own sprocket is the static chain model). The pipe can reach the CLIP seat. Gravity on the arm and wrist is small against 12.8 and about 1.1 Nm (masses A; servo 1.32 Nm at 6 V S, scaled to 5 V A). Basket drop with the CAD's sample centre at 46.1 in: hit rate 0.98 on the stubs (`flight.py`).

## Findings, worst first

**1. The SPECIMEN hinges in the claw instead of snapping on.** The pipe pushes up 35 mm ahead of the SAMPLE's centre (C). The lips reach only 6 mm ahead, and nothing supports the SAMPLE from below, so it tips nose-up. Only pad friction resists. Static solve: it starts to turn at 4 N (friction 0.3, 6 N per jaw), 23 N (0.6, 12 N) or 34 N (0.9, 12 N); all inputs A. At finding 2's grip it is near zero.
*Fix:* a tab on each jaw across the SAMPLE's front face, low down (claw z = -40, y = 21 to 24, inward to x = 13). It opens sideways with the jaw and doesn't limit pickup along the SAMPLE. It takes about 10 N at a 30 N CLIP force, and holds with a little pad or lip friction (C). Check it against a real CLIP and the wall. The jaws still pass the load to one M3 pivot screw and the claw servo's shaft, so load-test both.

**2. The closed jaws need not touch the SAMPLE.** Squeeze is 0.45 mm a side (A). The gears have 0.6 mm backlash: the idle jaw alone moves +/-1.5 degrees before the teeth meet (C), about 1.2 mm at the pads. That exceeds the 0.9 mm total squeeze, before horn play or SAMPLE size error.
*Fix:* set GRIP to about 17 (from 18.6) or command the servo well past closed, so it stays loaded; cut backlash to about 0.15 mm. A stalled claw servo draws up to 2.1 A at 6 V (S), so don't pair its port with the wrist's (2 A per pair, S).

**3. The lips leave only 1.05 mm along the SAMPLE.** If the SAMPLE end sits more than 1 mm toward the lips (floor: along the drive direction; wall: lift height), a closing lip hits its side at 10.9 degrees of jaw opening. The pads are then 5 mm or more off each side, so nothing is picked up (C). Dead reckoning and an assumed wall height can't hold 1 mm.
*Fix:* aim the claw 12 mm toward the lip end (drive farther at FLOOR, lift higher at WALL), which allows about +/-13 mm, and chamfer the lip tips. At CHAMBER the SAMPLE then slides up to the lips before the CLIP snaps; check that it does.

**4. The wrist end stop is too light.** At 30 N the M3 stop screw, 14 mm from the pivot, takes 230 N. With about 3 mm overhang (A) that is about 515 MPa in bending, in a 4 mm insert in PETG. At 49 N it is 840 MPa (C): expect it to bend or pull loose. The wrist then sags and the pipe height changes.
*Fix:* move the stop to about 28 mm radius (enlarge the left plate and ear) and use M4.

**5. Nothing but the motor holds the arm down at CHAMBER.** The pipe is 297 mm ahead of the pivot. A 30 N force needs 8.9 Nm, 70% of stall, and 43 N stalls it (C; Core Hex 3.2 Nm S, 4:1). The end stop argument covers the wrist only. The arm will also give under load by an unknown amount. This is unproven, not a failure, until the CLIP force is measured.
*Fix:* measure it first. Above about 25 N, use an owned HD Hex UltraPlanetary in place of the Core Hex (more torque, new mount).

**6. BASKET margins are thin.** The claw servo passes about 4 mm over the near lip (43 in S). The lift has 0.3 in of travel left. The SAMPLE's bottom is released about 0.65 in below the assumed 45 in far lip (C), not 1.75 in above it as the concept says. The drop still goes in.
*Fix:* set BASKET at 55 degrees instead of 50: about 15 mm more height and 19 mm less reach (C). Re-check on a measured basket.

**Verdict:** fix

**Most likely failure:** at the CHAMBER, the SPECIMEN pivots under the lips and the CLIP never snaps over the pipe.

**Cheapest test that would settle it:** print the two jaws and lips, put them on the claw servo, grip a clipped SAMPLE, and push the CLIP onto a 1.05 in pipe on a spring scale, with and without the front tabs. Note the force and how far the SAMPLE turns; this also measures the CLIP force for findings 4 and 5.
