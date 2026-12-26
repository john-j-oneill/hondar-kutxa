# Stage 3: kill round and scoring

Independent reviewers try to knock out each concept, then the frozen scorecard scores what's left. Needs a finished stage 2 that the coach has seen.

| Step | Agent | Model | Writes |
|---|---|---|---|
| K1 | `rules-inspector`, one per concept | Sonnet | `designs/<concept>/reviews/rules.md` |
| K1 | `mechanism-skeptic`, one per concept | Sonnet | `designs/<concept>/reviews/mechanism.md` |
| K1 | `drive-coach`, one per concept | Sonnet | `designs/<concept>/reviews/driving.md`, with the scorecard counts that are its job |
| K1 | `parts-researcher` in price mode, one per team | Sonnet | `teams/<TEAM>/<GAME>/prices.csv` |
| K1 | `match-modeler` in scorecard mode, one per team | Sonnet | any model files the scorecard still needs, `designs/scores_model.md` |
| K2 | each concept's designer, one round | Sonnet | fixed concept files, "Changes after review" |
| K3 | `layout-modeler`, one per concept | Sonnet | `layout.json`, `layout.md`; `scripts/layout.py` checks them, `scripts/layout_view.py` makes one viewer page |
| K4 | the same reviewers and `match-modeler` | Sonnet | updated reviews, model files and `scores_model.md` |
| K5 | main session | | `designs/stage3.md` |

K1's runs can all go together.

## Rules for the main session

- The rules in `stage1.md` and `stage2.md` still apply.
- **Don't tip the scales.** Nobody but the brief, the manual and the numbers speaks for or against a play. If the coach mentions what works in real matches, keep it out of every file and prompt until the scores are in, unless they ask for it to count.
- Reviewers don't see `notes.md` or other reviews.
- The scorecard is frozen. If it turns out to be wrong or unclear, tell the coach; don't adjust it to fit a result.
- Check a "fail" or "kill" against the page or the numbers before acting on it. A fixable fault goes back to the concept's designer once, then the reviewer who found it rechecks.
- If a reviewer says a motor or servo figure is missing, have `parts-researcher` look it up in spec mode. The reviewer rechecks before the scores go in.
- A missing price or detail is reported as missing. Score the rest and show how far the total could move.
- Put the scores in `designs/scores.json` and add them with `scripts/score.py`. It stops if the weights differ from `weights.json`. Show each criterion's score, and use its `what_if` list for the close calls.

## Finishing

`stage3.md` gives the gates, the score table, what almost killed each concept, close calls by the scorecard's rule, and the best idea to keep from each loser. End with a recommendation and questions for the coach, then stop.
