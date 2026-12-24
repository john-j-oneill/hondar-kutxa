# tip-nonstop robot code

It compiles against FTC SDK 12.0.0 and passes checks on a pretend robot. **It has never run on a real one.** Treat every number as a first guess.

## The files

In `TeamCode/src/main/java/org/firstinspires/ftc/teamcode/`:

| File | What it is |
|---|---|
| `Tuning.java` | every number you might change, with where it came from |
| `Robot.java` | owns the mechanisms, runs them in order each loop, current budget |
| `Drive.java` | mecanum, field-relative steering, heading, odometry |
| `Flywheel.java` | speed loop, encoder and jam protection |
| `BallPath.java` | intake, ramp, gate, beams, colour sensor, ball count |
| `Aim.java` | turns to your raised CELL and watches it |
| `TagCamera.java`, `WebcamTags.java` | the camera |
| `RobotOp.java` | shared by all OpModes: screen, camera |
| `TeleOpBase.java`, `AutoBase.java` | buttons; AUTO steps |
| `TeleOpRed/Blue`, `AutoRed/Blue`, `AutoRedShort/BlueShort` | what you pick on the Driver Station |
| `Bench.java` | workbench OpMode; does not drive |

`TeamCode/src/main/res/xml/tip_nonstop.xml` is the hardware configuration.

## Getting it onto the hub

1. Get FIRST's `FtcRobotController` project, SDK 12.
2. Copy what is **inside** our `TeamCode/src/main` into the project's `TeamCode/src/main`. Merge the folders. Don't delete or replace anything that is there, and leave the build files alone.
3. Build and install from Android Studio.
4. On the Driver Station, open Configure Robot and choose `tip_nonstop`.
5. The camera's serial number in the file is a placeholder. Scan, pick the camera for `Webcam 1`, save (under a new name if it won't save over ours) and activate that one.
6. An older Control Hub (BNO055 heading sensor) needs `LynxEmbeddedIMU` in place of `ControlHubImuBHI260AP`.
7. The beams are configured on digital channels 1 (gate) and 3 (full). Block each by hand and watch `beams`. If nothing changes, the signal is on the other channel of that 4-pin port (0 or 2).

## First run: wheels off the ground

Put the robot on blocks. **Eye protection. Nobody in line with the flywheel or the hood.**

**Run `Bench` first.** It never drives, and it moves one thing at a time, so a wrong direction or port shows up while it is cheap.

**Gate first, with the flag off the servo.** Bench INIT sends the servo to 0.50. Then fit the flag straight across (closed). D-pad right moves 0.01 a press: step until the flag is tipped about 95 degrees up the ramp (rearward), watching it all the way, and stop before it touches anything. If it goes the wrong way, step left instead. Put the number `servo` shows in `GATE_OPEN` (and fix `GATE_CLOSED` if 0.50 wasn't straight). Don't press A until both are right.

**Directions.** RT: intake underside goes in, ramp carries balls up. D-pad up to about 500: wheel tops go toward the front, `rpmL` and `rpmR` both positive and alike. The two motors are geared together, so if the wheel strains or barely turns, press X at once and check directions and ports. With the flywheel stopped, turn it 10 turns by hand: `counts` should change by about 405.

**Flywheel sweep.** D-pad up in steps of 100 from 0 to 2700 (Bench goes no higher). At each, wait, and note where it shakes. Never hold it between 2800 and 3250. Matches run at 2100 to 2700; Bench won't feed below 2100. X stops it.

**Drive directions.** Run `TeleOp Red` and press Back on the **second** gamepad (robot-relative). Stick forward: all four wheels forward. Stick right: front-left and rear-right forward, the other two back. Turn right: left side forward, right side back.

## Check the camera early

`WebcamTags.java` is the one part that has never run anywhere, not even on the pretend robot.

- The screen should say `camera ok`. To see cluster names and numbers, run FIRST's `ConceptAprilTag` sample (in the same project).
- In `TeleOp Red`, wheels off the ground, `heading` near 0: hold a raised red audience CELL (tags 34-37) behind the robot and press A. A `locked` rumble and `aim DONE` mean it saw the right cluster. With only another cluster in view you should get `NO TARGET`. Repeat in Blue with 38-41.
- Turn direction: with the CELL behind and to the **robot's left**, A must turn the robot right: left wheels forward, right wheels back. To the robot's right, the opposite. Then confirm on the floor.
- `NOT UP` on a raised CELL means the camera height or pitch (`CAM_*`) or `CELL_UP_MIN_IN` is wrong.

## What to tune, in order

| # | Measure | Line in `Tuning.java` | Good looks like |
|---|---|---|---|
| 1 | gate, on Bench (above) | `GATE_CLOSED`, `GATE_OPEN` | flag clears the balls, never binds |
| 2 | 10 hand turns, `counts` / 10 | `FLY_COUNTS_PER_REV` | screen rpm matches a tachometer |
| 3 | watch `rpmL` step up and settle | `FLY_FF`, then `FLY_P`, `FLY_I` | on speed in about a second, no hunting |
| 4 | at speed press B, feed one ball, read `low rpm`; also with no ball | `DIP_FRACTION` | well under a real dip, well over the wobble |
| 5 | `mm` and `rgb` with each ball colour, event-like light | `BALL_NEAR_MM`, `BALL_GONE_MM`, `RED_OVER_GREEN`, `COLOUR_GAIN` | every ball counted once, right letter |
| 6 | collect with 8 balls on the floor, many times | `COLLECT_RAMP`, `FULL_EJECT_S`, `FULL_SETTLE_S`, `FULL_BEAM_S` | stops at 4, never 5, keeps the 4th |
| 7 | shots from the launch spot (about 37 in.) and the wall (41 in.) | `POLLEN_RPM`, `NECTAR_RPM`, `WALL_RPM` | 9 of 10 in |
| 8 | short AUTO: `pose` against a tape measure | `COUNTS_PER_IN`, `STRAFE_SLIP` | within 2 in. |
| 9 | A from 20 degrees off | `AIM_P`, `AIM_MIN`, `AIM_TOL_DEG` | locked in under 1 s, no swinging |
| 10 | tip the HIVE by hand while holding RB | `TIP_DROP_IN`, `TIP_FRAMES` | stops on a tip, not on a bump |
| 11 | `amps` while pushing | `AMPS_LIMIT`, `AMPS_RECOVER` | no fuse trouble, drive still usable |

## AUTO

Set the intake touching your own audience-side wall as in `software.md`, 4 POLLEN loaded, robot still. Blue is the same turned 180 degrees.

Run **Auto Red short / Blue short** first (shoot 4, park). Use the long one only once it ends parked, without touching a wall, **9 times out of 10 on worn tiles**, with fresh and tired batteries.

AUTO ends early, everything off, if a wheel is told to move and hardly turns for 0.4 s. Balls left aboard after AUTO are **not** carried into TeleOp's count.

## Controls

Claim gamepads with Start+A (driver) and Start+B (second).

| Driver (gamepad 1) | Does |
|---|---|
| Left stick / right stick X | drive (field-relative) / turn. Any stick cancels aim |
| LB / RB | slow / fire (a shot already started is finished) |
| RT / LT | collect / spit (1.5 s empties the count) |
| A | aim; also clears a refusal |
| B | unjam: ramp back; flywheel back once it has stopped |
| X | stop mechanisms. Held buttons do nothing until let go |
| Y | wall shot |
| D-pad up / down / left-right | idle spin / swap encoder / trim 25 rpm |
| Back | ignore ball sensors (you count) |
| Start, held 1 s | zero heading: intake toward the audience wall |

**Second gamepad:** D-pad and Y as above; Back switches field-relative / robot-relative.

| Rumble (both pads) | Means |
|---|---|
| 1 to 4 short | balls aboard |
| one long / two long | full / wrong colour (let go of RT) |
| one very short (0.3 s) | aimed and locked |
| three long | won't shoot: read `aim` and `warn` |

| Screen | What to do |
|---|---|
| `NO TARGET`, `NOT UP`, `HIVE MOVING` | A again, or move a stick and let go of RB. RB without A shoots unaided |
| `FLY ENCODER? D-pad down` | swap encoders |
| `FLY STUCK` | let go of RB, idle off (D-pad up), then hold B. Also shows if both encoders are out |
| `RAMP STALL` | let go of the button, then clear the jam with B or LT |

TeleOp switches everything off 119 s after PLAY.

## Loop time

`loop` shows milliseconds. A review estimated 25 to 40. If it is much higher or jumps: check for a loose I2C or hub cable, and compare with the camera unplugged. If shots are thrown but not counted, a slow loop may be missing the dip: fix the loop before lowering `DIP_FRACTION`.

## Never run on real hardware

All of it. In particular: the camera code, bulk reads and loop time, motor and heading-sensor directions, the gate servo, flywheel gains and the speed dip, beams and colour sensing, current limiting, rumbles, aim on a moving robot, and every AUTO distance and time.
