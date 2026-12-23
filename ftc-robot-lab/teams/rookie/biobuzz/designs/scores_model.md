# Model scores, criteria A, C and D: rookie team, BIOBUZZ

Every number is from `scripts/match_model.py`, run on each concept's main plan (`analysis/match_model.json`). Points are averages over many matches, with success chances multiplied in; no single match scores them. **Scoring points** are the total minus the LEAVE and both PARK rows. Times and success rates are **assumed**. The partner does nothing.

| Concept | A: mid scoring points | A score | C: bad day points | C share | C score | D: unknown wrong points | D share | D score |
|---|---|---|---|---|---|---|---|---|
| tip-the-hive | 38.4 | **4** | 17.2 | 44.8% | **2** | 28.4 | 74.0% | **4** |
| claim-the-flowers | 26.4 | **3** | 4.2 | 15.9% | **1** | 13.2 | 50.0% | **3** |
| stock-the-flowers | 28.6 | **3** | 4.2 | 14.7% | **1** | 14.3 | 50.0% | **3** |
| fill-the-garden | 2.8 | **1** | 1.6 | 57.1% | **2** (band 3, capped) | 1.4 | 50.0% | **2** (band 3, capped) |

fill-the-garden is under 10 mid scoring points, so C and D are capped at 2.

## Old and new (before and after the concepts' fix round)

| Concept | Total low / mid / high, old | New | A points (score) | C points, share (score) | D points, share (score) |
|---|---|---|---|---|---|
| tip-the-hive | 26.9 / 48.8 / 136.6 | unchanged | 38.4 (4), unchanged | 17.2, 44.8% (2), unchanged | 28.4, 74.0% (4), unchanged |
| claim-the-flowers | 14.0 / 36.8 / 56.4 | 11.9 / 36.8 / 56.4 | 26.4 (3), unchanged | 6.3, 23.9% (1) to 4.2, 15.9% (1) | 13.2, 50.0% (3), unchanged |
| stock-the-flowers | 14.0 / 38.9 / 78.1 | 11.9 / 38.9 / 72.3 | 28.6 (3), unchanged | 6.3, 22.1% (1) to 4.2, 14.7% (1) | 14.3, 50.0% (3), unchanged |
| fill-the-garden | 9.7 / 13.8 / 16.8 | 9.3 / 13.1 / 15.8 | 3.5 (1) to 2.8 (1) | 2.0 (2) to 1.6 (2), 57.1% both | 1.75 (2) to 1.4 (2), 50.0% both |

No score changed. What changed in the models is listed at the top of `points.md`.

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
- **Added distances:** only drive distances a concept states, at the shared speed. No times are added for lifting, hand release or belt steps, since none is measured.

## Read these with the scores

- **D, exact half:** the three FLOWER and GARDEN concepts sit on a band edge. If the opponent took any more than half, claim-the-flowers and stock-the-flowers would drop from 3 to 2.
- **FLOWER low case:** the third FLOWER is lost by 0.15 s for claim-the-flowers, on the 24 in. of loading drive (6.3 points without it). The C score is 1 either way.
- **Mid, 4 FLOWERS:** stock-the-flowers has room for about 1.4 s more per FLOWER, claim-the-flowers about 4.1 s. Past that, stock's mid scoring falls to 22.0 and claim's to 19.8. That would take claim's A from 3 to 2.
- **stock-the-flowers mixed load:** the fit is tight. Without it, mid scoring is 22.7 (A stays 3, but close to the 20 edge).
- **tip-the-hive:** A is 1.6 under the next band (40). D keeps 74% partly because balls that no longer make a TIP stay in the CELL at 2 points each (14.4 of 28.4).
- **tip-the-hive supply:** the main plan assumes it can keep collecting POLLEN, and its FLOWER pickup is unproven (now 0.27 in. of flap overlap and a bar 0.08 in. under the ring). Its no-supply alternative (17.1 total at mid, `points.md`) is not scored.
