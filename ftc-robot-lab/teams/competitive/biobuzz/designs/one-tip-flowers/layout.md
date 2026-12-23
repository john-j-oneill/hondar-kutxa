# Blocky layout: one-tip-flowers

`layout.json`, 165 parts (97 with assumed sizes), 15 poses. `layout.py` still reports 19 overlapping pairs: the faults below plus the lead-ball and pickup-ball contacts they cause. Boxes and cylinders only; a clean result would not prove a mechanism works.

## Size (in, length x width x height)
Start 17.0 x 16.2 x 17.0 (limit 18 cube). Full 22.5 x 16.2 x 27.1 (limit 18 x 24 x 29). Text says 16 wide; the 0.2 is the left intake arm outside a roller that already reaches 0.1 from the side.

## Does not fit
| Fault | By how much | Rests on |
|---|---|---|
| Left side frame is inside the intake mouth: funnel, side fins and a GARDEN ball hit it | 1.65 of mouth width (frame y 6.25, mouth to 7.9); fins and frame share 1.25 of height | side frame z 1.0-2.8 (sketch) |
| Left front bumper has no place: any spot is in the mouth or outside the roller and arm | overlaps fins and GARDEN ball | bumper size assumed |
| Feed gate finger swings into the flywheel before it clears a POLLEN (about 75 deg needed; NECTAR about 88) | about 0.8 deep at 75 deg, more at 90 | pivot read from sketch |
| Gate pivot is 0.54 from conveyor shaft 3, so its cross shaft passes through a flap wheel | about 0.55 | 2.0 flap wheel assumed |
| At a FLOWER bottom the centre fins (r 2.0, axle 2.8) reach 4.8; the middle ring underside is 3.55 | 1.25; side fins about 0.5 | ring outer size assumed; heights sourced |
| Both rails run through the funnel as the carriage rises | full 0.59 rail section at each funnel wall | funnel height 1.3 assumed |
| Left lift slider, lowered, is down in the side frame | about 1.0 of height, 0.4 of width | 0.9 slider assumed |
| NECTAR hits the bare conveyor shafts between the flap wheels (3.34 clear, 3.6 ball) | 0.26 | 5mm shaft, 3.45 height |
| Intake arm stops have nothing to mount on: the arms are 2.4 from the right channel wall | drawn unattached | |

Also 0.01 cu in: the pivot shaft skims the rail bracket tops during the lift.

## Closest clearances
- V arms seat on the top ring (0, intended). Right V arm passes the top of the right rail with about 0.05.
- Flywheel to placing flap 0.21. Front left wheel to left rail and slider 0.22. Lift motor to Expansion Hub 0.24.
- Channel to FLOWER top ring 0.50. Flap over backstop 1.13 (text 1.15). Chassis to FLOWER lower ring 1.7.
- Battery to right intake arm and chain 0.65. Expansion Hub ends 0.24 from the rear face, under the 0.5 wiring space.

## Placed by me (concept gives no place)
Battery, switch (front right deck); hubs long side across; lift motor, spool, pulleys and cords (rear right); intake arm pivot (cross shaft under the floor, s 4.8, z 3.8); flywheel arm pivot (s 3.9, z 12.5, gives the 0.8 travel); cross members, rail brackets (C-type slider beside the rail); servos (left wall); sensors; right bumper; sign height (z 3.7-6.2). Colour sensor size is assumed.

## Shifts and disagreements
- V arms moved 0.22 forward so their inner faces, not centre lines, touch the 2.4 ring.
- Sketch hubs are 3.5 x 3.0; the real ones are 5.63 x 4.06. Sketch wheels are 1.5 wide; sourced 0.59. Sketch omits the battery.
- NECTAR hold positions are mine (lead ball backed off the finger).

## Depends on placeholders
Motor lengths, flap wheel size, channel walls, funnel, slider, and every FLOWER ring diameter and pipe.
