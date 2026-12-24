# tip-the-hive: the robot's program

**This code has never run on a real robot.** It compiles against FTC SDK 12.0.0 and has been tried only on a pretend robot on a computer. Treat every direction, distance and number as unchecked.

## The files

In `TeamCode/src/main/java/org/firstinspires/ftc/teamcode/`:

| File | What it does |
|---|---|
| `Tuning.java` | the numbers you change. Start here |
| `TipTeleOp.java` | driver control ("Hive TeleOp"): buttons, buzzes, match timer |
| `AutoBase.java` | the AUTO steps. `AutoRed`, `AutoBlue`, `AutoRedShoot` and `AutoBlueShoot` are the four programs that run them |
| `BenchTest.java` | "Hive Bench": try one motor or the gate at a time |
| `Robot.java` | puts the parts below together |
| `Drive.java` | the two drive wheels |
| `Intake.java` | the collecting flaps and ramp belt (one motor) |
| `Flywheel.java` | the launching wheel |
| `Shooter.java` | the gate, and the shooting sequence |

`TeamCode/src/main/res/xml/tip_the_hive.xml` says what is plugged in where:

| Name | Control Hub port |
|---|---|
| `left`, `right`, `intake`, `flywheel` | motor 0, 1, 2, 3 (each with its encoder cable) |
| `gate` | servo 0 |
| `imu` | the hub's own heading sensor |

## Getting it onto the hub

1. Get FIRST's **FtcRobotController** project, SDK 12, and open it in Android Studio.
2. Copy what is inside our `TeamCode/src/main/` into the project's `TeamCode/src/main/`: the `java` and `res` folders. **Add to what is there. Don't delete or replace the project's `TeamCode` folder**, which holds the files that build it.
3. Connect the Control Hub and press Run for `TeamCode`.
4. On the Driver Station, open Configure Robot, choose **tip_the_hive** and activate it.

**Older hub?** A hub from before late 2022 has a different heading sensor. In `tip_the_hive.xml`, change the tag `ControlHubImuBHI260AP` to `LynxEmbeddedIMU` and load again. The Java stays the same. The code also assumes the hub is mounted with its logo facing right and its USB ports up.

After any change to `Tuning.java`, press Run again.

## First run: wheels off the ground

Run **Hive Bench** (in the Utility menu) before anything else. It moves one thing at a time, only while you ask, so a wrong direction or port does no harm. TeleOp and AUTO send the gate to guessed positions, so don't run them until step 2 below is done.

- Robot on blocks, all wheels free. Hands, hair and sleeves clear.
- **Eye protection.** Nobody in front of or behind the flywheel.
- One person has the Driver Station and can press Stop. No balls except for the feed test.

dpad left/right chooses the item, A runs it, dpad up/down changes its number, X stops.

## What to tune, in this order

**1. Directions and encoders** (items `LEFT`, `RIGHT`, `INTAKE`, `FLYWHEEL`; hold A). Good looks like this, and `value` counts up:

| Item | Should turn |
|---|---|
| `LEFT` | forward (counter-clockwise seen from the left side) |
| `RIGHT` | forward (clockwise seen from the right side) |
| `INTAKE` | collecting: ramp belt climbs toward the back |
| `FLYWHEEL` | shooting: clockwise seen from the right side |

Backwards? Swap `FORWARD` and `REVERSE` on that motor's `..._DIR` line. No movement, or the wrong motor: check the ports. `value` stuck: check the encoder cable.

**2. Gate positions.** `0.50` and `0.72` are guesses, and a wrong one can drive the finger into the wall and strip the servo.

1. **Take the finger off the servo.** Choose `GATE_CLOSED` and press A. The servo goes to 0.50.
2. Put the finger on in the closed position, across the channel. Fine-tune with the dpad.
3. Choose `GATE_OPEN`. **Before pressing A**, press dpad down until it reads the same as your closed value. Now press A, then go up 0.01 at a time. If the finger heads for the wall, go down from the closed value instead.
4. Good: the finger swings about 75 degrees up the ramp without touching or buzzing.

Type both into `GATE_CLOSED` and `GATE_OPEN` and load again. The bench forgets its numbers, and TeleOp and AUTO never see them.

**3. Feed step** (item `FEED`). Put one ball low on the ramp, mark its place, press A once, measure. Good: it moves **60 mm** (55 to 67), with both small and large balls. Adjust with the dpad, then type the number into `FEED_COUNTS`. The gate stays closed.

**4. Counts per inch** (item `COUNTS`). Put the robot on the floor. Press A to zero, push it straight 40 inches by hand, and divide the number by 40. That goes in `COUNTS_PER_INCH` (start: 47.5).

**5. Flywheel speed.** On the bench, item `SPEED`, A: the `flywheel` line should reach `READY` and stay there. If it says `FAILED`, check the motor and encoder cables first. Then shoot in TeleOp with 4 balls, field clear, and change the speed with the dpad until balls drop into the CELL. Good: every shot lands, from your usual spot. Put that speed in `RPM_START` (expected 2200 to 2700; limit 3000). If the speed swings instead of settling, ask a mentor about `FLY_P` and `FLY_F`.

While shooting, check the gate never closes onto a ball. If balls stop short of the wheel, recheck step 3; `SEAT_COUNTS` sets how hard the waiting balls are pushed back to the gate.

**6. Driving**, on the floor. Turning too fast or slow: `TURN_SCALE`. Slow mode: `SLOW_POWER`. Tipping: make `ACCEL_S` bigger.

## AUTO, only after all of that

Start with the back against your wall, square, 4 POLLEN loaded (red: audience wall, X -12.75; blue: far wall, X +12.75). Pick the program on the Driver Station before every match:

| Program | Does |
|---|---|
| Hive AUTO Red shoot only, Hive AUTO Blue shoot only | drives out 19 in, shoots, stops |
| Hive AUTO Red, Hive AUTO Blue | the same, then drives the route and parks |

The screen's `plan` line says `SHOOT ONLY` or `SHOOT + PARK`.

**Use the shoot only programs until the full route has worked several times running.** The route has only been checked on paper: try it with no partner robot, a hand on Stop, and watch for the HIVE frame. Distances and headings are in the `STEPS` list in `AutoBase.java`; speeds and turn settings (`AUTO_POWER`, `TURN_KP` and friends) are in `Tuning.java`. If a drive or turn gets stuck or takes too long, AUTO stops for good and says `ABORTED`.

## Controls card (gamepad 1)

| Control | TeleOp |
|---|---|
| left stick up/down | drive |
| right stick left/right | turn (half speed) |
| left bumper (hold) | slow |
| A | flywheel on/off |
| dpad up/down | flywheel speed +/- 50 rpm |
| right trigger (hold) | collect |
| B | one short reverse, to clear a jam |
| right bumper (hold) | shoot (press A first) |
| Y | backup flywheel, only after `FAILED` |
| X | stop everything |

In AUTO no buttons do anything: your choice is the program you pick.

| Buzz | Means |
|---|---|
| 1 short | flywheel ready (once after A or a speed change) |
| 1 long | shot blocked, or flywheel failed: read `note` |
| 3 short | time to park |

- **Jam:** let go of trigger and bumper, then tap B.
- **Backup flywheel:** for a broken speed sensor. It runs at a fixed power, waits 3 s before the first shot, and leaves 0.8 s between shots. Speed will be less exact. A switches it off.
- **Collecting** stops by itself after 10 s; let go and pull again. Stop at 4 balls: the robot cannot count.
- **Match timer:** everything switches off 119 s after PLAY. For practice set `TELEOP_S = 0`.
- The robot remembers a half-finished feed step only until the OpMode stops. **If AUTO was cut off, tap B once before the first shot**, so the queue is seated.

## Never tried on a real robot

All of it. In particular: building it in Android Studio, motor directions, gate positions, feed and seating distances, flywheel speed and gains, backup mode, counts per inch, the heading sensor's mounting, the AUTO route and its timing, and how the buzzes feel.
