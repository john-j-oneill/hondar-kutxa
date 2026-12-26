# points.md — stage 2 CONCEPTS: match-model output, updated for the current concept files

Team rookie, game biobuzz. Written by the match-modeler in CONCEPTS mode (update). **hive-tips, residue-park and
flower-claim** were rebuilt from their current `concept.md`, `concept.json`, `layout.md` and `flight.json`, with the
shared values in `action_values.json` (now with `turn_s`, `repark_s`, and the actions `turn_pair` and
`repark_after_tip`). **garden-herd is unchanged from the previous run**: its row, its alternative and its bullet are
copied as they were.

Every number is `scripts/match_model.py` output: exit 0 on all six concept model runs (no case over time, no parameter
marked **NOT USED**). `scripts/flight.py` exits 1 on all three flight files (see Flight findings below). The hit rate
is the flight.py result for each concept's own shot, as the match-modeler instructions say. The scorecard's C2
setting (`hit_rate` 0.5) is run as a labelled second result, not the main case (see the conflict below).

Each total is an **average over many matches played that way**; "low" is the pessimistic case (largest times,
smallest rates), not a worst bound on one match. Partner robot does nothing in every model.

## All concepts — main case (flight.py hit rates)

| Concept | Plan the model prices (actions → seconds / points) | Low | Mid | High | Gaps its points rest on |
|---|---|---|---|---|---|
| **hive-tips** | AUTO leave (leave_s / 3); fire the 4 pre-loads from the tail-to-wall spot (drive_s+align_s+score_s / 0, no turn); TELEOP trips of collect, two 180° turns, drive, align, fire 4, return (n_cycles × (collect_s + 2·turn_s + drive_s + align_s + score_s + return_s) / tips_k × 20), with time kept for one re-park; re-park after a TIP (repark_s, only when a TIP happens); CELL residue (0 / remaining × 2); CELL give-up (0 / −min(tips_k,1) × 6). Mid case: 2 trips, 12 POLLEN gathered, landed 8.2 (threshold 8), one TIP | **7.6** | **17.3** | **61.0** | hit rate from flight.py (low 0.29, mid 0.68, high 1.00; swing 15.0); #1 first-TIP threshold (swing 8.0); #6 FLOWER pull-out (supply: 4 pre-loads + 16 staged); #8 whether landed balls stay in the CELL |
| **residue-park** | AUTO leave (leave_s / 3); one launch-spot visit firing the 4 pre-loads (drive_s+align_s+score_s / tips_k × 20, tips_k = 0 in every case); CELL residue (0 / remaining × 2); CELL give-up (0 / −0); PARK + hold after the 4th shot (park_s+hold_s / 5). No turn in its route | **10.6** | **13.4** | **15.9** | hit rate from flight.py (low 0.32, mid 0.68, high 0.99; swing 5.4): #8/#5, whether balls enter and stay in the tilted CELL. Never reaches a TIP in any case |
| **flower-claim** | AUTO leave (leave_s / 3); one claim trip in the last 60 s: LZ NECTAR capture (collect_s), drive to the FLOWER (drive_s), seat, release, place (place_s) / hit_rate × 1 × 2 = 1.6 at mid. One NECTAR per trip, one trip (N2 removed); the 3 pre-loads stay controlled and are not placed. No PARK, no CELL, nothing in a FLOWER before the last 60 s | **4.6** | **4.6** | **4.6** | seat hit rate from flight.py, 0.82 at every drag (the drop is the same at every drag; x error 0.07 in assumed), a rate for a stand flight.py flags as 1.5 in too close; ownership of the FLOWER (#4, contested, not a probability in the model) |
| **garden-herd** | AUTO leave (leave_s / 3); one GARDEN pass of 4 (herd_s / garden_share×4×1) | **4.6** | **5.8** | **6.6** | The gaps.md GARDEN-share range alone (swing 2.0 = the whole spread). Never rests on #1/#5/#6/#8 |

Free alliance points, listed separately and **not credited to any robot**: own GARDEN 4 staged POLLEN = 4 (score-08 ×
score-56), kept by residue-park, flower-claim and garden-herd (hive never moves) and by hive-tips when no TIP happens.
CELL nectar 6 (score-16 × score-53) is **given up by hive-tips exactly when a TIP happens** (the −6 step; the mid case
has one TIP, so −6 is in its mid total); kept by residue-park and flower-claim.

## Second result, labelled: the shared hit rate (0.5 / 0.75 / 0.9)

Same plans and same files, with `hit_rate` taken from `action_values.json` instead of flight.py. Labelled
`match_model_shared_hit.json` in each concept's `analysis/` folder. This is the scorecard's C2 setting (`hit_rate` 0.5).

| Concept | Low | Mid | High | Main case (flight.py) low / mid / high |
|---|---|---|---|---|
| hive-tips | 11.0 | 19.0 | 57.0 | 7.6 / 17.3 / 61.0 |
| residue-park | 12.0 | 14.0 | 15.2 | 10.6 / 13.4 / 15.9 |
| flower-claim | 4.0 | 4.5 | 4.8 | 4.6 / 4.6 / 4.6 |

What the choice changes: hive-tips is the concept it moves most. At 0.5 it reaches 11.0 in the pessimistic case
instead of 7.6, because 0.5 lands more balls than flight.py's 0.29 at the same planned route. At the mid case the
shared 0.75 is higher than flight.py's 0.68, which gives 19.0 against 17.3; both have one TIP. Residue-park moves
little (its one trip never reaches a TIP). Flower-claim barely moves.

## Labelled alternatives (not main cases, not scored here)

| File | What it adds | Low / Mid / High | Why it is not the main case |
|---|---|---|---|
| `garden-herd/analysis/match_model_alt_deterministic_drop.json` | The concept's own claim that its gravity drop is deterministic (share = 1.0) | 7.0 / 7.0 / 7.0 | A designer accuracy claim; drop scatter and X-park tolerance are unmeasured, and gaps.md hands the 0.4/0.7/0.9 range to every team identically (scorecard rule 1) |
| `flower-claim/analysis/match_model_alt_bottom_bonus.json` | **stale**: written for the previous four-element claim plan, not rerun | not run | Its plan is no longer the concept's plan. Kept, not updated |

## What a concept can't do that its plan needs

- **hive-tips** needs 12 POLLEN gathered in one match for its mid-case TIP (4 pre-loads + 2 trips × 4), and the
  mid case has only 2 trips in 120 s after the turns and the re-park are paid. Its supply depends on gaps #6 (FLOWER
  POLLEN pulling out at all). The lift can also hold balls beyond the magazine's 4 (mechanism review, finding 1);
  the model counts 4 per trip, as the rules limit (match-51), and books no extra.
- **residue-park** cannot recover a bounce-out: supply is one-shot (4 pre-loads), gaps #8 gives no range, and a
  missed ball is counted nowhere. Its first TIP needs 8 landed in the mid case and it lands 2.7, so no TIP
  occurs in any case the shared or flight.py rates allow.
- **flower-claim** has one trip, one element, and no second source of supply in its plan. Its single 2-point element
  rests on the seat (the mechanism review finds 8 to 26 % first-try seats without a chamfer), on the own-colour
  driver placing a NECTAR on the LZ tile each trip (assumed), and on ownership (#4), which the model books as
  the shared place_in_flower does and does not price.
  any other place, and its recovery nudges are unscheduled (no guaranteed count). A ball that misses
  the 2 in band is worth nothing where it ends up and is counted nowhere.
- **garden-herd** cannot push more than 4 per pass (match-51 cap = `max_control`), cannot score in

## Flight findings (scripts/flight.py, exit 1 on all three)

- **hive-tips**, shot "CELL at the hood angle" (228 in/s planned, 68°, tail to wall): the planned speed misses at
  the most drag (and the script reports it), so the hit rate uses the speed tuned to the piece, 232 in/s.
- **residue-park**, shot "preset 70, trim 0 (236 in/s)": the planned speed misses at the least and the most drag at the
  design spot. The hit rate uses the tuned speed, 238 in/s. The script also reports misses for every other trim and
  preset.
- **flower-claim**, shot "N1 drop, head seated on the FLOWER backstop": the script reports the robot 1.5 in too close to
  the target. The 0.82 hit rate is for that stand; it may not be reachable.

## Conflicts reported

1. **Hit rate (scorecard C2 vs match-modeler instructions).** scorecard.md §3 C2 defines the pessimistic run as
   `hit_rate` 0.5. The match-modeler instructions say to use flight.py's hit rates. Main case: flight.py (instructions).
   Second result: shared 0.5/0.75/0.9 (scorecard). The two give different C2 numbers for hive-tips (7.6 vs 11.0).
2. **Turns.** The shared values had no turn. Added `turn_s` (3/2/1 s per 180°) and the actions `turn_pair` and
   `repark_after_tip` (repark_s 12/8/5 s). `turn_s` and `repark_s` are used only by hive-tips, which is the only concept
   that turns or re-parks. The designer's own turn time (1.3 s per 180°) is not used.

## Decisions recorded (this update)

1. hive-tips is priced as the route in its current concept.md: fire the 4 pre-loads first (no FLOWER trip), then trips.
   The stage 1 cycle template has no turns; this update adds them through `turn_s`, not by changing the template.
2. Time for one re-park is reserved in every hive-tips trip count, and charged only when a TIP happens. The plan
   fits in 120 s in every case.
3. flower-claim books one element per trip (nectar_per_trip = 1, trips = 1) and multiplies its points by the hit
   rate. The shared place_in_flower action books four elements, which this plan does not place.
4. Ownership stays binary and unpriced (action_values.md decision 1). flower-claim's trip is the whole field route.
5. Free points are never credited to a robot; give-ups are subtracted as negative steps (hive-tips, when a TIP happens).

## Not here, by design

No scorecard totals and no winner: `designs/scores_model.md` and `scripts/score.py` belong to stage 3 scorecard mode.
This file gives the model output only, so every concept is judged on the same numbers.
