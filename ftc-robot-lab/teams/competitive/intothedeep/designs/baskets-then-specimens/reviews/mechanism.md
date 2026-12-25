# Mechanism review: baskets-then-specimens (after changes)

S = sourced, C = computed (my runs, on scratch copies), A = assumed. u = inches forward of the rear face.

## The earlier findings

| Earlier finding | Now |
|---|---|
| 1. Claws in one spot | **Fixed** by the tray. New tilt problem, 3 below |
| 2. Lift drive does not fit | **Fixed.** 72T gears at the right centre distance (54 mm, S) and no overlaps (C) |
| 3. Little basket margin | **Partly.** SAMPLE upright clears the lip by 1.9 in. 1 in short is still 0.60, bad case 0.40 (C) |
| 4. CLIP push loads the lift | **Fixed.** The lift presses down; about 6 Nm, braced bases. New: 2 below |
| 5. Slide depth; intake travel | Lift and travel **fixed**. The intake slide's height is **not**: 1 below |
| 6. Wiring, electronics | **Mostly.** Hubs and battery placed. Arm motor and sensor cables still unchosen |

## Findings now, worst first

**1. The chosen intake slide does not fit its gap.**
- The layout allows 1.5 in between the lift shaft and arm crossbar, with 0.005 to 0.015 in clearance (C).
- goBILDA's STEP of 3210-0004-0004 is at least 59 x 65 mm (2.3 x 2.6 in) along its length as supplied (S). The bare rails are smaller, so only home-made rigging might fit 1.5.
- **Ordinary design fixes it.** Mount the arm pivot 1.5 in higher on the carriage, slides unchanged. With a 2.32 in slide, four intake poses then show only three slivers at the stowed intake wrist (C). Lowest wall grip rises from 9 to 10.5 in (wall height A).
- The lift slides are also 48 mm wide, not the 38 modelled: they would foul the wheels by 0.17 in and the lift motors by 0.13 (C). Shift motors and slides a few mm.

**2. Nothing but friction stops the piece turning in the arm jaws.**
- The jaws pinch from the sides. The CHAMBER pipe pushes up on the CLIP 1.5 in behind that pinch.
- With one servo (about 1.1 Nm) I estimate the CLIP can take only 5 to 20 N before the SAMPLE rotates (A: jaw lever, friction). The CLIP force is unknown.
- **Ordinary design:** jaws with lips or ridges in the SAMPLE's side grooves, once the CLIP and SAMPLE are in hand.

**3. A floor-picked SAMPLE reaches the tray tilted 30 degrees.**
- It is picked up flat with the claw at 90 degrees and released at 60. The layout draws the held piece at a fixed 60 degrees to the jaws, which only suits High collect.
- Its low end would be about 0.75 in below the tray floor (C), so it touches early.
- **Ordinary design:** incline the tray floor and take it with the wrist angled to match, or let it tip flat and test that.

**4. The start pose as built is 20.09 in long; the limit is 18.**
- It leaves the intake slide run out 2.8 in. With the slide retracted and nothing else changed, start is 17.45 in with no overlaps (C). **A pose correction only.**
- Full reach is 38.9 in, not 36.3 (limit 42). The slide's nose runs 7.9 in past the claw, into the pile (C). Watch it at High collect.

**5. The basket still depends on stopping within about half an inch.** The wall touch and a calibrated stop are the fix; slide play (0.3 to 1 in, A) must be measured. **Ordinary design and tuning.**

**6. "No hits" in `geometry.py` is for a different layout.** Its shaft, front motors, hubs and intake slide are not where `layout.json` has them. I swept nine moves through the layout (four steps each, no field parts) and found two small intake-to-arm overlaps, avoidable by sequencing (C). Redo the checks after finding 1.

**Still unproven:** the hooks now sit 5.75 in behind the slide line, putting about 10 Nm into each slide, which has no rating. The hang sweep itself is robust.

## Conclusion

No fault found needs the concept changed.

- **Verdict:** fix
- **Most likely failure:** the SPECIMEN rotates in the arm jaws on the downward stroke and the CLIP does not seat.
- **Cheapest test that would settle it:** a real CLIP, SAMPLE and pipe, printed jaws on one servo, pressed down on a kitchen scale until the CLIP seats or the piece turns.
