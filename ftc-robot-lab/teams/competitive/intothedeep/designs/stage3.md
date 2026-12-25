# Stage 3: which robot, INTO THE DEEP, competitive team

**Pick: [known-spots-only](known-spots-only/concept.md), by the scorecard's tie rule.** baskets-then-specimens has the higher total, but by less than the 6 points the frozen scorecard calls a tie. It is a narrow result, and one modeling choice can reverse it: see "How firm is it?"

> **Found later, in stage 5: this pick would have gone the other way.** known-spots-only can't pick up the SPIKE MARK SAMPLE nearest the end wall: it is about 4 in from the wall, and the claw is 8.4 in from the robot's side. No designer or reviewer caught it, and neither did the main session. With that sample left out of AUTO, the frozen scorecard gives known-spots-only about 71.0 (AUTO points 22.5, so C4 falls from 5 to 3; average 119.1; low 73.6) against 79.8. That is no tie, and baskets-then-specimens wins. Its pickup reaches out past the front and turns, but it has never been through real CAD, which may cost it points too. See [stage5.md](stage5.md).

## Gates

| | Rules | Mechanism | Layout |
|---|---|---|---|
| baskets-then-specimens | fixable | fix | start 20.09 in long as drawn; 17.45 with the pickup slide pulled in (the skeptic's run) |
| yellow-basket-runner | fixable | fix | lift slides overlap the rear drive motors |
| specimen-chamber-first | fixable | fix | claw and SAMPLE overlap the pipe, but the CLIP was drawn on the wrong side |
| known-spots-only | fixable | fix | start pose puts the claw 0.4 in under the floor; barrier contact in the climb |

Nobody was knocked out. All four rules inspectors and mechanism skeptics say the open faults can be fixed in detailed design, with one exception: specimen-chamber-first may not be able to push hard enough if a real CLIP needs well over 40 N.

## Scores

Out of 5, with the weight in brackets. From [scores.json](scores.json), added by `scripts/score.py`.

| Concept | Points (30) | Bad day (15) | One unknown (10) | AUTO (8) | Reliability (17) | Driving (8) | Buildable (12) | Total |
|---|---|---|---|---|---|---|---|---|
| baskets-then-specimens | 5 | 5 | 5 | 5 | 4 | 2 | 0 | **79.8** |
| known-spots-only | 4 | 5 | 4 | 5 | 5 | 0 | 1 | **74.4** |
| yellow-basket-runner | 4 | 4 | 4 | 5 | 4 | 4 | 0 | **72.0** |
| specimen-chamber-first | 3 | 3 | 3 | 0 | 3.6 | 0 | 1 | **47.6** |

| Average points | Low | Middle | High | Middle, AUTO pieces counted once |
|---|---|---|---|---|
| baskets-then-specimens | 76.2 | 146.6 | 207.0 | 120.2 |
| known-spots-only | 77.7 | 124.8 | 133.5 | 98.4 |
| yellow-basket-runner | 67.0 | 139.9 | 198.9 | 113.5 |
| specimen-chamber-first | 53.8 | 107.1 | 165.0 | 99.6 |
| simplest robot | 22.3 | 32.9 | 36.6 | 24.9 |

**The tie rule:** the top two are 5.4 apart, so the higher low-case total wins: known-spots-only, 77.7 to 76.2.

## How firm is it?

The low-case lead of 1.5 comes from known-spots-only using its last 1.1 seconds to retry a miss. In the low case the two robots otherwise play the same match, and the other has the same spare time but doesn't mention retries.

| Reading | Totals | Pick |
|---|---|---|
| As written: score the plan each concept describes | 79.8 to 74.4, tie | known-spots-only, on the low case |
| Both retry in spare time | 79.8 to 74.4, tie; low cases equal | known-spots-only, on fewer risky steps (1 to 3) |
| Neither retries | 79.8 to about 72.1, no tie | **baskets-then-specimens** |
| baskets' tied chamber cycle counts for driving | 81.4 to 74.4, no tie | **baskets-then-specimens** |
| Aiming sideways at the wall isn't a lineup | 79.8 to 76.0, tie | known-spots-only |

yellow-basket-runner is 0.1 and 1.5 points short of two band edges. With both, it would total 80.0 and join the tie, and lose it on the low case.

**What the pick gives up:** 21.8 points in the middle case and 73.5 in the high case, because it never collects from the SUBMERSIBLE. **What it gains:** the most reliable cycle, 3 servos instead of 6, one claw and no hand-over.

## What almost killed each

- **baskets-then-specimens:** two claws gripping the same end of one piece. Replaced with a tray.
- **yellow-basket-runner:** a tilt motor needing three times its claimed torque (gone), and a bucket that can't pour (still to fix).
- **specimen-chamber-first:** hooks that couldn't reach over the HIGH RUNG (gone).
- **known-spots-only:** hooks and stubs hitting the RUNGS and floor on the way to LEVEL 3 (gone).

All three LEVEL 3 climbs failed review, and all three designers chose LEVEL 2 instead.

## Worth keeping from the others

- baskets-then-specimens: touch pads that buzz the gamepad when the robot is square on the CHAMBER, with the lift doing the push
- yellow-basket-runner: switches in the corner bumpers, so a drop only happens when both walls are touching
- specimen-chamber-first: a fixed bar on top of the CLIP, so the jaws don't have to hold it by friction

## Lessons for the pipeline

- **C7 (buildable) hardly separates anything:** 0 or 1 for every robot. Its scale is too strict. It wasn't changed, because the scorecard was frozen.
- **`check_concept.py` believes the size a designer writes down.** All four robots had trouble with the 18 in start once they were laid out in 3D.
- **A hit rate from `flight.py` starts when the piece leaves the robot.** It gave 99% to a bucket the piece can't leave.
- **Two UltraPlanetary motors end to end don't fit** across an 18 in robot with their plugs. Three of the four designers drew them that way.
- The manual does show the CLIP's shape (Figure 9-13), though not the force to push it on. Three designers and the main session said it didn't.

## Decided for the coach

1. The tie rule was applied as written, giving known-spots-only.
2. When two cycles are used equally, the one that's harder to drive counts.
3. Aiming by eye counts as a lineup every time, including sideways at the wall. That took known-spots-only from 1 to 0.

## Questions for the coach

1. Do you accept the pick, or would you rather build baskets-then-specimens for its higher ceiling?
2. Can you push a real CLIP onto a 1.05 in pipe with a scale under it? Every specimen robot depends on that number.
3. Can you measure where the barrier, pipes, BASKETS and RUNGS really are?
