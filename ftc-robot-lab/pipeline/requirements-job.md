# A requirements list instead of a game

For designing one thing, such as a module or a chassis, from a list of requirements. The stages, the agents and the coach's approvals stay the same. This page says what changes. `<JOB>` takes the place of `<GAME>` in every path: `games/<JOB>/`, `teams/<TEAM>/<JOB>/`.

| In a game | Here |
|---|---|
| `manual.pdf` | `games/<JOB>/requirements.md`: tables of ID, Must or Should, and text |
| Rules, scoring and field facts | `facts/requirements.jsonl`, one line per requirement |
| The match | A day of use: how long, how heavy, who drives, what goes wrong |
| Points | How well it does the job, measured the same way for every design |
| Strategies | Layouts: four that differ in how the job is done, not in size or style |

## Stage 1

| Step | Agent | Model | Writes |
|---|---|---|---|
| Q0 | main session | | `requirements.md` without anything about an existing design, and the brief in the coach's words |
| Q1 | `requirements-reader` | Sonnet | `facts/requirements.jsonl` |
| Q1 | `brief-clerk` | Haiku | `brief.jsonl` |
| Q1 | `parts-researcher` in allowed-parts mode | Sonnet | `teams/<TEAM>/<JOB>/allowed_parts.csv`, and lines in `inventory/motor_specs.csv` |
| | **Check:** `check_requirements.py`, `check_facts.py brief` | script | |
| Q2 | `gap-finder` in requirements mode | Sonnet | `gaps.md` |
| Q2 | `duty-modeler` | Sonnet | `duty.py`, `duty.json`, `duty.md` |
| | **Check:** run `duty.py`: it must give the saved `duty.json` | script | |
| Q3 | `model-checker` on the duty model | Sonnet | `duty_check.md` |
| Q4 | `scorecard-writer` | Sonnet | `scorecard.md`, `weights.json` |
| | **Check:** `score.py` on `weights.json` | script | |
| Q5 | main session | | `stage1.md`, then stop for the coach |

## Rules for the main session

- The rules in `stage1.md` still apply.
- If a design already exists, no agent sees it or hears of it until the scores are in. Take out notes about how it does things. Keep what was learned by measuring, and say so to the coach.
- An existing design can then be scored on the same frozen scorecard, by the same reviewers, as one more entry. Reviewers aren't told which one it is.
- `scope` says what this job covers: `now`, `later` for another part of the product, or `process` for how the work is done. A `later` requirement can still limit this job, such as the space it leaves.
- Every `must` in scope is a gate. Every `should` in scope counts on the scorecard.
