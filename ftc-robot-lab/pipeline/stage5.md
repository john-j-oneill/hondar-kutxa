# Stage 5: full robot

The rest of the chosen robot in CAD, joined, checked and reviewed as one machine, with everything needed to build it. Needs stage 4's CAD, and its test results or the coach's word to go on without them. One team at a time.

| Step | Agent | Model | Writes (in `designs/<concept>/robot/`) |
|---|---|---|---|
| R1 | `part-measurer`, and `parts-researcher` for prices | Sonnet | real sizes in `inventory/dimensions.csv`, missing prices in `prices.csv` |
| R1b | the stage 4 mechanism's `cad-modeler` | Sonnet | that CAD corrected to R1's real sizes, before anything is built round it |
| R2 | `integrator` | Sonnet | `interfaces.md`, `robot.json`: the modules, and where they meet |
| R3 | `cad-modeler`, one per new module | Sonnet | `<module>/cad/`; `scripts/cad.py` checks each |
| R4 | `scripts/robot.py`, then `integrator` in join mode | Sonnet | `cad/`, `figures.json`, `bom.csv`; `joining.md` says who fixes each clash |
| R5 | `structures`, `assembly`, `mechanism-skeptic`, `rules-inspector`, `drive-coach`, all in robot mode | Sonnet | `reviews/` |
| R6 | the module's `cad-modeler`, one round each | Sonnet | fixed CAD for R4's and R5's findings together |
| R7 | `integrator` in join mode again, then `build-writer` | Sonnet | `joining.md` and `interfaces.md` as fixed; then `build_guide.md`, `software.md` |
| R8 | main session | | `designs/stage5.md`, one viewer page |

With two new modules that is 16 agent runs per robot. R3's runs go together, and so do R5's and R6's.

## Rules for the main session

- The rules in the earlier stage files still apply. Tell the coach how many runs are coming.
- **Real sizes first.** Don't start R3 while the vendor has a model nobody has measured. Ask the coach for the files on the measurer's "please add" list.
- **Two or three new modules.** Each has to be buildable and testable on a bench. The stage 4 mechanism is a module as it stands.
- Read `interfaces.md` before R3. Two modules must never own the same part, bolt pattern or space.
- After R3 and R6, run `scripts/cad.py` on every module and then `scripts/robot.py`. Look at the pictures. A check that passes means the parts fit, not that the robot works.
- If a piece flies, update `flight.json` with the joined robot's exit height and how far it reaches each way, and run `scripts/flight.py`. If a launcher was drawn or moved in this stage, do the same with `launch.json` and `scripts/launch.py`, before R4. `software.md` takes its speeds and places from the result.
- Read every `OK` entry, and every `ok` in `robot.json`.
- If R4 finds a clash that stops the reviewers judging the robot, have it fixed before R5. Otherwise it waits for R6.
- Check a serious finding against the CAD or the numbers before sending it back.
- One fix round. What's still open goes in the report.
- If a brief limit is broken (time, cost, motors, printing), say so at the top of the report.

## Finishing

`stage5.md` gives: pictures, how the robot measures up to the game's limits and to each point of the brief, what the reviewers found, what's still open, what to print, buy and measure, and what the software has to do. Then stop. The coach builds it, or picks the next team.
