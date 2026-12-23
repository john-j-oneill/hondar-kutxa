# Mechanism recheck: one-tip-flowers (after the fix round)

Numbers are computed by my scripts from concept and layout positions, on sourced field sizes. Robot and FLOWER ring sizes are mostly assumed. The flap model ignores friction and bounce.

## Earlier findings

| Finding | Status |
|---|---|
| 1. Fins miss the POLLEN | **Fixed.** r 2.0 at z 2.8 overlaps 0.62 and the chassis clears the ring by 1.7. The fin tops meet the ring front (1.25 over the 3.55 opening; ring size assumed), so TPU fins must fold and the hub stay under. A weak arm spring would let the roller ride up: at z 4.2 it misses. |
| 2. Sprung floor hits FLOWER | **Fixed.** Floor rigid, 0.4 to 0.5 clear (+/-0.5). |
| 3. Grip and stall | **Partly.** 0.35 squeeze on both sizes and about twice the rim force. See new problem 2. |
| 4. Sizes land apart | **Fixed on paper.** POLLEN lands s 19.87, NECTAR 19.45, but only above about 55 in/s exit (NECTAR 40). Slower, the ball never rides the flap and lands by speed (POLLEN s 19.1 at 35). The 35 I assumed before was too low. |
| 5. Lift may hang | **Fixed** (pull-down cord); binding still to test. |
| 6. Hand-over not drawn | **Partly.** Drawn true size. With the axle at 2.8 a POLLEN leaves the fins about 0.25 before shaft 1 takes it, and shaft 3 to flywheel overlaps by only 0.06. Move shaft 1 down 0.3 and shaft 3 up 0.3. |

## New problems and layout clashes, worst first

1. **NECTAR hits the bare conveyor shafts** (3.34 clear, 3.6 ball, floor now rigid). **Small change:** shafts 3.75 off the floor with about 2.5 flap wheels. Hangs on the assumed 2.0 wheel.
2. **The flywheel arm tightens itself.** Pivoting on the drive gear, motor torque swings the wheel into the ball: up to 0.30 Nm (assumed motor data), like 7 N of ball force. POLLEN is held by the stop, but NECTAR can be squeezed past 0.35, up to 1.15, and jam. **Small change:** carry the motor on the arm, or test and stiffen the arrangement. Depends on the pivot position.
3. **Gate finger hits the flywheel** before clearing a ball (about 75 to 88 deg), and its shaft runs through flap wheel 3. **Change:** a gate entering through the side wall. A redesign of one small part, not of the concept.
4. **Left frame in the mouth, funnel and GARDEN ball.** **Small change:** end that rail behind the funnel (about s 3.5; the wheel axle at s 5.3 stays held) and drop the left bumper. Square up by IMU.
5. **Rails pass through the funnel; left slider sits in the frame.** **Small change:** notch each funnel wall where the rail passes; move the left rail 0.4 inboard or notch the frame. Funnel and slider sizes are placeholders. Rail length has only 0.3 spare.
6. **Intake arm stops float** 2.4 from the wall. **Small change:** a bracket. The 0.01 rail-bracket skim is trivial.

Nothing breaks the concept. Start and raised sizes fit.

**Old verdict:** fix
**New verdict:** fix (all small changes, none yet drawn)

**Most likely failure:** NECTAR catches or jams on its way up, at the conveyor shafts or under the self-tightening flywheel.

**Cheapest test that would settle it:** A cardboard 65 deg channel with one flap-wheel shaft and the flywheel on its geared arm; 30 mixed POLLEN and NECTAR feeds at placing speed.
