# Model scores: C1 to C4 and the scoring share, competitive team

Figures come from `scripts/match_model.py` on each concept's main plan: `analysis/match_model.json`, `_badday.json` and `_heavy.json`. Scores apply the straight lines and steps in `../scorecard.md`. Point values are **sourced**. Times, distances and success rates are **assumed**. Nothing is measured. No totals or winner here.

Updated after the concepts' fix round ("Changes after review").

**Every point total is an average over many matches**, not a score one match could have. The simplest robot averages 18.1, and one real match of it scores 0 to 21. The partner does nothing.

## Scores

| Criterion | tip-nonstop | tip-then-flowers | one-tip-flowers | flower-keeper |
|---|---|---|---|---|
| C1 other points | **0.0** | **1.9** | **1.2** | **1.9** |
| C2 ranking-point actions | **4.0** | **3.5** | **1.5** | **1.0** |
| C3 bad day | **2.9** | **2.9** | **2.5** | **0.5** |
| C4 heavy HIVE | **3.0** | **3.0** | **3.0** | **0.0** |
| Scoring share (multiplies C5 to C7) | **1.00** | **1.00** | **0.81** (0.809) | **0.43** (0.430) |

## Old and new

"Old" is before the fix round, "new" is after. **No score, share, middle total or TIP count changed.**

| | tip-nonstop old / new | tip-then-flowers old / new | one-tip-flowers old / new | flower-keeper old / new |
|---|---|---|---|---|
| C1 | 0.0 / 0.0 | 1.9 / 1.9 | 1.2 / 1.2 | 1.9 / 1.9 |
| C2 | 4.0 / 4.0 | 3.5 / 3.5 | 1.5 / 1.5 | 1.0 / 1.0 |
| C3 | 2.9 / 2.9 | 2.9 / 2.9 | 2.5 / 2.5 | 0.5 / 0.5 |
| C4 | 3.0 / 3.0 | 3.0 / 3.0 | 3.0 / 3.0 | 0.0 / 0.0 |
| Share | 1.00 / 1.00 | 1.00 / 1.00 | 0.81 / 0.81 | 0.43 / 0.43 |

## What changed in the models

The same rule for all four: change a model only where a change alters something it counts. Shared values are untouched, and no designer's time is used.

| Concept | Change | In the model |
|---|---|---|
| tip-then-flowers | AUTO drive before launching about 16 in., was 12 | `d_start` 12 to 16, in all six files |
| tip-then-flowers | 3 POLLEN plus 1 NECTAR with the claw closed | None: the plan already empties POLLEN before picking up NECTAR, and TIP loads stay 4 |
| tip-then-flowers, one-tip-flowers | Some FLOWER bottoms not used | None: POLLEN sources are not modelled separately (`d_cycle` is shared) |
| one-tip-flowers | At most 3 NECTAR | A 4th FLOWER now takes a second trip (`N4`, same route as flower-keeper), in all its files |
| one-tip-flowers | Launch spot at x -16.15 | None: `d_start` stays 0, other distances are shared |
| tip-nonstop | 3 balls if all NECTAR; launch distance 31 to 41 in. | None: no load is all NECTAR in the plan, and the launch spot is a shared value |
| flower-keeper | No GARDEN pickup | None: its plan never collected there |
| flower-keeper | Back off more than 4 in. before moving the tray | None: the drive away and line-up cover it. Adding 16 in. of driving to every POLLEN load changes no points in one-tip-flowers or flower-keeper |

The `d_cycle` bad-day correction (below) is now also in the alternative files.

## C1: other expected points

Middle-case total less TIP points, LEAVE and both PARKs. The 6 points for the staged NECTAR stay subtracted. Anchors: 5.6 = 0, 30 = 3, 45 = 5.

| | tip-nonstop | tip-then-flowers | one-tip-flowers | flower-keeper |
|---|---|---|---|---|
| Middle total | 66.5 | 73.5 | 48.0 | 34.0 |
| TIP points | 60 | 40 | 20 | 0 |
| LEAVE + AUTO PARK + PARK | 3 + 4.75 + 4.75 | same | same | same |
| C1 points | -6.0 | 21.05 | 15.45 | 21.45 |
| Band | 5.6 or less | 5.6 to 30 | 5.6 to 30 | 5.6 to 30 |
| Score | 0.0 | 1.9 | 1.2 | 1.9 |

tip-nonstop is negative because it gives up the staged NECTAR and its leftover launches are zero in the middle case.

## C2: ranking-point actions

| | tip-nonstop | tip-then-flowers | one-tip-flowers | flower-keeper |
|---|---|---|---|---|
| TIPS, middle case | 3: 2.0 | 2: 1.5 | 1: 0.5 | 0: 0 |
| TIPS, high case | 8: +1 | 7: +1 | 1: +0 | 0: +0 |
| SWARM help (13 of 13) | 1.0 | 1.0 | 1.0 | 1.0 |
| Score | 4.0 | 3.5 | 1.5 | 1.0 |

## C3: bad day

Anchors: 14.2 = 0, 35 = 3, 55 = 5.

| | tip-nonstop | tip-then-flowers | one-tip-flowers | flower-keeper |
|---|---|---|---|---|
| Bad-day total (middle column) | 34.6 | 34.5 | 31.6 | 17.6 |
| TIPS | 1 | 1 | 1 | 0 |
| Band | 14.2 to 35 | 14.2 to 35 | 14.2 to 35 | 14.2 to 35 |
| Score | 2.9 | 2.9 | 2.5 | 0.5 |
| AUTO / TELEOP seconds | 12.9 / 109.7 | 13.4 / 101.6 | 12.4 / 106.2 | 5.4 / 109.2 |

## C4: biggest unknown goes wrong

15 POLLEN for the first TIP, 21 for each later one.

| | tip-nonstop | tip-then-flowers | one-tip-flowers | flower-keeper |
|---|---|---|---|---|
| Heavy total (not scored) | 64.9 | 66.3 | 48.0 | 34.0 |
| TIPS | 1 | 1 | 1 | 0 |
| Score | 3.0 | 3.0 | 3.0 | 0.0 |
| AUTO / TELEOP seconds | 20.8 / 116.9 | 21.1 / 114.5 | 20.4 / 107.7 | 3.8 / 114.7 |

## Scoring share

(middle total - 18.1) / (55 - 18.1), held from 0 to 1.

| | tip-nonstop | tip-then-flowers | one-tip-flowers | flower-keeper |
|---|---|---|---|---|
| Middle total | 66.5 | 73.5 | 48.0 | 34.0 |
| Share | 1.000 | 1.000 | 0.809 | 0.430 |

## Variant check, and one correction

- **Heavy:** all four files changed only what the scorecard says (`first`, plus `later` where the plan uses it). Plans and periods match the main files.
- **Bad day:** all four also held `d_cycle` at its low value (60 in.). It is where the spilled POLLEN lands, which is the field, not the robot or drivers, so it is now back to the main file's entry (middle 40) in all four. The middle totals and the C3 scores are the same either way. Apart from time used, one figure moves: the bad-day high total of tip-nonstop (and of tip-then-flowers with no FLOWER run) is 49.8, not 45.0. `points.md` is corrected.
- The other bad-day changes match the scorecard. `keep`, `staged` and `flower_cap` stay as in the main file (field and opponent).

## Choices made where the scorecard is open (same for all four)

- **"Not re-planned."** Actions and their order stay. Counts (AUTO trips, TIPS, FLOWERS, loads) follow the plan's own formulas and fall to what fits the time. Keeping the middle-case counts would run over time on the bad day.
  - AUTO's extra collect trip drops out in the three launching concepts.
  - one-tip-flowers and flower-keeper drop from 2 FLOWERS to 1 (flower-keeper is about 6 s short of 2).
  - In both, the plan puts NECTAR only on a FLOWER it has put POLLEN in. If flower-keeper could skip that on the bad day (its labelled alternative, 21.9), its C3 would be higher, about 1.1. That is a different plan, so it is not used.
- **G5 (time):** no model file, main or alternative, runs over time in any case.

## Close edges

- **tip-nonstop's third middle-case TIP fits with 0.2 s to spare** (113.7 of 113.9 s of cycle time). At `d_cycle` 40.5 in. instead of 40 it is lost: 65.7 points, 2 TIPS, C2 3.5 and C1 about 0.9.
- **The shared launch spot may be too close.** It is 45 in. from the field's centre line. tip-nonstop's own text puts its robot front 62 to 72 in. out, and one-tip-flowers launches from the wall. This was true before the fix round too. Longer trips would cost TIPS, tip-nonstop's third first. It has not been modelled.
- **tip-then-flowers gets its high-case +1 with exactly 7 TIPS** (5.6 s to spare). With 6, its C2 would be 2.5.
- **The high-case TIP counts need spilled POLLEN to be collected again**, since only 40 exist (gap 2).
- **TIPS depend on holding 4.** tip-then-flowers' 4th ball rests on assumed part sizes. A 3-ball load has not been modelled.
