# Robot code format

`scripts/code.py <concept>/robot/code` compiles the code against the real FTC SDK, checks the rules below, and runs the tests on a pretend robot (`scripts/ftcsim/Sim.java`). `scripts/ftcsim/example/` is a small working example. `scripts/code.py --show <full class name>` prints what an SDK class really offers. Look there instead of remembering.

```
robot/code/
  plan.md                 what each class does, and what the tests must show
  README.md               how to install, first run, what to tune
  TeamCode/src/main/java/org/firstinspires/ftc/teamcode/    the robot's code
  TeamCode/src/main/res/xml/<name>.xml                      the hardware configuration: hubs, ports, names
  sim/                    tests, and this robot's physics. Never copied to the robot
```

`TeamCode/` is copied over the one in FIRST's FtcRobotController project. It adds no other libraries.

## Rules the script checks

- Java 8. No compiler warnings.
- `OpMode` only, never `LinearOpMode`. No `sleep`, threads, `ElapsedTime`, `getRuntime()` or system clock. **The only clock is the OpMode's `time` field**, passed to whatever needs it, so tests can run a whole match in a second.
- One configuration file. Every device in it is used by its exact name, no two share a port, and each type is one the SDK knows.
- Every OpMode starts, runs 5 seconds and stops with **no camera plugged in**, and no motor moves before PLAY.

## Rules the reviewers check

- One class per mechanism, with a small list of named states, and an `update(time)` that never waits. OpModes only read buttons and call mechanisms.
- **Every number someone might tune is in `Tuning.java`**, with its unit, where it came from, and whether it's measured, computed or assumed.
- Every state that waits for a sensor or a speed has a time limit, and says on the screen when it was reached.
- Limits that protect the machine sit in the mechanism's class, below the OpModes, so no button can get past them.
- AUTO is a list of steps, each with a time limit. Red and blue run the same steps, turned or mirrored in one place.
- The camera is behind a small interface. The OpMode makes it in `protected ... makeCamera()`, so a test can replace it. Without a camera, everything else works.
- Read each motor's encoder once per loop. Use bulk reads.
- Comments explain why. The team in the brief has to be able to change this code.

## Tests

- Classes in `sim/` whose names end in `Test`. Every public method without arguments is one test.
- **A test acts as a driver and watches the motors.** It presses buttons and changes sensors through `Sim`, then checks motors, servos and the screen. It uses no private parts of the robot's code.
- What a test expects comes from `software.md` and `plan.md`, never from reading the code.
- Physics goes in `sim/` too: which way balls and wheels move, and speed dips when a ball is thrown. Say which numbers are assumed.
- The pretend motors are simple: they follow a commanded speed with a short lag. **A passing test shows the logic is right, not that the robot works.** Speeds, control gains, aim and driving distances need the real robot.
