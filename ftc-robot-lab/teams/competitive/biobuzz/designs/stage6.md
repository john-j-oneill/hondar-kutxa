# Stage 6: robot code, competitive

The Java for `tip-nonstop`: driver control and AUTO for both alliances, camera aiming, and a bench program. It compiles against the FTC SDK 12.0.0 and passes 121 tests on a pretend robot. **It has never run on a real robot, or been built in Android Studio. The part that reads the camera has never run anywhere.**

## What it does

| Program | What it does |
|---|---|
| TeleOp Red / Blue | Mecanum drive steered from the field's point of view, collecting, aiming at the raised CELL, shooting. Everything switches off 119 s after PLAY |
| Auto Red short / Blue short | Backs out 4 in, aims, shoots four balls, parks in the LOADING ZONE |
| Auto Red / Blue | The same, but goes to the GARDEN for more balls and shoots again before parking |
| Bench | Flywheel, gate and ball path, one at a time. Never drives |

It's 18 files and 1,900 lines. The numbers to tune are in `Tuning.java`.

## What the tests can and can't show

They were written from the plan by an agent that hadn't seen the code. The code was then broken on purpose 11 ways, and the tests caught all 11.

They show the logic is right: the order of things, time limits, ball counting, what happens when a cable comes loose. They can't show motor directions, aim, what the camera sees, how the balls really move, or driving distances.

## What was found on the way

| Found by | Problem | Done |
|---|---|---|
| Code reviewer | A ball jammed at the flywheel looked like a dead encoder, so the motors kept pushing | `FLY STUCK`: power off |
| Code reviewer | A shot that left just after the gate closed wasn't counted | Counted for 0.2 s more |
| Tester | The gate could close onto a ball half way through | The ramp backs off for 0.2 s first |
| Tests | Pressing X during a shot hid it from the count | The flywheel holds steady round each shot, 0.4 s at most |
| Tests | The 4th ball was counted twice | The robot remembers it has one the color sensor hasn't seen |
| Rules inspector | With RT held, it took back the opponent's NECTAR it had just spat out (G408) | Collecting stays off until RT is let go |
| Rules inspector | AUTO forgot balls still aboard and could collect a 5th (G407) | The count carries over |
| Drive coach | Aim said `DONE` with nothing in view, then let the driver shoot | `NO TARGET` stops the shot |
| Drive coach | The driver had to look down to know what was going on | Rumbles for locked and for refused |
| Drive coach | Reclaiming a gamepad with Start + A could reset the steering | Hold Start for 1 s |

## Still open

- **The camera.** Test it early; the README says how.
- **The GARDEN trip is the risky part of AUTO.** It counts wheel turns, sideways included, and passes within about 2 in of the walls. Use the short AUTO until the long one ends parked, without touching a wall, 9 times out of 10.
- **AUTO won't notice it's blocked on its first 4 in.** It would on a later leg. If its wheels slip instead, it can't tell, and could drive into the HIVE frame.
- **Time to park is tight.** The longest parking leg has 3.6 s and took 3.2 s in simulation.
- **The count can still be wrong** if a ball is rolled back past the color sensor with B or LT, and it doesn't carry over from AUTO to TeleOp. LT held 1.5 s empties it.
- Gate positions, color limits, flywheel settings and aim settings are guesses until measured.

## On the real robot, in this order

`robot/code/README.md` has the steps.

1. Bench, wheels off the ground: gate positions **with the flag off the servo first**, then directions.
2. Flywheel, in steps up to 2700 rpm. Never hold it between 2800 and 3250, where stage 5 expects it to shake.
3. Drive directions, then the camera check, still off the ground.
4. Tuning, in the README's order.
5. Short AUTO, then the long one.

## Files

In `tip-nonstop/robot/code/`: `TeamCode/`, `README.md`, `plan.md`, `sim/` (tests, not for the robot), `reviews/`. Run the tests with `python3 scripts/code.py teams/competitive/biobuzz/designs/tip-nonstop/robot/code`.
