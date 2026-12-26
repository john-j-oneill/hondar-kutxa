# hive-tips — match model notes (stage 2 CONCEPTS)

Model: `match_model.json` in this folder. Run:
`python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips/analysis/match_model.json`
(from the repo root). Every parameter is copied **verbatim** from
`teams/rookie-qwen4-haiku/biobuzz/action_values.json` (shared values, origin provenance kept), so this concept
is priced with exactly the same numbers as every other concept. gaps.md ranges are used exactly as
given: first TIP 15/8/4, later TIPs 21/12/7, hit_rate 0.5/0.75/0.9.

## The plan the model prices

This is the stage 1 full plan, which is what the concept describes:

1. **AUTO — leave_wall** (`leave_s` → `auto_leave_pts`): drive off the perimeter wall, stop clear of
   it. No other AUTO actions; no firing in AUTO (an early TIP flips the up CELL and gives up the free
   6 CELL points with no point gain — score-23 keeps the 20 either way).
2. **TELEOP — cycles** (shared `launch_cycle` route method, verbatim from the action_values
   plan_template): repeat collect (≤ `max_control` = 4 per trip, match-51) → drive → align → shoot →
   return until `n_cycles = min(floor(teleop_s/cycle_s), max_trips)` cycles fit in 120 s. A TIP pays
   (`tips_k*tip_pts`) only when enough balls have **landed** for the gaps #1 threshold; `tips_k` is
   the largest k with `landed ≥ first_tip_pollen + (k−1)*later_tip_pollen`.
3. **cell_residue** (`remaining*cell_left_pts`, 0 s): POLLEN that landed but did not tip stays in the
   up CELL at match end, 2 each (score-53/34/24). Counted in every case.
4. **cell_free_given_up** (−`min(tips_k,1)*cell_free_pts`, 0 s): if the hive tips at all, the alliance
   loses the 3 staged NECTAR's 6 free points (score-16 × score-53); subtracted exactly when that
   happens. If no TIP happens the alliance keeps them — free points, never credited to the robot.

What follows from the design and nothing else: the action set (collect-and-launch only; no PARK, no
GARDEN, no FLOWER claim — the concept's deliberate skips), holds = 4 (geometry-enforced magazine cap
= `max_control`), and the launch geometry (tail-to-wall park ≈ 3.0 ft from the CELL opening's lower
edge, computed in `geometry_checks.py`) which sits inside the shared `drive_s`/`align_s`/`score_s`
legs. The concept's T-minus launcher inhibit (assumed 12–15 s) needs no parameter: it fits inside the
cycle budget and only serves the rest-at-rest assessment (score-24).

## What the points rest on

- **gaps #1** (`first_tip_pollen`/`later_tip_pollen`) — the largest swing in the run (8.0). At the
  pessimistic end (15) two cycles land only 8 balls and no TIP happens; the plan still pays residue.
- **gaps #5/#8** (`hit_rate`, swing 7.6) — landing share behind every tip/residue count.
- **gaps #6** — whether staged FLOWER POLLEN pulls out at all. If not, supply falls from 20 to 4
  pre-loads and `gathered` collapses; the model's `supply` = 20 is the coach-sanctioned assumption.
- Time parameters swing 4.0 each in the mid case (38 s/cycle mid; 60 s pessimistic → only 2 cycles).

## Unpriced / assumed, flagged

- The whole cycle chain is rookie-calibrated **assumed** times (no field testing possible); the brief
  describes no cycle times.
- Residue assumes balls stay put in the tilted CELL (gaps #8: no retention data).
- Spilled balls from earlier TIPs are not counted as supply (gaps #2: do not assume where they land).
- One real match scores most 57 and least 3 + whatever residue survives; a jam that stops every cycle
  leaves LEAVE 3 only (the zero path is outside the average, like every deterministic action here).

## Free points (listed separately, never credited to the robot)

- Own GARDEN 4 staged POLLEN = 4 points (score-08 × score-56): kept — this plan never touches a
  GARDEN.
- CELL nectar 6 points (score-16 × score-53): kept while no TIP happens; **given up** (subtracted,
  step 4) exactly when a TIP happens.

## Partner

Partner robot does nothing in every case. No result here needs the partner. The supply chain uses
only balls that exist at start (4 pre-loads + 16 staged FLOWER POLLEN).
---

## Script output (verbatim, exit 0)

```

## low: 11.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | cycles | 120.0 | 0.0 | 0.00 |
| driver | cell_residue | 0.0 | 8.0 | - |
| driver | cell_free_given_up | 0.0 | 0.0 | - |

auto: 8.0 of 30 s used

driver: 120.0 of 120 s used

## mid: 19.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | cycles | 114.0 | 20.0 | 0.18 |
| driver | cell_residue | 0.0 | 2.0 | - |
| driver | cell_free_given_up | 0.0 | -6.0 | - |

auto: 5.0 of 30 s used

driver: 114.0 of 120 s used

## high: 57.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 3.0 | 3.0 | 1.00 |
| driver | cycles | 115.0 | 60.0 | 0.52 |
| driver | cell_residue | 0.0 | 0.0 | - |
| driver | cell_free_given_up | 0.0 | -6.0 | - |

auto: 3.0 of 30 s used

driver: 115.0 of 120 s used

## What matters most (middle case is 19.0)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| first_tip_pollen | 21.0 | 27.0 | 8.0 | assumed |
| hit_rate | 15.0 | 22.6 | 7.6 | assumed |
| score_s | 15.0 | 19.0 | 4.0 | assumed |
| return_s | 15.0 | 19.0 | 4.0 | assumed |
| drive_s | 15.0 | 19.0 | 4.0 | assumed |
| collect_s | 15.0 | 19.0 | 4.0 | assumed |
| align_s | 15.0 | 19.0 | 4.0 | assumed |
| leave_s | 19.0 | 19.0 | 0.0 | assumed |
| later_tip_pollen | 19.0 | 19.0 | 0.0 | assumed |
```
