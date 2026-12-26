# FTC robot lab

**End goal:** a complete FTC robot that suits one game and one team's brief: full CAD, print files, bill of materials, assembly steps and the Java that runs it.

**Where things go**

- `games/<GAME>/`: facts about the game. The same for every team, so nothing about a team goes here.
- `teams/<TEAM>/`: one team's `brief.md`, and its parts. Reused from game to game.
- `teams/<TEAM>/<GAME>/`: that team's work on that game, including `designs/`.
- `inventory/kits/`: what's in each kit you can buy.
- `inventory/library.csv`: where to download vendors' models and drawings. `scripts/library.py` puts the files in `inventory/library/`, which Git ignores because they're the vendors'. Sizes taken from them go in `inventory/dimensions.csv`.
- `inventory/motor_specs.csv`: how fast and strong each motor and servo is, from its vendor. `scripts/check_concept.py` compares every job with it.

**The brief** is what the team wants, in its own words. Its limits are as firm as the game rules, and its wishes count on the scorecard. It beats anything in this file. Every design and review agent from stage 2 on reads `brief.jsonl`.

"The coach" means whoever is running the session. Write anything meant for students to suit the team in the brief: short and plain if it doesn't say.

## Stages

The coach approves each stage before the next one starts. Finish a stage, report, and stop.

1. **Understand the game.** Scoring, limits, geometry, what a strong match looks like.
2. **Concepts.** Three or four robots that differ in strategy, not just in shape. Words, rough sketches and numbers. No CAD.
3. **Kill round.** Reviewers attack every concept. The coach picks one.
4. **Riskiest mechanism first.** CAD, print and physically test it alone. Real test data comes from the coach.
5. **Full robot.** CAD, analysis where it matters, print files, bill of materials, assembly steps.
6. **Robot code.** Java for the FTC SDK, compiled and tested on a pretend robot. Tuning needs the real one.
7. **Report and tidying.** A 2 to 3 page PDF of how it went. Then everything but the chosen robot is deleted; Git keeps it.

## Agents do the work

- Use an agent for almost every step. The main session starts agents, passes files between them, runs checks and talks to the coach.
- Agents and scripts must work for any game. Anything about one game or team goes in its own folder.
- Use the cheapest model that passes its checks: Haiku, then Sonnet, then Opus.
- In OpenCode, those names mean the small, medium and large models, and each agent's model is already set. For figure mode and report mode, use `fact-checker-figures`. To give an agent a second round, pass its `task_id`.
- The stages are described in `pipeline/stage1.md` to `stage7.md`.
- Start every agent's description with its stage and team, like `S4 rookie: launcher CAD`, or `S1: read the manual` for shared work. `scripts/tokens.py` sorts the token count by it.

## Running a kill round

- Use `rules-inspector`, `mechanism-skeptic` and `drive-coach`. Run them in parallel, one concept per run.
- Give each reviewer the concept file, the game folder, and the team's `brief.jsonl` and `parts.csv`. Don't pass on the designer's reasoning, your own opinion or another reviewer's notes.
- Tell the coach how many agent runs a round will take before starting it.
- Each review is saved unedited in `teams/<TEAM>/<GAME>/designs/<concept>/reviews/`. Then summarize where the reviewers disagree.
- Reviewers agreeing is weak evidence, since they are similar models with similar blind spots.
- One folder per concept, `teams/<TEAM>/<GAME>/designs/<concept>/`: `concept.md` (what reviewers see), `notes.md` (the designer's reasoning, not for reviewers), `reviews/`, `analysis/`, `cad/`.
- `structures` and `assembly` need CAD. Don't run them before stage 4.

## Rules

- **Never invent** part specs, dimensions, rule text or test results. Use the team's parts list, the manual or a vendor page, and say which.
- Mark every number as **measured**, **sourced** (with the source) or **assumed**.
- Cite rule numbers. If the manual is silent, say so.
- If a script can check it, a script decides. No agent can overrule a failed check.
- Don't look for `results/`, and don't search the web for this game's robots, strategies or scores. Web searches for vendor part specs are fine.
- If you recognize a game from training, say so. Don't pass memory off as analysis.

## Design conventions

- CAD in Python with build123d. Export STEP for CAD and 3MF or STL for printing.
- Millimetres. X right, Y forward, Z up, Z = 0 on the field tiles.
- Unless the brief says otherwise: print the structure, brackets, hoods and intakes, and buy the motors, shafts, bearings, wheels and fasteners.
- Printed parts should print without supports: overhangs at least 30 degrees from horizontal.
- Printers, machines and materials come from the brief.
- Robot code follows `pipeline/code-format.md`, and `scripts/code.py` checks it.
