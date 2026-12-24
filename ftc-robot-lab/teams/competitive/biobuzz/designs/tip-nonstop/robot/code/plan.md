# tip-nonstop: code plan

SDK 12.0.0. **M** measured (CAD), **S** sourced, **C** computed, **A** assumed. Package `org.firstinspires.ftc.teamcode`. Config `tip_nonstop.xml`. Nothing has run on hardware.

## 1. Changes to software.md

**Checked and right:** ports; directions as physical motions (ramp "clockwise" is right: its rollers ride over the balls); mecanum signs (top rollers form an X, M); 0.4 s to full speed = 0.41 g against 1.04 g tipping (C).

| Sums | Value |
|---|---|
| Drive 4:1+5:1 = 76/21 x 68/13 (S) | 18.93; 28 x 18.93 = 530 counts/wheel rev; /(96 pi mm = 11.87 in) = **44.66 counts/in**; 6000/18.93 = 317 rpm = 1.59 m/s (C) |
| Flywheel 3:1 = 84/29, then 60T:30T | 28 x 2.897 / 2 = **40.55 counts/wheel rev** (10 hand turns = 405); 6000/2.897 x 2 = 4143 rpm free; 2370 rpm = 1601 counts/s (C) |
| Launch distance | start centre y -62.8, back 4 = -58.8; ball exit 5.8 behind centre; aim point y -16.2: 36.8 in (C) |

`Direction` to set (the SDK marks the UltraPlanetary motor `CW`; verify on blocks): FL, RL, flywheelLeft, intake **REVERSE**; FR, RR, flywheelRight, ramp **FORWARD**. The SDK's motor type assumes 20:1, so use counts/s only, never angle units.

| Wrong or missing in software.md | Plan |
|---|---|
| Aims at separate tags | SDK 12 gives one **cluster** per CELL, origin at the opening centre (S). Aim at that: section 3 |
| AUTO: "x below about -30" clears the frame. At -30 the robot's side is at x -21.3, inside the frame (-24.7) | Centre x must be -35.4 or less; the path uses **-44** |
| Flag a beam blocked 3 s while idle: balls aboard block both | Gate beam flagged only at count 0; full beam only when it claims full with under 3 counted |
| Does not say the ramp runs while collecting | It must, gate closed, and 1 s after |
| Full: ramp stays still. A 2nd NECTAR is then left at the entrance | Ramp runs 0.4 s more, then stops |
| Colour sensor counts 4: a 4th POLLEN stops short of it (C, from CAD positions) | Full beam makes the 4th; count becomes 4 |
| Blue: "heading 0 = this pose" would mean a different heading from red | Heading is field heading: 0 = facing audience wall. Blue AUTO starts at 180 |
| Field-relative drive is in the concept only | Field-relative. **gamepad2 Back** switches to robot-relative and back, for a dead heading sensor. It is not tied to "ignore sensors": a driver overriding a stuck beam must not find the steering changed |
| GARDEN "at an angle": the robot (half width 8.7) is wider than the mouth (5.7), and an angle reaches less | Square to the wall; expect 2 or 3 of the 4 (C) |
| Read every motor's current: not in bulk reads, 8 slow commands | One motor per loop, in turn |

## 2. Classes

`Robot` owns `Drive`, `Flywheel`, `BallPath`, `Aim`; `update(time)` does, in order: clear bulk cache on each `LynxModule` (mode MANUAL), read, current budget, mechanisms, outputs. Also in `init_loop`.

| Class | Job |
|---|---|
| `Tuning` | every number |
| `Drive` | mecanum, field-relative, slew limit, IMU heading, odometry |
| `Flywheel` | one speed loop on one encoder, same power to both motors |
| `BallPath` | intake, ramp, gate, beams, colour sensor, ball queue |
| `Aim` | turn to own up CELL; watch it for tipping |
| `TagCamera`, `WebcamTags` | camera interface; SDK implementation |
| `RobotOp` (abstract `OpMode`) | builds `Robot`, `makeCamera()`, telemetry, `stop()` closes camera |
| `TeleOpBase`, `AutoBase` | buttons; AUTO steps |
| six small subclasses, `Bench` | section 3 |

### Flywheel (RUN_WITHOUT_ENCODER, FLOAT)

power = FF x target + P x err + I, clamped 0..1. I grows only when |err| < 300 rpm and the gate is closed, clamped 0.2. Power 0 above 2800 rpm.

| State | Leaves when |
|---|---|
| OFF | wanted (idle on, fire, AUTO) -> SPIN; unjam and rpm < 100 -> BACK |
| SPIN | **ready** = within 3% of target 2 loops running. Not wanted -> OFF. Power > 0.3 and rpm < 300 for 1 s -> LOST |
| LOST | open loop FF x target, never ready, warns. Encoder switched -> SPIN; not wanted -> OFF |
| BACK | power -0.15 while B held |

### BallPath

Priority: spit (LT) > unjam (B) > feed (RB) > collect (RT). Releasing returns to IDLE (collect via COAST). Gate is closed in every state but OPEN.

| State | Outputs (intake, ramp) | Next |
|---|---|---|
| IDLE | 0, 0 | by button |
| COLLECT | 1.0, 0.35 | becomes full -> FULL_EJECT; wrong colour -> WRONG; RT up -> COAST |
| COAST | 0, 0.35 | 1 s -> IDLE |
| FULL_EJECT | -1.0, 0.35 | 0.25 s (0.30 with 2 NECTAR) -> FULL |
| FULL | 0, 0.35 for 0.4 s then 0 | RT up -> IDLE. RT while already full comes straight here |
| WRONG | -1.0, -0.5 | 0.6 s -> IDLE; warn, rumble. Balls not counted for 0.6 s after |
| SPIT | -1.0, -0.5 | held 1.5 s: queue emptied; release -> IDLE |
| UNJAM | 0, -0.3 (and flywheel BACK) | B up -> IDLE |
| FEED_WAIT | 0, 0 | flywheel ready, not blocked by Aim, 0.25 s since gate closed -> OPEN |
| OPEN | ramp 0.5; intake 0.5 only if full beam blocked | rpm falls 5% of target below its value at opening: remove front ball, `shots`+1 -> FEED_WAIT. 1 s: `misses`+1, warn NO DIP -> FEED_WAIT (if the ramp never turned: RAMP STALL instead, and it stays off until RB is released). A fall below 50% of target is a dead encoder, not a shot: close. Block, RB up or flywheel LOST -> close |

- **Gate opens only from FEED_WAIT with the flywheel ready.** Enforced here, not in the OpModes.
- **A ball:** colour distance < 60 mm; a new one only after it has read > 70 mm. Colour on that first loop: BLUE if b >= r and b >= g; RED if r > 1.2 g; else POLLEN. Opponent's colour -> WRONG, not counted.
- **Full:** POLLEN + 2 x NECTAR >= 4 (so 2 NECTAR), or full beam blocked > 0.3 s **in COLLECT or COAST** (count then made up to 4 with POLLEN; warn `FULL BEAM` if under 3 were counted). Latched until a ball is shot or spit empties the queue.
- Beams: `getState()` false = blocked.
- **Ignore sensors:** no counting, no full, no eject, no beam warnings. Shots still remove balls.
- **Stall:** intake or ramp at |power| >= 0.2 with under 100 counts/s for 1 s: that motor 0, warn, until the state changes.

### Aim

`cell` = audience if |heading| <= 90, else far; held from the A press until aim is OFF. Height of a sighting above tiles `h = 7.40 + y sin48 + z cos48` (M camera place and pitch).

| State | Does | Next |
|---|---|---|
| OFF | nothing | A -> TURN |
| TURN | a fresh sighting of either own cluster with h >= 52 sets target = heading_now - atan2(x, B), B = 7.13 + y cos48 - z sin48; until then target = 0 or 180 by `cell`. Feed blocked | within 3 deg for 0.1 s, or 1.5 s -> DONE |
| DONE | wheels still | stick past deadband or X -> OFF (also from TURN) |

- t = -0.015 x (target - heading), magnitude 0.08 to 0.4.
- **Cell watch**, active while A-aim is on or fire is held, camera fresh frames only: a cluster of `cell`'s side seen with h < 52 before any up sighting -> **NOT UP**. After an up sighting (h noted), 2 frames with h below that by 3 in -> **HIVE MOVING**. Either blocks feeding until fire is released and aim is OFF. No sighting: no block.

### Drive (RUN_USING_ENCODER, BRAKE, `setVelocity`)

Stick f = -left_y, s = left_x, turn t = right_x (clockwise +), deadband 0.05. Field-relative: rel = heading - D, D = +90 red, -90 blue (driver faces the field); forward = f cos rel - s sin rel; right = f sin rel + s cos rel. LB x 0.35. Slew: the (forward, right) vector and t each change at most 2.5 per second (C: 0.4 s), also when stopping. FL = F+R+T, FR = F-R-T, RL = F-R+T, RR = F+R-T; divide by the largest if over 1; x 2500 counts/s. Current budget scales the result.

**Odometry** from the four encoders: fwd = mean(FL,FR,RL,RR)/44.66; right = (FL-FR-RL+RR)/4/44.66/1.15; rotate by heading. `Drive.goTo(x, y, speed)` holds heading 0 of the alliance frame; speed in/s = min(speed, 3 x distance); arrived within 1 in and 3 deg. It holds heading with the aim gain and maximum.

**Heading** = IMU yaw (CCW +) + offset. Hub: logo RIGHT, USB UP (M). `public static double carriedHeadingDeg = Double.NaN`: AUTO's `stop()` writes its heading; TeleOp `init` uses it (else 0) and sets NaN.

**Current:** total = sum of the last reading of all 8. Over 15 A: drive scale falls 1.0/s to 0.4, then intake scale to 0.5. Under 13 A: recover, intake first.

### Added after the tests and reviews (these win over everything else in this plan)

**Flywheel**

| Rule | |
|---|---|
| Dead encoder | The one in use reads under `LOST_RPM` while the other reads over 1000: LOST at once, not after 1 s. LOST lasts through new RB presses until D-pad down swaps the encoder |
| Stuck wheel | Both encoders under `LOST_RPM` for `LOST_S` with power on: state `STUCK`, power 0 until RB is up and idle is off. `warn` `FLY STUCK`, not `FLY ENCODER?` |

**Ball path**

| Rule | |
|---|---|
| RB released while OPEN | The shot in progress finishes: the ramp runs until the dip or the 1 s limit, then the gate closes. No new one starts |
| Any other stop while OPEN (X, LT, B, a block from Aim, flywheel no longer SPIN, target changed) | New state `BACK_OFF`: gate stays open, ramp -0.5 for `BACK_OFF_S` = 0.2, intake 0, then the gate closes and the new state starts. The flag would otherwise close onto a ball half way through (the flag's sweep and the ball overlap by up to 35 mm). STOP, `TELEOP_END_S` and `AUTO_END_S` cut everything at once |
| Late dip | For `LATE_DIP_S` = 0.2 after the gate closes, with the flywheel still in SPIN at the same target, a dip still counts as a shot, once |
| Flywheel held round a shot | From the gate opening until `LATE_DIP_S` after it closes, the flywheel keeps its target and power, whatever is pressed: X, B, a trim, wall shot or RB let go take effect after that, 0.4 s at most. So a ball that leaves always shows as a dip, in OPEN, BACK_OFF or just after, and is counted once. A target change alone no longer cuts a shot. STOP and the time limits still cut at once |
| Counting | Balls count only while being brought in (COLLECT, COAST, FULL_EJECT, FULL). **The 4th POLLEN has never passed the colour sensor** (counted by the full beam, or preloaded): remember "one aboard not seen yet", and don't count its first pass, whether it happens in a feed or in a later collect. It is forgotten when the queue is empty |
| Last POLLEN | The full beam made the queue 4: the intake runs `FEED_INTAKE` in every OPEN until the queue is empty, whatever the beam says, because the eject may have moved that ball off the beam |
| Full, RT let go early | The 0.4 s of ramp in FULL always finishes |
| Wrong colour | After WRONG, collecting stays off until RT is released, or the robot takes the same NECTAR in again (G408) |
| Ramp jammed in a feed | `RAMP STALL` only, without `NO DIP` |

**Aim**

| Rule | |
|---|---|
| Which CELL | Only the cluster of `cell` counts. The other own cluster is ignored, even if it is up |
| Nothing seen | Camera ok, but no up sighting of that CELL during TURN: `aim` ends as `NO TARGET` and blocks feeding. Without a camera it ends as `DONE`, as before. RB without A stays the driver's own shot |
| Clearing a block | Pressing A again clears any block and aims anew. RB up with aim off still clears it |

**Driver**

| Rule | |
|---|---|
| Start | heading = 0 only after being held 1 s with A and B up, because Start + A claims a gamepad |
| gamepad2 | D-pad (all four) and Y do the same as on gamepad1; Back switches the steering. Both gamepads rumble |
| New rumbles | aim ends as DONE with a sighting: `locked`, one of 0.3 s. RB pressed or held while feeding is blocked, or the flywheel is LOST or STUCK: `refused`, 3 long, once per press |
| Idle | starts off |
| End of TeleOp | `TELEOP_END_S` = 119: PLAY comes after the field's clock starts (G404) |
| TeleOp INIT | sends the servo nothing (G403); the first `loop` closes the gate. AUTO INIT still closes it |

**AUTO**

| Rule | |
|---|---|
| FIRE1 | `NO TARGET` doesn't stop it: the CELL is up at the start by rule. `NOT UP` and `HIVE MOVING` do |
| HIVE MOVING | remembered to the end of AUTO: no GARDEN, no FIRE2 |
| Queue | never emptied by the program. Balls left after FIRE1 stay counted; with 4 aboard, skip the GARDEN |
| Pushing on something | in any `go` step, wheels asked for more than 8 in/s and moving at under a quarter of it for 0.4 s: AUTO ends there, everything off. `PARK2` limit 3.6 s |

## 3. Shared names

| OpMode name | Class (public, not final) |
|---|---|
| TeleOp Red / TeleOp Blue | `TeleOpRed`, `TeleOpBlue` (`@TeleOp`) |
| Auto Red / Auto Blue | `AutoRed`, `AutoBlue` (`@Autonomous`, `preselectTeleOp` = that TeleOp) |
| Auto Red short / Auto Blue short | `AutoRedShort`, `AutoBlueShort` |
| Bench | `Bench` (`@Utility`) |

**Devices:** `driveFL driveFR driveRL driveRR flywheelLeft flywheelRight ramp intake gate gateBeam fullBeam colour imu "Webcam 1"`. Get `colour` as `NormalizedColorSensor` and cast to `DistanceSensor`. Voltage and hub current are not read.

### Camera

```java
public interface TagCamera {
    final class Sight {
        public final String cluster;      // AprilTagClusterDetection.metadata.name
        public final double x, y, z;      // ftcPose, inches: CELL opening centre from the lens
        public Sight(String cluster, double x, double y, double z) { this.cluster = cluster; this.x = x; this.y = y; this.z = z; }
    }
    java.util.List<Sight> fresh();        // null: no new frame since last call. Empty: new frame, no cluster
    boolean ok();                         // false: no camera
    void close();
}
// in RobotOp:
protected TagCamera makeCamera() { return new WebcamTags(hardwareMap); }
```

`WebcamTags`: `VisionPortal`, "Webcam 1", 640x480 MJPEG, default `AprilTagProcessor` (current-game library, inches), decimation 2, `getFreshDetections()`, clusters only. Any exception building it: `ok()` false, `fresh()` null.

| Cluster name | Tags (manual; SDK agrees) | Own for | Launch heading |
|---|---|---|---|
| `RED AUDIENCE` | 34-37 | red | 0 |
| `RED SCORING` (far) | 30-33 | red | 180 |
| `BLUE AUDIENCE` | 38-41 | blue | 0 |
| `BLUE SCORING` (far) | 42-45 | blue | 180 |

**Camera frame (S):** x right, y along the view, z up. The camera looks back, so +x is the robot's **left**. Lens 7.13 behind the robot centre, 7.40 up, on the centre line, pitched 48 (M). Do **not** use `ftcPose.bearing` or `elevation`: the pitch distorts them.

**To fake it:** target B in behind the robot centre, x in to the robot's left, H in up: a = B - 7.13, u = H - 7.40; y = a cos48 + u sin48; z = -a sin48 + u cos48. It needs a turn of -atan2(x, B) (CCW +). From the launch spot, on target: B 42.6, H 58.4 gives y 61.6, z 7.7 (C). Down CELL: H about 35.5 (C).

### Screen (`addData` key: value)

| Key | Value |
|---|---|
| `balls` | count, space, P/N front first: `3 PPN`; empty `0 ` |
| `full` | `yes` / `no` |
| `path` | BallPath state name |
| `rpm` / `target` | whole numbers |
| `ready` | `yes` / `no` |
| `encoder` | `L` / `R` |
| `aim` | `OFF` `TURN` `DONE` `NO TARGET` `NOT UP` `HIVE MOVING` |
| `cell` | `audience` / `far` |
| `heading` | degrees, 0 decimals |
| `sensors` | `on` / `IGNORED` |
| `drive` | `field` / `robot` |
| `beams` | `gate clear, full blocked` (each word as it is) |
| `camera` | `ok` / `none` |
| `shot` | `normal` / `wall` |
| `idle` | `on` / `off` |
| `amps` | total, 1 decimal |
| `rumble` | last sent: `1 short` to `4 short`, `1 long`, `2 long`, `locked`, `refused` |
| `warn` | any of `FLY ENCODER? D-pad down`, `FLY STUCK`, `INTAKE STALL`, `RAMP STALL`, `NO DIP`, `WRONG COLOUR`, `GATE BEAM`, `FULL BEAM`, `TIME`, joined by `; `. The last five but TIME stay 3 s |
| `loop` | ms |
| AUTO: `step`, `pose` | step name; `x, y` in alliance frame, 0 decimals |
| Bench: `counts`, `rpmL`, `rpmR`, `low rpm`, `servo`, `rgb`, `mm` | |

Rumble on gamepad1: ball count changes -> that many blips; becomes full -> 1 long; wrong colour -> 2 long.

### Tuning (constant, value, unit, basis)

| Group | Constants |
|---|---|
| Flywheel | `POLLEN_RPM` 2370, `NECTAR_RPM` 2370, `WALL_RPM` 2280 (C); `RPM_MIN` 2100, `RPM_MAX` 2700 (C shake); `RPM_CUT` 2800 (C); `TRIM_RPM` 25 (A); `FLY_COUNTS_PER_REV` 40.55 (C); `FLY_FF` 1/4143 per rpm (C); `FLY_P` 0.001 per rpm, `FLY_I` 0.002 per rpm s (A); `FLY_I_ZONE` 300 rpm, `FLY_I_MAX` 0.2 (A); `READY_FRACTION` 0.03, `READY_LOOPS` 2 (A); `LOST_RPM` 300, `LOST_POWER` 0.3, `LOST_S` 1.0 (A); `STOPPED_RPM` 100, `BACK_POWER` 0.15 (A) |
| Feed | `DIP_FRACTION` 0.05, `FEED_LIMIT_S` 1.0, `GATE_SETTLE_S` 0.25, `FEED_RAMP` 0.5 (limit S software.md), `FEED_INTAKE` 0.5 (A) |
| Gate servo | `GATE_CLOSED` 0.50, `GATE_OPEN` 0.89 (A: 95 deg of about 243; find both and the sign on Bench); `GATE_BENCH_RANGE` 0.45 (A) |
| Ball path | `COLLECT_INTAKE` 1.0, `COLLECT_RAMP` 0.35, `COAST_S` 1.0, `FULL_EJECT_S` 0.25, `FULL_EJECT_NECTAR_S` 0.30, `FULL_SETTLE_S` 0.4, `FULL_BEAM_S` 0.3, `WRONG_S` 0.6, `REVERSE_RAMP` 0.5, `UNJAM_RAMP` 0.3, `SPIT_EMPTY_S` 1.5, `BEAM_STUCK_S` 3.0, `WARN_S` 3.0 (A) |
| Colour | `BALL_NEAR_MM` 60, `BALL_GONE_MM` 70, `RED_OVER_GREEN` 1.2, `COLOUR_GAIN` 2 (A) |
| Drive | `COUNTS_PER_IN` 44.66 (C); `STRAFE_SLIP` 1.15 (A); `DRIVE_MAX_CPS` 2500, `SLOW` 0.35, `DEADBAND` 0.05 (A); `SLEW_PER_S` 2.5 (C) |
| Camera, aim | `CAM_BACK_IN` 7.13, `CAM_UP_IN` 7.40, `CAM_PITCH_DEG` 48 (M); `CELL_UP_MIN_IN` 52, `TIP_DROP_IN` 3, `TIP_FRAMES` 2 (A); `AIM_TOL_DEG` 3, `AIM_LIMIT_S` 1.5, `AIM_HOLD_S` 0.1, `AIM_P` 0.015, `AIM_MIN` 0.08, `AIM_MAX` 0.4 (A) |
| Protect | `AMPS_LIMIT` 15, `AMPS_RECOVER` 13, `SCALE_PER_S` 1.0, `DRIVE_SCALE_MIN` 0.4, `INTAKE_SCALE_MIN` 0.5, `STALL_POWER` 0.2, `STALL_CPS` 100, `STALL_S` 1.0, `TELEOP_END_S` 120 (S), `AUTO_END_S` 29.0 (A) |
| AUTO | `AUTO_SPEED` 33, `SWEEP_SPEED` 10 in/s; `GARDEN_LATEST_S` 10, `FIRE2_LATEST_S` 19, `PARK_BY_S` 21; positions and limits of section 5 (A) |

## 4. Controls (gamepad1)

| Control | Does |
|---|---|
| Left stick / right stick X | drive and strafe / turn; either cancels aim |
| LB hold / RB hold | slow / fire |
| RT / LT hold (> 0.5) | collect / spit |
| A | aim at own up CELL |
| B hold | unjam |
| X | stop: intake, ramp, gate, flywheel idle off, aim off; held RB, RT, LT, B ignored until released |
| Y | wall shot on/off (`WALL_RPM`) |
| D-pad up / down | flywheel idle on/off / swap encoder |
| D-pad left / right | trim -/+ 25 rpm (result clamped 2100..2700) |
| Back | ignore ball sensors on/off. Steering stays as it was |
| **gamepad2** Back | field-relative / robot-relative steering |
| Start | heading = 0 (intake toward audience wall) |

Target = front ball's rpm (POLLEN if empty) or `WALL_RPM`, plus trim. Flywheel runs while idle is on or RB held. TeleOp starts with an empty queue. At `TELEOP_END_S`: everything off, gate closed, for good; `warn` TIME.

**Bench** (worth having: one small OpMode. SDK's TestHardware covers single motors and sensors, not these): D-pad up/down flywheel target +/-100 rpm, 0..2700 (spin-up sweep; holds there); A hold: feed, same rules as RB; B clears `low rpm` (lowest rpm since: dip depth); D-pad left/right servo -/+0.01 within closed +/- `GATE_BENCH_RANGE`, shown; RT/LT collect/spit (eject time, colours); X all off. Screen adds left-encoder `counts` (hand calibration), both rpm, `rgb`, `mm`, `amps`.

## 5. AUTO

Coordinates: **red frame**, field inches. Blue runs identical numbers: its frame is turned 180, only the heading offset (180) and cluster names differ. Robot 17.5 x 17.7: 8.74 to each side, 9.21 ahead, 8.50 behind, turn radius 12.7 (M). Init: pose (-13, -62.8), queue PPPP, gate closed, intake touching own wall. Heading held 0. **"Own audience CELL" below is red's name for the CELL the robot starts under.** Blue starts at the far wall, so its CELL is the far one, `BLUE SCORING`.

| Step | Action | Ends | If it fails |
|---|---|---|---|
| `BACK` | flywheel on; go (-13, -58.8): LEAVE | arrived / 1.5 s | carry on |
| `AIM1` | aim | DONE / 2 s | carry on on IMU |
| `FIRE1` | fire | shots+misses = 4, or 2 misses in a row, or NOT UP / HIVE MOVING / 7 s | close gate, carry on |
| `SETTLE` | wait | 1.0 s (balls in flight; spill lands, G409) | |
| | go on only if an up own audience cluster was seen in the last 0.5 s, no HIVE MOVING, time <= 10 s; else `PARK1` (also: no camera) | | |
| `TO_GARDEN` | empty the queue; go (-61, -50) | 3 s | skip to `PARK1` |
| `SWEEP` | collect; go (-61, -61.5) slow | 2 s | carry on |
| `DWELL` | collect | 0.5 s | |
| `BACK_OUT` | collect; go (-61, -50) | 1.5 s | |
| `TO_LAUNCH` | go (-13, -58.8), flywheel on | 3 s | `PARK1` |
| `AIM2` | aim; needs an up own cluster seen and time <= 19 s | DONE / 2 s | `PARK1` |
| `FIRE2` | as `FIRE1` | 5 s | |
| `PARK1` | flywheel off; go (-44, -55) | 3 s | stop here if x is not -35.4 or less: `PARK2` would cut through the frame |
| `PARK2` | go (-44, 36) | 4.5 s | next |
| `PARK3` | go (-56, 36): 2.7 in inside LOADING ZONE | 2 s | |
| `DONE` | all off | | |

At `PARK_BY_S` any earlier step jumps to `PARK1`. At `AUTO_END_S`: all off. **Short:** `BACK AIM1 FIRE1 SETTLE PARK1-3`.

Clearances (C): at x -44 the robot is 10.6 from the HIVE frame and over 13 from the left FLOWER (depth A); PARK1 stays at y < -45, below the frame (-19.5); GARDEN: 2.3 from the side wall, front 1.3 from the audience wall. About 23 s nominal (C, at full planned speed).

## 6. Tests

**Physics for `sim/` (A except directions).** Physical positive (forward, collect, up the ramp, launch) as the motor turns (`Motor.speed` sign): FL, RL, flywheelLeft, intake **negative**; FR, RR, flywheelRight, ramp **positive**. Wheel speeds w in that sense, counts/s /44.66 = in/s: forward = mean; right = (FL-FR-RL+RR)/4/1.15; CCW rad/s = -(FL-FR+RL-RR)/4/14.55; update `yawDegrees`. Flywheel rpm = counts/s x 60/40.55; motors `top` 2800. A thrown ball: 0.15 s after the gate opens with the ramp running, multiply both flywheel motors' `speed` by 0.90, once (a `load` would be hidden by the speed loop). Servo: set `min`/`max` 0.50/0.89. Before each TeleOp test set `Drive.carriedHeadingDeg` = NaN. Fake camera: subclass the OpMode, override `makeCamera()`. Current: set `Motor.amps`.

1. Every OpMode: inits with no camera, no motor moves before PLAY, gate at closed; TeleOp works without camera (`camera none`).
2. Each drive stick, heading 0 and 90, red and blue: all four wheel directions match field-relative mecanum. Turn right = clockwise.
3. LB gives 0.35; full speed takes 0.35 s or more from rest, and stopping likewise, for forward, strafe and turn.
4. Start zeroes heading. AUTO then TeleOp keeps field heading. gamepad2 Back: robot-relative, and back. Ignore sensors (gamepad1 Back) leaves the steering alone.
5. RT: intake and ramp forward, gate closed; release: intake stops, ramp 1 s more.
6. Yellow and own colour counted, in order; screen and blips. Two balls with a gap below 60/above 70 mm count 2; one steady ball counts 1.
7. 3 POLLEN then full beam 0.3 s: `4`, full, intake reverses 0.25 s then stops and stays stopped while RT held, 1 long rumble; a 0.1 s crossing does nothing. 2 NECTAR: full, ramp stops after 0.4 s, reverse 0.30 s.
8. Opponent's colour (both alliances): intake and ramp reverse 0.6 s, stop, not counted, 2 long, warn.
9. RB from stopped: gate stays closed until rpm is within 3%; ramp <= 0.5; dip closes the gate, stops ramp, count -1; waits for speed; four balls four openings.
10. No dip: closes after 1 s, `NO DIP`, count unchanged. Release mid-feed: closed, ramp stopped.
11. Gate never open unless flywheel ready, whatever buttons (RB with B, LT, X, a loaded wheel).
12. Gate beam blocked or clear does not change firing. Count 0 and blocked 3 s: `GATE BEAM`. Full beam alone: full, count 4, `FULL BEAM`; no warning after 3 counted POLLEN, nor for balls aboard at count > 0. Beam blocked while firing changes no count.
13. Targets: 2370, wall 2280, trim by 25, never under 2100 or over 2700; idle on/off; wheel coasts; both motors get the same power, same physical direction.
14. Left encoder unplugged: `FLY ENCODER?` within 1.5 s, not ready, gate shut; D-pad down: speed held on the right. One motor `dead`: the other still reaches target.
15. LT reverses both; 1.5 s empties the queue, a short tap does not. B: gate closed, ramp back, flywheel back only once under 100 rpm. X stops all.
16. Stalled intake or ramp (`load` 1) for 1 s: off, warn; releasing and pressing tries again.
17. Total 20 A: drive slows first, then intake; recovers under 13 A. Under 15 A: untouched.
18. gamepad1 Back: full beam and colour do nothing; fire still works.
19. A with no tags: turns to 0 or 180, whichever is nearer, stops within 3 deg or at 1.5 s; no feed while turning. Any stick cancels.
20. A with own up cluster offset: turns by -atan2(x, B), both signs, both alliances. Opponent's clusters ignored. Down CELL (H 35.5): `NOT UP`, no feed.
21. Height drops 3 in during fire: `HIVE MOVING`, gate closes; stays blocked until RB up and aim off. A 1 in wobble does not.
22. After 120 s TeleOp: all motors 0, gate closed, buttons dead.
23. AUTO red and blue with physics: leaves wall by 4 in, fires 4 at speed, sweeps GARDEN, fires again, ends at (-56, 36) (blue mirrored through the centre), within 3 in. Never touches frame (|x| < 24.7 and |y| < 19.5) with 8.74 half width, or crosses x = 0. All off by 29 s.
24. AUTO: tip in FIRE1 -> no GARDEN, straight to PARK. No camera -> fires once, parks. CELL down at AIM2 -> no FIRE2.
25. AUTO: a blocked wheel or stalled drive still ends all off by 29 s; `PARK1` starts by 22 s. Short AUTO never visits the GARDEN. Flywheel never ready (dead encoders): FIRE ends at its limit.

**Not testable here:** bulk reads (the pretend robot has no `LynxModule`), loop time, real colour and distance, camera, control gains, servo travel. No change to `Sim.java` is needed.
