# Stage 1: INTO THE DEEP, competitive team

**Status:** finished. The coach asked for the whole pipeline to run without stopping, so the scorecard was frozen on that approval and hasn't been reviewed line by line. The choices made for the coach are listed below.

## The game, from the manual

Robots carry one piece at a time: a SAMPLE for a BASKET or NET ZONE, or a SPECIMEN (a SAMPLE that a HUMAN PLAYER has fitted with a CLIP) for a CHAMBER. At the end they can climb the RUNGS.

- Facts: [scoring](../../../games/intothedeep/facts/scoring.jsonl), [match](../../../games/intothedeep/facts/match.jsonl), [robot](../../../games/intothedeep/facts/robot.jsonl), [field](../../../games/intothedeep/facts/field.jsonl). The field in words: [field.md](../../../games/intothedeep/field.md).
- What the manual leaves open: [gaps.md](../../../games/intothedeep/gaps.md).
- Main limits: starts within 18 x 18 x 18 in; stays within 20 x 42 in afterwards, with no height limit; 8 motors; 12 servos; holds 1 piece.

## What a match is worth

Average points for one robot whose partner does nothing. Every time and success rate is assumed. Details: [match_model.md](match_model.md).

| | Low | Middle | High |
|---|---|---|---|
| Strong match | 74.5 | 155.4 | 224.6 |
| Same, if AUTO pieces count once | 74.5 | 129.0 | 188.7 |
| Simplest robot: pushes SAMPLES and parks | 22.3 | 32.9 | 36.6 |

- The biggest unknown is whether a piece scored in AUTO counts again at the end of TELEOP: 26.4 points in the middle case.
- LEVEL 3 beats LEVEL 2 by 8.8 in the middle case and loses by 1.9 in the low case. The checker couldn't confirm the LEVEL 2 figures, because the write-up doesn't give that climb's time or success rate.

## The team

- Goal: the playoffs at the state championship. The brief has no `must` lines.
- No owned part is banned: [inventory_check.md](inventory_check.md). Motors: 14 (4 assumed from the kit) against a limit of 8. Servos: 11 (3 assumed) against 12.
- Not on the parts list, but required: robot controller, main power switch, battery fuse, wire, robot signs, Driver Station device.
- The Smart Robot Servo V2's power and stall current need a datasheet check against Table 12-2.

## Scorecard

[scorecard.md](scorecard.md), frozen before any concept existed. The pushing robot scores 19.0. Totals within 6 points are a tie.

| C1 match points | C2 bad day | C3 one unknown goes wrong | C4 AUTO | C5 reliability | C6 driving | C7 buildable |
|---|---|---|---|---|---|---|
| 30 | 15 | 10 | 8 | 17 | 8 | 12 |

## Checks

| Check | Result |
|---|---|
| Quotes on their pages | 446, 0 problems |
| Rules covered | 246, 0 problems |
| Figures read twice, second reader blind | 26, 0 disagreements |
| Facts checked against the text | no wrong values at the first check; 14 needed better wording, and the authors then corrected others of the same kind. All 126 changed or new facts were rechecked. |
| Match model | 4 omissions found and fixed; second check found none that change a total |
| Scorecard weights | total 100 |

Still open:

- robot-129, 130 and 131 (size of the drivers' stand) list the three sides separately. The rule limits the volume.
- The checker marked match-09 wrong. The main session kept it, because page 21's note on E rule violations supports it.
- match-57, 69 and 94 were corrected after the second check, and the main session, not a checker, compared them with the page.

## Memory, kept separate

The main session and the memory witness recognize this game, and so do some of the agents. What the witness remembers is in [memory.md](../../../games/intothedeep/memory.md). No agent that worked on the facts, the model or the scorecard was given that file, and all were told not to use what they remember. That's an instruction, not a barrier.

## Decided for the coach

1. The scorecard weights stand as written. The writer is least sure of C5 (17) and C4 (8).
2. AUTO pieces count twice in the middle case, with "once" always shown too.
3. The robot uses a REV Control Hub. The team must confirm it has one, or buy it. Needing an Expansion Hub as well loses points, as the brief says.
4. No budget limit, because the brief gives none. Costs are still reported.
5. The partner does nothing.

## Questions for the coach

1. Is there an official answer on whether AUTO pieces count again at the end?
2. Do you have a Control Hub, power switch, fuse and Driver Station?
3. Can you get real SAMPLES and CLIPS, to weigh them and time the clipping?
4. Is there a SUBMERSIBLE you can test a climb on?
5. Is there a budget?
