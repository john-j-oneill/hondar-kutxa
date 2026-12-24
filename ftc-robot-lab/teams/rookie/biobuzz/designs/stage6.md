# Stage 6 results: rookie team, BIOBUZZ

The Java for `tip-the-hive`: driver control, AUTO for both alliances, and a bench program for measuring and tuning. It compiles against the FTC SDK 12.0.0 and passes 154 tests on a pretend robot. **It has never run on a real robot, or been built in Android Studio.**

## What it does

| Program | What it does |
|---|---|
| Hive TeleOp | Drive, collect, shoot while a button is held. Everything switches off 119 s after PLAY |
| Hive AUTO Red / Blue | Drives out 19 in, runs five feed steps for four balls, then parks in the LOADING ZONE. `SHOOT ONLY` can be picked before the match |
| Hive Bench | Runs one thing at a time, for motor directions, gate positions, feed step, wheel speed and driving distance |

It's 11 files and about 1,570 lines. The numbers to tune are in `Tuning.java`; AUTO's distances and angles are in `AutoBase.java`.

## What the tests can and can't show

They were written from the plan by an agent that hadn't seen the code. The code was also broken on purpose 11 ways. Ten were caught, and the test that missed the other was rewritten and now catches it.

They show the logic is right: the order of things, time limits, what happens when a cable comes loose. They can't show motor directions, how far a ball really moves, aim, driving distances or control settings.

## What was found on the way

| Found by | Problem | Done |
|---|---|---|
| Planner | With a fixed feed step, the 4th ball stops short of the wheel | See the next row |
| Tester | **The gate would close onto that ball.** Every stage 5 check missed it | After each shot, the belt pushes the queue back against the closed gate |
| Tests | Values tried in the bench program carried into matches | The bench keeps its own copies |
| Code reviewer | A shot cut short left balls half way, and the gate closed on the ones behind | The next step runs only what was missing |
| Drive coach | Turning was too fast to line up a shot; a blocked shot gave no sign | Half speed, stops at once; the gamepad buzzes |
| Drive coach | A loose encoder cable could send one side to nearly full power | No speed control in TeleOp |
| Tests | The same loose cable in AUTO sent the robot off course and it carried on | AUTO stops when it's 25 degrees off |
| Rules inspector | Switch-off came just after the buzzer; the gate moved at TeleOp's INIT | 119 s; nothing moves before PLAY |

## Still open

- **Which AUTO is the default?** `SHOOT + PARK`, as planned. The drive coach and the code's writer would rather have `SHOOT ONLY` until the route is proven. The coach decides.
- **AUTO parks by counting wheel turns,** for about 100 inches. Wheel slip adds up.
- **It can't see the HIVE tip.** If it tips during AUTO's shots, spilled balls could land on the robot.
- **It can't count balls.** The driver stops at four.
- If a shot is cut at the wrong moment, the gate can still land on the ball it was feeding. In simulation, the next shot frees it.

## On the real robot, in this order

`robot/code/README.md` has the steps.

1. Wheels off the ground: motor directions and encoder cables, in Hive Bench.
2. Gate positions, **with the finger off the servo first**. The ones in the code are guesses.
3. Feed step: 60 mm of ball per step.
4. Counts per inch, by pushing the robot 40 inches.
5. Wheel speed. Do stage 5's slow spin-up first, because the towers may shake.
6. Driving, then AUTO with `SHOOT ONLY`, then the full route.

Put what you measure in `Tuning.java` and mark it measured.

## Files

In `tip-the-hive/robot/code/`: `TeamCode/`, `README.md`, `plan.md`, `sim/` (tests, not for the robot), `reviews/`. Run the tests with `python3 scripts/code.py teams/rookie/biobuzz/designs/tip-the-hive/robot/code`.
