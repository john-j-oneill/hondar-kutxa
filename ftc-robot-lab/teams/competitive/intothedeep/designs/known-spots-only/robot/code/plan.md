# known-spots-only: code plan

Lengths: lift in mm of carriage travel; arm in degrees, 0 level, + up. "M" measured, "S" sourced, "C" computed, "A" assumed. Nothing here has run on a robot.

`robot/software.md` still holds, except where section 1 changes it.

## 1. Changes to software.md

### 1.1 The LOW RUNG touch (computed from the CAD meshes in `robot/cad/view.json`)

**Pose: arm 0, wrist B (not A), claw closed. Drive in at lift 340 until the stubs stop on the barrier, then stop powering the lift so it settles.** Rung: 1 in dia, centre Z 495.3, top 508 (S, field.md). Barrier: top 50.8 (S), outer face 9 outside the rung centre (A).

| Check | Result (C) |
|---|---|
| Where the robot stops | Only the stub noses reach the barrier (tips Y 213.3, Z 40.5..53.5: 10 overlap). Rung centre is then at CAD Y 223 |
| Clearance while driving in at lift 340 | 49 or more from the LOW RUNG at any distance out; 184 from the HIGH RUNG |
| First contact when lowering | claw base at lift 277. Stopped 8 short or 8 past: 273..281. 40 short: 289. Stubs at -25: 261. Arm off by -4 or +4 deg: 301 or 256 |
| Still reaches the rung | stopped up to 60 short; at 80 short it misses |
| Barrier | nothing that moves comes below Z 476 ahead of the frame |
| Balance at this pose | centre of mass CAD (-5, -62, 210). Tips back at 0.47 g, forward at 0.68 g |
| Force up on the claw that lifts the front wheels | 25 N |
| Lift and arm resting on the rung, lift unpowered | 20.5 N (2.09 kg of effective moving mass, no friction): **rests without lifting the wheels, 4 N spare** |
| Lift powered below contact | lifts the front wheels about 0.6 per mm. The claw stays on the rung, so it cannot tip over, but noses lifted 10 clear the barrier top |

So "lower until it rests" must mean **power 0 with FLOAT**, never a powered push. Friction may hold the lift up: see step TOUCH (section 5).

**Leaving the rung.** With wrist B the claw servo ends up 4 to 19 below the rung's top on the far side (C), so backing straight out catches it. When AUTO ended on the rung, TeleOp raises the lift 40 at PLAY, before anyone drives. (Added: not in software.md.)

### 1.2 Other mistakes and gaps

| # | software.md | Change |
|---|---|---|
| 1 | Re-zero: run arm to its sensor (-46.6), then lift to 0. Its own line says that puts the claw into the TILES | After the arm sensor, move the arm to -20, then run the lift down, then go to FLOOR |
| 2 | Re-zero has no button | D-pad left |
| 3 | "Slow within 50 of each end" and "no power cap". Slowing by cutting power (say 35%, 73 N) stalls under the hanging robot (about 90 N) just before lift 0 | No end slow-down during HANG. Full power to the lift sensor |
| 4 | CLAW toggle at FLOOR: after a miss the claw is at lift 85, where open jaws hit the decks | Opening there: lower to 8 first, then open. One press |
| 5 | 1+2 takes 20.2 s | Turning is not counted. The 10.5 s check before each trip stays |
| 6 | No pose for when AUTO cannot finish a step | Section 5 |

### 1.3 Scales and directions

| Scale | Sum | Value |
|---|---|---|
| Lift | 28 x 3.61 x 5.23 = 528.6 counts a shaft turn; 45:45; pulley 120 mm a turn (S) | 4.405 counts/mm |
| Drive | 528.6 / (pi x 75) | 2.244 counts/mm |
| Arm | 288 x 40 / 10 = 1152 a turn (S) | 3.2 counts/deg |

These agree with the CAD (ratios in `lift/cad/cad.md`, ruling 1; 10T:40T in `../cad/cad.md`). The SDK's UltraPlanetary type says 560 counts (20:1): never use it for distances. Lift motors: both mesh only with the shaft's gear, so same direction (CAD). Drive: motors face outward, so left REVERSE, right FORWARD (A). Arm and lift FORWARD (A). Check all on the bench.

### 1.4 SDK 12.0.0

- `OpMode.blackboard` carries AUTO's encoder offsets to TeleOp.
- `@Autonomous(preselectTeleOp = "TeleOp")` queues TeleOp. Drivers still choose the AUTO.
- `Gamepad` has `aWasPressed()` and friends. **Don't use them**: detect edges in our code. I could not confirm they work on the pretend robot.
- Not read: the release notes and samples (no access to FIRST's repository). Class signatures and motor annotations came from `scripts/code.py --show` and `javap`. Unsure: whether encoder counts survive an OpMode change (assumed yes, unless reset); the Expansion Hub's address (2, assumed: check the configuration on the hub); how `RevRoboticsCoreHexMotor`'s CCW orientation affects the arm's sign.

## 2. Classes

Package `org.firstinspires.ftc.teamcode`. Each mechanism has `update(time)`.

| Class | Job |
|---|---|
| `Tuning` | every number |
| `Robot` | finds devices, MANUAL bulk caching (`clearBulkCache` first thing each loop on every `LynxModule`), updates mechanisms, writes the screen |
| `Drive` | mecanum, heading hold, 0.2 g limit, odometry, moves to a point |
| `Lift` | own position loop, ends, stall cut |
| `Arm` | own position loop, power cap, floor interlock |
| `Hand` | claw and wrist, jaw guard |
| `Latch` | pin |
| `Superstructure` | poses and button sequences; holds the interlocks that need two mechanisms |
| `TeleOpMode` | reads gamepad1, calls the above |
| `AutoBase` (abstract), `Auto10`, `Auto11`, `Auto12` | step list; each subclass only says how many SPIKE MARK SAMPLES |

| Class: state | Does | Leaves when |
|---|---|---|
| Lift: IDLE | power 0 | a target is set |
| Lift: MOVING | P loop + gravity term | within tolerance -> HOLD; stall -> STALLED; `LIFT_MOVE_S` -> STALLED |
| Lift: HOLD | P + gravity term | new target |
| Lift: STALLED | power 0, BRAKE; screen `warn` | new target (a button) |
| Lift: HANGING | full power down, no end slow-down | lift sensor pressed, or 5 mm below 0 -> HOLD_HANG; stall or `HANG_S` -> STALLED |
| Lift: FLOATING | power 0, FLOAT (AUTO touch) | new target (restores BRAKE) |
| Lift: HOMING | -`HOME_POWER` | sensor -> zero, HOLD; `HOME_S` -> STALLED |
| Arm: MOVING / HOLD / STALLED / HOMING | as Lift, sensor at -46.6 | as Lift |
| Latch: OUT / IN | servo | IN only from HANG with the lift sensor pressed; OUT on the second CANCEL |
| Drive: MANUAL | sticks, heading hold | a back-off or a point move starts; HANG |
| Drive: MOVING | odometry to a point and heading | arrived -> MANUAL; time limit -> MANUAL and `warn`; CANCEL |
| Drive: FLOAT | FLOAT, power 0, sticks ignored | CANCEL |
| Superstructure pose | START, FLOOR, WALL, CHAMBER, BASKET, HANG_UP, HANGING, HUNG, HOMING | the buttons in section 4 |
| Superstructure step | NONE, CLOSING, OPENING, SNAPPED, BACKING | each waits `CLAW_S` or for a mechanism, never more than its limit |

**Interlocks** (no button gets past them):

1. Lift target clamped to 0..690. No upward power at or above 690.
2. Arm goes below -41 only with the lift at 60 or more. Lowering the lift under 60 with the arm below -41: arm up to -41 first, lift waits.
3. **Jaws closed while the lift is in 45..95 or will cross it** (decks are hit 50..90, C). Close, wait `CLAW_S`, then move. Reopen after, if wanted open.
4. Pose changes: lift starts at once, arm `ARM_DELAY_S` later.
5. Arm power at most 0.6; 1.0 only in pose CHAMBER. In CHAMBER, arm more than `ARM_CHAMBER_ERR_DEG` from target for `ARM_STALL_S`: stop drive, lift to 595, screen `ARM STALL`.
6. Lift above 150 (position or target): no wheel's commanded speed changes faster than 4400 counts/s^2. Scale all four changes by the same factor. Applies to sticks, release, back-offs, AUTO and CANCEL.
7. Stall: |power| 0.25 or more and speed under `STALL_SPEED` for `STALL_S` -> power 0. Not while holding the hung robot.
8. Latch IN only with the lift sensor pressed **and** the lift reading 15 mm or less, so a sensor stuck pressed can't latch it early.

**Kinematics** (x right, y forward, w CCW; counts/s): fl = y+x-w, fr = y-x+w, rl = y-x-w, rr = y+x+w. `setVelocity` in RUN_USING_ENCODER. Mecanum wheels slip sideways: the robot travels `STRAFE_SCALE` (0.9) of what the wheels roll. So odometry **multiplies** the wheels' sideways travel by it, and a sideways speed command is **divided** by it. Odometry is turned by IMU yaw.

**Zeros.** Position = counts / scale + offset. AUTO init: STOP_AND_RESET_ENCODER, offsets 30.5 and -41, stored in `blackboard` key `"zeros"` as `double[]{liftMm, armDeg}`. TeleOp init: if the key exists, don't reset and use it; else as AUTO. Homing and HANG update it. Touch end: key `"onRung"` = Boolean TRUE; TeleOp removes it at PLAY.

**Init and PLAY.** `init()` sets no motor power and **no servo position**. `start()` sends claw closed, wrist A, latch out, and takes the IMU yaw as zero (IMU: logo UP, USB RIGHT).

## 3. Shared names

| OpMode name | Class | Annotation |
|---|---|---|
| `TeleOp` | `TeleOpMode` | `@TeleOp(name = "TeleOp")` (import clashes: write one annotation in full) |
| `AUTO 1+0` | `Auto10` | `@Autonomous(name = ..., preselectTeleOp = "TeleOp")` |
| `AUTO 1+1` | `Auto11` | same |
| `AUTO 1+2` | `Auto12` | same |

No camera, so no camera interface and no `makeCamera()`.

Devices: as `TeamCode/src/main/res/xml/known_spots.xml`: `frontLeft frontRight rearLeft rearRight liftA liftB arm claw wrist latch armTouch liftTouch imu`. Read `liftA`'s encoder only; give both lift motors the same power. Touch sensors: `getState()` false = pressed.

**Screen** (`telemetry.addData(key, value)`, every loop):

| Key | Value |
|---|---|
| `pose` | START, FLOOR, WALL, CHAMBER, BASKET, HANG_UP, HANGING, HUNG, HOMING |
| `lift` | mm, whole number, e.g. `595` |
| `arm` | degrees, whole number, e.g. `-47` |
| `claw` | `OPEN` or `CLOSED` |
| `latch` | `OUT` or `IN` |
| `drive` | `MANUAL`, `MOVING`, `FLOAT` |
| `warn` | empty, or the last of: `LIFT STALL`, `ARM STALL`, `LIFT TIMEOUT`, `ARM TIMEOUT`, `DRIVE TIMEOUT`, `HOME FAILED`; cleared by the next pose button |
| `step` | AUTO only: the step name in section 5, plus `DONE` or `STUCK` |

**Tuning** (writer adds any others it needs, with the same notes):

| Constant | Value | Unit | Basis |
|---|---|---|---|
| `LIFT_COUNTS_PER_MM`, `ARM_COUNTS_PER_DEG`, `DRIVE_COUNTS_PER_MM` | 4.405, 3.2, 2.244 | | C, 1.3 |
| `LIFT_MIN`, `LIFT_MAX`, `LIFT_SLOW` | 0, 690, 50 | mm | software.md; slow A |
| `LIFT_SLOW_POWER` | 0.35 | | A |
| `LIFT_KG` | 0.12 | power | C: 20 N / 166 N |
| `LIFT_KP`, `ARM_KP` | 0.005, 0.02 | power/count | A, tune |
| `LIFT_TOL`, `ARM_TOL` | 5, 2 | mm, deg | A |
| `STALL_S`, `STALL_SPEED` | 0.2, 100 | s, counts/s | A (cut within 0.25 s) |
| `LIFT_MOVE_S`, `ARM_MOVE_S`, `HANG_S` | 3, 2.5, 6 | s | A |
| `CLAW_S`, `LATCH_S`, `ARM_DELAY_S` | 0.3, 0.5, 0.2 | s | A, A, software.md |
| `ARM_POWER`, `ARM_STALL_S`, `ARM_CHAMBER_ERR_DEG` | 0.6, 0.3, 5 | | software.md; A |
| `ARM_START`, `ARM_SENSOR`, `ARM_SAFE_LOW`, `ARM_HOME_PARK` | -41, -46.6, -41, -20 | deg | C |
| `LIFT_START`, `ARM_LOW_MIN_LIFT` | 30.5, 60 | mm | C; A |
| `HOME_POWER`, `HOME_S`, `HOME_LIFT` | 0.25, 4, 150 | power, s, mm | A |
| `JAW_LOW`, `JAW_HIGH` | 45, 95 | mm | C + margin |
| `CLAW_CLOSED`, `CLAW_OPEN` | 0.50, 0.64 | servo | A: bench |
| `WRIST_A`, `WRIST_B` | 0.33, 0.67 | servo | A (93 deg of 270): bench |
| `LATCH_OUT`, `LATCH_IN` | 0.33, 0.67 | servo | A: bench |
| `ACCEL` | 4400 | counts/s^2 | software.md (0.2 g) |
| `DRIVE_MAX`, `AUTO_SPEED`, `CREEP_SPEED` | 2600, 1600, 340 | counts/s | A; 28 in/s; 6 in/s |
| `TURN_MAX`, `TURN_RADIUS` | 120, 312.5 | deg/s, mm | A; C (half track 192.5 + half wheelbase 120) |
| `HEADING_KP` | 30 | counts/s per deg | A |
| `STRAFE_SCALE` | 0.9 | | A: measure |
| `ARRIVE_MM`, `ARRIVE_DEG` | 15, 3 | | A |
| `FIELD_HALF` | 70.5 | in | A (field.md: slightly under 72) |
| `STUB_OUT` | 0 | mm | 0..-25, set per field |
| `AUTO_END`, `TRIP_MIN` | 29.5, 10.5 | s | A; software.md |
| `TOUCH_LIFT`, `TOUCH_STUCK_ABOVE`, `TOUCH_PUSH_TO` | 340, 310, 265 | mm | C |
| `TOUCH_SETTLE_S`, `TOUCH_PUSH` | 1.0, 0.15 | s, power | A |

**Poses** (lift, arm, wrist): FLOOR 8, -41, A. WALL 170, -46.6, B. WALL lifted 271. CHAMBER 595, -46.6, B; snap 506. BASKET 688, +55, A. HANG_UP 381, +90, A. TOUCH 340, 0, B. FLOOR lifted 85. Back-offs: WALL 152, CHAMBER 152, BASKET 203 (mm).

## 4. Controls (all on gamepad1)

| Button | Does |
|---|---|
| Left stick | drive: forward and sideways (robot's own directions) |
| Right stick x | turn. Released: hold heading |
| A | FLOOR; opens the claw if it holds nothing. Ignored while Start is held |
| B | WALL. Ignored while Start is held |
| X | CHAMBER |
| Y | BASKET |
| Right bumper | claw toggle. Closing at FLOOR: then lift 85. Closing at WALL: then lift 271, back 152. Opening at FLOOR: lift 8, then open |
| Right trigger (over 0.5, on the press) | SCORE. CHAMBER 1st: lift 506, wait. 2nd: open, lift 595, back 152. BASKET: open, back 203, FLOOR. FLOOR: open. Other poses: nothing |
| D-pad up / down | lift target +25 / -25, inside the interlocks |
| D-pad left | RE-ZERO (section 1.2): lift to 150, arm to sensor, arm -20, lift to sensor, FLOOR. Not while HANGING or HUNG |
| Left bumper | HANG UP |
| Start | HANG, only in pose HANG_UP with lift and arm there, and A and B not held. Drive floats. Lift to 0, latch IN, wait `LATCH_S`, lift power 0: HUNG |
| Back | CANCEL: cancels sequences and drive moves, ramps the drive to 0 (limit 6), lift and arm hold where they are (HANGING: lift holds, exempt from stall cut). Pressed again with nothing running: latch OUT |

A claw "holds something" after it was closed by the right bumper, or at PLAY without AUTO history (preload). Opening clears it. Sticks are ignored during an automatic back-off. A new pose button cancels the sequence before it. HANGING and HUNG ignore every button but Back.

## 5. AUTO

Same steps for red and blue: every position is from the start pose, and the field turns 180 (red needs no code). Positions below are **blue**, field inches (field.md axes), heading 0 = +X, CCW positive. The position is the **wheel centre** (CAD Y -40). Stub tips are 254 mm (10.0 in) ahead of it, plus `STUB_OUT`; FLOOR claw centre 181 mm (C).

| Point | x, y, heading | Basis |
|---|---|---|
| S start | -62.1, 38.0, 90 | left side on the wall, stubs at Y 48, outside the NET ZONE (G303) |
| S2 clear | -56, 42, 90 | room to turn |
| P before basket | -52.8, 52.8, 135 | 8 in back from C |
| C corner | -58.4, 58.4, 135 | both stubs on the walls: `FIELD_HALF` - (254 + 180)/1.414 mm |
| K standoff | -40.4, m, 0 | m = 48, then 58 |
| M pickup | -32.4, m, 0 | claw 12 mm past the SAMPLE's centre |
| W1 | -45, 32, 135 to 270 on the way to W2 | stays 16 in from the marks |
| W2 | -8, 32, 270 | own half, clear of the outriggers' likely places (A) |
| T touch | -8, 24.75, 270; command 22.75 | stubs stop on the barrier; the extra 2 in squares it |

PLAY: odometry = S, claw closed on the preload.

| Step (`step`) | Does | Done | Limit, s | If it fails |
|---|---|---|---|---|
| LEAVE | S2 | arrived | 1.5 | STUCK |
| RAISE | to P; BASKET pose at once | arrived and lift >= 680 and arm >= 52 | 3.5 | drive not arrived: STUCK. Lift or arm not up: skip to LOWER_END |
| IN | creep to C, pushing 1.5 in past | arrived, or limit (normal) ; then odometry = C | 2.0 | continue |
| DROP | open, wait `CLAW_S` | time | 0.5 | - |
| OUT | back to P, lift still up | arrived | 2.0 | STUCK |
| (check) | before each trip: `AUTO_END` - time < `TRIP_MIN`, or no marks left -> LOWER_END | | | |
| FETCH | to K; FLOOR pose (arm after `ARM_DELAY_S`), claw open below 45 | arrived and lift <= 15, arm within tol | 3.5 | STUCK |
| GRAB | creep to M | arrived | 2.5 | continue |
| CLOSE | close, wait, lift 85 | lift there | 1.5 | STUCK |
| BACK | to K | arrived | 2.0 | STUCK |
| RAISE, IN, DROP, OUT | as above | | | |
| LOWER_END | arm 0, wrist B, lift 340, claw closed; drive to W1 | arrived and lift within tol of 340 | 4.0 | STUCK |
| CROSS | to W2 | arrived | 4.0 | STUCK |
| APPROACH | creep to T | arrived, or limit (normal) | 2.5 | continue |
| TOUCH | drive 0; lift FLOATING for `TOUCH_SETTLE_S`. If lift still above 310: power -0.15 until lift <= 265, or stall, or 1 s; then FLOATING | time | 2.5 | - |
| DONE | `onRung` = TRUE, all drive 0 | | | |

- **STUCK:** drive ramps to 0, lift and arm hold, nothing more moves. Blind driving after a blocked leg could score fouls.
- **At `AUTO_END`**, from any step: drive 0, lift and arm power 0, lift FLOAT. If in APPROACH or TOUCH, set `onRung`.
- A lift or arm timeout anywhere outside RAISE: stop that motor and continue.

## 6. What the tests must show

Physics in `sim/`: the two sensors follow the motor positions (position = (reverse ? -1 : 1) x ticks / scale + start offset); a stop for the rung (lift cannot go below 277) used where said; a lift or arm load of 1 for stalls. Clear `OpMode.blackboard` at the start of each test.

1. No motor power and no servo command before PLAY, in all four OpModes. At PLAY: claw closed, wrist A, latch out.
2. Ports and names match section 3; no camera asked for.
3. Sticks: forward, right and turn give the signs in section 2; released heading is held when `yawDegrees` changes.
4. FLOOR, WALL, CHAMBER, BASKET, HANG UP each reach lift +-5, arm +-2, wrist as section 3.
5. A opens an empty claw, never one that holds a piece.
6. Right bumper toggles; at FLOOR lifts to 85; at WALL lifts to 271 and backs 152; opening at 85 lowers to 8 before the servo opens.
7. SCORE: the two CHAMBER presses, BASKET, FLOOR, as section 4. Nothing moves between the two presses.
8. After a back-off, and at every pose change, the lift starts before the arm (0.2 s).
9. D-pad +-25, never outside 0..690, and never under 60 with the arm below -41.
10. Lift never passes 693 and never has upward power at 690; within 50 of either end power <= 0.35 (except HANG).
11. Lift stall: power 0 within 0.25 s, `warn` says `LIFT STALL`. Also `LIFT TIMEOUT` on a too-slow lift (`top` small).
12. Arm power <= 0.6 except CHAMBER. Arm stall: at CHAMBER drive stops and lift goes to 595, `ARM STALL`; elsewhere power 0.
13. Arm never below -42 with the lift under 55, in every transition, including from START.
14. Claw servo is at CLOSED whenever the lift is 50..90, in every transition.
15. Lift over 150: no wheel's commanded speed changes faster than 4400 counts/s^2 (5% margin) on start, stick release, reversal, strafing, back-offs, CANCEL and all of AUTO.
16. HANG UP then Start: drive floats and ignores sticks, lift reaches 0 at full power (also with `load` 0.6), then latch IN, then lift power 0. Latch never IN while the lift sensor is open. A lift stall in HANG cuts power.
17. Start does nothing outside HANG_UP, or with A or B held.
18. Back stops drive (ramped) and sequences; mechanisms hold; second press releases the latch. During HANGING the lift holds.
19. RE-ZERO with sensors offset by a few degrees and mm: ends at FLOOR with correct numbers; the lift never goes under 60 while the arm is below -41; a dead sensor gives `HOME FAILED` within the limit.
20. TeleOp after AUTO on the same `Sim`: encoders not reset, `lift` and `arm` read right; with `onRung`, lift rises 40 at PLAY before any drive. TeleOp first: assumes 30.5 and -41.
21. AUTO 1+0, 1+1, 1+2: steps in order with 0, 1 and 2 pickups; claw opens only in DROP and FETCH; preload not dropped before C; finishes under 30 s with the pretend motors.
22. AUTO ends TOUCH with arm 0, wrist B, lift resting on the rung stop, lift power 0, FLOAT. With no rung stop and no gravity (lift stays at 340): the push runs and ends at 265 with power 0.
23. AUTO with too little time (slow motors) skips the second mark and still reaches TOUCH.
24. A drive leg that cannot arrive (wheel `dead`) ends in STUCK: drive 0, nothing else moves.
25. All motor power 0 and no new movement after `AUTO_END`, including stopping mid-step.
26. AUTO's commanded path: the integrated wheel speeds end within 3 in of each point in section 5, and red and blue need no difference.

Not testable here (real robot): every time, distance, servo position, gain, direction; that the lift back-drives under its own weight; CLIP and CHAMBER forces. G410 (under-the-chassis SAMPLE) is a drivers' rule with no code.

## 7. Decisions after the reviews

These beat sections 1 to 6. The letters say which review: C code, D driving, R rules. The reviews are in Git at commit `92b02eb`.

| # | From | Decision |
|---|---|---|
| 1 | C1 | At CHAMBER the general arm stall doesn't apply. The arm holds hard enough that 30 N at the pipe (0.65 of stall) gives less than 5 deg, up to full power. `ARM STALL` there only when it is more than 5 deg off and not moving for 0.3 s; then lift 595 and the arm keeps holding |
| 2 | C7, D5 | Arm power gets a gravity term, `ARM_KG` x cos(arm angle), 0.09 (computed: 1.2 of 12.8 Nm, empty claw level). The floor interlock lets go at -44, not -42 |
| 3 | C2 | Lift sensor pressed at INIT, with no zeros from AUTO: zero there. In HANG, accept the sensor when the reading is 60 mm or less; the latch still needs 15 or less after zeroing. A sensor stuck pressed high up must still not latch |
| 4 | C3, D1 | While HANGING with the lift stopped (Back, stall or timeout) and the latch out: Start resumes; left bumper goes back to HANG UP, slowly. Drive stays floating until HANG UP is reached |
| 5 | C4 | At `AUTO_END` FLOAT only from APPROACH or TOUCH. Otherwise lift power 0 with BRAKE |
| 6 | C5, D, R2 | IN: on time-out, take the corner only if odometry is within 3 in of it. Otherwise keep the claw closed and go to LOWER_END without resetting the position |
| 7 | C6, D4 | SCORE works only when lift and arm have arrived. A press before that is ignored, not stored. After a stalled or D-pad-moved snap at CHAMBER, SCORE snaps again before it opens |
| 8 | D2 | With the lift above 150 the sticks reach a third of `DRIVE_MAX`; the 0.2 g limit stays |
| 9 | D3 | TeleOp doesn't hold heading in poses WALL, CHAMBER and BASKET, so the stubs can square the robot |
| 10 | D4 | RE-ZERO: hold D-pad left for 1 s |
| 11 | D4 | After CANCEL or `ARM STALL` the sticks work again once let go below 0.15, or after 0.5 s below half. Gamepad 1 rumbles once at every new `warn` |
| 12 | C8 | Drive FLOAT switches the wheels to `RUN_WITHOUT_ENCODER`, and back afterwards |
| 13 | C9 | Send zero-power behaviour only when it changes |
| 14 | C10 | Every AUTO time limit goes in `Tuning` |
| 15 | R, preload | AUTO's `init()` commands the claw CLOSED and nothing else, so it grips the preload while the robot waits. TeleOp's `init()` still commands nothing |
| 17 | writer | During the CHAMBER snap the lift counts as arrived within 10 mm of 506 (30 N of push holds it 5.1 mm short, and `LIFT_TOL` is 5). So a push that stays on ends in neither `LIFT TIMEOUT` nor an ignored SCORE |
| 16 | - | `TRIP_MIN` stays 10.5: a second SAMPLE in the HIGH BASKET averages about 13 points (middle case) and the RUNG touch under 3, so the SAMPLE comes first |

Not changed: the claw swings 1.8 in past the stubs between BASKET and FLOOR (R1), so drivers back off before pressing A; the 29.5 s clock starts at the press of start (R3). Both go in the README's rules for drivers.

The tests' pretend arm needs weight, and a push from the pipe while a SPECIMEN snaps on.
