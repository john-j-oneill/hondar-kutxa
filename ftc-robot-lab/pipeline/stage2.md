# Stage 2: concepts

Four robots per team that differ in strategy. Words, a sketch and numbers. No CAD. Needs a finished stage 1 and a scorecard the coach has approved.

| Step | Agent | Model | Writes |
|---|---|---|---|
| C1 | `strategy-scout`, one per team | Sonnet | `designs/strategies.md` |
| C1 | `match-modeler` in shared-values mode, one per team | Sonnet | `action_values.json`, `action_values.md`; `flight_shared.json` if a piece could fly |
| C2 | `concept-designer`, one per strategy | Sonnet | `designs/<concept>/`: `concept.json`, `concept.md`, `sketch.svg`, `notes.md`; `flight.json` if a piece flies, `launch.json` if it's launched |
| | **Check:** `check_concept.py`, `flight.py` where there's a `flight.json`, `launch.py` where there's a `launch.json`, and look at each sketch | script | |
| C3 | `match-modeler` in concepts mode, one per team | Sonnet | `designs/<concept>/analysis/`, `designs/points.md` |
| C4 | main session | | `designs/stage2.md` |

About 7 runs per team. C1's two runs can go together, but C2 needs both. `check_concept.py` needs stage 1's `games/<GAME>/limits.json`.

## Rules for the main session

- The rules in `stage1.md` still apply.
- Designers don't see the scorecard, other concepts or each other's notes.
- Give every concept the same shared values. A designer's own speed or accuracy claims don't count.
- `flight.py` works out where a flying piece goes with gravity and a spread of drag. A planned shot that misses goes back to its designer. It can't show grip, jams or bouncing out: those need a bench. Its hit rate starts when the piece leaves the robot, so it doesn't show that the piece gets out.
- `launch.py` checks that the launcher can give the speed and angle `flight.py` takes as given: that something squeezes the piece, the wheel is fast enough, and it pushes the right way. Compare the positions in `launch.json` with the sketch. If it says **NOT CHECKED**, read the designer's sums yourself. A launcher that fails goes back to its designer.
- `check_concept.py` checks the sizes a designer wrote down. Only the 3D layout in stage 3 shows whether the robot really starts inside the limit.
- `check_concept.py` also compares what each motor's job needs with `inventory/motor_specs.csv`. If a part isn't in it, run `parts-researcher` in spec mode, then check again. Don't leave a published figure to a bench test.
- A points estimate that rests on assumed pieces, in `match_model.py`'s output, says so in `stage2.md`.
- If a concept fails its check twice, run it once on the next model up and tell the coach.
- Two concepts that turn out to be the same play: send one back to the scout.

## Finishing

`stage2.md` compares the concepts in one table: the play, average points, motors and servos, and the worst unproven part. It doesn't pick a winner or give scorecard totals: that's stage 3. End with questions for the coach, then stop.
