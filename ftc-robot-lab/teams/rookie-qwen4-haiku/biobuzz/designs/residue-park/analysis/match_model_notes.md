# residue-park — match model notes (stage 2 CONCEPTS)

Model: `match_model.json` in this folder. Run:
`python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/residue-park/analysis/match_model.json`
(from the repo root). Every parameter is copied **verbatim** from
`teams/rookie-qwen4-haiku/biobuzz/action_values.json`. gaps.md ranges used exactly as given.

## The plan the model prices

1. **AUTO — leave_wall** (`leave_s` → `auto_leave_pts`): timed departure off the wall, then stop and
   hold. No firing in AUTO (strategy fixes AUTO = leave and stop; an early TIP flips the up CELL and
   costs the free CELL points). AUTO PARK deliberately not attempted: at pessimistic shared values a
   combined leave+park needs 38 s > 30 s AUTO (action_values `park_auto` note) — recorded as a coach
   decision, not a claim.
2. **TELEOP — fire_preloads** (`drive_s + align_s + score_s` → `tips_k*tip_pts`): ONE visit to the
   launch spot fires all 4 pre-loads into the up CELL. This is the shared `launch_cycle` route method
   minus `collect_s` and `return_s`: single trip, no FLOWER trips (nothing is collected), parks
   afterwards instead of returning. `gathered = min(max_control, supply)` = 4; `landed =
   gathered*hit_rate`; `tips_k` uses the same gaps #1 threshold method as the shared template, so a
   TIP is booked only if enough balls land for it.
3. **cell_residue** (`remaining*cell_left_pts`, 0 s): the payout — balls that land and stay score 2
   each at match end (score-53/34/24). Counted in every case.
4. **cell_free_given_up** (−`min(tips_k,1)*cell_free_pts`, 0 s): kept from the shared template for
   correct accounting. With 4 pre-loads, max landed = 4 × 0.9 = 3.6 < 4 = best first-TIP threshold,
   so `tips_k` = 0 in **every** case: the hive never tips in this model and the alliance keeps its
   free 6 CELL points. (The concept's "windfall" that 4 pre-loads tip the hive at the optimistic
   threshold is NOT counted — under the shared method the expected landed count 3.6 stays below 4.)
5. **park_zone** (`park_s + hold_s` → `teleop_park_pts`): drive to the LOADING ZONE and stay at least
   partly inside until 0:00 (score-50, assessed end of MATCH, score-28).

What follows from the design and nothing else: holds = 4 pre-loads in a gravity magazine (one-shot
supply), the single-visit launch route (no collect, no return leg), and the park-and-hold ending.
Launch spot ≈ 3.75 ft (concept) sits inside the shared `drive_s`/`align_s`/`score_s` legs; the
computed ±4 % speed band is a mechanism risk, not a model parameter.

## What the points rest on

- **gaps #8** — whether balls enter AND stay in the tilted CELL. This is the concept's only scoring
  route besides LEAVE + PARK; `hit_rate` (swing 3.2) is the one uncertain parameter that moves the
  total at all. If balls neither enter nor stay, the score falls back to LEAVE + PARK = 8, exactly
  the floor brief-02 rules out.
- **gaps #5** — ball properties behind hit_rate.
- It does **not** rest on gaps #1 thresholds in practice (tips_k = 0 everywhere), which is its
  independence claim — and also why its ceiling is low.

## Unpriced / assumed, flagged

- Missed/bounce-out balls are never recovered and counted nowhere (one-shot supply; gaps #8 forbids
  assuming a bounce-out limit). A ball that lands but rolls out of the CELL is likewise counted
  nowhere.
- Residue assumes balls stay put in the tilted CELL (gaps #8: no retention data) — the concept names
  this as its risk #1 with a ~20-launch mock-CELL test.
- Flywheel feasibility (~220 in/s muzzle, Core Hex unproven) is a mechanism risk outside the model.
- Nothing protects the LOADING ZONE from an opponent (gaps #4: manual silent).
- One real match scores most 15.2 and least 3 (fails to leave and park); DQ zeroes it (score-76).

## Free points (listed separately, never credited to the robot)

- Own GARDEN 4 staged POLLEN = 4 points: kept — never touched.
- CELL nectar 6 points: kept — the hive never tips in this model (tips_k = 0), so nothing is given
  up. This is the plan's stated advantage over hive-tips.

## Partner

Partner robot does nothing in every case. No result here needs the partner. Supply is the 4 pre-loads
only — the concept makes no FLOWER trips, so it is the one concept whose supply does not depend on
gaps #6 at all.
---

## Script output (verbatim, exit 0)

```

## low: 12.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | fire_preloads | 36.0 | 0.0 | 0.00 |
| driver | cell_residue | 0.0 | 4.0 | - |
| driver | cell_free_given_up | 0.0 | 0.0 | - |
| driver | park_zone | 30.0 | 5.0 | 0.17 |

auto: 8.0 of 30 s used

driver: 66.0 of 120 s used

## mid: 14.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | fire_preloads | 23.0 | 0.0 | 0.00 |
| driver | cell_residue | 0.0 | 6.0 | - |
| driver | cell_free_given_up | 0.0 | 0.0 | - |
| driver | park_zone | 19.0 | 5.0 | 0.26 |

auto: 5.0 of 30 s used

driver: 42.0 of 120 s used

## high: 15.2 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 3.0 | 3.0 | 1.00 |
| driver | fire_preloads | 14.0 | 0.0 | 0.00 |
| driver | cell_residue | 0.0 | 7.2 | - |
| driver | cell_free_given_up | 0.0 | 0.0 | - |
| driver | park_zone | 10.0 | 5.0 | 0.50 |

auto: 3.0 of 30 s used

driver: 24.0 of 120 s used

## What matters most (middle case is 14.0)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| hit_rate | 12.0 | 15.2 | 3.2 | assumed |
| score_s | 14.0 | 14.0 | 0.0 | assumed |
| park_s | 14.0 | 14.0 | 0.0 | assumed |
| leave_s | 14.0 | 14.0 | 0.0 | assumed |
| later_tip_pollen | 14.0 | 14.0 | 0.0 | assumed |
| hold_s | 14.0 | 14.0 | 0.0 | assumed |
| first_tip_pollen | 14.0 | 14.0 | 0.0 | assumed |
| drive_s | 14.0 | 14.0 | 0.0 | assumed |
| align_s | 14.0 | 14.0 | 0.0 | assumed |
```
