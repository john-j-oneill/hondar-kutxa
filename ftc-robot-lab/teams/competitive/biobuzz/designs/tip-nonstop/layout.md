# Blocky layout: tip-nonstop

`layout.json`: 150 parts (84 with assumed sizes), 13 poses. Inches. It shows what fits as solids, not that anything works.

**Size:** 17.6 long x 17.5 wide x 15.0 high. Inside the 18 cube. The concept says 16.5 high, but nothing it describes reaches that (highest: flywheel wheels, 15.0).

**Count:** 8 motors, 1 servo, 4 wheels, 2 flywheel wheels, 2 hubs, battery, switch, 2 signs, camera, 2 sensors. Matches `concept.json`.

## Doesn't fit

| Fault | By | Rests on |
|---|---|---|
| Third NECTAR in a full queue runs into the intake roller core | 0.19 cu in (about 0.25 deep) | 1.4 core dia (sketch) |
| NECTAR passing under a ramp roller hits its core; fingers squashed 1.1 | 0.08 cu in (about 0.2) | 0.75 core dia (assumed) |
| Hood pushed out for NECTAR hits the camera | 0.16 cu in; clear at half travel | 0.8 hood travel, camera size (both assumed) |
| Ramp rollers 2 and 3 fingers overlap as sketched | 0.2; roller 3 moved 0.25, now 0.04 apart | sketch positions |

## Fits, closest clearances

- Roller 2 to roller 3 fingers 0.04. Control Hub to ramp motor 0.06 (no 0.5 wiring space).
- NECTAR in the 3.9 channel: 0.15 each side.
- Lid to flywheel gear 0.22, to flywheel motor 0.23. Roller 1 to flywheel wheel 0.31.
- Battery to rear motor 0.46. Camera to switch 0.48; NECTAR flight path to camera 0.5.
- 5.5 long motors (concept text) instead of the shared placeholders (3.95 / 4.35): same faults, no new ones.

## Soft contacts allowed, but large

- TPU fingers must bend about 1.6 over the front funnel wall, 1.1 over the channel wall ends, and 1.2 to 1.8 on the FLOWER pipe and middle ring.
- Funnel walls can't stand much above 3.8 near the roller, so they are low beside the balls.
- FLOWER: the core touches the middle ring with the tips about 0.45 past the POLLEN's near face, as the concept says. Ring outer size and pipes are assumed.

## Parts the concept didn't place (my choice)

Frame rails and 3 cross rails (5 of 8 extrusions), side plates, flywheel cheek plates, lid posts, sign brackets, battery position under the ramp, switch at y = +2.5, sensors, servo (under the crest, moving a flag), hood travel, inertia ring size (3.0), gear sides (60T on motor).

Shifted: camera 0.2 forward and 0.5 down (to stay in 17.6 and clear the hood); roller 3 by 0.25; flywheel motors 0.2 down to mesh the gears. Wiring is not modelled.

## Text and sketch

- Motors are 5.5 long in the text and sketch; `placeholders.md` gives 3.95 to 4.75. Placeholders used.
- Sketch puts the 4th POLLEN about 0.1 to 0.5 beyond the text's 12.7 to 13.2 (mine: 13.3).
- Sketch top view shows no battery.
