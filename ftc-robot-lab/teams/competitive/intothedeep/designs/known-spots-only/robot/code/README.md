# known-spots-only: robot code

FTC SDK 12.0.0. **None of this has run on a real robot.** It passes its tests on a pretend robot, which shows the logic is right and nothing about speeds, gains, aim or distances.

## Install

1. Get FIRST's `FtcRobotController` project, version 12.0.0, and open it in Android Studio.
2. Copy the contents of this folder's `TeamCode/` over the project's `TeamCode/`. Don't copy `sim/`.
3. Connect the Control Hub to the computer and press Run.

## Configuration

The file is `TeamCode/src/main/res/xml/known_spots.xml`. On the Driver Station: menu, **Configure Robot**, pick `known_spots`, **Activate**.

| Hub and port | Name |
|---|---|
| Control Hub motor 0, 1, 2, 3 | `frontLeft`, `frontRight`, `rearLeft`, `rearRight` |
| Expansion Hub motor 0, 1 | `liftA` (its encoder is read), `liftB` |
| Expansion Hub motor 2, with encoder | `arm` |
| Expansion Hub servo 0, 2, 4 | `claw`, `wrist`, `latch` |
| Expansion Hub digital 1, 3 | `armTouch`, `liftTouch` |
| Control Hub built-in IMU (logo up, USB right) | `imu` |

The file assumes the Expansion Hub's address is **2**. If yours differs, change `port="2"` on its `LynxModule` line.

## Before every INIT

Lift carriage about 30 mm above the bottom (or all the way down on its sensor) and arm about 41 degrees below level. The program believes this; it can't check the arm.

## First run: wheels off the ground

Put the robot on blocks. One person keeps a thumb on **STOP**. Keep hands out of the lift and arm.

1. **One device at a time first** (REV Hardware Client can do this). Check that each name moves the right thing, and that forward / up / claw-up makes its encoder count **up**. For the left drive motors forward counts down, because the code reverses them.
2. **Touch sensors** read "false" when pressed. The arm sensor presses at 46.6 degrees below level, the lift sensor at the bottom.
3. INIT `TeleOp`, press PLAY. Nothing should jump.
4. Left stick forward: all four wheels roll forward. Stick right: front left and rear right forward, the other two back. Right stick right: left side forward, right side back. Wrong wheel: fix its direction in `Drive.java`.
5. D-pad up once: the carriage rises 25 mm and `lift` rises. **If it runs the wrong way, press STOP** and fix `Lift.java` (both motors) or the wiring.
6. Press B (WALL): the arm goes a little down and `arm` reads -47. Same rule, `Arm.java`.
7. Hold D-pad left for 1 s (RE-ZERO). It should end at FLOOR with no warning.

## What to tune, in this order

All numbers are in `Tuning.java`. Change one, reload, try again.

| # | Tune | How to measure |
|---|---|---|
| 1 | `CLAW_CLOSED`, `CLAW_OPEN`, `WRIST_A`, `WRIST_B`, `LATCH_OUT`, `LATCH_IN` | Move each servo by hand in REV Hardware Client until it sits right; copy the number. Do this with the lift raised so the jaws clear the decks |
| 2 | CLIP snap force | On the bench, before anything on the CHAMBER (`../cad/test_plan.md`) |
| 3 | `LIFT_COUNTS_PER_MM`, `ARM_COUNTS_PER_DEG` | Command a pose, measure the real travel with a ruler and protractor, scale the number by screen / real |
| 4 | `LIFT_KG`, then `LIFT_KP`, `LIFT_KD` | At rest `lift` should match the pose. Rests low: raise `KG`. Rests high: lower it. Bounces: raise `KD`. Sluggish: raise `KP` |
| 5 | `ARM_KG`, then `ARM_KP`, `ARM_KD` | Holding a SAMPLE on a **low** battery, press A: `arm` must read -41, never -43 or lower |
| 6 | `ARM_CHAMBER_KP`, `ARM_CHAMBER_KD` | At CHAMBER, pull on the claw with a spring scale to 30 N at the pipe point: under 5 degrees of give, no buzzing |
| 7 | `DRIVE_COUNTS_PER_MM` | On tiles, lift down. PLAY, drive straight ahead about 1.5 m. New = old x (screen "ahead") / (tape distance) |
| 8 | `STRAFE_SCALE` | Same, sideways. New = old x (tape distance) / (screen "right") |
| 9 | Braking with the lift up | At BASKET, let go of a full stick and press Back. The back wheels must stay down. If not, lower `ACCEL` |
| 10 | `HANG_HOLD_POWER`, `HANG_HOLD_KP`, `HANG_BACK_SPEED` | Hang low over padding with a hand near STOP. The latch must go in; left bumper after a stopped hang must lower the robot gently |
| 11 | Field: `WALL_LIFT`, `WALL_LIFTED`, `CHAMBER_*`, `BASKET_*`, `HANG_LIFT` | See "First measurements on a real field" in `../software.md`. Start with the barrier-to-RUNG distance |
| 12 | `STUB_OUT`, AUTO points, `AUTO_SPEED` and the turn numbers | Run `AUTO 1+0` from the exact start. Fix the first point that is wrong, then run again. Watch the 135-degree turn on the way to the rung for overshoot (`TURN_KP`, `TURN_SHARE`, `TURN_BRAKE_SHARE`) |
| 13 | Time | Film `AUTO 1+0`, then `1+1`, then `1+2`, and time each step. 20 clean runs of one before trusting the next |

`TRIP_MIN` stays 10.5 s on purpose: a second SAMPLE is worth more than the rung touch. A slow robot will then sometimes miss the touch.

## Buttons (all on gamepad 1; press start + A to claim it)

| Button | Does |
|---|---|
| Left stick | Drive and strafe. A third of full speed when the lift is up |
| Right stick | Turn |
| A | FLOOR. Opens an empty claw |
| B | WALL |
| X | CHAMBER |
| Y | BASKET |
| Right bumper | Claw open / closed. Closing at FLOOR lifts a little; at WALL lifts and backs off |
| Right trigger | SCORE. CHAMBER: once to snap, look, again to let go and back off. BASKET: drop, back off, lower. Ignored until lift and arm have arrived |
| D-pad up / down | Lift 25 mm up / down. After moving a snap, SCORE snaps again |
| D-pad left, **held 1 s** | RE-ZERO lift and arm |
| Left bumper | HANG UP. After a stopped hang: lower back to HANG UP |
| Start | HANG, from HANG UP only. Also goes on with a stopped hang |
| Back | CANCEL: stop. **Press again: releases the latch** |

After Back or `ARM STALL`, let the sticks go before driving. The gamepad rumbles at each new warning: look at `warn`.

| `warn` | Means |
|---|---|
| `LIFT STALL`, `LIFT TIMEOUT` | Lift blocked or too slow; it is off. Press a pose again. During a hang: see below |
| `ARM STALL` | At CHAMBER the arm was held off its angle: the lift rose to get clear. Elsewhere the arm is off |
| `ARM TIMEOUT`, `DRIVE TIMEOUT` | A move did not finish |
| `HOME FAILED` | RE-ZERO never found a sensor. Check the wiring |

## Drivers' rules

- **INIT an OpMode every match.** There is no default. INIT `TeleOp` if you run no AUTO. TeleOp is queued after AUTO.
- **Power the robot off and on between matches**, so no old positions are carried over.
- **Start position:** left side against your side wall, facing the BASKET end, stubs at Y 48 in (below the NET ZONE tape). Same for red and blue.
- **Preload:** hold the SAMPLE in the jaws and press INIT on an AUTO: the claw closes. (`TeleOp` closes it only at PLAY.)
- **Press start promptly.** AUTO counts 29.5 s from your press. The Driver Station's 30 s timer must be on.
- **Back off before pressing A** after BASKET: the claw swings about 1.8 in past the stubs.
- **Under the robot (G410):** holding a piece, never drive over a loose SAMPLE and never push one aside; go round. Second driver calls "under". If one goes under the front: stop, do not turn or strafe, back straight out until you see it, go round. If it comes with you, set your own piece down. To reach a third SPIKE MARK SAMPLE, push it away from the wall first, claw empty.
- **Hang:** back up until the rear wheels meet the barrier, HANG UP, then Start. Start early.
  - Stopped partway (`LIFT STALL`, or Back): Start goes on, left bumper goes back down.
  - `latch` still `OUT` at the top: the motors alone are holding you. Stopping the OpMode drops the robot.
  - Once `HUNG`, **don't press Back twice.** That pulls the latch.
- At the buzzer, let go of everything.
