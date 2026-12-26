# points.md — stage 2 CONCEPTS: match-model output, after the model check

Team rookie, game biobuzz. Rebuilt for **hive-tips, residue-park and flower-claim** from their current concept files and
the model check (`designs/points_check.md`, P1–P10). The **garden-herd** row, alternative and bullet are unchanged.

Every number is `scripts/match_model.py` output: exit 0 on all seven runs (six main and shared-rate runs, plus the
hive-tips alternative). Each total is an average over many matches; "low" is the pessimistic case (largest times, smallest
rates). Partner robot does nothing in every model.

## What changed since the last version (all concepts alike)

- **Whole-ball payouts use the chance that enough balls land**, not the average count against a threshold. A TIP is
  booked with P(landed ≥ threshold) for X ~ Binomial(gathered, hit rate), exact (checker P2, P10). `tip_chance_1..3` per case
  give the chance of the 1st, 2nd and 3rd TIP threshold. The expected CELL residue and the −6 give-up follow from the same
  chances. Residue-park's high case is now 0.96 (all 4 land), not 0.
- **Re-park after every TIP** (checker P1): charged `repark_s` × expected TIPs. The trip count is the largest count whose
  expected time, with those re-parks, fits 120 s (`trips` per case, set by `scratch/build2.py`; the script checks the time).
  At high this gives 3 trips, not 4 (the old model charged one re-park for all TIPs).
- **PARK added where the rules allow and the case's time allows** (checker P5–P8):
  - AUTO PARK is one AUTO move with LEAVE (30 / 19 / 10 s, which fits every case) in all three concepts. Both score
    (score-48 and score-49 are separate rows). The robot must end partly in the zone and not touching the wall; the zone is
    11 in deep, so this is assumed possible and not tested.
  - TELEOP PARK where the time left allows: flower-claim (mid and high, inside the last 60 s), hive-tips (high only). Off
    where no time is left. The concepts' texts say "no PARK"; the models now add it where time allows, and the concept files
    have not been changed to say so.
- **Bottom NECTAR Bonus** added to flower-claim (checker P3). Its one NECTAR is both TOP and BOTTOM (score-41).
- **Flower pieces** (checker P4): 4 pre-loads, 1 sent in the staging drop, 3 held, so 4 controlled at the peak, not 5.
- **Hit rate:** main case is flight.py's rate for each concept's own shot (instructions). The shared 0.5 / 0.75 / 0.9 is the
  labelled second result. The scorecard's C2 pins 0.5; see `designs/scores_model.md` §1.

## All concepts — main case (flight.py hit rates)

| Concept | Plan the model prices (actions → seconds / points) | Low | Mid | High | Rests on |
|---|---|---|---|---|---|
| **hive-tips** | AUTO leave + park, one move (30 / 19 / 10 s → 3 + 5); fire the 4 pre-loads from the tail-to-wall spot (drive + align + score / 0); trips per case 1 / 2 / 3 (collect, two 180° turns, drive, align, fire 4, return; 42 s per trip at mid); TIP (20 × expected TIPs); CELL residue (2 × expected balls left in the CELL); CELL give-up (−6 × chance of at least one TIP); TELEOP PARK at high only (10 s, time left 21 s); re-park per expected TIP (repark_s × E_tips, 0 points) | **12.6** | **23.0** | **57.0** | #1, #5, #6, #8 (§C3 in scores_model) |
| **residue-park** | AUTO leave + park, one move (8 points); one launch-spot visit firing the 4 pre-loads (drive + align + score / 0); CELL: 20 × P(all 4 land at the threshold) at high, plus 2 × expected balls that land and stay, minus 6 × TIP chance; TELEOP PARK (drive to zone, hold: 5) | **15.6** | **18.4** | **26.7** | #8, #5; #1 at high only |
| **flower-claim** (fails R105, comparison only) | AUTO leave + park, one move (8); staging drop of one pre-load (robot only); one claim trip in the last 60 s: capture, drive, seat, release (2 × hit rate); Bottom NECTAR Bonus (5 × hit rate); TELEOP PARK where 60 s minus the claim allows it (mid, high; not low) | **13.7** | **18.7** | **18.7** | #4, #7, the seat (mechanism review); ownership unpriced |
| **garden-herd** | (unchanged from the previous run) | **4.6** | **5.8** | **6.6** | (unchanged) |

Free alliance points, listed separately and **not credited to any robot**: own GARDEN 4 staged POLLEN (score-08 × score-56),
kept by residue-park, flower-claim and garden-herd, and by hive-tips when no TIP happens. CELL nectar 6 (score-16 ×
score-53): **given up by hive-tips with the chance of a TIP** (the −6 step), kept by residue-park and flower-claim.

## Second result, labelled: the shared hit rate (0.5 / 0.75 / 0.9)

Same plans, with `hit_rate` from `action_values.json`. Labelled `match_model_shared_hit.json`.

| Concept | Low | Mid | High | Main case low / mid / high |
|---|---|---|---|---|
| hive-tips | 16.0 | 24.3 | 53.8 | 12.6 / 23.0 / 57.0 |
| residue-park | 17.0 | 19.0 | 24.1 | 15.6 / 18.4 / 26.7 |
| flower-claim | 11.5 | 18.2 | 19.3 | 13.7 / 18.7 / 18.7 |

## Labelled alternative, not scored: hive-tips with one trip fewer for a TELEOP PARK

`designs/hive-tips/analysis/match_model_alt_park.json`. One trip fewer in every case; TELEOP PARK where the time then allows.

| | Low | Mid | High |
|---|---|---|---|
| hive-tips main | 12.6 | 23.0 | 57.0 |
| hive-tips alternative (one trip fewer, park) | **15.3** | **23.8** | 49.0 |

Parking instead of a trip scores more at low and mid, and less at high. Not the main case, because the instructions keep
the scoring trips. flower-claim has no such alternative (its one trip is its only field route). residue-park has no trips to
trade.

## Labelled alternative, garden-herd (unchanged)

| File | What it adds | Low / Mid / High | Why it is not the main case |
|---|---|---|---|
| `garden-herd/analysis/match_model_alt_deterministic_drop.json` | The concept's own claim that its gravity drop is deterministic (share = 1.0) | 7.0 / 7.0 / 7.0 | A designer accuracy claim; drop scatter and X-park tolerance are unmeasured, and gaps.md hands the 0.4/0.7/0.9 range to every team identically (scorecard rule 1) |

## What a concept can't do that its plan needs

- **hive-tips** needs 12 POLLEN gathered for its mid-case TIP chance of 0.67 (4 pre-loads + 2 trips × 4), and 8 for the first TIP at 100 % landing.
  Its supply depends on gaps #6 (FLOWER POLLEN pulling out at all). The lift can also hold balls beyond the magazine's 4
  (mechanism review, finding 1); the model counts 4 per trip (match-51) and books no extra.
- **residue-park** cannot reach a mid or low TIP: 4 balls against a threshold of 8 (mid) or 15 (low). Its only TIP chance is
  at high, 0.96 with the flight.py rate. Supply is one-shot; a missed ball is counted nowhere.
- **flower-claim** has one trip, one element, and no second source of supply in its plan. Its points rest on the seat (the
  mechanism review finds 8 to 26 % first-try seats without a chamfer), the own-colour driver placing a NECTAR on the LZ tile
  each trip (assumed), and ownership (#4), which is not priced as a probability.
- **garden-herd** cannot push more than 4 per pass (match-51 cap = `max_control`), cannot score in

## Flight findings (scripts/flight.py, exit 1 on all three; unchanged)

- **hive-tips**, shot "CELL at the hood angle" (228 in/s planned, 68°, tail to wall): the planned speed misses at the most drag
  (the script reports it), so the hit rate uses the speed tuned to the piece, 232 in/s.
- **residue-park**, shot "preset 70, trim 0 (236 in/s)": the planned speed misses at least and most drag at the design spot.
  The hit rate uses the tuned speed, 238 in/s.
- **flower-claim**, shot "N1 drop, head seated on the FLOWER backstop": the script reports the robot 1.5 in too close to the
  target. The 0.82 rate is for that stand and may not be reachable.

## Decisions and conflicts

1. **Hit rate (scorecard C2 vs instructions).** Main case: flight.py (instructions). C2 is scored on the scorecard's 0.5
   (`scores_model.md` §1). The two give different C2 numbers for hive-tips in the table above.
2. **Turns and re-parks.** `turn_s` (3 / 2 / 1 s per 180°) and `repark_s` (12 / 8 / 5 s) are used by hive-tips only.
   The stage 1 cycle template is unchanged.
3. **Flower bottom bonus.** Included in the main case. gaps.md (Minor) says the bottom wording can read as one winner per
   colour; if so it is worth less. Ownership is not a probability, as in the shared values.
4. **Stale files removed:** `flower-claim/analysis/match_model_alt_bottom_bonus.json` (its bonus is now in the main case).
   The old `match_model_notes.md` files in the three analysis folders describe earlier plans and are not rewritten.

## Not here, by design

No scorecard totals and no winner: `designs/scores_model.md` and `scripts/score.py` belong to stage 3 scorecard mode.
