# Match model check: INTO THE DEEP, competitive team

This checks the corrected models. **No problem that changes a total is left.** Strong 74.5 / 155.4 / 224.6 and simplest 22.3 / 32.9 / 36.6 (low / mid / high) reproduce, every script table row is in `match_model.md`, and all cases are within time.

## Earlier problems

| Earlier problem | Status |
|---|---|
| High case left 13 s of AUTO idle | Fixed. One SUBMERSIBLE yellow in AUTO, at its own success rate `auto_sub_ok`; it fits only in the high case |
| Second off-field neutral left behind | Fixed. Scored in mid and high; does not fit in low |
| Missed yellows paid nothing | Fixed. `miss_net` 0 / 0.5 / 0.8, stated as the modeller's own assumption |
| No LEVEL 1 fallback after a failed climb | Fixed |

## Scoring facts

| Fact | Worth | Counted by the plan? |
|---|---|---|
| score-07, 14 | PARK 3 | Simplest: yes, both periods. Strong: LEVEL 1 in AUTO (same 3) and a climb in TELEOP; only the highest counts |
| score-08, 15 | NET ZONE 2 | Simplest: yes, including second pushes. Strong: missed yellows |
| score-09, 16 | LOW BASKET 4 | Overflow only; reason holds |
| score-10, 17 | HIGH BASKET 8 | Yes |
| score-11, 18 | LOW CHAMBER 6 | Overflow only; reason holds |
| score-12, 19 | HIGH CHAMBER 10 | Yes |
| score-13, 20 | LEVEL 1, 3 | AUTO touch, and TELEOP fallback |
| score-21 | LEVEL 2, 15 | Fallback from LEVEL 3; reason holds |
| score-22 | LEVEL 3, 30 | Yes |
| score-23, 24 | RP | Not match points |
| score-57, 59, 61 | 3 own spike, 3 yellow spike, 2 own off-field | Yes |
| score-60 | 2 off-field neutrals | Preload, plus the second in mid and high |
| score-63 to 65 | SUBMERSIBLE pieces | Yellow used; own colour left, slower |
| score-36, 38 | 0 | Nothing paid |
| score-89, 90 | fouls | None assumed |

## Pieces, strong plan (low / mid / high)

| | Low | Middle | High |
|---|---|---|---|
| Preload + yellow spike in AUTO | 1 + 2 | 1 + 3 | 1 + 3 |
| Yellow spike left to TELEOP | 1 | 0 | 0 |
| Second off-field neutral | 0 | 1 | 1 |
| SUBMERSIBLE yellow, AUTO + TELEOP | 0 + 0 | 0 + 4 | 1 + 9 |
| BASKET attempts / expected arrivals | 4 / 2.75 | 9 / 7.6 | 15 / 13.85 |
| Expected misses left in NET ZONE | 0 | 0.7 | 0.9 |
| SPECIMENS, off-field + spike / expected on CHAMBER | 5 / 3.5 | 5 / 4.25 | 5 / 4.65 |
| CLIPS used / left | 5 / 15 | 5 / 15 | 5 / 15 |
| Off-field neutral left | 1 | 0 | 0 |
| Yellow share of SUBMERSIBLE left | 10 | 11 | 10 |
| Most held at once | 1 | 1 | 1 |

Simplest robot: 10 different pieces pushed in every case (1 + 3 + 3 + 3), plus 3 / 2 / 1 second pushes of missed ones. Never more than 1 held.

## Counted twice

Nothing found.
- Preload and second neutral are the 2 off-field neutrals, each used once.
- AUTO and TELEOP SUBMERSIBLE pieces come out of one `neutral_share`.
- NET ZONE points go only to the missed fraction, never to a piece in a BASKET (score-33).
- The simplest robot's second push pays only the failed share, once, in TELEOP.
- A second count applies only to AUTO pieces where `auto_counts` is 2.

## Ranges, rules and reasons
- All eight `gaps.md` ranges match exactly. The new model parameters (`miss_net`, `auto_sub_ok`, `d_rung_obs`, `d_ch_suby`) each have a reason.
- `auto_counts` at its worst (middle): 155.4 - 26.4 = 129.0, matching the script and the document.
- Actions are allowed in their periods and the order works.

## Notes worth 0 points (not counted as problems)
- **TELEOP start, low case:** the one leftover spike cycle is still charged from the BASKET, though the robot starts at the RUNG (41 in to the marks, not 23). This adds 0.7 s, which fits in the 2.6 s spare.
- **`d_ch_suby` = 41 in** is a straight line that clips the SUBMERSIBLE frame. It is used only when the second neutral is skipped and SUBMERSIBLE pieces are scored, which happens in none of the three cases.
- **LEVEL 2 comparison:** `match_model.md` gives LEVEL 2 rates and totals (76.4 / 146.6 / 219.8), but neither JSON has a LEVEL 2 climb time or success rate, and the document does not state them. These figures were not checked.
- **PARK instead of the AUTO touch:** my copy also gives 232.2 in the high case (+7.6) and 155.4 in the middle. It does not include the extra drive to the leftover yellow in the low case, so the document's 73.9 there was not reproduced. The document leaves this as an open choice, with its reason.
- **SPECIMEN preload alternative** (70.5 / 150.7 / 226.8): not reproduced; it is not part of the plan's totals.
