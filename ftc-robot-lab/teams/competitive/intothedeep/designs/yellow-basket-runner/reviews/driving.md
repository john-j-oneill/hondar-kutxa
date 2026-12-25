# Drive coach: yellow-basket-runner

These are opinions from judgment, not measurements. The good part first: scoring happens in your own NET ZONE, where opponents may not touch you (G425, p85), and the climb is protected in your ASCENT ZONE in the last 30 s (G427, p86). Defence gets you at the pile and on the road.

## Objections, worst first

**1. The LEVEL 3 climb is a five-step stunt with no way back.** (test it)
At about T-30 a nervous driver lines up the hooks by eye, then "eases back 0.5 in", then swings from the latches while hooks feel for the HIGH RUNG. If the real centre of mass is 1 in off, the hooks stop 1 to 2 in short (the concept's own figure). From the station you see the robot hanging tilted and swaying, hooks just missing, and nothing described to retry. Past step 4 the LOW RUNG is gone. The concept's own model gives 141.5 middle with LEVEL 3 and 139.9 with LEVEL 2: three weeks of work for 1.6 points.
Test: the cardboard side profile with weights on two bars, then move the weight 1 in and repeat.

**2. The claw has to land within about a third of an inch.** (confident)
Jaws open 2.2 in around a 1.5 in piece: 0.35 in each side. The claw has yaw and pitch but no side-to-side motion, and the concept never says the software strafes the robot onto the target. So the driver does it with mecanum and extension, over a barrier, into 60 pieces. At 2 in off, or with a neighbour touching, you see the claw close on air or sit on a second piece, then "open, lift, retry", again and again. A low battery or a shove makes it worse.

**3. The basket aim may have nothing to look at.** (test it)
The drop needs the AprilTag hold: the concept gives 0.99 with it, 0.82 by odometry and 0.50 in the low case, with odometry from drive-motor encoders that slip and get bumped. One webcam has to look down at the pile and also find a tag. Backed into the corner and facing out diagonally, the nearest side-wall tag is well off to one side; the tags ahead are across the field, about 12 ft away, past the SUBMERSIBLE. You would see the robot hunt, or tip short onto the floor.
The corner offers walls and a post to back against, and the concept doesn't use them or say why. A rear bumper stop with tilt and slide set to suit would survive a dead camera.
Test (under an hour): mount the webcam at 15.5 in at its picking angle, stand it at the scoring pose with a robot-sized box in the SUBMERSIBLE, and see which tags it reads and how much the pose jitters. Then try 20 tips from a hard stop.

**4. A long, busy front end gets hit in the pile.** (hunch)
14 in of printed-slider extension carries three servos, reaches about 13 in past the barrier where contact with opponents is expected, and then has to retract into the same space between the towers where the bucket hangs. After a knock you see the claw drop beside the bucket, or the slide bind half out. Sliders and servos need to be spares you can swap in five minutes. Keep "shake" and "out".

## Counts (scorecard.md)

**C5 Reliability** (highest cycle: the climb)
- a = 0 (no game piece; the SAMPLE cycle has a = 1, claw to bucket)
- b = 2: latches take the LOW RUNG; ratchet engages
- d = 4: climb steps 2, 3, 4, 5 have no described way to clear or undo (step 1 is free repositioning)
- R = 6, **score 2**. (SAMPLE cycle: a 1, d 0.) d = 5 gives the same score.

**C6 Driving load** (SUBMERSIBLE yellow SAMPLE cycle)
- Commands = 3: extension adjustment, grab, score (carry, transfer, raise, tip and stow are software)
- Lineups = 1: pickup by eye. Scoring has the described AprilTag hold, so it is not counted
- D = 4, **score 4**. (If the tag hold fails, D = 5, score 3.)

**C7 Can this team build it**
- Motions = 8: lift, tilt, extension, claw grip, claw yaw, claw pitch, bucket arm, ratchet
- +1 printed parts carry the robot's weight (hooks, latches, tower plates, ratchet)
- +1 parts marked "needs part number"
- B = 10, score 0 before the hub mark. Expansion Hub needed: take 1, not below 0. **Score 0**

C5 and C6 are before the share multiplier, which the main session applies.

## Summary

**Scores:** C5 = 2, C6 = 4, C7 = 0

- **Verdict:** fix. Drop to the LEVEL 2 latch hang, make the robot (not the driver) centre the claw, and give the basket a physical stop.
- **What dies first:** the second stage of the climb, when the real robot's balance turns out not to match the model.
- **What I'd steal from this:** the rear-face latches that give an unpowered LEVEL 2 hang from a single retraction.
