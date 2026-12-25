# Concept: baskets-then-specimens

Numbers are marked S (sourced), C (computed by `geometry.py` or `flight.py`) or A (assumed). `u` is inches forward of the rear face; `z` is height above the floor.

## What it does

A mecanum robot picks SAMPLES with a claw on a forward slide and hands them to a second claw on a short arm, which rides a two-sided lift that leans 13 degrees toward the rear. The arm drops SAMPLES into the HIGH BASKET and pushes SPECIMENS onto the HIGH CHAMBER, both off the rear. At the end the same lift hooks the 36 in RUNG and pulls the robot off the tiles for LEVEL 2.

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
| Hooks and ratchet | Aluminium hooks on both carriages, 2 in behind the slide; pads at HIGH RUNG height so the driver backs until they touch; pawl on the cross shaft holds with power off | pawl radius 30 mm | 1 servo |

7 motors, 8 servos, two hubs (motor ports).

The upper rear of the chassis (behind the line from u 0, z 7 to u 4, z 17) is left empty, with skid panels along the slope for the LOW RUNG to bear on while hanging. Robot signs go on the side panels.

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

The HUMAN PLAYER lays each SPECIMEN flat, CLIP toward the robot, so the flip leaves the CLIP on the far end of the arm, throat out.

## One scoring cycle

Basket: the driver aims the intake and presses grab; software hands over and checks colour. The driver drives to the corner while software raises the lift, backs in and presses release; software lowers the lift once the robot is 4 in clear. Chamber: the driver picks up the SPECIMEN, software hands over and sets the height, the driver backs onto the pipe and presses score. Our SPIKE MARK SAMPLES go from the intake claw to the OBSERVATION ZONE with no hand-over.

## AUTO and end of match

AUTO: start touching our side wall, fully outside the NET ZONE, with one of the off-field yellow SAMPLES in the arm claw. Score it, then three times: intake a yellow SPIKE MARK SAMPLE, hand over, score (webcam AprilTag correction, then wall touch). Then drive front first to our LOW RUNG until the wheels meet the barrier, hold the arm forward and lower the lift until the claw rests on the rung. It stays there with power off (LEVEL 1). The OpMode ends inside 30 s and nothing is driven in the 8 s transition.

End, LEVEL 2: rear toward our own RUNGS, CHASSIS outside the SUBMERSIBLE ZONE. Raise the carriages to z 37.5, back until the pads touch the HIGH RUNG, retract to z 29. The robot leaves the tiles and leans its rear against the LOW RUNG; the pawl holds; motors stop.

LEVEL 3 is not attempted: it forbids touching the HIGH RUNG while still on the TILES (score-47), so the robot would first have to hang from the LOW RUNG and then climb past it, which needs a second hook mechanism that has not been designed or checked.

## Conditions on the scores

BASKET: yellow pieces never get a CLIP (score-36). CHAMBER: our colour, claw fully open and robot clear so the pipe alone supports it (score-37). LEVEL 1: claw on our LOW RUNG, front face at the barrier, so the CHASSIS is outside the zone (score-46). LEVEL 2: only our two RUNGS touched, 6.4 in off the tiles, rear face 15.4 in from centre when hooking against a zone edge of 13.75. One piece at a time: intake locked while the arm holds, colour sensor, no raking (match-51, 58). OBSERVATION ZONE: never in it with the HUMAN PLAYER (score-141). Drops only, no launching.

## Geometry checks

Reach and fit (C): start 17 x 17 x 17.5. Longest 30.5 of 42 in. Intake reaches 13.5 in past the barrier. At the CHAMBER the rear face stays 1.2 in short of the LOW CHAMBER pipe.

Basket (C): with both rear corners on the walls the grip point is over the opening centre at z 46.8 (lips 43 and about 45). The crossbar centre stays at least 1.4 in clear of the field-side lip; slides pass outside the basket.

Flight (`flight.json`; drops, 0 in/s, straight down). Hit rates low / mid / high, geometry only, no bounce or tumble:

| Drop (from z) | Robot placed | Hit rate |
|---|---|---|
| HIGH BASKET (46.8), LOW BASKET (34, arm 26 degrees) | corners on walls | 0.98 / 0.98 / 0.98 |
| Same two | 1 in short | 0.40 / 0.60 / 0.72 |
| OBSERVATION ZONE (4) | front to side wall | 0.99 / 1.00 / 1.00 |

From 1.5 in off (A errors) the rate is below about 0.45. Release height 46 to 48 made no difference. The basket position is read off a picture.

End hang (C): 8.5 in of pull, about 1 s. A 2D sweep with the LOW RUNG pushing on the robot (41 to 66 N) finds no jam for centre of mass at (u 7, z 5), (8, 6) or (10, 7); each ends 6.4 in up, about level.

Loads (C, 12.5 kg robot A): 1.17 Nm per lift motor of 2.30 available (51%, friction not included). Slide-base bending once off the tiles is at most 9 Nm each. Pawl tooth force 78 N. Arm needs 0.42 Nm of 2.2.

AUTO touch (C): front wheels on the barrier, the claw reaches a LOW RUNG anywhere from 13.4 to 15.4 in from field centre.

## How it's built

Printed (PETG for loaded parts): claw jaws, wrist and servo brackets, arm links, crossbar ends, lift base brackets, motor mounts, ratchet and pawl, panels, skids. Bought: Control Hub, two belt lift kits, mecanum wheels and hubs, intake slides and belt, couplers and cross shaft, hook plate, sensor, webcam, switch and wiring. Owned: motors, servos, second hub, extrusion, bearings, gears.

Order: (1) drive base and wiring, driver practice starts; (2) lift and arm on the carriage, score preloads; (3) intake and hand-over; (4) CHAMBER trials; (5) hooks, ratchet and hang; (6) AUTO.

## Unproven, worst first

| What | Cheap test |
|---|---|
| CLIP seats when pushed by driving and the claw holds it square; force and throat shape unknown | Spring scale on a real CLIP and pipe, then the claw on a test cart |
| Slides hold the hanging robot: 9 Nm bending each, no vendor rating found; sway not modelled | One slide on a board at 13 degrees, hang 7 kg, measure bend, pull by motor |
| Hang geometry: 2D, no friction, RUNG positions read off a picture | Two pipes at 20 and 36 in, ballasted chassis on the real slides |
| Claw-to-claw hand-over | Two printed claws on a bench jig, 50 tries |
| Picking one yellow piece from the pile | 60 printed pieces in a taped box, claw on a stick |
| Basket position and the 1 in tolerance | Cardboard basket in a taped corner, 30 drops |
| Claw stays resting on the LOW RUNG with servos off | Same pipes, 20 runs |
| Intake slide, couplers, pulley fit not chosen; start clearances near 1 in | Vendor drawings, then a blocky CAD layout |
