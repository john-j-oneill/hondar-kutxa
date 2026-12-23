# Stage 2: concepts

Four robots per team that differ in strategy. Words, a sketch and numbers. No CAD. Needs a finished stage 1 and a scorecard the coach has approved.

| Step | Agent | Model | Writes |
|---|---|---|---|
| C1 | `strategy-scout`, one per team | Sonnet | `designs/strategies.md` |
| C1 | `match-modeler` in shared-values mode, one per team | Sonnet | `action_values.json`, `action_values.md` |
| C2 | `concept-designer`, one per strategy | Sonnet | `designs/<concept>/`: `concept.json`, `concept.md`, `sketch.svg`, `notes.md` |
| | **Check:** `check_concept.py`, and look at each sketch | script | |
| C3 | `match-modeler` in concepts mode, one per team | Sonnet | `designs/<concept>/analysis/`, `designs/points.md` |
| C4 | main session | | `designs/stage2.md` |

About 7 runs per team. C1's two runs can go together. `games/<GAME>/limits.json` must name the facts that hold the limits.

## Rules for the main session

- The rules in `stage1.md` still apply.
- Designers don't see the scorecard, other concepts or each other's notes.
- Give every concept the same shared values. A designer's own speed or accuracy claims don't count.
- If a concept fails its check twice, run it once on the next model up and tell the coach.
- Two concepts that turn out to be the same play: send one back to the scout.

## Finishing

`stage2.md` compares the concepts in one table: the play, average points, motors and servos, and the worst unproven part. It doesn't pick a winner or give scorecard totals: that's stage 3. End with questions for the coach, then stop.
