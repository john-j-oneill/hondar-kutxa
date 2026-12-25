# yellow-basket-runner

A mecanum robot reaches into the SUBMERSIBLE with a horizontal extension and a top-down claw, and takes one yellow SAMPLE that its camera picked out. It drops the SAMPLE into a bucket on a tilting two-slide lift, which tips it into the HIGH BASKET from behind the robot. The same lift climbs to LEVEL 3 in two stages, using a pair of one-way latches on the rear face to hold the LOW RUNG.

Numbers: **S** sourced, **C** computed (from assumed masses and positions), **A** assumed; unmarked design dimensions are A.

## Sketch

`sketch.svg`: side view (scoring pose), top view, LEVEL 3 end pose, one scale.

## Mechanisms

| Mechanism | Job | How it works and size | Drive |
|---|---|---|---|
| Drive | move | 15 long x 16 wide frame of REV extrusion, about 4 in mecanum wheels | 4 motors, 10.4:1 |
| Extension | reach the pile | two-stage printed-slider slide on REV 15 mm extrusion, string driven, 14 in travel, passes between the lift towers above the tilt shaft | 1 motor |
| Claw | pick and hold one | two jaws, opening limited to 2.2 in (piece is 1.5 in, S), yaw to match the piece, pitch down to pick and back to unload | 3 servos |
| Lift | raise bucket, climb | two goBILDA 4-stage belt slides (15.1 in retracted, 38.4 in travel, 120 mm per pulley turn, S), one each side; 31 in used | 2 motors, 27.4:1 |
| Tilt | aim the lift | both slides on one shaft 8.5 in ahead of the rear face, 2.5 in up; -8 deg (forward, hard stop) to +45 deg (back) | 1 motor, 228:1 total |
| Bucket | hand over and score | on a 6 in arm on the carriage; hangs low between the towers to load, swings up and back to tip | 1 servo |
| Hooks | pull on a RUNG | open-downward, on brackets reaching 4 in behind the slides, about 9.5 in up the lift when retracted | lift |
| Latches | hold the LOW RUNG | two plates on the rear face, 10 in up; a sprung gate lets the rung in from above and cannot open upward; open below | none |
| Ratchet | hold the climb unpowered | pawl on the lift shaft, engaged by servo after the final pull | 1 servo |

8 motors, 5 servos. 8 motors need one Expansion Hub beside the Control Hub (4 motor ports per hub, A).

## Path of a SAMPLE and clearing jams

1. **Pick:** the extension goes over the 2 in barrier about 5 in up; camera gives yaw; claw drops and closes; colour sensor checks. Wrong or doubled: one button opens and lifts; retry.
2. **Carry:** claw rises to 7 in, extension retracts. Snag: "out" button, or back up.
3. **Transfer:** claw pitches up and drops it about 2 in into the bucket. Missed: the claw sensor shows empty; re-pick from the floor, or "shake" nods the bucket arm.
4. **Raise:** drive rear-first to the corner; lift rises and tilts 15 deg, bucket swings back. Stuck: "down" brings it back level.
5. **Tip** into the basket. Still in the bucket: tip again. Basket full: low-basket preset.

## One scoring cycle

Driver: steers the extension over a yellow piece and presses grab; drives to the corner; presses score. Software: finds the piece and claw angle, grabs, checks colour, transfers, holds position on an AprilTag, raises, tips and stows, and limits acceleration while the lift is up.

## AUTO and end of match

AUTO: preload, then the three yellow SPIKE MARK SAMPLES, into the HIGH BASKET; then a hook touches the LOW RUNG (S: 3 points). How many fit in 30 s is untested; it can leave for the rung after any piece.

End of match, rear toward the LOW RUNG, chassis fully outside the SUBMERSIBLE ZONE (one button per step):

1. Tilt 25 deg, extend 12 in: hooks are 20 in up and 4 in behind the rear face. Back up until they are over the LOW RUNG.
2. Retract while tilting to 33 deg. The rung goes down through the latch gates; ease back 0.5 in. The robot hangs from the latches, tilted about 52 deg, lowest point 1.4 in off the tiles (C). This is already LEVEL 2, held with no power.
3. Hooks lift 1 in off the LOW RUNG, tilt to 38 deg, extend to 19.6 in so they are above the HIGH RUNG on the robot side; tilt to 45 deg to put them over it.
4. Tilt to 30 deg, retract fully. The LOW RUNG leaves the latches from below and slides down the outside of the robot.
5. Tilt to the -8 deg stop: the robot levels under the HIGH RUNG with its lowest point 22.4 in up (C), above the LOW RUNG top at 20 in. Engage the ratchet.

The HIGH RUNG is first touched after step 2, off the tiles and holding only the LOW RUNG.

## Geometry checks

All C, from a side-view model with 11.7 kg total mass (A), centre of mass 5.5 in ahead of the rear face and 4.9 in up.

| Check | Result |
|---|---|
| Start size | 16 wide x 16.8 long (with latches) x 17.6 high, limit 18 |
| Extended | 31 long with extension out, 22 with lift back; limit 42 x 20 |
| Basket | bucket 49 in up, 7 in behind the rear face at 15 deg and 30 in of slide; high far lip is 45 in (lip 43 S, far lip A) |
| Not tipping while raised | centre of mass 3.0 in ahead of rear axle; braking limit 0.36 g |
| Reach into SUBMERSIBLE | claw up to about 13 in past the inner edge of the barrier with the front against the frame |
| Lift and climb force | 116 N weight, two motors stall at about 240 N of belt pull: 48 % of stall (motor 0.105 Nm S, 80 % efficiency A) |
| Lift time | 31 in in about 2.2 s |
| Tilt | at most about 5 Nm needed, about 18 Nm stall |
| Final hang unpowered | ratchet holds the slides; gravity presses the tilt onto its forward stop |

**Drop into the basket** (`flight.py`): release at 48 in, -55 deg, 22 in/s, 1.5 in short of the opening centre (on the robot side). Every speed from 20 in/s up goes in at that place, at all three drag values. Releasing over the centre is worse (about 0.6 or less by odometry) because the piece carries forward. Hit rates low / mid / high: by odometry 0.50 / 0.82 / 0.99; held on an AprilTag to 0.5 in, 0.99 in all three. Angles from -65 to -45 deg give 0.82 to 0.87 by odometry. The low basket (release 31 in) behaves the same: 0.50 / 0.82 / 0.99. Bounce-out is not modelled.

## How it's built

Printed (PETG; TPU jaw pads): claw and brackets, bucket, arm, hook brackets, latches, extension sliders, ratchet, tower plates, camera clamp. Bought: slide kits, 5 mm hex pulley drive, mecanum wheels, Control Hub, webcam, colour sensor, switch, fuse, wire, tubing, signs (prices not found). Owned: motors, servos, extrusion, gears, bearings, Expansion Hub, battery; the second 5:1 stage for lift and tilt comes from the drive motors' unused cartridges.

Order: (1) drive; (2) lift at fixed tilt and bucket, hand-loaded; (3) tilt; (4) latches and LEVEL 2; (5) extension, claw, transfer; (6) stage-2 climb and ratchet; (7) camera and AUTO.

## Unproven, worst first

| Risk | Cheap test |
|---|---|
| Two-stage climb: stage 3 works only if the real centre of mass is near the model. 1 in farther forward or higher and the hooks stop about 1 to 2 in short of the HIGH RUNG (C) | cardboard or plywood side profile with weights, hung from two bars at 20 and 36 in; then weigh and balance the built robot |
| Slides and printed hooks carry the whole robot, with hooks 4 in off the slide line; rating unknown. The SUBMERSIBLE may move (gap 3) | hang 18 kg (3 x its share) from one slide and hook pair, bent 30 deg, on the bench; print hooks in two orientations |
| Robot scraping or snagging on the LOW RUNG in step 4, and swinging | trial on a braced bar with the drive base and lift only |
| Picking one yellow from a pile: jaws need a gap (SAMPLE weight and shape, gap 5) | dump 60 pieces in a taped 42.75 x 27.5 box; try a hand-held copy of the claw; compare a small roller |
| Slide pulley on a 5 mm hex shaft, and belts under 58 N each while pulling down | buy one kit early; pull 12 kg |
| Claw-to-bucket drop, and aiming the basket drop by odometry alone | 50 transfers; 50 tips into a mock basket |
| REV-41-3334 is not on the manual's example servo list | check its datasheet against 8 W and 4 A |
