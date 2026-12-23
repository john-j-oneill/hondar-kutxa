# Concept points, competitive team, BIOBUZZ

Every figure comes from `scripts/match_model.py` on the files in each concept's `analysis/` folder. Point values are **sourced**. Times, distances and success rates are **assumed** (`../action_values.json`). Nothing is measured.

**Every total is an average over many matches**, not a score one match could have. For comparison, the simplest robot (`../match_model_simple.json`) averages 14.2 / 18.1 / 20.2 (low / mid / high), and one real match of it scores 0 to 21. The partner does nothing.

Each cell reads **points / TIPS / TIP ranking points**. P1 is POLLINATOR 1 (4 TIPS, score-63) and P2 is POLLINATOR 2 (7 TIPS, score-64). TIPS is the count the model completes in that case.

**SWARM (16 LEAVE and PARK points, score-62): no concept earns it alone in any case.** One robot gets at most 13. The win ranking points are not modelled.

## Main case: the plan each concept describes

Nothing goes into a FLOWER before the last 60 s (`gaps.md`).

| Concept and plan | Low | Mid | High |
|---|---|---|---|
| tip-nonstop | 39.8 / 0 / none | 66.5 / 3 / none | 167.0 / 8 / P1+P2 |
| tip-then-flowers | 36.2 / 0 / none | 73.5 / 2 / none | 170.4 / 7 / P1+P2 |
| one-tip-flowers | 29.6 / 0 / none | 48.0 / 1 / none | 87.8 / 1 / none |
| flower-keeper | 15.2 / 0 / none | 34.0 / 0 / none | 80.3 / 0 / none |

## Bad day

The robot and driver values are all at their low values: `speed`, `park_ok`, `collect`, `lineup`, `shoot`, `hit`, `npick`, `place`, `place_ok`, `pplace`, `pplace_ok`. `d_cycle` (where spilled POLLEN lands) is the field, so it follows the column, as do balls per TIP, `staged`, `keep` and `flower_cap`. **Read the mid column as the bad day.**

| Concept and plan | Low | Mid | High |
|---|---|---|---|
| tip-nonstop | 39.8 / 0 / none | 34.6 / 1 / none | 49.8 / 2 / none |
| tip-then-flowers | 36.2 / 0 / none | 34.5 / 1 / none | 47.6 / 1 / none |
| one-tip-flowers | 29.6 / 0 / none | 31.6 / 1 / none | 34.5 / 1 / none |
| flower-keeper | 15.2 / 0 / none | 17.6 / 0 / none | 20.5 / 0 / none |

## Heavy HIVE

15 POLLEN for the first TIP and 21 for each later one in every column. Everything else follows the column.

| Concept and plan | Low | Mid | High |
|---|---|---|---|
| tip-nonstop | 39.8 / 0 / none | 64.9 / 1 / none | 74.2 / 3 / none |
| tip-then-flowers | 36.2 / 0 / none | 66.3 / 1 / none | 106.4 / 2 / none |
| one-tip-flowers | 29.6 / 0 / none | 48.0 / 1 / none | 87.8 / 1 / none |
| flower-keeper | 15.2 / 0 / none | 34.0 / 0 / none | 80.3 / 0 / none |

## Labelled alternatives

These are not the main case. "Early POLLEN" assumes the Q&A allows POLLEN into FLOWERS from the start of TELEOP (score-36 against match-57). NECTAR still waits for the last 60 s.

| Alternative | Low | Mid | High |
|---|---|---|---|
| tip-then-flowers, no FLOWER run | 39.8 / 0 / none | 66.5 / 3 / none | 167.0 / 8 / P1+P2 |
| one-tip-flowers, **early POLLEN allowed** | 29.6 / 0 / none | 58.7 / 1 / none | 108.0 / 1 / none |
| flower-keeper, **early POLLEN allowed** | 22.7 / 0 / none | 55.4 / 0 / none | 94.0 / 0 / none |
| one-tip-flowers, NECTAR into FLOWERS it has not filled | 32.6 / 0 / none | 58.6 / 1 / none | 94.3 / 1 / none |
| flower-keeper, NECTAR into FLOWERS it has not filled | 17.9 / 0 / none | 43.7 / 0 / none | 80.3 / 0 / none |
| one-tip-flowers, own-half FLOWERS only | 29.6 / 0 / none | 48.0 / 1 / none | 67.5 / 1 / none |
| flower-keeper, own-half FLOWERS only | 15.2 / 0 / none | 34.0 / 0 / none | 53.5 / 0 / none |

| Alternative, bad day | Low | Mid | High |
|---|---|---|---|
| tip-then-flowers, no FLOWER run | 39.8 / 0 / none | 34.6 / 1 / none | 49.8 / 2 / none |
| one-tip-flowers, **early POLLEN allowed** | 29.6 / 0 / none | 31.6 / 1 / none | 42.8 / 1 / none |
| flower-keeper, **early POLLEN allowed** | 22.7 / 0 / none | 29.3 / 0 / none | 35.9 / 0 / none |
| one-tip-flowers, NECTAR into FLOWERS it has not filled | 32.6 / 0 / none | 31.6 / 1 / none | 40.4 / 1 / none |
| flower-keeper, NECTAR into FLOWERS it has not filled | 17.9 / 0 / none | 21.9 / 0 / none | 25.8 / 0 / none |
| one-tip-flowers, own-half FLOWERS only | 29.6 / 0 / none | 31.6 / 1 / none | 34.5 / 1 / none |
| flower-keeper, own-half FLOWERS only | 15.2 / 0 / none | 17.6 / 0 / none | 20.5 / 0 / none |

| Alternative, heavy HIVE | Low | Mid | High |
|---|---|---|---|
| tip-then-flowers, no FLOWER run | 39.8 / 0 / none | 64.9 / 1 / none | 74.2 / 3 / none |
| one-tip-flowers, **early POLLEN allowed** | 29.6 / 0 / none | 48.0 / 1 / none | 108.0 / 1 / none |
| flower-keeper, **early POLLEN allowed** | 22.7 / 0 / none | 55.4 / 0 / none | 94.0 / 0 / none |
| one-tip-flowers, NECTAR into FLOWERS it has not filled | 32.6 / 0 / none | 58.6 / 1 / none | 94.3 / 1 / none |
| flower-keeper, NECTAR into FLOWERS it has not filled | 17.9 / 0 / none | 43.7 / 0 / none | 80.3 / 0 / none |
| one-tip-flowers, own-half FLOWERS only | 29.6 / 0 / none | 48.0 / 1 / none | 67.5 / 1 / none |
| flower-keeper, own-half FLOWERS only | 15.2 / 0 / none | 34.0 / 0 / none | 53.5 / 0 / none |

## The plan used for each

- **tip-nonstop.** AUTO: LEAVE, launch 4 pre-loads, more collect-and-launch trips if they fit, park. TELEOP: TIP cycles, swapping sides, then launches left in the up CELL, then PARK. NECTAR it sweeps up is treated as one POLLEN.
- **tip-then-flowers.** Same TIP play, ending early enough for two LOADING ZONE trips: one NECTAR each, left FLOWER and far FLOWER, then PARK. It empties its POLLEN before the first pickup.
- **one-tip-flowers.** AUTO as above from the audience wall. TELEOP: finish the first TIP, stop launching, collect a load and wait. Last 60 s: pour POLLEN, then pick up NECTAR (at most 3 a trip) and put one on each filled FLOWER, then PARK. If the TIP can't be finished in time, its launches stay in the CELL.
- **flower-keeper.** AUTO: LEAVE and PARK, keeping 3 pre-loads. TELEOP: wait at a FLOWER, then the same last 60 s with 3 per load.

The number of FLOWERS and loads is whatever scores most in the time, and it changes by case:

| Model (main plan) | Case | FLOWERS given NECTAR | POLLEN loads | POLLEN in them | Idle s before 1:00 |
|---|---|---|---|---|---|
| one-tip-flowers, main | low | 1 | 1 | 4 | 14 |
| one-tip-flowers, main | mid | 2 | 2 | 8 | 45 |
| one-tip-flowers, main | high | 3 | 4 | 15 | 59 |
| one-tip-flowers, bad day | low | 1 | 1 | 4 | 14 |
| one-tip-flowers, bad day | mid | 1 | 1 | 4 | 0 |
| one-tip-flowers, bad day | high | 1 | 2 | 5 | 35 |
| one-tip-flowers, heavy | low | 1 | 1 | 4 | 14 |
| one-tip-flowers, heavy | mid | 2 | 2 | 8 | 21 |
| one-tip-flowers, heavy | high | 3 | 4 | 15 | 44 |
| flower-keeper, main | low | 1 | 2 | 4 | 58 |
| flower-keeper, main | mid | 2 | 3 | 8 | 58 |
| flower-keeper, main | high | 4 | 4 | 12 | 59 |
| flower-keeper, bad day | low | 1 | 2 | 4 | 58 |
| flower-keeper, bad day | mid | 1 | 2 | 4 | 58 |
| flower-keeper, bad day | high | 1 | 2 | 5 | 58 |
| flower-keeper, heavy | low | 1 | 2 | 4 | 58 |
| flower-keeper, heavy | mid | 2 | 3 | 8 | 58 |
| flower-keeper, heavy | high | 4 | 4 | 12 | 59 |

### Rules applied to every concept

- **Hold limit.** No robot ever holds more than 4, or 3 for flower-keeper (match-51). All POLLEN is poured or launched before NECTAR is picked up. The last POLLEN load is collected only up to what fits in the FLOWERS, though it is charged the time of a full load.
- **Smaller loads.** `collect`, `shoot` and `pplace` are for 4 balls and `npick` for 2 NECTAR. A load of k takes k/4 (or k/2) of that time. Driving, `lineup` and `place` don't shrink. This is assumed and probably kind to small loads.
- **NECTAR route.** The LOADING ZONE, then the left FLOWER, the far FLOWER, then further ones, then park. A robot carries as many NECTAR as it holds. tip-then-flowers makes one trip each. one-tip-flowers and flower-keeper carry at most 3, so need two trips for 4 FLOWERS.
- **Room.** A FLOWER takes `flower_cap` less `staged` less one NECTAR of our POLLEN (4, 4 and 5 in low, mid and high).
- **TIP points.** The 6 points of staged NECTAR are subtracted once if the HIVE TIPS.

## What a concept can't do that its plan needs

- **tip-nonstop:** nothing missing for its plan. It can't score in FLOWERS or deliberately in the GARDEN. Its TIP ranking points rest on picking spilled balls back up fast: only 40 POLLEN exist.
- **tip-then-flowers:** it can't put POLLEN into a FLOWER (the claw takes NECTAR) or launch NECTAR (the lane is too low). Its plan needs neither. It carries one NECTAR per trip. With the claw loaded it holds 3 POLLEN, which does not affect TIP cycles: the claw is loaded only in the FLOWER run. Its lane now holds 4 POLLEN on paper (assumed part sizes, not laid out); if it holds only 3 while tipping, these TIP numbers are too high and have not been modelled. It drives about 16 in. before the AUTO launch, and takes nothing from FLOWER bottoms in the last 60 s (not modelled: the model has no separate POLLEN sources).
- **one-tip-flowers:** as described, it can't use the far up CELL, so it has one TIP at most and waits in the first 60 s of TELEOP. Its channel can't reorder balls. Slow placing of NECTAR through the flywheel is unproven, and every FLOWER point depends on it.
- **flower-keeper:** it never launches, so 0 TIPS and no TIP ranking points in any case. It no longer collects GARDEN balls (no plan here used them). Its ramp sensor counts to 3. It backs off more than 4 in. before moving the tray; this is taken as part of driving away and lining up.

## What moves each score

| Concept | Largest swings in the mid case, one unknown at a time (points) |
|---|---|
| tip-nonstop | `later` 20.0, `collect` 20.0, `first` 13.6 |
| tip-then-flowers | `collect` 20.0, `first` 19.2, `hit` 14.4 |
| one-tip-flowers | `place_ok` 11.4, `keep` 9.3, `staged` 4.9 |
| flower-keeper | `place_ok` 11.4, `keep` 9.3, `flower_cap` 4.5 |

## Cautions

- FLOWERS beyond two are on the opponent's half. `keep` is probably optimistic there, and the straight-line distances ignore the HIVE frame. The "own-half" rows show the result without them.
- If a low NECTAR blocks a FLOWER's bottom (gap 3), there are fewer places to collect POLLEN from.
- `staged` assumes the POLLEN already in a FLOWER stays there. A robot that collects from that FLOWER's bottom lowers it.
- POLLEN poured early can be taken from the bottom by either alliance. The early-POLLEN rows don't count that loss.
- No concept's idle time is filled with GARDEN pushing, since none of them describes it.
- Some TIP plans use nearly all of TELEOP, so small delays can lose the last TIP or launch.
