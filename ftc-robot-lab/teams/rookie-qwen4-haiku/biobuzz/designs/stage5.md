# Stage 5: stopped halfway: hive-tips can't score as designed.

**Don't build or print this robot.** Its launcher can't throw a ball, and its lift drops balls beside the magazine. Both faults come from how the parts are arranged in the concept, so better parts won't fix them. Nothing has been built or tested.

## The two faults

**1. The launcher.** The ball rests on top of the wheel by its own weight, and nothing presses it there. That gives about 35 in/s, and the shot needs 228. (The most a wheel can push is friction times the ball's weight. With a friction of 0.8 to 1.0 over 30 to 50 mm of contact, both assumed, v = sqrt(2 x friction x g x distance) = 27 to 39 in/s. The ball's mass cancels out.) The wheel's top also moves level, not up at 68 degrees. To leave at 68, the ball has to be squeezed against the wheel and driven up its front or its back. The gate and the magazine sit above the wheel, in the way of both.

- The launcher's modeler worked out a layout that would throw: exit 2.8 in above the tiles, wheel at 2,458 rpm, about 44 N of squeeze (friction and stiffness assumed). It needs 56 mm more room at the front than the robot has.
- The fault was in the concept from stage 2. Its designer, both kill-round reviews of it and the main session all missed it. `flight.py` takes the exit speed as given.

**2. The lift.** The ball leaves the lift's top beside the ramp into the magazine. Four attempts by three agents didn't fix it (`hive-tips/robot/interfaces.md`, section 0).

**The runner-up isn't a way out.** residue-park's ball rests against two launcher wheels that are 0.46 in apart. The ball is 2.8 in, so it can't go between them, and nothing presses it on. That is still so in its latest version (`residue-park/concept.md`, Launcher); only its motor was fixed.

## What was finished

| Module | CAD check | Printed | State |
|---|---|---|---|
| Intake and lift | 0 problems | 1.8 kg, 61 h without the bench stand | Balls miss the ramp. Three feet have no screw holes. |
| Drive base | 0 problems | 0.88 kg, 26 h | Good. Printed caps hold the drive wheels on: test them. |
| Electronics and signs | 0 problems | 0.37 kg, 11 h | Good. Wiring isn't drawn. |
| Launcher | 0 problems | 0.08 kg, 4 h | Can't throw |
| **Total** | | **3.1 kg, 102 h** | |

Joined by the main session with `scripts/robot.py`: 454 parts, no overlaps in 4 positions (start, full, gate open, door open), 17.8 x 17.8 x 17.2 in against 18, about 7.5 kg (partly guessed). Priced parts come to $1,054 (`robot/figures.json`; `bom.csv` shows each listing's packs on every row that shares it, so its rows can't simply be added up) with nothing owned, and the smallest items have no price. The five whole-robot reviews weren't run. The parts fit together; the robot still can't score.

## What the pipeline learned

- `cad.py` finds parts nothing holds, missing screws, screws that aren't as long as their name says, empty bearings, and clashes hidden by a wide `OK` entry.
- The integrator overlaps its plan with the finished CAD before anyone draws, and gives each module its share of the size limit. Two modules had come out too big for the 18 in limit.
- Designers say what presses a piece against its wheel, and reviewers check it. That would have stopped this design in stage 2.

## Why it stopped here

- The run stopped after the modules were drawn, and the coach then chose to end it with a report. Reviews, a build guide and code would have described a robot that can't score.
