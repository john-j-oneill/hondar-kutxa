# Concept: tip-nonstop (competitive team)

Numbers are marked **S** sourced, **C** computed or **A** assumed. Field values are S from `field.md` (+/-1 to 2 in.).

## What it does

It picks POLLEN and NECTAR off the TILES through a front roller, holds up to 4 in a single file on a ramp, and launches them backwards and upwards into the up CELL from either side of the HIVE. Mecanum wheels carry it between the spill and the launch spot, and a rear camera on the CELL's AprilTags turns it on target. It does nothing with FLOWER tops or GARDEN scoring.

## The sketch

`sketch.svg`: side and top view at 10 px per inch.

## Mechanisms

**Drive.** Four mecanum wheels, about 4 in. (A), one UltraPlanetary HD Hex motor each, frame of kit 420 mm extrusion. Size 17.6 wide x 17.8 long x 17 high (A); it never expands.

**Intake (A in the sketch).** A roller across a 13.4 in. mouth between the front wheels (C from 1.5 in. wheels and 0.6 in. plates, both A). Printed TPU fingers, 2.5 in. radius, axle 4.6 in. up, so the tips pass 2.1 in. above the TILE (A). Fingers are angled to push balls toward the middle. One motor.

**Funnel and ramp (B).** Fixed walls narrow from 13.4 to 4.4 in. (A): one NECTAR (3.6, S) passes, two POLLEN side by side (5.6) do not. A 45 degree floor with three chain-linked TPU finger rollers above it carries balls up. The fingers bend to take either size. One motor, separate from the intake.

**Gate (F).** A servo flag holds the top ball off the wheel while it spins up.

**Launcher (C).** Two kit 90 mm grip wheels on one shaft, a printed inertia ring, and a printed hood hinged and held by bands. The gap is set for POLLEN (about 2.55 in., A); NECTAR pushes the hood out. Ball leaves at 65 degrees, 13.6 in. up (A). Two motors, one at each end, each through 3:1 then 60:30 gears.

**Camera and sensors.** USB camera below the hood, facing back and up. One beam break at the mouth, one at the gate.

## Path of a ball, and clearing jams

| Step | Jam | How the driver clears it |
|---|---|---|
| TILE to roller | ball wedged under roller | hold "spit": intake reverses |
| Roller to funnel | two balls arch at the narrow end | spit and back away; re-approach at an angle |
| Funnel to ramp | stalls between rollers | ramp and intake reverse together, then forward |
| Ramp to gate | a fifth ball (path is long enough for 5 POLLEN) | software counts 4 and reverses the intake; spit button as backup |
| Gate to flywheel | ball stuck under wheel or hood | flywheel and ramp reverse; the hinged hood can be lifted by hand after the MATCH |
| Flight | misses | release fire; press aim again |

## One scoring cycle

1. A TIP spills balls. The driver waits until they have touched the TILES (catching them is not allowed, S match-55).
2. Driver sweeps them up. Software runs the count and stops at 4.
3. Driver drives round the HIVE to the other side. Travelling forward, the launcher already faces back at the HIVE, so no turnaround is needed. The frame spans x = +/-24.7 (S); plan to pass outside it.
4. Driver presses aim. Software turns to the tags, reads distance and sets wheel speed.
5. Driver holds fire. Software opens the gate and feeds one ball at a time.

NECTAR: after a TIP the drive team enters one in the LOADING ZONE (S score-20); the robot takes it like POLLEN.

## AUTO and end of match

**AUTO** (red; blue is the same turned 180 degrees). Start with 4 POLLEN loaded, intake against the audience wall near x = -13 (A). Drive about 4 in. off the wall (LEAVE), launch 4. If time allows, sweep the GARDEN, then the left FLOWER bottom, and launch again. Finish partly in the LOADING ZONE.

**End.** Launch until the driver's timer cue, then drive to the LOADING ZONE and PARK. Balls resting in the up CELL still count (S score-34).

## Geometry checks (script, no air drag)

Aim point: 5.6 in. up the opening from its lower lip, at 16.2 from the field's Y = 0 line and 58.3 high (C). d is the horizontal distance from the ball's exit to that point. A shot counts if the ball's whole width crosses the opening inside the lip and the roof (C).

| Check | Result |
|---|---|
| Exit speed window at d = 30 / 34 / 40 in., both sizes | 214-238 / 202-225 / 198-218 in./s (C): about +/-5% |
| One fixed setting of 213 in./s | scores for d = 31 to 40 in., both sizes (C) |
| Exit angle 2 degrees low, at 213 in./s | short shots at near distances: needs d of 34 or more (C) |
| Side-to-side aim allowed at d = 28 to 40 in. | +/-17 to +/-12 degrees (C, POLLEN) |
| Wheel speed for 213 in./s (ball at half of rim speed, A) | about 2300 rpm (C); 4000 rpm available on 6000 rpm motors (A) |
| Robot front from Y = 0 at d = 28 to 40 | 59 to 71 in.; the wall is at 72 (C) |
| Height under the down CELL | 30.6 - 17 = 13.6 in. spare (C) |
| Start box and after-start limit | 17.6 x 17.8 x 17 inside 18 x 18 x 18 (S robot-13 to 15) |
| Ramp room for 4 NECTAR | centres span 10.8 in.; ball path is about 16 in. (C) |
| Camera to up-CELL tags at d = 28 to 40 | looks up 45 to 54 degrees, 6 to 15 degrees off the tag face (C) |

## How it is built

Bought: see `concept.json`. Owned: motors, servo, flywheel wheels, frame, shafts, bearings, gears, chain, battery. To buy: mecanum wheels and hubs, camera, two beam breaks, and control-system items not in `parts.csv`. Printed: side plates, ramp, funnel, TPU rollers, hood, inertia rings, mounts.

Order: (1) launcher on a bench clamp, tested before anything else; (2) ramp and intake as one bolt-in module, tested by hand with power; (3) drive base; (4) join, wire, sensors; (5) camera aim; (6) AUTO.

## Unproven, worst first

| Unknown | Cheap test |
|---|---|
| A pile of balls funnels into single file without arching, two sizes | cardboard funnel, one printed roller on a drill, pour in 6 mixed balls 30 times |
| Holed balls fly as computed: drag, spin and two sizes through one hood will change the speeds | bench launcher and a cardboard opening at true height and lean; 40 of each size at three distances |
| Sprung hood gives NECTAR and POLLEN speeds that both fit | same rig, same wheel speed, film the exit |
| TPU fingers reach a POLLEN in the FLOWER's lower ring under the 3.55 middle ring (S) | printed FLOWER bottom; push the roller in by hand, 20 pulls |
| 3 rollers move a ball up 45 degrees without stalling | ramp module on the bench |
| HD Hex motor in the bundle is REV-41-1291, and the gearbox can be set to 3:1 | read the motor label and the kit's cartridges |
| Camera reads tags on a tilted, moving CELL | print tags on a board at 30 degrees, 50 in. up |
| Balls to TIP, and where they spill | count and film on a real HIVE (`gaps.md` 1, 2) |
