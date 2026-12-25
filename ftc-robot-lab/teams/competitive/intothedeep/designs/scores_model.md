# Model scores: C1 to C4

Every total is an average over many matches played that way (points are multiplied by success chances), not a score one match could have. For scale, one real match for the pushing robot of `match_model_simple.json` could score from 0 to 38 (36 on the middle times; 26 if AUTO pieces count once) (`match_model.md`). The partner does nothing.

All numbers come from `scripts/match_model.py`, run on each concept's `analysis/match_model.json` (main case) and its `match_model_v*.json` variant files. The `match_model_level2.json` alternatives are not scored. No totals are worked out here.

## Scores

| Concept | C1 middle total | C1 score | C2 low total | C2 score | C3 lowest variant | C3 score | C4 AUTO, counted once | C4 score |
|---|---|---|---|---|---|---|---|---|
| baskets-then-specimens | 146.6 | 5 | 76.2 | 5 | 120.2 (V1) | 5 | 29.1 | 5 |
| yellow-basket-runner | 141.5 | 5 | 68.3 | 4 | 115.1 (V1) | 5 | 29.1 | 5 |
| specimen-chamber-first | 107.4 | 3 | 58.3 | 3 | 88.5 (V4) | 3 | 10.3 | 0 |
| known-spots-only | 133.6 | 4 | 78.1 | 5 | 107.2 (V1) | 4 | 29.1 | 5 |

## Bands

| Concept | C1 | C2 | C3 | C4 |
|---|---|---|---|---|
| baskets-then-specimens | 140 or more | 73 or more | 115 or more | 28 or more |
| yellow-basket-runner | 140 or more | 61 to under 73 | 115 or more | 28 or more |
| specimen-chamber-first | 90 to under 115 | 49 to under 61 | 75 to under 95 | under 12 |
| known-spots-only | 115 to under 140 | 73 or more | 95 to under 115 | 28 or more |

## C3 variants (middle-case totals)

| Concept | V1 AUTO once | V2 HP slow | V3 clips hard | V4 no hang | V5 samples hard |
|---|---|---|---|---|---|
| baskets-then-specimens | 120.2 | 132.3 | 139.1 | 136.5 | 137.2 |
| yellow-basket-runner | 115.1 | 141.5 * | 141.5 * | 122.6 | 129.9 |
| specimen-chamber-first | 99.9 | 90.4 | 95.4 | 88.5 | 98.9 |
| known-spots-only | 107.2 | 133.6 | 130.2 | 114.7 | 133.2 |

\* The concept has none of the changed parameters, so there is no variant file and the total is the main middle case.

## Within 3 points of a band edge

| Concept | Criterion | Number | Edge | Distance | Score now | Score in the next band |
|---|---|---|---|---|---|---|
| baskets-then-specimens | C4 | 29.1 | 28 | 1.1 above | 5 | 4 |
| yellow-basket-runner | C1 | 141.5 | 140 | 1.5 above | 5 | 4 |
| yellow-basket-runner | C3 | 115.1 | 115 | 0.1 above | 5 | 4 |
| yellow-basket-runner | C4 | 29.1 | 28 | 1.1 above | 5 | 4 |
| specimen-chamber-first | C2 | 58.3 | 61 | 2.7 below | 3 | 4 |
| specimen-chamber-first | C4 | 10.3 | 12 | 1.7 below | 0 | 1 |
| known-spots-only | C4 | 29.1 | 28 | 1.1 above | 5 | 4 |

## Share for C5 and C6

The smaller of 1 and (C1 middle total / 120), for the main session to put in `scores.json`.

| Concept | Share |
|---|---|
| baskets-then-specimens | 1.00 |
| yellow-basket-runner | 1.00 |
| specimen-chamber-first | 0.90 |
| known-spots-only | 1.00 |

## How the variants were read

- A variant sets the middle value of each listed parameter and leaves the plan and its formulas as they are. Only the middle case of a variant file is meaningful.
- V3 changes only `ch_ok` and `hang_s`, as listed. specimen-chamber-first also has `auto_ch_ok` for its AUTO SPECIMEN. With that at low too, its V3 is 91.4 instead of 95.4; its C3 (V4) does not change.
- V4 sets `asc2_ok`, `asc3_ok` and `asc2_fallback` to 0 where present. The LEVEL 1 contact still pays at `asc1_ok`, assuming each robot can touch the RUNG.
