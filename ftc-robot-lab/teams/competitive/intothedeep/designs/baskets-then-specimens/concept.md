# Concept: baskets-then-specimens

Numbers are marked S (sourced), C (computed by `geometry.py` or `flight.py`) or A (assumed). `u` is inches forward of the rear face; `z` is height above the floor.

## What it does

A mecanum robot picks SAMPLES with a claw on a forward slide and hands them to a second claw on a short arm, which rides a two-sided lift that leans 13 degrees toward the rear. The arm drops SAMPLES into the HIGH BASKET and pushes SPECIMENS onto the HIGH CHAMBER, both off the rear. The same lift hooks the 36 in RUNG and pulls the robot up in one stroke.

## Sketch

`sketch.svg`: two side views and a top view at one scale.

## Mechanisms

| Mechanism | Job and how it works | Main dimensions (A unless marked) | Driven by |
|---|---|---|---|
| Drive | Mecanum, motors inboard, open at the front for the intake | 16 long x 17 wide; 96 mm wheels (S) | 4 motors, 3:1 + 5:1 |
| Intake slide | Carries the intake claw out over the 2 in barrier, under the LOW RUNG | pivot z 5.5; u 14 retracted, u 17 at hand-over, u 30 extended; slide part not chosen | 1 motor, belt |
| Intake claw | Picks from above; yaws to line up; pitches 180 degrees to present the piece upside-up for hand-over | grips the 1.5 in width near the far end; 4.75 in from pitch axis to grip | 3 servos |
| Lift | Two 4-stage belt slides, one each side, 12.5 in apart, joined by one cross shaft at the bottom | 384 mm retracted, 976 mm travel (S); carriage z 9 to 41 | 2 motors, 5:1 + 5:1 |
| Arm, wrist, claw | Crossbar 4.5 in forward of the lift; arm swings over the top from down-forward to level-rear | 7 in from pivot to grip, wrist at 5 in | 4 servos (2 on the pivot) |
| Hooks and ratchet | Aluminium hooks on both carriages, 2 in behind the slide; bumper pads at rung height so the driver backs until they touch; pawl on the cross shaft holds with power off | pawl radius 30 mm | 1 servo |

7 motors, 8 servos, two hubs (motor ports).

The upper rear of the chassis (behind the line from u 0, z 7 to u 4, z 17) stays empty, because the LOW RUNG passes through it during the climb. Robot signs go on the side panels.

## Path of a game piece, and jams

| Step | What happens | How the driver clears a jam |
|---|---|---|
| 1. Pickup | Slide out, claw down, close, colour sensor checks | Wrong colour or two pieces: open, lift, retry |
| 2. Retract and flip | Slide returns, claw pitches up, piece held long-ways front to back | Snag on the barrier: extend 2 in, raise pitch, retract |
| 3. Hand-over | Arm claw closes on the near 1 in; intake jaws hold the far 1 in; intake opens | "Undo" button: arm opens first, intake still holds, run again. A dropped piece lands in the open front, pick it again |
| 4. Lift | Carriage and arm go to the preset | Stall detected: stop, lower, retry |
| 5. Basket | Back until both rear corners touch the walls; arm to 55 degrees; wrist down; open | Piece on the rim: back away, lower, pick up from floor |
| 6. Chamber | Arm level to the rear, drive back until the CLIP seats, lower 1 in, open, drive off | Not seated: keep hold, drive forward, back in again |
| Power off | Claws, arm and pawl move by hand | |

A SPECIMEN is staged by the HUMAN PLAYER lying flat with the CLIP on the end toward the robot. The flip then puts the CLIP on the far end of the arm, throat facing out.

## One scoring cycle

Basket: the driver drives to the SUBMERSIBLE side, aims the intake, presses grab. Software flips and hands over, checks colour. The driver drives to the corner; software raises the lift once the hand-over is done. The driver backs into the corner and presses release. Software lowers the lift as the robot pulls 4 in clear.

Chamber: the driver picks the SPECIMEN at the OBSERVATION ZONE, software hands over and sets chamber height, the driver backs onto the pipe and presses score (lower 1 in, open).

Our SPIKE MARK SAMPLES go from intake claw to OBSERVATION ZONE with no hand-over.

## AUTO and end of match

AUTO: start beside our NET ZONE (not in it) with a yellow SAMPLE in the arm claw. Score it, then three times: intake a neutral SPIKE MARK SAMPLE, hand over, return to the corner (webcam AprilTag correction, then wall touch). Finish at the SUBMERSIBLE and touch the LOW RUNG with a hook.

End: face away from the SUBMERSIBLE, chassis outside the zone. Raise the carriages to z 37.5, back until the pads touch the HIGH RUNG, retract to z 9. The pawl clicks in as it goes, then motors stop.

## Geometry checks

Reach and fit (C): start 17 x 17 x 17.5. Extended length 30.5 of 42. Top of slides 49.1. Retracted slide top z 16.7. Intake reaches 13.5 in past the barrier face. At the CHAMBER the rear face stays 1.2 in short of the LOW CHAMBER pipe.

Basket (C): with rear corners on both walls, grip point is at the opening centre, z 46.8 (lips 43 and about 45). The crossbar centre is 1.4 in clear of the field-side lip at top height and farther on the way up. Slides are outside the basket's width and inside the corner walls.

Flight (`flight.json`, drops, 0 in/s, straight down; `x` is release point from opening centre, + toward the corner):

| Drop | From z | Place | Hit rate low / mid / high |
|---|---|---|---|
| HIGH BASKET | 46.8 | both corners on walls (x 0) | 0.98 / 0.98 / 0.98 |
| HIGH BASKET | 46.8 | 1 in short (x -1) | 0.40 / 0.60 / 0.72 |
| LOW BASKET | 34 (arm 26 degrees) | both corners on walls | 0.98 / 0.98 / 0.98 |
| LOW BASKET | 34 | 1 in short | 0.40 / 0.60 / 0.72 |
| OBSERVATION ZONE | 4 | front to side wall | 0.99 / 1.00 / 1.00 |

Height from 46 to 48 changed nothing. Position does: beyond 1.5 in off (A errors), the rate falls below about 0.45. These rates cover geometry only, not bounce, a tumbling release or a sideways miss. All depend on a basket position read off a picture.

Climb (C): the lean carries the hooks from 1 in behind the rear face (z 37.5) to u 5.6 (z 9), so the robot starts outside the LOW RUNG and ends under the HIGH RUNG. A 2D sweep, with the LOW RUNG pushing on the chassis and slides, finds no jam for centre of mass at (u 7, z 5), (8, 6) or (10, 7). Pitch ranges from 15 degrees rear-down to 65 front-down. Final lowest point is 22.4 to 24.0 in (needs more than 20). No part of the chassis box is more than 13.8 in from the hook, so at any pitch it ends at least 2 in above the rung.

Loads (C, with 12.5 kg robot A): 1.17 Nm per lift motor of 2.30 available (51%, about 4.5 A); about 3.4 s to pull up; up to 26 Nm bending at the base of the two slides together. Arm needs 0.42 Nm of 2.2.

## How it's built

Printed (PETG for loaded parts): claw jaws, wrist and servo brackets, arm links, crossbar ends, lift base brackets, motor mounts, ratchet and pawl, panels, skids. Bought: Control Hub, two belt lift kits, mecanum wheels and hubs, intake slides and belt, couplers and cross shaft, hook plate, sensor, webcam, switch and wiring. Owned: motors, servos, second hub, extrusion, bearings, gears.

Order: (1) drive base and wiring, driver practice starts; (2) lift, hooks, ratchet, and a climb trial with ballast; (3) arm on the carriage, score preloads; (4) intake and hand-over; (5) CHAMBER trials; (6) AUTO.

## Unproven, worst first

| What | Cheap test |
|---|---|
| The slides carry the climb: up to 13 Nm bending each at 13 degrees, no vendor load rating found | Mount one slide kit on a board at 13 degrees, hang 7 kg at climbing extension, measure bend, then pull it down with one motor |
| The climb path: 2D only, no swing, friction on the LOW RUNG, sideways lean or SUBMERSIBLE movement; rung positions read off a picture | Two 1 in pipes at 20 and 36 in, a plywood chassis of the same size and mass on the real slides |
| CLIP seats when pushed by driving, and the claw holds the piece square | Spring scale on a real CLIP and pipe, then the claw on a test cart |
| Claw-to-claw hand-over | Two printed claws on a bench jig, 50 tries |
| Picking one yellow piece from the pile | 60 printed pieces in a taped box, claw on a hand-held stick |
| Basket position and the 1 in tolerance | Cardboard basket at 43 in in a taped corner, drop 30 pieces |
| Intake slide, couplers, pulley fit to REV motors: parts not chosen | Choose from vendor drawings before ordering |
| Start-pose clearances near 1 in (intake claw to crossbar) | Blocky CAD layout |
