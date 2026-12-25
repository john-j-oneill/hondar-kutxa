# tip-the-hive: what the program must do

None of this has run on a robot. Start values are guesses to tune.

## Devices

Directions are worked out from the CAD (mirrored motors, gears, belts). **Check with wheels off the ground**, then set each direction in code.

| Name | Port | Forward / positive means | Seen from |
|---|---|---|---|
| `left` (4:1 + 5:1) | motor 0 | drives forward | left side: counter-clockwise |
| `right` (4:1 + 5:1) | motor 1 | drives forward; opposite sense to `left` | right side: clockwise |
| `intake` (5:1) | motor 2 | collect and feed: flaps' bottom goes back, ramp belt climbs rearward (the gears reverse the belt roller) | right side: flaps clockwise, upper gear counter-clockwise |
| `flywheel` (no gears) | motor 3 | shoot | right side: clockwise |
| `gate` (servo) | servo 0 | closed: finger across the channel. Open: tip swings about 75 degrees up the ramp | find both on the bench |

Sensors: four motor encoders, hub heading sensor (USB side up). **No ball sensor, no camera.**

**Buttons (suggested):** sticks drive and turn; left bumper (hold) slow; A flywheel on/off; right trigger (hold) collect; B (each press) one reverse pulse; right bumper (hold) shoot; X stop everything; Y backup flywheel (no speed sensor), only after it failed. Turning is half speed and stops at once.

## By itself, in order

**Shoot (while held):** flywheel up to speed, **then** open gate, wait about 0.2 s, run one feed step, close gate, **seat the queue**, wait for speed again, repeat. Release: finish the step, close the gate. Never open the gate with the flywheel slow or off.

**Feed step: every ball moves about 60 mm** (55 to 67 works), whatever its size, because the program cannot tell sizes. A large-ball step (75) closes the gate onto the next small ball; 60 gets the lead ball to the wheel and keeps ball 2 behind the gate. Balls sit 67 to 75 mm apart, so each later one starts 7 to 15 mm further back, and the 4th stops 8 to 18 mm short of the wheel (computed). The gate would then close onto it. **So after every step, with the gate closed, run the belt about 40 mm more (0.4 s at most).** That pushes the waiting balls back against the gate, and every ball starts from the same place. Four balls take four steps; AUTO runs five, one spare. **The belt has to run about twice that: start at 120 mm of belt,** about 3.5 turns of the intake output shaft (computed). A ball rolling between a moving belt and a still plate goes half as far as the belt. It goes further if it slides, and past the end of the plate. So set the step on the bench: mark a ball's place, run one step, measure, and adjust until it moves 60 mm. Do it with small and large balls.

**After a step is cut short,** the next one runs only the counts still missing. After any reverse, seat the queue before opening the gate.

**Buzzes:** one short when the flywheel is ready, one long when a shot is blocked or the flywheel failed, three short when it's time to park.

**Jam:** reverse only in pulses of about 0.2 s; one motor drives flaps and belt, so a long reverse empties the robot.

**Counting:** the driver stops collecting at 4 balls (the 4th stays at the nose).

## Start values and limits

| Item | Start | Basis / limit |
|---|---|---|
| Flywheel speed (velocity control) | 2200 rpm, adjustable | computed range 2200 to 2700; "at speed" within 4%. Cap 3000: shaking not checked above |
| Intake power | 0.5 | full is about 0.7 m/s belt (computed) |
| Intake into closed gate | only while the trigger is held; cut out after 10 s | **never run the belt into a closed gate for long** (assumed limit) |
| Stalled intake (commanded, encoder still) | stop after 1 s | protects finger, belts, motor (assumed; 2 s at most) |
| Drive acceleration | 0 to full in 0.4 s | front lifts at about 1.2 g, rear at 0.9 g (computed) |
| Drive slow mode | 0.35 power | full speed about 1.5 m/s (computed) |
| Servo | only between the two bench positions | finger hits the wall otherwise |
| End of AUTO, end of match, Stop | all motors off, flywheel too; gate closed | rules G403, G404 |

## AUTO (red), start to stop

Start: rear against the audience wall at X -12.75 in, facing +Y, 4 POLLEN pre-loaded, gate closed.

1. Start the flywheel.
2. Drive forward about 19 in (this also LEAVEs).
3. Stop. Shoot with five feed steps.
4. Stop the flywheel.
5. Drive on encoders and heading by way of (x -40, y -26) and (-40, +26) to the red LOADING ZONE; stop partly inside. About 100 in. (119 in. with step 2).
6. Stop all motors.

Points are field inches from the concept, untested: go slowly and check HIVE frame clearance. Blue is red turned 180 degrees: `code/plan.md` has the steps, measured at the middle of the rear axle. Calibrate counts per distance by driving 1 m (ratio about 19:1, wheel 90 mm).

**End of match:** with about 15 s left, the driver parks in the LOADING ZONE.
