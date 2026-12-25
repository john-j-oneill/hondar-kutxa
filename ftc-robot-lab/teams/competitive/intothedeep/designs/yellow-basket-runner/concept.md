# yellow-basket-runner

A mecanum robot reaches into the SUBMERSIBLE with a horizontal extension, and a camera-guided claw drops straight down on one yellow SAMPLE. The claw puts it in a bucket on a vertical two-slide lift, which tips it into the HIGH BASKET while the robot sits against both corner walls. At the end the lift pulls the LOW RUNG into two latches for a LEVEL 2 hang that needs no power.

**S** sourced, **C** computed from a side-view model with assumed masses (11.1 kg, centre of mass 6.4 in ahead of the rear face, 4.6 up), **A** assumed. Unmarked design sizes are A. Sketch: `sketch.svg`.

## Mechanisms

| Mechanism | How it works and size | Drive |
|---|---|---|
| Drive | frame 15 long x 16 wide, 96 mm mecanum, wheel axles 3 and 13 in from the rear face | 4 motors, 10.4:1 |
| Extension | two moving stages of printed sliders on two extrusion rails 6.4 in apart, 19 in travel, cord driven; latex tubing holds it in | 1 motor |
| Claw | hangs from the extension: 60T gear and printed rack drop it straight down 4 in (tips 4 in up to floor), yaw, reaches 10 in past the front, jaws opening 2.6 in (two pieces side by side need 3.0); webcam 4 in ahead, 12 in up, on the same carriage | 3 servos |
| Lift | two goBILDA 4-stage belt slides (S: 38.4 in travel, 120 mm per pulley turn), vertical, 4 in ahead of the rear face; one cross shaft, so the sides cannot differ; 32 in used | 2 motors, 27.4:1 |
| Bucket | on an 8 in fork arm on the carriage, between the rails; one servo swings it, one keeps it level and tips it | 2 servos |
| Hooks | on the carriage, hinged on vertical shafts so that the hook load puts no turning force on the hinge's servo or catch; folded sideways inside the rear face until the end, then swung out 4.9 in behind the lift by tubing against a metal stop | 1 servo releases |
| Latches | two 1/4 in aluminium channels on the rear face, open downward: inner wall, outer wall, and a sprung roof gate on a metal shaft that lets the rung in from above only. Rung sits 7 in up | none |
| Bumpers | two rear-corner blocks 2.2 in proud, each with a touch sensor, adjustable 1 in | none |

7 motors, 6 servos; one Expansion Hub (more than 4 motors).

## Buttons and what software does

| Press | Software then does |
|---|---|
| Sticks | field-centric drive; slower and gentler while the lift is up |
| D-pad up / down (hold) | extends / retracts, to put a yellow piece in the camera view (about 9 x 7 in, A) |
| A, grab | stops drive; finds the nearest yellow; strafes, extends and yaws to it; drops, closes, raises; checks colour. If good: retracts, turns the piece crosswise, opens 2 in over the bucket. If not: opens and waits |
| B, stop | stops any sequence; claw opens and rises; lift lowers if raised |
| X (hold), dock | turns to face out of the corner and drives back until both bumper switches press |
| Y, high / right bumper, low | moves claw carriage forward 4.5 in; raises lift; swings bucket, finishing only at full height; tips if both switches are pressed (otherwise waits for a second Y); returns the bucket and lift |
| Left bumper | nods the bucket to settle a piece, or tips again |
| Start | manual claw: sticks move and yaw, A closes (camera not needed) |
| Back + Y (last 30 s only) | moves claw carriage forward 4.5 in; releases the hooks and raises them to 22 in |
| Back + A | pulls; stops at the latch height, eases back onto the latches, then draws the extension back in |

A scoring cycle is four commands: extend, A, X, Y. While the bucket sensor sees a SAMPLE, A is blocked. The claw moves down only when the drive and extension are still.

**Jams.** Wrong colour, two pieces or a miss: claw opens; nudge and press A. Snag: B, then D-pad down or back up. Piece missed the bucket: re-pick. Stuck in the bucket: left bumper. HIGH BASKET full: right bumper. Camera fails: Start.

## AUTO and end of match

AUTO: from rear against the wall beside the own NET ZONE, outside both zones: preload, then the three yellow SPIKE MARK SAMPLES, into the HIGH BASKET; then back to the LOW RUNG and rest the bucket on it (arm straight back, lift lowered) for LEVEL 1. How many fit in 30 s is untested.

End: rear toward the LOW RUNG, chassis outside the zone. Back + Y; drive back until the hooks are over the rung; Back + A. The front wheels stay on the floor and roll while the rear lifts, then the robot swings free and ends hanging nose-down, tilted about 71 deg. Missed rung: B lowers, reposition, repeat (possible until a latch has closed). If only one latch closes, keep pulling: both hooks are on one shaft-driven lift. After the match two people lift the robot up and the rung leaves the open bottom.

## Geometry checks

| Check (C) | Result |
|---|---|
| Start | 16 wide x 17.2 long x 16.6 high; claw parked raised over the bucket; extension in, lift down |
| Expansion | largest: 32 long (extension and camera out), 16 wide; no tilt, so no combination passes 42 x 20. Hanging poses: at most 18.4 long |
| Basket move | docked, rear face 10.2 in from the corner along the diagonal; bucket, arm, carriage and folded hooks stay at least 0.7 in from both baskets through the whole raise, swing and lower. Basket 1 in closer than calibrated: they touch |
| Tipping | raised: braking limit 0.38 g |
| Pull | peak 109 N, 45 % of stall (motor 0.105 Nm S, 80 % A); 32 in of lift in about 2.3 s |
| Latch load | about 103 N on the outer walls, 34 N on the gates (both latches together), plus swing |
| Hang | lowest point 2.8 in up, 0.8 above the 2 in barrier; with centre of mass moved 1 in any way, 2.8 to 3.2 |
| During the pull | the front wheel meets the barrier's top edge (down to 1.5 in) for part of the swing and should ride over it; not supporting the robot at the end |

**Drop** (`flight.py`): release at 49.5 in (low 32.5), -55 deg, 22 in/s, 1.5 in short of centre. Docked and calibrated: hit rate 0.99 to 1.00. Basket 1 in from the calibrated place: 0.77 to 0.92. Bounce-out not modelled.

## How it's built

Printed (PETG, TPU pads): claw parts, bucket, arm, sliders, camera bracket, bumpers, mounts, battery box. Cut from aluminium plate: latches, hooks, yokes. Bought: listed in `concept.json` with `prices.csv` prices, about $1,350 (driver station and gamepads not included). Owned: motors, servos, extrusion, gears (spare 5:1 cartridges come from the drive motors' kits), bearings, Expansion Hub, battery with fuse. Battery strapped in a closed box on the left side plate; switch labelled on the right; a sign on each side plate; Control Hub and Expansion Hub on the inner faces of the side plates.

Order: (1) drive; (2) lift, bucket, bumpers, scoring by hand-loading; (3) latches and hooks, the hang; (4) extension and claw by hand control; (5) camera grab; (6) AUTO.

## Unproven, worst first

| Risk | Cheap test |
|---|---|
| Camera grab from a pile: needs about 0.5 in accuracy; stacked and touching pieces; SAMPLE shape unknown | 60 pieces in a taped box, hand-held copy of jaws and camera; 50 grabs. If poor, try a roller |
| Pull onto latches: belt slides side-loaded about 7 Nm each (rating unknown), gates catching, barrier contact, SUBMERSIBLE moving | drive base, one-day wooden lift copy on a braced bar over a 2 in strip; then 18 kg on each slide and hook |
| Basket position at the event differs from practice | measure on the field; move bumpers; 20 tips |
| Claw rack, camera cable and sliders getting hit in the pile | bench cycling; carry a spare claw and sliders |

## Changes after review

| Finding | What I did |
|---|---|
| Drive 1: LEVEL 3 is five steps with no way back, little gain | Accepted. LEVEL 3 dropped for the latch LEVEL 2; two button chords, repeatable until a latch closes |
| Mech 1, 2: tilt near stall, teeth overloaded | Confirmed by lever arm; tilt removed |
| Mech 3: hooks level with the HIGH RUNG | No HIGH RUNG step |
| Mech 4: latch needs an outboard wall, metal pivot; little clearance | Channel latches in aluminium, outer wall; moved from 10 to 7 in up, clearance 2.8 in |
| Mech: hooks and slides unrated | Aluminium hooks; load now 4.9 in off the slides only during the pull; still unproven, test above |
| Mech 5, Drive 2: claw swings in an arc, 0.35 in a side, driver must centre it | Vertical rack drop; jaws 2.6 in; camera on the claw; robot strafes and extends itself |
| Drive 3: basket aim had nothing to look at | AprilTags dropped; both rear corners on the walls, with switches. Also found my old bucket would have inverted during the swing: added the level/tip servo |
| Drive 4: long front end gets hit | Stays (needed for reach); B stops and retracts, spares carried. Rails moved apart so the bucket rises between them |
| Rules 1 (R104, G413) | Tilt removed; footprint above |
| Rules 2 (R101), R102 | Claw stow stated; extension held by tubing, lift and bucket rest at the bottom, claw held by the initialised OpMode |
| Rules 3 (LEVEL 3, chassis swinging in) | LEVEL 3 gone; LEVEL 2 starts outside the zone |
| R202, R204 | Plate edges deburred and capped; jaws open by hand with power off; robot lifts off |
| R401, R606, R609 | Sign, battery and switch places stated |
| R501, R502 | Vendor drawing for REV-41-1600 lists REV-41-1291 (S). Servo passes R502 (inventory_check.md); bring the REV page |
| R714 | Logitech C270, single sensor (A) |
| G303 | Start position stated |
| G410 | Bucket sensor blocks a second grab; claw lowers only at rest, so it does not rake. Jaws grip the top 0.8 in, so a piece underneath is left |
