# Stage 4: hive-tips' intake and lift

**Don't print this yet.** The CAD passes `scripts/cad.py`, but in the model the ball comes off the lift beside the ramp, not on it. Nothing has been built or tested.

It was picked because every ball the robot scores after the first four goes through it.

![The ball at the top of the lift, seen from behind](stage4-ball-misses-ramp.png)

## What it is

A grip wheel pulls one POLLEN out of the FLOWER. A chain lift with paddles carries it up to a ramp and into a magazine that holds four. A sliding gate, moved by one servo, lets one ball at a time drop to the launcher. `hive-tips/cad/cad.md` has the details.

| | |
|---|---|
| Printed parts | 56 |
| Filament | 2.0 kg, of which 0.24 kg is the bench stand |
| Print time | 67 hours, of which 7 are the bench stand |
| `scripts/cad.py` | 0 problems in 37 positions |

## What each round found

| Round | Result |
|---|---|
| First draft | The ball's path was there, but the magazine, ramp and servo hung in the air and there were no screws. The script said 0 problems. |
| Frame added | 44 screws, all drawn longer or shorter than their names. Two shafts missed their bearings. |
| Three reviews | The gate's arm hit the gate, balls missed the ramp, the paddles hit the frame, and a jam would overload the shafts. |
| Fix round | About half fixed, then the agent stopped with 31 problems left. |
| New modeler, one try | The 31 are gone. The ramp isn't fixed. |

`scripts/cad.py` now also finds parts that nothing holds, models without screws, screws that aren't as long as their name says, bearings without a shaft, and clashes excused by a too-wide `OK` entry.

## Still open

1. **Balls miss the ramp.** Widening the ramp puts it in the paddles' way, so the ramp or the lift has to move.
2. **The paddles are only pressed onto the chain.** They need links made for it.
3. **The inner block at the lift's top, and its ramp, aren't screwed to the frame.**
4. **A jam at full motor power would bend the lift's bottom shaft.** The design counts on a motor current limit that isn't in any code yet. The steel's strength is assumed.
5. **A fifth ball is stopped only by the sensor count.** One motor drives the grip and the lift, so a jam stops both.
6. The modeler looked at only some of the pictures, and tool reach wasn't checked again after the fixes.

## What to do first

The first test needs no printing: a cardboard ramp and paddle, 20 balls, and see how many land. The plan is `hive-tips/cad/test_plan.md`, and results go in `test_results.csv`. Its pass marks, such as 18 of 20, are the planner's own.

Measure before printing: the chain's width, the bearing's bore, the inserts, and the smallest and largest ball. Buy: M3 screws longer than 12 mm, 18 inserts, and a colour sensor. The kit doesn't have them.

## Decided without the coach

- The pipeline allows one fix round. The first draft wasn't complete enough to review, so it got one more round before the reviews. The fix round failed, so a new Haiku modeler got one try. After that, what was open stayed open.
- Stage 5 goes ahead without test results, with the problems above on its list.
