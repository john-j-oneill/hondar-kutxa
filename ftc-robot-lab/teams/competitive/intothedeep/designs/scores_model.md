# Model scores: C1 to C4

Every total is an average over many matches played that way (points are multiplied by success chances), not a score one match could have. For scale, one real match for the pushing robot of `match_model_simple.json` could score from 0 to 38 (36 on the middle times; 26 if AUTO pieces count once) (`match_model.md`). The partner does nothing.

All numbers come from `scripts/match_model.py`, run on each concept's `analysis/match_model.json` (the plan in `concept.md` as changed after review, LEVEL 2 for all four) and its `match_model_v*.json` variant files. No totals are worked out here.

## Scores

| Concept | C1 middle total | C1 score | C2 low total | C2 score | C3 lowest variant | C3 score | C4 AUTO, counted once | C4 score |
|---|---|---|---|---|---|---|---|---|
| baskets-then-specimens | 146.6 | 5 | 76.2 | 5 | 120.2 (V1) | 5 | 29.1 | 5 |
| yellow-basket-runner | 139.9 | 4 | 67.0 | 4 | 113.5 (V1) | 4 | 29.1 | 5 |
| specimen-chamber-first | 107.1 | 3 | 53.8 | 3 | 86.6 (V3) | 3 | 10.3 | 0 |
| known-spots-only | 124.8 | 4 | 77.7 | 5 | 98.4 (V1) | 4 | 29.1 | 5 |

## Bands

| Concept | C1 | C2 | C3 | C4 |
|---|---|---|---|---|
| baskets-then-specimens | 140 or more | 73 or more | 115 or more | 28 or more |
| yellow-basket-runner | 115 to under 140 | 61 to under 73 | 95 to under 115 | 28 or more |
| specimen-chamber-first | 90 to under 115 | 49 to under 61 | 75 to under 95 | under 12 |
| known-spots-only | 115 to under 140 | 73 or more | 95 to under 115 | 28 or more |

## C3 variants (middle-case totals)

| Concept | V1 AUTO once | V2 HP slow | V3 clips hard | V4 no hang | V5 samples hard |
|---|---|---|---|---|---|
| baskets-then-specimens | 120.2 | 132.3 | 139.1 | 136.5 | 137.2 |
| yellow-basket-runner | 113.5 | 139.9 * | 139.9 * | 129.8 | 121.1 |
| specimen-chamber-first | 99.6 | 90.1 | 86.6 | 97.0 | 90.1 |
| known-spots-only | 98.4 | 124.8 | 121.4 | 114.7 | 124.4 |

\* The concept has none of the changed parameters, so there is no variant file and the total is the main middle case.

## Within 3 points of a band edge

| Concept | Criterion | Number | Edge | Distance | Score now | Score in the next band |
|---|---|---|---|---|---|---|
| baskets-then-specimens | C4 | 29.1 | 28 | 1.1 above | 5 | 4 |
| yellow-basket-runner | C1 | 139.9 | 140 | 0.1 below | 4 | 5 |
| yellow-basket-runner | C3 | 113.5 | 115 | 1.5 below | 4 | 5 |
| yellow-basket-runner | C4 | 29.1 | 28 | 1.1 above | 5 | 4 |
| specimen-chamber-first | C4 | 10.3 | 12 | 1.7 below | 0 | 1 |
| known-spots-only | C4 | 29.1 | 28 | 1.1 above | 5 | 4 |

## Share for C5 and C6

The smaller of 1 and (C1 middle total / 120), for the main session to put in `scores.json`.

| Concept | Share |
|---|---|
| baskets-then-specimens | 1.00 |
| yellow-basket-runner | 1.00 |
| specimen-chamber-first | 0.89 |
| known-spots-only | 1.00 |

## Readings that could change a score

| Reading | What it changes |
|---|---|
| known-spots-only retries missed pieces in spare time, as its `concept.md` says. No other concept has that step | Without it: C1 117.9 (2.9 above the 115 edge), C2 76.2, C3 91.5, which scores 3 instead of 4; share 0.98 |
| V3 changes only `ch_ok` and `hang_s`. specimen-chamber-first also has `auto_ch_ok` | With that at low too, its V3 is 82.6 instead of 86.6; same score |
| BASKET success is the smaller of the shared rate and the `flight.py` hit rate | Multiplying them instead: no score changes |
| yellow-basket-runner's hit rate assumes its preset is calibrated to the basket | Basket 1 in closer than calibrated: C1 134.3, C3 107.9; same scores |

## How the variants were read

- A variant sets the middle value of each listed parameter and leaves the plan and its formulas as they are. Only the middle case of a variant file is meaningful.
- V4 sets `asc2_ok` to 0 (no plan has a LEVEL 3 climb or a fallback to LEVEL 2 now). The LEVEL 1 contact still pays at `asc1_ok`, assuming each robot can touch the RUNG.
