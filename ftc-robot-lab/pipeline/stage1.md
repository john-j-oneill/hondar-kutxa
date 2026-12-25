# Stage 1: understand the game and the team

Works for any game and any team. Needs `games/<GAME>/manual.pdf`, `teams/<TEAM>/brief.md` and poppler (`pdftotext`, `pdftoppm`).

The main session starts agents, runs the checks and talks to the coach. It doesn't read the manual or do the analysis.

## Part A: the game (about 11 runs, once per game)

Skip this if it's already done for this game. Files go in `games/<GAME>/`.

| Step | Agent | Model | Writes |
|---|---|---|---|
| A1 | `manual-indexer` | Haiku | `manual/`, including `reading_plan.json` |
| A1 | `memory-witness` | Sonnet | `memory.md` |
| A2 | `rules-reader`: scoring, match and robot, one run each | Sonnet | `facts/scoring.jsonl`, `match.jsonl`, `robot.jsonl` |
| A2 | `field-surveyor` | Sonnet | `facts/field.jsonl`, `field.md` |
| | **Check:** `check_facts.py quotes`, `coverage`, `blind` | script | `checks/figure_questions.jsonl` |
| A3 | `fact-checker` in text mode, one run per 100-200 facts | Haiku | `checks/text_<file>.jsonl` |
| A3 | `fact-checker` in figure mode | **Sonnet** (override) | `checks/figure_answers.jsonl` |
| | **Check:** `check_facts.py compare` | script | |
| A4 | `gap-finder` | Sonnet | `gaps.md`, `limits.json` |
| | **Check:** `check_facts.py limits` | script | |

## Part B: the team (5 runs, once per team)

B1 can run alongside part A. The rest need part A finished. B1 files go in `teams/<TEAM>/`, the others in `teams/<TEAM>/<GAME>/`.

| Step | Agent | Model | Writes |
|---|---|---|---|
| B1 | `brief-clerk` | Haiku | `brief.jsonl`, and `parts.csv` by script |
| | `parts-researcher`, only for a kit with no list yet | Sonnet | `inventory/kits/<kit>.csv` |
| | **Check:** `check_facts.py brief`, then `build_parts.py` again if a kit was added | script | |
| B2 | `inventory-clerk` | Haiku | `inventory_check.md` |
| B2 | `match-modeler` | Sonnet | `match_model.json`, `match_model_simple.json`, `match_model.md` |
| | **Check:** `match_model.py` on both models | script | |
| B2 | `model-checker` | Sonnet | `match_model_check.md` |
| B3 | `scorecard-writer` | Sonnet | `scorecard.md`, `weights.json` |
| | **Check:** `score.py` on `weights.json`, and the same weights in `scorecard.md` | script, main session | |
| B4 | main session | | `stage1.md` |

## The brief

If the start prompt includes a brief, save it as `teams/<TEAM>/brief.md`, word for word. If there's no brief, ask for one: a single sentence will do. Take the clerk's questions to the coach straight away.

| Kind | Example | What it does |
|---|---|---|
| `goal` | "make the playoffs" | Sets the scorecard weights |
| `must` | "6 wheels max" | A concept that breaks it is out |
| `prefer` | "if possible" | Earns points on the scorecard |
| `have` | "we own 12 wheels" | Goes in the parts list. It isn't a limit. |
| `context` | "rookies", "we have a printer" | Sets realistic times and how parts get made |
| `unclear` | | Becomes a question |

Part A agents never see a brief, because the facts are the same whoever is asking. If a brief changes, rerun part B only.

## Rules for the main session

- Give each agent its folders, its topic or mode, and nothing else. No hints, opinions or other agents' replies.
- Don't show one team's work to another team's agents. Don't open other teams' results or earlier runs yourself, in folders or in git history.
- Agents running at the same time share one scratch folder. Give each its own subfolder in its prompt.
- `memory-witness` gets only the game's name, its season and the file to write. No other agent is given `memory.md`.
- When a check fails, send the failed lines back to the agent that wrote them. Ask it to look through its other facts for the same kind of mistake: the checker finds some, not all. Then have the checker recheck every corrected fact, so its report isn't out of date. If it fails twice on the same thing, run it once on the next model up, and tell the coach.
- When two readers disagree about a figure, get a third reading. Don't pick one yourself.
- Run the checks in the tables yourself, even if the agent says it ran them. If the coach changes a weight, change it in `scorecard.md` and `weights.json`, then check again.
- Send `model-checker`'s problems back to `match-modeler`, then have `model-checker` look again. Start B3 only when it finds nothing, or the rest is listed for the coach.
- Don't start A4 or B2 until the checks pass or the remaining problems are listed for the coach.

## Finishing

`stage1.md` is a short summary built from the files above, with links to them. It keeps memory separate from analysis, lists checks that failed, and ends with the questions for the coach. Then stop.

## What the checks can't catch

- `quotes` proves a quote is on the page, not that it was understood.
- `coverage` counts rules, not whether everything inside a rule was used.
- A fact nobody wrote down can't be checked. Unnumbered sections aren't covered by a script.
- Figure mode is told not to look at the first reader's answers. Nothing physically stops it.
- The text checker misses some mistakes, mostly a penalty without its condition, or advice written as a ban. Asking the author to look for more of the same finds others.
- Agents may be able to see parts of the main session's conversation. Keeping them apart is an instruction, not a barrier. Read an agent's log when its independence matters.
