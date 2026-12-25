# tip-the-hive: code plan (rookie, BIOBUZZ, SDK 12.0.0)

**M** measured from CAD, **S** sourced, **C** computed, **A** assumed. No camera (so no camera interface or `makeCamera()`), no ball sensor.

Files: package `org.firstinspires.ftc.teamcode`; configuration `TeamCode/src/main/res/xml/tip_the_hive.xml` (names `left`, `right`, `intake`, `flywheel`, `gate`, `imu`; select it on the Robot Controller).

## 1. Changes to `software.md`

| Item | Finding |
|---|---|
| Ratios | UltraPlanetary "4:1" is 3.61 (S: revrobotics.com/rev-41-1602), "5:1" is 68/13 = 5.23 (S). Drive **18.9:1**, intake 5.23:1, flywheel 1:1 (REV-41-1600, no cartridge; not the concept's REV-41-1291) |
| Counts | 28 per motor turn (S: SDK type, 560 at 20:1). Drive 28 x 18.9 = 529 per wheel turn; / (pi x 90 = 282.7 mm) = **47.5 /in** (C). Intake 146.5 per turn. 2200 rpm x 28 / 60 = **1027 counts/s** |
| Speeds | Drive 6000/18.9 = 318 rpm = 1.50 m/s free (C). Belt: 1147 rpm, gears 20 to 40 (M) = 573 rpm on 10 mm sleeve + 2 mm belt: **0.66 to 0.72 m/s**, not 0.8 |
| Feed | 120 mm belt / 34.6 mm per output turn (0.5 x 2 pi x 11) = 3.47 turns = **508 counts** (C) |
| Directions | `software.md` agrees with the CAD's gears and belts |
| **Fixed step runs short** | From the CAD review (C): lead ball at 221.5 small/217.4 large mm up the ramp, wheel touches at 267/251, balls 67.3/74.9 apart, step 60. Each later ball starts 7 to 15 mm further back; the 4th stops 8 to 18 mm short of the wheel. The gate would then close onto that ball. So after each step, with the gate closed, the belt **seats** the queue: it runs `SEAT_COUNTS` to push the balls back against the gate, and every ball starts from the same place. Four balls take 4 steps; **AUTO runs 5**, one spare |
| AUTO points | They are the middle of the rear axle (turning centre, A). Driving totals 119 in, not 109 |
| Heading sensor | The configuration names `ControlHubImuBHI260AP`, the one in Control Hubs sold now. A hub from before late 2022 has a BNO055: change the tag to `LynxEmbeddedIMU`. The code is the same |
| Added | TeleOp switches everything off 120 s after PLAY (`TELEOP_S` = 0 turns that off for practice, and `match` then shows `PRACTICE`); screen says PARK NOW at 105 s; flywheel fails safe if it doesn't turn (unplugged encoder would mean full power) |
| SDK | Use `gamepad1.aWasPressed()` edges, `LynxModule` bulk caching `AUTO`, `@Utility` for the bench OpMode, `setVelocity` for the flywheel |

## 2. Classes

`Tuning` (constants only). `Robot` (builds the four mechanisms and IMU, sets bulk caching, `update(time)`, `stopAll()`, writes screen lines). `Drive`, `Intake`, `Flywheel`, `Shooter` (owns the gate servo). `TipTeleOp`; `AutoBase` (abstract, holds the step list and runner), `AutoRed`, `AutoBlue`; `BenchTest`. No method waits. Each loop: read pads, call mechanisms, `Robot.update(time)`, telemetry.

**Drive**: arcade mix `left = f + t`, `right = f - t` (scaled to keep within 1), `f = -left_stick_y`, `t = right_stick_x`. Slow multiplies by `SLOW_POWER`. Each side's power changes at most `1/ACCEL_S` per second, up and down; `stop()` is immediate. Mode `RUN_USING_ENCODER`, brake.

**Intake** (stall check: commanded and encoder changes under `STALL_COUNTS` for `STALL_S`)

| State | Does | Leaves when |
|---|---|---|
| OFF | stopped | trigger held: COLLECT; B pressed: REVERSE |
| COLLECT | power `INTAKE_POWER` | released: OFF; `COLLECT_LIMIT_S` continuous: CUT; stall: STALLED; B: REVERSE |
| REVERSE | `-INTAKE_POWER` for `REVERSE_S` | time: OFF (COLLECT again if trigger still held) |
| FEED | (Shooter only) `INTAKE_POWER` until moved `FEED_COUNTS` | counts or `FEED_LIMIT_S`: OFF; stall: STALLED |
| SEAT | (Shooter only) `INTAKE_POWER` until moved `SEAT_COUNTS` | counts or `SEAT_LIMIT_S`: OFF. Standing still against the gate is normal here, so it is never a stall |
| CUT | stopped | trigger released: OFF; B: REVERSE |
| STALLED | stopped (stall is checked before `FEED_LIMIT_S`) | trigger and shoot both released: OFF; B: REVERSE |

While Shooter is not IDLE or BLOCKED, trigger and B are ignored and the intake is still except during FEED and SEAT. FEED may start from CUT.

**Flywheel** (target clamped to `RPM_MIN..RPM_MAX`; "in band" = within `READY_BAND` of target)

| State | Leaves when |
|---|---|
| OFF (power 0) | switched on: SPIN_UP |
| SPIN_UP | in band for `READY_HOLD_S`: READY; under `DEAD_RPM` after `DEAD_S`: FAILED; `SPIN_LIMIT_S`: FAILED |
| READY | out of band, or target changed: SPIN_UP (time limits restart) |
| FAILED (power 0) | switched on again (A): SPIN_UP |

`DEAD_S` is timed from entering SPIN_UP. Switching off from any state: OFF.

**Shooter** (gate closed in every state except OPENING and FEEDING)

| State | Does | Leaves when |
|---|---|---|
| IDLE | | shoot held: WAIT |
| WAIT | waits for flywheel | flywheel READY: OPENING; released: IDLE; `WAIT_LIMIT_S`: BLOCKED |
| OPENING | gate open | `GATE_S`: FEEDING; released, or flywheel OFF/FAILED: CLOSING (no feed) |
| FEEDING | starts one Intake FEED | counts or limit: CLOSING; stall: CLOSING, then BLOCKED; flywheel OFF/FAILED: stop intake, CLOSING. Release does **not** cut it. A speed dip (SPIN_UP) is ignored |
| CLOSING | gate closed | `GATE_S`: BLOCKED after a stall; SEATING if a feed step ran, else WAIT if held, else IDLE. `feeds` + 1 if a step ran (resets when the OpMode starts) |
| SEATING | gate closed; Intake SEAT | Intake done: WAIT if held, else IDLE. Flywheel OFF/FAILED: stop intake, IDLE |
| BLOCKED | | released: IDLE |

### Added after the reviews (these win over the tables above)

| Part | Rule |
|---|---|
| **Unfinished step** | A feed step cut short (flywheel off, X, AUTO's limit, or a jam after it had started moving) leaves a ball half way. The shooter remembers the counts still owed, and its next step runs only those. Collecting or reversing forgets them |
| **Unseated queue** | After any reverse, or a seat that was cut short, the balls sit too low. The next time shoot is held, the shooter runs SEATING first, gate closed, then WAIT |
| **Shoot with the flywheel off** | WAIT goes to BLOCKED at once if the flywheel is OFF or FAILED, not after 5 s. `note` says `press A` or `flywheel failed: check cable, Y for backup` |
| **Backup flywheel** | Y, only when FAILED: state `BACKUP`, power target / 6000 with no speed feedback, counted as ready after `BACKUP_S` = 3 s, 0.8 s between shots. A switches it off |
| **TeleOp drive** | Motors `RUN_WITHOUT_ENCODER`, so a loose encoder cable can't send a side to full power. AUTO keeps `RUN_USING_ENCODER`. Turn stick x `TURN_SCALE` = 0.5. The 0.4 s ramp applies to forward only; turning starts and stops at once |
| **Buzzes** (gamepad 1; `buzz` on the screen shows the last) | flywheel READY for the first time after being switched on or its target changed: `1 short`, not after every shot. BLOCKED or FAILED: `1 long`. Park warning: `3 short` |
| **End of TeleOp** | `TELEOP_S` = 119, because PLAY comes after the field's clock starts. `PARK_WARN_S` = 104 |
| **TeleOp INIT** | sends the servo nothing: the robot must stay still between AUTO and TELEOP (G403). The first `loop` closes the gate. AUTO INIT still closes it |
| **AUTO off course** | During a DRIVE step, a heading more than `OFF_COURSE_DEG` = 25 from the step's own ends AUTO: `ABORTED STUCK`. An unplugged encoder makes that side run flat out, and the steering then hides it from the stuck check |
| **AUTO choice** | Four programs on the Driver Station's list, nothing to pick during INIT: `AutoRed` "Hive AUTO Red", `AutoBlue` "Hive AUTO Blue" (shoot, then park), `AutoRedShoot` "Hive AUTO Red shoot only", `AutoBlueShoot` "Hive AUTO Blue shoot only" (end `DONE` after step 2, which already LEAVEs). Screen key `plan`: `SHOOT + PARK` or `SHOOT ONLY` |

## 3. Shared names

OpModes: `TipTeleOp` `@TeleOp(name="Hive TeleOp")`; `AutoRed` `@Autonomous(name="Hive AUTO Red", preselectTeleOp="Hive TeleOp")`; `AutoBlue` same with "Blue"; `BenchTest` `@Utility(name="Hive Bench")`.

**Directions** (`Tuning`, `DcMotorSimple.Direction`), and what a test sees in `Sim` (`motor.asked()` sign, motor's own sense):

| Motor | Setting | Sim sign for drive forward / collect / shoot |
|---|---|---|
| left | REVERSE | negative |
| right | FORWARD | positive |
| intake | REVERSE | negative |
| flywheel | FORWARD | positive |

**`Tuning`** (all `public static final`; BenchTest keeps its own copies, so a value tried on the bench never reaches a match)

| Constant | Start | Unit, basis |
|---|---|---|
| `LEFT_DIR, RIGHT_DIR, INTAKE_DIR, FLYWHEEL_DIR` | above | C from CAD + SDK sample convention; check |
| `COUNTS_PER_INCH` | 47.5 | counts, C |
| `SLOW_POWER` / `ACCEL_S` | 0.35 / 0.4 | power / s, C (tipping) |
| `INTAKE_POWER` | 0.5 | A |
| `FEED_COUNTS` | 508 | counts, C; bench |
| `FEED_LIMIT_S`, `REVERSE_S` | 2.0, 0.2 | s, A. A step takes about 0.4 s; longer than `STALL_S`, so a jam halfway is reported as a stall |
| `SEAT_COUNTS`, `SEAT_LIMIT_S` | 170, 0.4 | counts, C: 40 mm of belt, 20 mm of ball; the furthest-back ball needs 15. s, A |
| `COLLECT_LIMIT_S`, `STALL_S`, `STALL_COUNTS` | 10, 1.0, 20 | s, s, counts, A |
| `RPM_START`, `RPM_MIN`, `RPM_MAX`, `RPM_STEP` | 2200, 2000, 3000, 50 | rpm, C / A (shake not checked above 3000) |
| `FLY_COUNTS_PER_REV` | 28 | S |
| `FLY_P, FLY_I, FLY_D, FLY_F` | 10, 3, 0, 11.7 | velocity PIDF, A; F = 32767/2800 |
| `READY_BAND`, `READY_HOLD_S` | 0.04, 0.1 | fraction, s, C / A |
| `SPIN_LIMIT_S`, `DEAD_S`, `DEAD_RPM` | 4, 0.5, 200 | s, s, rpm, A |
| `GATE_CLOSED`, `GATE_OPEN` | 0.50, 0.72 | servo position, **A**: find on bench (75 degrees on an assumed 270 degree range; sign may be opposite) |
| `GATE_S`, `WAIT_LIMIT_S` | 0.2, 5 | s, A |
| `AUTO_POWER`, `AUTO_MIN_POWER`, `SLOWDOWN_IN` | 0.4, 0.15, 8 | A |
| `HEADING_KP`, `TURN_KP`, `TURN_MIN`, `TURN_MAX` | 0.02, 0.012, 0.12, 0.35 | power per degree / power, A |
| `TURN_TOL_DEG`, `SETTLE_S` | 3, 0.25 | A |
| `AUTO_FEEDS` | 5 | C (section 1) |
| `AUTO_STOP_S`, `TELEOP_S`, `PARK_WARN_S` | 29, 120, 105 | s, S (rules) / A |

IMU: `RevHubOrientationOnRobot(LogoFacingDirection.RIGHT, UsbFacingDirection.UP)` (C from build guide). `resetYaw()` at PLAY. `start()` saves `time`; all match and AUTO times count from it. `Robot.stopAll()` (also called by `stop()`) closes the gate. Yaw is positive counter-clockwise.

**Screen lines** (`telemetry.addData(key, value)`; value starts with the state word; `at=` is `time` when the state began)

| Key | Value |
|---|---|
| `flywheel` | `OFF/SPIN_UP/READY/FAILED rpm=2195 target=2200 at=3.2` |
| `shooter` | `IDLE/WAIT/OPENING/FEEDING/CLOSING/SEATING/BLOCKED feeds=3 at=4.0` |
| `intake` | `OFF/COLLECT/REVERSE/FEED/SEAT/CUT/STALLED at=1.0` |
| `gate` | `OPEN` or `CLOSED` |
| `drive` | `NORMAL`, `SLOW` or `STOP` |
| `match` | TeleOp: `PRACTICE` when `TELEOP_S` is 0, else `87 s left`; `PARK NOW 15 s left`; `ENDED` |
| `auto` | `2/9 SHOOT` (step number of the section 5 table, name `DRIVE/SHOOT/TURN/STOP`), then `DONE` in place of `9/9`, or `ABORTED TIMEOUT` / `ABORTED STUCK` |
| `alliance` | AUTO only: `RED` or `BLUE` |

## 4. Controls (gamepad 1 only)

| TeleOp control | Does |
|---|---|
| left stick up/down | drive |
| right stick left/right | turn |
| left bumper (hold) | slow |
| A | flywheel on/off |
| dpad up / down | target +/- `RPM_STEP` |
| right trigger > 0.5 (hold) | collect |
| B (press) | one reverse pulse |
| right bumper (hold) | shoot |
| Y | backup flywheel, only when it has FAILED |
| X | stop: flywheel off, shooter IDLE, gate closed, intake off; drive zero while held |

The shooter does not switch the flywheel on: press A first. Screen shows why.

**BenchTest: worth having**: belt, gate and speed numbers are guesses. In the Utility menu, so it can't be picked for a match. On blocks, no balls except for FEED. Copy found values into `Tuning`.

| Control | Does |
|---|---|
| dpad left / right | choose item (screen `item`); changing item stops all motors |
| dpad up / down | change the item's value (screen `value`) |
| A | run the item |
| X | stop |

| `item` | A | `value` |
|---|---|---|
| `LEFT`, `RIGHT`, `INTAKE`, `FLYWHEEL` | hold: that motor at 0.2 in program forward (flywheel 0.2 too) | counts |
| `GATE_CLOSED`, `GATE_OPEN` | press: send servo there; dpad moves it live by 0.01 | position |
| `FEED` | press: one feed step, gate stays closed. Put one ball low on the ramp, mark, measure; aim 60 mm (55 to 67), small and large | counts, dpad 20 |
| `SPEED` | press: flywheel on/off (nobody in front or behind) | target rpm, dpad `RPM_STEP`; `flywheel` line shown |
| `COUNTS` | press: zero. Push the robot 40 in by hand (motors float) | `left=1900 right=1900`; divide by 40 |

No motor moves in BenchTest without a press or hold. The servo does not move until an A press.

## 5. AUTO

Start (both): rear against the wall, gate closed, 4 POLLEN, robot square. **Red:** audience wall, X -12.75, facing +Y; rear-axle middle at (-12.75, -70.2). **Blue:** far wall, X +12.75, facing -Y; at (12.75, 70.2). The field is symmetric by a half turn (FLOWERS, LOADING ZONES, GARDENS, HIVE start: `field.md`), so **blue is red turned 180 degrees and the steps are identical** (headings are relative to the start). `AutoBase` holds the list once; `AutoRed`/`AutoBlue` only name the alliance. Flywheel starts at PLAY.

| # | Step | Heading (deg, + left) | Red pivot after (in) | Limit s |
|---|---|---|---|---|
| 1 | DRIVE 19 in | 0 | (-12.75, -51) | 3.5 |
| 2 | SHOOT until `AUTO_FEEDS` steps done; then flywheel off | | | 12 |
| 3 | TURN to 47 | 47 | | 3 |
| 4 | DRIVE 37 in | 47 | (-40, -26) | 5.5 |
| 5 | TURN to 0 | 0 | | 3 |
| 6 | DRIVE 52 in | 0 | (-40, 26) | 7 |
| 7 | TURN to 69 | 69 | | 3 |
| 8 | DRIVE 11 in | 69 | (-50, 30) | 3 |
| 9 | STOP | | | |

Blue positions are the red ones with both signs flipped.

- DRIVE: distance = mean of both encoders' change. Power ramps with `ACCEL_S`, `AUTO_POWER`, falling to `AUTO_MIN_POWER` over the last `SLOWDOWN_IN`; steer by `HEADING_KP` x heading error (left of target: left faster). TURN: opposite powers `TURN_KP` x error, between `TURN_MIN` and `TURN_MAX`, until within `TURN_TOL_DEG`. Stop and wait `SETTLE_S` after each.
- **Drive or turn fails** (time limit, or either drive encoder still for `STALL_S` while powered): ABORTED, everything off, no later steps (dead reckoning is lost; G417).
- **Shoot fails** (flywheel FAILED, Shooter BLOCKED, or limit): flywheel off, gate closed, **carry on** to step 3. A step in progress finishes or is cut at the limit.
- At `AUTO_STOP_S`, or Stop: everything off.

Checked (C: CAD footprint 15.5 in ahead of the axle, 1.8 behind, 7.7 left, 8.0 right; script sweeping every step): HIVE frame (X +/-24.7, Y +/-19.5, taken as a solid box) never closer than **7.1 in**; FLOWERS never within 10 in; wall 4.7 in at the end; red stays at X < 0 (G402), blue mirrors. Ends about 4 in inside the LOADING ZONE. A 5 degree heading error moves 52 in by 4.5 in. Shot: exit about 31 in from the CELL lip (concept allows 21 to 39). Estimated 20 s (A).

## 6. What the tests must show

Test physics (in `sim/`, A): yaw rate (deg/s) = (rightFwd - leftFwd) / 47.5 / 14.4 in track (C) x 57.3, with leftFwd = -left.speed, rightFwd = right.speed. Flywheel dips about 15% when a feed step ends. Stall = `load = 1`.

1. INIT, all OpModes: no motor asked; gate only ever `GATE_CLOSED` (none sent in BenchTest). No camera needed.
2. Every motor direction: the sign table above for forward, turn (right stick right: both sides negative in Sim), collect, shoot; B reverses the intake.
3. Drive: full stick takes about 0.4 s to full; release ramps down; slow caps at 0.35.
4. A toggles; flywheel asks 1027 counts/s; screen SPIN_UP then READY with `at=`. dpad changes by 50, clamped 2000..3000.
5. Flywheel never ready (`load=0.3`): FAILED by 4 s, power 0. `encoderUnplugged` or `dead`: FAILED by 0.6 s.
6. Shoot: gate never leaves closed while flywheel is OFF, FAILED or out of band at opening; opens, 0.2 s, intake runs until `FEED_COUNTS` (power drops within +60 counts; the pretend motor then coasts up to about 150 more), closes, seats the queue, waits for READY again, repeats while held. The gate never closes onto a ball.
The servo is only ever sent `GATE_CLOSED` or `GATE_OPEN` outside BenchTest.
7. Release during a feed: it completes, gate closes, no more. Release in OPENING: no feed.
8. A or X during a feed: intake stops, gate closes. Stuck intake during feed: gate closes within 1.2 s.
9. Flywheel off, bumper held 5 s: BLOCKED, gate closed, intake still.
10. Collect runs only while held; CUT at 10 s; restarts after release.
11. Intake stall or unplugged encoder: stopped after 1 s; B pulse still works.
12. B: one 0.2 s pulse per press, even if held.
13. X: all off and gate closed; drive zero while held.
14. TeleOp 120 s: all off, gate closed, `ENDED`, buttons dead; `PARK NOW` from 105 s. TeleOp INIT moves nothing (G403). After `stop()` the gate is closed.
15. AUTO red and blue: same motor history; flywheel on, 19 in, 5 feeds with READY before each, then route; final headings and distances as the table (+/-2 in, +/-4 deg); `DONE` before 30 s; everything off and gate closed (G403).
16. AUTO, drive motor `load=1` or encoder unplugged: ABORTED within the step's limit, all off. IMU frozen (no yaw physics): turn times out, ABORTED.
17. AUTO, flywheel dead: no gate opening, still drives the route and ends `DONE`.
18. AUTO at 29 s with anything running: all off.
19. BenchTest: motors only on press/hold; each item's screen values; FEED keeps the gate closed; item change and X stop all.
20. Screen lines of section 3 appear with those words.

`Sim` needs no change: it has no `LynxModule`, so bulk caching is a loop over an empty list. `Run` starts only `@TeleOp`/`@Autonomous`, so tests start `BenchTest` themselves. `Sim` cannot show brake, servo travel, slip, ball motion, or that directions are right.
