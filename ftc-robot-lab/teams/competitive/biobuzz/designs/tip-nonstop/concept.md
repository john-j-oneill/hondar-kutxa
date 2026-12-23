# Concept: tip-nonstop (competitive team)

Numbers are marked **S** sourced, **C** computed or **A** assumed. Field values are S from `field.md` (+/-1 to 2 in.).

## Changes after review

| Finding | Done | Still open |
|---|---|---|
| Rules: 8 motors, one Control Hub (R505) | Added an owned Expansion Hub REV-31-1153; 8 ports, one motor each | none |
| Rules, driving 3: fifth ball (G407) | 3.9 in. channel; 4 POLLEN fill it from the gate, so a 5th cannot get in; a sensor at the 4th position shows "full" even if a count is missed; intake then runs reversed | a 5th can sit in the funnel until thrown out: not a hard stop; test |
| Rules: opponent NECTAR (G408) | Colour sensor at the channel entrance; reverse on the wrong colour | sensor reading test |
| Driving 1, mechanism 3: two sizes, unknown order | The same sensor records each ball; software sets the speed for the next one | telling two touching POLLEN apart; band tuning |
| Mechanism 1: no room for front drive motors | Front motors under the ramp, #25 chain to front wheels; all motors drawn | real motor size (assumed 1.7 x 1.7 x 5.5 in.) |
| Mechanism 2: hood wraps 20 degrees | Ramp crests to 5 degrees; hood wraps 60 degrees (3.1 in. of contact); exit lowered to 12 in. | slip test |
| Mechanism 4: POLLEN zigzag | Channel 4.4 to 3.9 in. | NECTAR has only 0.3 in. total clearance |
| Mechanism 5: FLOWER reach | Recomputed: the roller core stops on the ring and tips pass 0.4 in. beyond the ball's near face. Kept as a dry-floor extra | rests on assumed ring shape; test, and drop the step if fingers catch a NECTAR (G418) |
| Mechanism 6: bed size, short shaft, rollers not drawn | Side plates and ramp split and bolted; shafts cut from 400 mm; rollers and gate drawn and checked for clashes | wiring not drawn |
| Driving 2: funnel arch | Funnel now entirely under the roller's fingers, so reversing touches any arch | funnel is steeper (about 56 degrees from straight, was 38): test |
| Driving 4: only one way to aim | Manual fire at a fixed speed; keyed camera mount | none |
| Rules G417, G403/404 | Aim only at own up CELL; stop feeding when it moves; motors off at period ends | software tests |
| Rules G409 | Lid over the ramp; spill lands mostly at 23 to 40 in. from Y = 0 (A), robot rear is at 44 or more | where balls really fall |
| Rules: width, signs, switch | 17.5 x 17.6 x 16.5 in.; 6.5 x 2.5 signs on both sides above the wheels (90+ degrees apart); switch REV-31-1387 on the rear face; hood has a hard stop | part sizes not checked |
| Rules R202/R203: removing balls unpowered | Lift the lid, or roll the rollers by hand and balls run out of the mouth | check on the build |
| Driving 5: long trips and defence | Not changed (same match plan). Preferred launch range 33 to 38 in. keeps the front 3 in. or more off the wall | defence |

## What it does

It picks POLLEN and NECTAR off the TILES through a front roller, queues up to 4 on a ramp, and launches them backwards and upwards into the up CELL from either side of the HIVE. Mecanum wheels carry it between the spill and the launch spot, and a rear camera on the CELL's AprilTags turns it on target. It does nothing with FLOWER tops or GARDEN scoring.

## The sketch

`sketch.svg`: side and top view at 12 px per inch.

## Mechanisms

**Drive.** Four mecanum wheels, about 4 in. dia. x 1.6 wide (A), one UltraPlanetary HD Hex each, frame of kit extrusion. Rear motors drive their wheels directly; front motors sit under the ramp and drive by #25 chain (15 tooth both ends). 17.5 wide x 17.6 long x 16.5 high (A); it never expands.

**Intake.** A 12.8 in. roller of printed TPU fingers, 2.5 in. radius, axle 4.6 in. up and 15.1 from the rear face; tips pass 2.1 above the TILE (A). One motor above it.

**Funnel and ramp.** Walls narrow from 12.8 to 3.9 in. over 3 in. of length (A). A 46 degree floor (C) with three chain-linked finger rollers (1.3 in. radius) carries balls up and over a crest. One motor, under the ramp.

**Gate.** A servo pops a flag up through the floor to hold the top ball 2.2 in. short of the wheel.

**Launcher.** Two kit 90 mm grip wheels on one shaft, printed inertia ring, and a printed hood held by bands. Ball touches at 5 degrees and leaves at 65, 12 in. up (A). Gap set for POLLEN (A); NECTAR pushes the hood out. A motor at each end through 3:1 and 60:30 gears.

**Sensors.** Rear camera; colour and distance sensor 8 in. down the path from the gate (C); beam break at the gate.

**Electronics.** Control Hub and Expansion Hub upright on the side walls above the rear motors; battery under the ramp.

## Path of a ball, and clearing jams

| Step | Jam | How the driver clears it |
|---|---|---|
| TILE to roller | ball wedged under roller | hold "spit": intake reverses |
| Funnel | two balls arch at the channel | spit; the fingers reach the whole funnel; back away |
| Channel and ramp | stall between rollers, wrong colour | ramp and intake reverse together |
| Full | fifth ball at the mouth | automatic reverse; spit as backup |
| Gate to flywheel | ball stuck under wheel or hood | flywheel and ramp reverse, gate down |
| Flight | misses | release fire; aim again, or use manual fire |

## One scoring cycle

1. A TIP spills balls. The driver waits until they have touched the TILES (S match-55).
2. Driver sweeps them up. Software counts, identifies each ball and reverses the intake when full. A queue holds 4 POLLEN, or 3 balls if all NECTAR (C).
3. Driver drives round the HIVE (frame spans x = +/-24.7, S) to the other side. The launcher already faces back.
4. Driver presses aim; software turns to the tags and sets speed.
5. Driver holds fire; the gate feeds one ball at a time and waits for wheel speed.

NECTAR: after a TIP the drive team enters one in the LOADING ZONE (S score-20); the robot takes it like POLLEN.

## AUTO and end of match

**AUTO** (red; blue is turned 180 degrees). Start with 4 POLLEN, intake against the audience wall near x = -13 (A). Drive 4 in. off the wall (LEAVE), launch 4 from d = 37 (C). If time allows, sweep the GARDEN, then the left FLOWER bottom, and launch again. Finish partly in the LOADING ZONE.

**End.** Launch until the timer cue, drive to the LOADING ZONE and PARK. Balls resting in the up CELL count (S score-34).

## Geometry checks (script, no air drag)

Aim point: 16.2 from Y = 0, 58.3 high (C). d is the horizontal distance from ball exit to that point. A shot counts if the whole ball crosses the opening.

| Check | Result |
|---|---|
| Speed window at d = 31 / 36 / 41, both sizes | 218-242 / about 205-227 / 202-222 in./s (C): about +/-5% |
| One setting of 220 in./s | scores for d = 31 to 41, both sizes (C) |
| Exit 2 degrees low at 220 | needs d of 34 or more (C) |
| Wheel speed for 220 (ball at half rim speed, A) | about 2370 rpm (C); 4000 available from 6000 rpm motors (A) |
| Robot front from Y = 0 at d = 31 to 41 | 62 to 72 in.; wall at 72 (C) |
| Under the down CELL | 30.6 - 16.5 = 14 in. spare (C) |
| Start box | 17.5 x 17.6 x 16.5 inside 18 cube (S robot-13 to 15) |
| Queue: 4th POLLEN / 5th POLLEN centre, from rear face | 12.7-13.2 (in channel or funnel end) / 14.5-15.1 (at the roller) (C) |
| Sensor at 8 in. of path | covered by 4 POLLEN or 3 NECTAR, clear with 3 POLLEN (C) |
| Gate ball to wheel axle | 4.2 in., no contact before the gate opens (C) |
| Camera to up-CELL tags | looks up 45 to 52 degrees, 8 to 15 off the tag face (C) |
| Side-to-side aim allowed | +/-16 to +/-12 degrees, POLLEN (C) |

## How it is built

Bought: see `concept.json`. Owned: motors, servo, Expansion Hub, flywheel wheels, frame, shafts, bearings, gears, chain, sprockets, battery. To buy: mecanum wheels and hubs, camera, two sensors, and control-system items not in `parts.csv`. Printed parts longer than the printer bed (about 13 in., A) are split.

Order: (1) launcher on a bench clamp, tested first; (2) ramp and intake as one module; (3) drive base; (4) join, wire, sensors; (5) camera aim; (6) AUTO.

## Unproven, worst first

| Unknown | Cheap test |
|---|---|
| Mixed pile funnels into single file without arching | cardboard funnel, printed roller on a drill, 30 pours of 6 balls; try reverse on each jam |
| Holed balls fly as computed; 60 degrees of hood grips without slip; bands suit both sizes | bench launcher, cardboard opening at true height, 40 of each size at three distances |
| Never more than 4, and order known | feed touching pairs past the sensors 30 times; try a 5th ball |
| Finger rollers carry balls up 46 degrees and over the crest | ramp module on the bench |
| Motors, hubs and chain fit as drawn | measure the parts, then CAD the side plates |
| Fingers reach a FLOWER's bottom POLLEN without catching a NECTAR | printed FLOWER bottom, 20 pulls |
| Camera reads tags on a tilted, moving CELL | tags on a board at 30 degrees, 50 in. up |
| Balls to TIP, and where they spill | count and film on a real HIVE (`gaps.md` 1, 2) |
