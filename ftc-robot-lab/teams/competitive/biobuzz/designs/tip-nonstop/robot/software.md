# tip-nonstop: what the program must do

Untested. Values are starting points (**A** assumed, **C** computed). Front = intake end.

## Ports and directions

Directions are worked out from the CAD: **check with wheels off the ground.** "Right view" = looking at the robot's right side.

| Device | Port | Positive means |
|---|---|---|
| Drive FL, RL | Control motor/enc 0, 2 | forward: wheel counter-clockwise from the left |
| Drive FR, RR | Control motor/enc 1, 3 | forward: clockwise in right view |
| Flywheel L, R | Expansion motor/enc 0, 1 | launch: wheel tops go to the front. Both motor shafts turn counter-clockwise in right view, so **opposite ways seen from each motor's own shaft** (30T/60T gears reverse) |
| Ramp | Expansion 2 | balls go up: clockwise in right view |
| Intake | Expansion 3 | collect: clockwise in right view (underside goes in) |
| Gate servo | Expansion servo 0 | **opens by tipping the flag up the ramp** (rearward), 95 degrees: counter-clockwise in right view. Closed = straight across. Find both on the bench; limit travel to them |
| Gate beam (ball at gate) | Expansion digital 0-1 | |
| Full beam (front) | Expansion digital 2-3 | |
| Colour sensor | Expansion I2C 1 | |
| Camera C270 | Control Hub USB | looks backward, 48 degrees up |
| IMU | Control Hub | logo **right**, USB **up** |

Mecanum: strafe right = FL and RR forward, FR and RL back.

## Driver controls

Left stick drive and strafe, relative to the field (away from the driver is always away); right stick X turn. **Any stick movement cancels aim.** Back on the **second** gamepad switches to robot-relative, for a dead heading sensor.

| Control | Does | Control | Does |
|---|---|---|---|
| LB hold | slow | RB hold | fire |
| RT hold | collect | LT hold | spit: intake and ramp reverse |
| A | aim at own up CELL | Y | wall shot on/off |
| B hold | unjam launcher: gate closed, ramp and flywheel slowly back (from stopped) | X | stop mechanisms |
| D-pad up | flywheel idle on/off | D-pad left/right | flywheel -/+ 25 rpm |
| D-pad down | flywheel encoder L/R | **Back** | **ignore ball sensors** on/off (the driver then counts) |
| Start | **hold 1 s:** zero heading (squared to audience wall, intake toward it) | | |

**Second gamepad:** the same D-pad and Y, and Back for the steering.

**Rumble:** (both gamepads) one of 0.3 s = aimed and locked; three long = won't shoot, look at the screen; 1 to 4 short pulses = balls aboard, on each change; one long = full; two long = wrong colour (check the gamepads can rumble). Show count, rpm and sensors on screen.

## What happens by itself

**Flywheel:** one speed loop on one encoder, same output to both motors (two loops would fight through the gears). Coast, not brake. Calibrate counts per wheel turn by turning the flywheel 10 times by hand.

**Fire, while RB held:**
1. Spin to speed; wait until the encoder is within 3% (**A**).
2. Open gate; ramp at no more than 0.5 power.
3. **Keep the ramp running until the flywheel speed dips** (5%, **A**). Then close the gate, stop the ramp, count one out. No dip in 1 s: close and stop anyway.
4. Wait for speed, repeat. Letting go of RB finishes the shot in progress, then stops. Any other stop runs the ramp back 0.2 s before the gate closes, so the flag never comes down on a ball. Never open the gate with the wheel stopped or slow.

**Collect:** intake and ramp both run, gate closed, and the ramp 1 s longer. The colour sensor sees each ball (POLLEN yellow, NECTAR own colour), records size and order, counts. Capacity 4 POLLEN or 2 NECTAR; **never more than 4**. The 4th POLLEN stops short of the colour sensor, so the full beam counts it.

**Full** (count reached, or full beam blocked over 0.3 s; passing balls cross it): **reverse the intake only, 0.25 s, then stop**. The ramp runs 0.4 s more, or a second NECTAR stays at the entrance. Do not run the intake forward while full. A longer reverse (the launcher's notes say 1 s) can throw out the 4th ball too. A third NECTAR needs about 0.3 s. **Tune with 8 balls.**

**Opponent's NECTAR (G408):** wrong colour at the sensor: at once reverse intake and ramp, 0.6 s (**A**; a NECTAR has further to go than a POLLEN), then stop and rumble. Don't count it, and don't collect again until RT is released. Test red against blue under event-like light.

**Aim (A):** first turn with the IMU to the launch heading (0 = facing the audience wall, for the audience CELL; 180 for the far CELL), then fine-tune on the camera. Use the SDK's tag clusters, whose origin is the centre of the CELL's opening: `RED AUDIENCE` (tags 34-37), `RED SCORING` (far, 30-33), `BLUE AUDIENCE` (38-41), `BLUE SCORING` (far, 42-45). Own colour and up only. The camera is pitched, so work the angle out from x, y and z, not from the SDK's bearing (`code/plan.md`). No camera: stay on the IMU heading. Camera working but its CELL not seen raised: `NO TARGET`, and no feeding until A is pressed again, or a stick cancels the aim and RB is let go. Stop within 3 degrees (**A**) or after 1.5 s. **If the CELL moves (tipping), stop feeding.**

**Wall shot (Y):** push the intake end square against the wall behind the launch spot (about 41 in. from the aim point), fire with RB at about **2280 rpm** (C: 212 in./s scaled from 2370). Untested.

**If something fails:** camera: IMU heading and wall shot. Colour sensor: driver counts and watches colour. Full beam: Back ignores it. Gate beam: firing still runs on the speed dip. One flywheel motor: the other carries on (D-pad down if it held the encoder). IMU: camera aim and driver.

## Limits

| Limit | Start | Basis |
|---|---|---|
| Flywheel speed | 2370 rpm both sizes; then one per size. Allowed 2100 to 2700 | C; never hold 2800 to 3250 (shake) |
| Drive acceleration | **0.5 g**: 0 to full (about 1.6 m/s) in no less than 0.33 s; start 0.4 s, all axes | driving review; `figures.json` tips at 1.04 g back, 1.31 front, 1.39 to 1.49 sideways |
| Total current | read one motor per loop, in turn (reading all eight is slow); keep under 15 A sustained (**A**) by scaling drive first, then intake | 20 A fuse; four drive motors alone could pull 19 to 26 A pushing (estimate) |
| Stall | intake or ramp commanded, encoder still 1 s: stop | A |
| Timeouts | collect into full: per Full; gate beam blocked over 3 s with no balls aboard: flag it; feed 1 s; aim 1.5 s; eject 0.6 s | A |
| Period ends | all motors off, flywheel too; gate closed | G403, G404 |

## AUTO (red; blue is turned 180 degrees). All untested

Blue starts at the far wall, so where red uses its audience CELL, blue uses its far one.

Setup (G304): intake end touching the audience wall near x = -13 in., on your own side, 4 POLLEN loaded and touching the robot, motionless. Heading is the field's: 0 = facing the audience wall, so blue starts at 180.

1. Flywheel to 2370 rpm, gate closed.
2. Drive back 4 in. off the wall (LEAVE; about 37 in. from the aim point).
3. Aim at tags 34-37 (IMU 0 first). Fire 4. Stop if the CELL moves. Do not catch the spill (G409).
4. Only if the camera still sees your audience CELL up, and time allows: collect along the audience-left GARDEN (x -72 to -49 in., against the wall), square to the wall. Expect 2 or 3 of its 4 balls. If the HIVE tipped or there is no camera, skip to step 6.
5. Return and fire **only if your CELL is still the audience one**.
6. Flywheel off. Drive to the red LOADING ZONE (-x wall, y +24.5 to +47.5 in.), with the robot's centre at x -44 in. (it must stay beyond -35.4 to clear the HIVE frame); stop at least partly inside (PARK).
7. All stop before AUTO ends.

Timeout every drive leg; skip 4 if step 6 would be at risk. The FLOWER step is dropped. Also write a short AUTO: steps 1 to 3 and 6.
