# garden-herd — match model notes (stage 2 CONCEPTS)

Models in this folder:
- `match_model.json` — the main case. Run:
  `python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/garden-herd/analysis/match_model.json`
- `match_model_alt_deterministic_drop.json` — a **labelled alternative**, not the main case.

Every parameter is copied **verbatim** from `teams/rookie-qwen4-haiku/biobuzz/action_values.json`. The gaps.md
range for GARDEN herding (0.4/0.7/0.9) is used exactly as given, identically for every team.

## The plan the model prices (main case)

1. **AUTO — leave_wall** (`leave_s` → `auto_leave_pts`): drive off the wall; carry all 4 pre-loads
   through the transition untouched (control = 4, exactly the match-51 cap). Optional repositioning
   of the remaining AUTO seconds is not modelled (no points, no shared parameter for it).
2. **TELEOP — garden_pass** (`herd_s` → `garden_share*max_control*garden_pts`): one pass that puts
   4 POLLEN into our own GARDEN strip. This is the shared `herd_to_garden` expression **verbatim**:
   one full pass of `max_control` = 4 balls, `garden_share` (the gaps range) multiplied into points,
   so the total is an average over many matches. Stops early enough for everything to rest before the
   end-of-TELEOP assessment (score-26/22). The opponent's GARDEN is never touched (score-44: points
   go to the GARDEN's own alliance, so pushing at the far corner would gift the opponent).

What follows from the design and nothing else: the action set (GARDEN herding only — no CELL, no
FLOWER, no PARK; that is the strategy), holds = 4 pre-loads in the magazine, and the supply note:
supply for pushing comes from the 4 pre-loads (score-10); GARDEN POLLEN are deliberately NOT used so
the alliance keeps its free 4.

## The deterministic-drop claim — why it is not in the main case

The concept replaces the shared pass's *pushing* with a gravity drop from a 3.2 in lip and claims
`garden_share` is not consumed by these 4 balls. That is a designer accuracy claim about its own
mechanism, and the scorecard (rule 1, C1 anchors) says designer claims never enter: the drop's
scatter is unmeasured (concept risk 3), the X-park tolerance ±0.63 in is unverified for rookie
drivers without vision (concept risk 1), and gaps.md hands the 0.4/0.7/0.9 range to every team
identically. The claim is saved as `match_model_alt_deterministic_drop.json` (share = 1.0, flat 7) to
bound what the concept claims — clearly labelled, not the main case. Recovery nudges of loose balls
are priced by `garden_share` too but are not scheduled: they happen only if needed and no count is
guaranteed.

## What the points rest on

- **garden_share** (gaps range, swing 2.0 — the whole spread): at the low end (0.4) most pushed/dropped
  balls stop short of a strip only 2 in deep and score nothing (1.6 from the pass); at the high end
  (0.9) 3.6. Nothing else moves the total.
- It does **not** rest on gaps #1/#5/#6/#8: no CELL, no launches, no FLOWER pull-out. Its one unknown
  is the range gaps.md hands out anyway — that is this concept's independence claim.

## Unpriced / assumed, flagged

- The GARDEN free-point give-up is **not parameterised** (action_values.md decision 2): herding near
  own GARDEN can knock out its staged 4 POLLEN (score-45), costing the alliance 4 free points
  (score-08 × score-56). That depends on the plan, has no gaps range, and stage 1 kept GARDEN free
  points in narrative only — so this concept books the risk here instead of a number. The concept's
  high lip (clears placed-ball tops by 0.25 in) is designed to let it reverse over its own drops
  without scraping them; staged-row displacement is still unmeasured.
- `herd_s` (30/20/12 s) is a rookie-calibrated assumption for one pass; the concept claims no times.
- Balls that miss the band end on tiles worth nothing and are counted nowhere (no shared parameter
  covers a missed ball's fate).
- Servo legality/voltage and flap-closure reliability are mechanism risks outside the model.
- One real match scores most 6.6 and least 3 (pass scores nothing at the pessimistic share); DQ
  zeroes it (score-76).

## Free points (listed separately, never credited to the robot)

- CELL nectar 6 points: kept — hive never touched.
- Own GARDEN staged 4 POLLEN = 4 points: kept in principle (the plan adds to the strip, it does not
  replace it), with the displacement risk above booked, not subtracted.

## Partner

Partner robot does nothing in every case. No result here needs the partner. Supply is the 4 pre-loads
only.
---

## Script output (verbatim, exit 0)

```

## low: 4.6 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | garden_pass | 30.0 | 1.6 | 0.05 |

auto: 8.0 of 30 s used

driver: 30.0 of 120 s used

## mid: 5.8 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | garden_pass | 20.0 | 2.8 | 0.14 |

auto: 5.0 of 30 s used

driver: 20.0 of 120 s used

## high: 6.6 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 3.0 | 3.0 | 1.00 |
| driver | garden_pass | 12.0 | 3.6 | 0.30 |

auto: 3.0 of 30 s used

driver: 12.0 of 120 s used

## What matters most (middle case is 5.8)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| garden_share | 4.6 | 6.6 | 2.0 | assumed |
| leave_s | 5.8 | 5.8 | 0.0 | assumed |
| herd_s | 5.8 | 5.8 | 0.0 | assumed |
```

---

## Alternative script output (verbatim, exit 0) — garden-herd deterministic drop

```

## low: 7.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | garden_pass | 30.0 | 4.0 | 0.13 |

auto: 8.0 of 30 s used

driver: 30.0 of 120 s used

## mid: 7.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | garden_pass | 20.0 | 4.0 | 0.20 |

auto: 5.0 of 30 s used

driver: 20.0 of 120 s used

## high: 7.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 3.0 | 3.0 | 1.00 |
| driver | garden_pass | 12.0 | 4.0 | 0.33 |

auto: 3.0 of 30 s used

driver: 12.0 of 120 s used

## What matters most (middle case is 7.0)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| leave_s | 7.0 | 7.0 | 0.0 | assumed |
| herd_s | 7.0 | 7.0 | 0.0 | assumed |
```
