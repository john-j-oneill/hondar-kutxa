# yellow-basket-runner: blocky layout

128 parts, 23 poses; 7 motors and 6 servos as in `concept.json`, 2 hubs, battery, switch, 2 signs, 7 sensors. s = inches ahead of the rear face. All checks are on simple solids.

## Does not fit

1. **Lift slides run into the rear drive motors.** A 15.1 in retracted slide under the stated 16.6 in height reaches down to z 1.48; the motor on the s 3 axle reaches z 2.77 and s 3.88. Overlap 1.29 in high, 0.63 in along s, both sides, 0.63 cu in each (the only overlaps left in the script output). Raising the slides 1.32 in would clear it (height 17.9, 0.1 under 18, not the stated 16.6). Moving them 0.63 in or more forward would also clear the motors (not modelled). Motor position is mine (direct drive on the axle).
2. **The latch outer wall has nothing to hold it** (by inspection, not the script). The rung enters from above, leaves through the bottom and runs on past both ends, so any tie from the outer wall to the rear face crosses its path. The model's outer walls touch only the gates, yet the concept puts about 103 N on them.
3. **Reaching in from a CHAMBER face** (not posed): camera at z 10.7 to 13.3 and raised claw rack to 14.2 meet the low chamber pipe (z 11.95 to 13). From a RUNG face they clear. The concept names no face.

## Fits, closest clearances (in)

| Where | Clearance |
|---|---|
| Carried piece retracting over the bucket front wall (tips 4 up, 2 in walls) | 0.008 |
| Tip servo to carriage crossbar, start | 0.03 |
| Rear wheel to side plate | 0.08 |
| Extension stage to carriage crossbar | 0.27 |
| Docked: latch outer wall to corner wall | 0.32 |
| Fork leg to extension rail | 0.41 |
| Lift motor back to slide (0.5 wanted for wiring) | 0.43 |
| Folded hook hinge passing the LOW BASKET (concept says 0.7 or more) | 0.54 |
| Hanging: front wheel to barrier (lowest point 2.83 up, concept 2.8) | 0.83 |

- Sizes: start 17.2 x 16 x 16.6; longest 32.08; tallest 50.8 (tipping).
- The lift needs the claw at least 3.5 in forward before rising; the stated 4.5 is enough.
- The bucket must not start swinging below about 10 in of lift: at 8 in it meets the raised claw rack.
- Extension: 11 in rails and 19 in travel leave only **1.5 in of overlap** per stage at full reach, carrying claw and camera. The front stage can be only 6.75 in long if length is to stay about 32.

## Placed or changed by me

- Not given in the concept: all motor, hub, switch, sensor and servo-body positions; extension motor (between the drive motors, left, s 9.5); frame crossmembers and rail brackets.
- Lift motors are coaxial, back to back, sharing one 45T gear. Two separate gear pairs do not fit between the slides.
- Shifts: slides 0.5 outward (to y 5.0 to 6.0) for the lift motors; arm pivot 0.45 lower than the sketch (z 9.9); retracted claw at s 6.25 (sketch path 6.5); extension stages nested outboard of the rails so the bucket can pass.
- Stages sit on the outside of each rail; the extension cord route is only partly drawn.

## Text and sketch disagree

- The sketch draws the loading bucket above the pivot (z 17 to 19, over the start height). Its piece path and the text put it below; modelled below.
- "Lift lowered, arm straight back" for LEVEL 1 puts the bucket near z 10, 8.5 under the LOW RUNG. It needs about 11 in of lift.
- Hooks "4.9 in behind the lift" ends at the rung's centre, so a lip behind the rung needs about 0.75 more. Folded, the two then cross the middle and must be staggered front to back (done).

## Depends on placeholder or assumed sizes

- Slide section 1 x 1.5 and motor length: items in the lift area, and the 0.43 wiring gap. Finding 1 rests on sourced slide length and motor diameter, plus where I put the slide.
- Bucket, claw, fork and hook shapes are assumed: the 0.008 and 0.03 clearances, the swing limit and the minimum claw advance.
- BASKET shape and position are read from figures and the sketch: the 0.54 figure.
