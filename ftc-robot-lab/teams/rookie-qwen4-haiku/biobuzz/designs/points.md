# points.md — stage 2 CONCEPTS: match-model output for all four concepts

Team rookie, game biobuzz. Written by the match-modeler in CONCEPTS mode. Every number below is
`scripts/match_model.py` output (exit 0 on all six runs: no case over time, no parameter marked
**NOT USED**); full verbatim tables live in each `designs/<concept>/analysis/match_model_notes.md`.

**Single source of numbers:** every parameter in every model is copied **verbatim** from
`teams/rookie-qwen4-haiku/biobuzz/action_values.json` (shared values; origin provenance kept in each model). The
gaps.md ranges are used exactly as given, identically for every team: first TIP 15/8/4, later TIPs
21/12/7, GARDEN share 0.4/0.7/0.9, FLOWER capacity 5/7/9, hit_rate 0.5/0.75/0.9. No designer's own
speed or accuracy claim enters any main case (scorecard rule 1). Partner robot does nothing in every
model. Each total is an **average over many matches played that way**; "low" is the pessimistic case
(largest times, smallest rates), not a worst bound on one match.

## All concepts — script output, plans used

| Concept | Plan the model prices (actions → seconds / points) | Low | Mid | High | Gaps its points rest on |
|---|---|---|---|---|---|
| **hive-tips** | AUTO leave (leave_s / 3); TELEOP collect-and-launch cycles, shared route method (n_cycles×cycle_s / tips_k×20); CELL residue (0 s / remaining×2); CELL give-up (0 s / −min(tips_k,1)×6) | **11.0** | **19.0** | **57.0** | #1 TIP thresholds (swing 8.0), #5/#8 landing share (swing 7.6), #6 FLOWER pull-out (supply 20 → 4 if it fails) |
| **residue-park** | AUTO leave (leave_s / 3); one launch-spot visit firing the 4 pre-loads (drive_s+align_s+score_s / tips_k×20 — tips_k = 0 in every case); CELL residue (0 s / remaining×2); CELL give-up (0 s / −0); PARK + hold (park_s+hold_s / 5) | **12.0** | **14.0** | **15.2** | #8/#5 only: whether balls enter and stay in the tilted CELL (hit_rate, swing 3.2). Never rests on #1 |
| **flower-claim** | AUTO leave (leave_s / 3); pre-chime staging at the LZ tile (drive_s / 0); post-chime claim trip, 4 elements into one owned FLOWER (drive_s+place_s / min(4,capacity)×2 = 8 flat) | **11.0** | **11.0** | **11.0** | Ownership of the FLOWER (score-39, binary, gaps #4 silent — top unmodelled risk), #7 capacity/perch behaviour, score-36/G410 early-scoring contradiction |
| **garden-herd** | AUTO leave (leave_s / 3); one GARDEN pass of 4 (herd_s / garden_share×4×1) | **4.6** | **5.8** | **6.6** | The gaps.md GARDEN-share range alone (swing 2.0 = the whole spread). Never rests on #1/#5/#6/#8 |

Free alliance points, listed separately and **not credited to any robot** (per the stage 1 rules):
own GARDEN 4 staged POLLEN = 4 (score-08 × score-56) — kept by all four concepts (garden-herd adds
to its strip; displacement risk booked in its notes, not subtracted, because no shared rate exists);
CELL nectar 6 (score-16 × score-53) — kept by residue-park, flower-claim and garden-herd (hive never
moves), and **given up by hive-tips exactly when a TIP happens** (the −6 step above; if no TIP
happens in the low case it is kept, which is why the low total is 11 and not 5).

## Labelled alternatives (not main cases, not scored here)

| File | What it adds | Low / Mid / High | Why it is not the main case |
|---|---|---|---|
| `flower-claim/analysis/match_model_alt_bottom_bonus.json` | Bottom NECTAR Bonus +5 on the claim trip (score-54/38/41: a lone qualifying NECTAR is both TOP and BOTTOM) | 16.0 / 16.0 / 16.0 | Bottom status is contested like ownership (gaps #4), and gaps #3 says assume a bottom NECTAR blocks the POLLEN above it — a trade-off, not free points |
| `garden-herd/analysis/match_model_alt_deterministic_drop.json` | The concept's own claim that its gravity drop is deterministic (share = 1.0) | 7.0 / 7.0 / 7.0 | A designer accuracy claim; drop scatter and X-park tolerance are unmeasured, and gaps.md hands the 0.4/0.7/0.9 range to every team identically (scorecard rule 1) |

## What a concept can't do that its plan needs

- **flower-claim** has no shared parameter for its riskiest physical step: scooping the NECTAR off
  the LZ tile into the crescent nest ("rehearsal required", concept.md). If the scoop fails there is
  no NECTAR, no ownership claim, and the model books neither contingency. It also collects nothing
  from FLOWER bottoms (`collect_s` dropped and stated), so its supply is only what it carries in.
- **residue-park** cannot recover a bounce-out: supply is one-shot (4 pre-loads), gaps #8 forbids
  assuming a bounce-out limit, and a missed ball is counted nowhere. Its "windfall" (4 pre-loads
  tipping the hive at the optimistic threshold) is **not** counted: expected landed 3.6 < 4.
- **garden-herd** cannot push more than 4 per pass (match-51 cap = `max_control`), cannot score in
  any other place, and its recovery nudges are unscheduled (no guaranteed count). A ball that misses
  the 2 in band is worth nothing where it ends up and is counted nowhere.
- **hive-tips** is the only concept whose supply depends on gaps #6 (staged FLOWER POLLEN pulling
  out at all); if pull-out fails, `gathered` collapses to the 4 pre-loads and the model's cycles
  overstate what a real match delivers — the low case (2 cycles, no TIP) is its honest floor.

## Decisions recorded (unattended run — no questions asked)

1. **garden-herd main case uses `garden_share` verbatim** despite the concept's deterministic-drop
   claim: the claim is designer accuracy about an unmeasured mechanism, and scorecard rule 1 bars it
   from the main case. The claim is preserved as the labelled alternative above, so nothing is lost.
2. **flower-claim main case does not count the Bottom NECTAR Bonus**: ownership/bottom status is
   contested (gaps #4) and gaps #3 makes it a trade-off against POLLEN supply. Alternative file books
   it for whoever wants to score it.
3. **Ownership stays binary, not probabilised** (action_values.md decision 1): flower-claim's flat 8
   carries no ownership probability; the contest is flagged as its top unmodelled risk instead.
4. **residue-park keeps the `cell_free_given_up` step even though tips_k = 0 everywhere**: it proves
   the plan never gives up the free 6, and keeps the accounting identical to the shared template.
5. **hive-tips is priced as the stage 1 plan** — its concept.md describes exactly that plan, so the
   main case is the stage 1 route method verbatim (scorecard C1/C2 anchors quote these totals).
6. Free points are never credited to a robot; give-ups are subtracted as negative steps wherever a
   plan causes one (only hive-tips does).

## Not here, by design

No scorecard totals and no winner: `designs/scores_model.md` and `scripts/score.py` belong to stage 3
scorecard mode. This file gives the model output only, so every concept is judged on the same numbers.