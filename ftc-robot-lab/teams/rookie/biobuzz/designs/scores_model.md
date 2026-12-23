# Model scores, criteria A, C and D: rookie team, BIOBUZZ

Every number is from `scripts/match_model.py`, run on each concept's main plan (`analysis/match_model.json`). Points are averages over many matches, with success chances multiplied in; no single match scores them. **Scoring points** are the total minus the LEAVE and both PARK rows. Times and success rates are **assumed**. The partner does nothing.

| Concept | A: mid scoring points | A score | C: bad day points | C share | C score | D: unknown wrong points | D share | D score |
|---|---|---|---|---|---|---|---|---|
| tip-the-hive | 38.4 | **4** | 17.2 | 44.8% | **2** | 28.4 | 74.0% | **4** |
| claim-the-flowers | 26.4 | **3** | 6.3 | 23.9% | **1** | 13.2 | 50.0% | **3** |
| stock-the-flowers | 28.6 | **3** | 6.3 | 22.1% | **1** | 14.3 | 50.0% | **3** |
| fill-the-garden | 3.5 | **1** | 2.0 | 57.1% | **2** (band 3, capped) | 1.75 | 50.0% | **2** (band 3, capped) |

fill-the-garden is under 10 mid scoring points, so C and D are capped at 2.

## Files behind C and D

| Concept | C | D |
|---|---|---|
| tip-the-hive | `match_model_bad_day.json`, low case (`first_need`, `later_extra` held at 8 and 4) | `match_model_unknown_wrong.json`, mid case (`first_need` 15, `later_extra` 6, so later TIPS take 21) |
| claim-the-flowers, stock-the-flowers | `match_model.json`, low case | `match_model_unknown_wrong.json`, mid case (FLOWER points x 0.5) |
| fill-the-garden | `match_model.json`, low case | `match_model_unknown_wrong.json`, mid case (GARDEN points x 0.5) |

No case used for a score runs over time.

## Choices made where the scorecard leaves them open (same for all four)

- **Share removed in D:** exactly half for FLOWER, NECTAR and GARDEN points, as the table words it. It applies to every row of that action, pre-loads included.
- **Band edges:** a share of exactly 50% goes in "50 to under 70%". Shares are rounded to 9 decimals first, so computer rounding can't move an exact half.
- **Capping and rounding:** bands are read from unrounded script values.
- **C without HIVE counts:** the low case is run unchanged.

## Read these with the scores

- The three FLOWER and GARDEN concepts sit exactly on a band edge in D. If the opponent took any more than half, claim-the-flowers and stock-the-flowers would drop from 3 to 2.
- tip-the-hive keeps 74% in D partly because balls that no longer make a TIP stay in the CELL at 2 points each: 14.4 of its 28.4 points.
- tip-the-hive's main plan assumes it can keep collecting POLLEN, and its FLOWER pickup is unproven. Its no-supply alternative (17.1 total at mid, `points.md`) is not scored.
