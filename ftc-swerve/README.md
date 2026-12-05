# FTC swerve: blocks to Java

A Java port of `FullSwerve_v1`, a Blocks TeleOp for a mostly 3D-printed,
FTC-legal swerve robot built as a summer side project:
four modules, each with a drive motor and a servo that steers it.

```
blocks/                     the original OpMode, as exported from Blocks
  FullSwerve_v1.blk           re-uploadable to the Robot Controller
  FullSwerve_v1.js            the JavaScript Blocks generates from it
TeamCode/src/main/java/org/firstinspires/ftc/teamcode/swerve/
  FullSwerveTeleOp.java       the OpMode: gamepad in, drive commands out
  CalibrateSwerve.java        step-by-step steering calibration, saved on the hub
  SwerveCalibration.java      loads and saves the calibration file
  SwerveDrive.java            the four modules: hardware names, offsets, layout
  SwerveModule.java           one motor + one steering servo
  SwerveKinematics.java       robot velocity -> per-module heading and speed
  SteeringMath.java           heading -> servo position, flipping the wheel when that's shorter
  HeadingController.java      proportional heading hold for field-centric mode
TeamCode/src/test/java/...    tests for the math, runnable on a laptop
```

`SwerveKinematics`, `SteeringMath` and `HeadingController` use no FTC classes,
so you can test them without a robot, and an autonomous path follower can drive
through `SwerveDrive.drive(vx, vy, omega)` the same way the TeleOp does.

## Getting it onto the robot

A Java OpMode has to be built inside the FTC SDK project:

1. Clone [FtcRobotController](https://github.com/FIRST-Tech-Challenge/FtcRobotController)
   (or fork it, so the robot code gets its own repository) and open it in
   Android Studio.
2. Copy `TeamCode/src/main/java/org/firstinspires/ftc/teamcode/swerve/` into the
   same place in that project.
3. To run the tests, add `testImplementation 'junit:junit:4.13.2'` to the
   `dependencies` block of `TeamCode/build.gradle`, copy the `src/test` folder
   across too, and run `./gradlew :TeamCode:testDebugUnitTest`.
4. Plug in the Control Hub and press Run. **FullSwerve (Java)** shows up next to
   the Blocks version, with the same controls on gamepad 2.

It uses the same configuration names as the Blocks version: motors `Swerve0` to
`Swerve3`, servos `SSwerve0` to `SSwerve3` and `imu`.

## Calibrating the steering

Run **Calibrate Swerve** with the robot on a box so the wheels are off the
ground; it works from either gamepad and explains each step on the Driver
Station. For each module you:

1. line the wheel up straight ahead with the D-pad,
2. turn it half a turn and line it up again (the servo travel between the two
   gives that servo's scale),
3. spin the wheel and say whether its top moves toward the front or the back
   (which decides the offset, and so which way is forward).

Each result is saved straight away to
`/sdcard/FIRST/settings/swerve_calibration.properties` on the hub, which
survives restarts and reinstalls. Both OpModes read it at init and fall back to
the defaults in `SwerveDrive.java` without it. A test mode then points all four
wheels with the sticks so you can check the result.

[`config/swerve_calibration.properties`](config/swerve_calibration.properties)
is a starting file holding the Blocks version's values.

To keep a copy, or to carry a calibration over to a fresh hub:

```bash
adb pull /sdcard/FIRST/settings/swerve_calibration.properties
```

## How it differs from the Blocks version

Checked against the original JavaScript on 20,000 random gamepad, heading and
servo states: strafe and turn commands match exactly, and so does every
servo position and motor power except in these deliberate changes:

- **Modules hold their heading when the robot stops.** In Blocks, letting go of
  the sticks asked for a heading of `atan2(0, 0)`, so every module swung to the
  same angle each time.
- **A flipped heading is never past the servo's range.** With the Blocks
  version's 1.08 servo scale, about 27 degrees of module rotation is out of the servo's reach.
  Blocks could pick the flipped direction even when that was out of reach, so
  the servo stopped at 1 and the wheel pointed the wrong way.
- **Wheel speeds are scaled down together** if any would go over full power.
  With the current speed limits that only happens when a stick is pushed
  all the way into a corner while also turning.
- The LED colour is only sent when the mode changes, and motor power only when
  it changes, which saves loop time.
- Dropped: telemetry for `leftFrontPower` and friends, which were never set,
  and the unused `SwerveDrive`, `SwerveTurnInPlace` and `SwerveDriveStraight`
  functions. Telemetry now shows each module's servo position and power.

The math now uses one convention throughout (x right, y forward, angles
counter-clockwise in radians) instead of the Blocks mix of negated yaws and
0..1 angle fractions. The `+0.5` in `SteeringMath.headingToTurns` keeps your
servo offsets valid.

## Worth checking

- **Field-centric heading.** The robot turns until its heading matches the
  right stick's angle, where 0 is pushing right. So pushing up turns the robot
  90 degrees left rather than pointing its front up. This is how the Blocks
  version behaved; if that wasn't intended, set
  `STICK_TO_HEADING_OFFSET_DEG = -90` in `FullSwerveTeleOp`.
- **Module positions** are corners of a 2x2 square, as in Blocks; they set how
  hard the robot turns against how fast it strafes. `ChassisRadiusInches` was
  declared there but never used.

## Toward RoadRunner and autonomous

- RoadRunner's quickstart ships mecanum and tank drive classes, not swerve, so
  you'd write a drive class that turns RoadRunner's commanded robot velocity
  into `SwerveDrive.drive(vx, vy, omega)`. Most of the work is in
  `SwerveKinematics` already, but its inputs are motor power, not inches per
  second, so you'd add a feedforward (kS, kV) like the quickstart's.
- Servo steering has no feedback: `getPosition()` returns where the servo was
  told to go, not where it is. Counting drive-motor ticks won't tell you where
  the robot went, so use separate odometry: two dead-wheel pods, ideally on a
  goBILDA Pinpoint, which RoadRunner's quickstart already supports.
- A wheel that is still turning to its new heading pushes the robot the wrong
  way. Scaling each wheel's power by the cosine of its steering error, or
  waiting for the servos to settle before driving, smooths that out; it
  matters more for following a path than for TeleOp.
