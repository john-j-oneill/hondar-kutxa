# Stage 4: riskiest mechanism

Real CAD for the part of each chosen robot most likely to fail, ready to print and test on a bench. Needs the coach's pick from stage 3.

| Step | Agent | Model | Writes |
|---|---|---|---|
| M1 | main session | | picks the mechanism: the one most points depend on, whose failure would sink the robot |
| M1 | `part-measurer`, one per team | Sonnet | real sizes of the bought parts, in `inventory/dimensions.csv`; `teams/<TEAM>/printer.json` if it's missing |
| M2 | `cad-modeler`, one per mechanism | Sonnet | `designs/<concept>/cad/model.py`, `cad.md` |
| M2 | `scripts/cad.py` | | `cad/print/`, `cad/step/`, `report.json`: fit, overlaps, printer size, overhangs, time and filament |
| M3 | `structures`, `assembly` and `mechanism-skeptic` in CAD mode, one each | Sonnet | `cad/reviews/` |
| M4 | the same `cad-modeler`, one round | Sonnet | fixed CAD, with each finding answered in `cad.md` |
| M5 | `test-planner` | Sonnet | `cad/test_plan.md`, `test_results.csv` |
| M6 | main session | | `designs/stage4.md`, one viewer page |

That is six agent runs per mechanism, and one per team to measure parts. M3's three can go together, and M5 can't start before M4.

## Rules for the main session

- The rules in the earlier stage files still apply.
- Tell the modeler exactly where the mechanism starts and stops, and nothing about what you expect.
- Run `scripts/cad.py` yourself after every modeler run, and look at the pictures. "0 problems" means the solids fit. It doesn't mean the mechanism works.
- If the mechanism throws or drops a piece, put the CAD's real exit height and angle in the concept's `flight.json` and run `scripts/flight.py`. If wheels launch it, put the CAD's wheel, backing and path positions in `launch.json` and run `scripts/launch.py`. After the tests, put the measured mass, speed and angle in, marked **measured**.
- Read every `OK` entry in `model.py`. Each must be a real joint.
- Check a serious finding against the CAD or the numbers before sending it back.
- If two reviewers contradict each other, work out the case yourself before the modeler changes anything. Both can be right, at different moments.
- There's one fix round. Anything still open goes in the report, not into a second round.
- Bought parts marked `assumed` go on the list to measure before printing.

## Finishing

`stage4.md` gives, for each mechanism: pictures, what the checks and reviewers found, what's still open, what to print, buy and measure, the cost, and the first test. Then stop. The coach prints and tests it, and fills in `test_results.csv`. Stage 5 starts from those numbers, or from the coach's word to go on without them.
