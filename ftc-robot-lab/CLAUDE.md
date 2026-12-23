# FTC robot lab

**End goal:** a complete FTC robot for the game in `games/<GAME>/` that fits the coach's brief: full CAD, print files, bill of materials and assembly steps.

**The brief** is `games/<GAME>/brief.md`. Its limits are as firm as the game rules. Its wishes are tie-breakers. It beats anything in this file or `inventory/`. Every design and review agent from stage 2 on reads `brief.jsonl`.

This is a learning project, not a competition entry. The coach is a mechanical engineer. The students are new 6th and 7th graders, so anything written for them should be short and plain.

## Stages

The coach approves each stage before the next one starts. Finish a stage, report, and stop.

1. **Understand the game.** Scoring, limits, geometry, what a strong match looks like.
2. **Concepts.** Three or four robots that differ in strategy, not just in shape. Words, rough sketches and numbers. No CAD.
3. **Kill round.** Reviewers attack every concept. The coach picks one.
4. **Riskiest mechanism first.** CAD, print and physically test it alone. Real test data comes from the coach.
5. **Full robot.** CAD, analysis where it matters, print files, bill of materials, assembly steps.

## Agents do the work

- Use an agent for almost every step. The main session starts agents, passes files between them, runs checks and talks to the coach.
- Agents and scripts must work for any game. Anything about one game goes in `games/<GAME>/`.
- Use the cheapest model that passes its checks: Haiku, then Sonnet, then Opus.
- Stage 1 is described in `pipeline/stage1.md`. Later stages get their own file when we reach them.

## Running a kill round

- Use `strategist`, `rules-inspector` and `drive-coach`. Run them in parallel, one concept per run.
- Give each reviewer the concept file, the game folder and the inventory. Don't pass on the designer's reasoning, your own opinion or another reviewer's notes.
- Tell the coach how many agent runs a round will take before starting it.
- Save each review unedited in `designs/<concept>/reviews/`. Then summarize where the reviewers disagree.
- Reviewers agreeing is weak evidence, since they are similar models with similar blind spots.
- One folder per concept, `designs/<concept>/`: `concept.md` (what reviewers see), `notes.md` (the designer's reasoning, not for reviewers), `reviews/`, `analysis/`, `cad/`.
- `structures` and `assembly` need CAD. Don't run them before stage 4.

## Rules

- **Never invent** part specs, dimensions, rule text or test results. Use the inventory, the manual or a vendor page, and say which.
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
- Shop limits are in `inventory/shop.md`.
