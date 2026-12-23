# Stage 1: understand the game

Works for any game. Needs `games/<GAME>/manual.pdf`, `games/<GAME>/brief.md` and poppler (`pdftotext`, `pdftoppm`).

The main session starts agents, runs the checks and talks to the coach. It doesn't read the manual or do the analysis.

| Step | Agent | Model | Writes (in `games/<GAME>/`) |
|---|---|---|---|
| 1 | `manual-indexer` | Haiku | `manual/`, including `reading_plan.json` |
| 1 | `brief-clerk` | Haiku | `brief.jsonl` |
| 1 | `memory-witness` | Sonnet | `memory.md` |
| 2 | `rules-reader`: scoring, match and robot, one run each | Sonnet | `facts/scoring.jsonl`, `match.jsonl`, `robot.jsonl` |
| 2 | `field-surveyor` | Sonnet | `facts/field.jsonl`, `field.md` |
| | **Check:** `check_facts.py quotes`, `coverage`, `blind` | script | `checks/figure_questions.jsonl` |
| 3 | `fact-checker` in text mode | Haiku | `checks/text_report.jsonl` |
| 3 | `fact-checker` in figure mode | **Sonnet** (override) | `checks/figure_answers.jsonl` |
| | **Check:** `check_facts.py compare` | script | |
| 4 | `gap-finder` | Sonnet | `gaps.md` |
| 4 | `inventory-clerk` | Haiku | `inventory_check.md` |
| 5 | `match-modeler` | Sonnet | `match_model.json`, `match_model_simple.json`, `match_model.md` |
| 6 | `scorecard-writer` | Sonnet | `scorecard.md` |
| 7 | main session | | `stage1.md` |

That's 13 agent runs, plus any repeats. Agents in the same step can run at the same time.

## The brief

`brief.md` is what the coach wants, in the coach's own words. If the start prompt includes a brief, save it there word for word. If there's no brief, ask for one: it can be a single sentence.

`brief-clerk` sorts it into limits (`must`), wishes (`prefer`), background (`context`) and questions (`unclear`). Run `check_facts.py brief` afterwards, and take the `unclear` lines to the coach straight away.

| Who | What they do with it |
|---|---|
| `inventory-clerk` | Designs to the tightest of the rules, the brief and the parts we have |
| `match-modeler` | Sets times that suit the team |
| `scorecard-writer` | Makes limits into gates, and wishes into scored criteria |
| Stage 2 onward | Every designer and reviewer reads `brief.jsonl`. A concept that breaks a `must` fails. |
| `rules-reader`, `field-surveyor`, `fact-checker`, `gap-finder` | **Never see it.** The facts are the same whatever we want. |

If the brief changes, rerun only `brief-clerk`, `inventory-clerk`, `match-modeler` and `scorecard-writer`, then anything after stage 1.

## Rules for the main session

- Give each agent the game folder, its topic or mode, and nothing else, except where the brief table above says so. No hints, opinions or other agents' replies.
- `memory-witness` gets only the game's name, its season and the file to write. No other agent is given `memory.md`.
- When a check fails, send the failed lines back to the agent that wrote the facts. If it fails twice on the same thing, run it once on the next model up, and tell the coach.
- When two readers disagree about a figure, get a third reading. Don't pick one yourself.
- Don't start step 4 until the checks pass or the remaining problems are listed for the coach.

## Finishing

`stage1.md` is a short summary built from the files above, with links to them. It keeps memory separate from analysis, lists checks that failed, and ends with the questions for the coach. Then stop.

## What the checks can't catch

- `quotes` proves a quote is on the page, not that it was understood.
- `coverage` counts rules, not whether everything inside a rule was used.
- A fact nobody wrote down can't be checked. Unnumbered sections aren't covered by a script.
- Figure mode is told not to look at the first reader's answers. Nothing physically stops it.
