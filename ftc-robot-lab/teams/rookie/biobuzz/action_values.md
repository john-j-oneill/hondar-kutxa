# Shared action values: rookie team, BIOBUZZ

Every concept is judged with `action_values.json`. All times, success rates and distances are **assumed**; point values and counts are **sourced** (fact ids in the file). Points here include success chances, so they are averages over many matches, not what one attempt scores.

## Where the values come from

| Values | Source |
|---|---|
| All 25 parameters of `match_model.json` | Copied unchanged (checked by script) |
| `first_need`, `later_extra` | Already match `gaps.md`: first TIP 15 / 8 / 4, later TIPS `first_need + later_extra` = 21 / 12 / 7 |
| `flower_pts`, `bonus_pts`, `garden_pts`, `flowers`, `nectar_area` | Sourced: score-55, 54, 56, 07, 17 |
| `place_s`, `p_flower`, `nectar_flower_s`, `flower_staged_in` | Worked back from the "Points per second" tables in `match_model.md`; the script gives the same seconds and points |
| `flower_cap` 5 / 7 / 9 | `gaps.md` item 7 gives 5 to 9; 7 is our midpoint |
| `p_garden` 0.4 / 0.7 / 0.9 | Shared range in `gaps.md`. `match_model.md` counted every ball, which was optimistic |
| `p_auto_pick` 0.3 / 0.5 / 0.8, `auto_pick_dist_in` 53 | Second AUTO trip in `match_model.md` and `field.md` |
| `nectar_cell_trip` | **New.** NECTAR fetched from the LOADING ZONE (`park_dist_in` each way), same collect, line-up, launch and hit values as POLLEN |

## Seconds and points per action (script output, low / mid / high)

| Action | Seconds | Points | Limit |
|---|---|---|---|
| `leave` | 0.8 / 0.5 / 0.4 | 2.7 / 2.8 / 3.0 | Once |
| `auto_preload` | 9.0 / 5.5 / 3.5 | 0.0 / 0.0 / 0.0 | Once; TIP only if enough balls land |
| `auto_trip` | 24.3 / 15.0 / 9.7 | 0.0 / 0.0 / 20.0 | Optional; does not fit AUTO in the low case |
| `auto_park` | 4.8 / 3.2 / 2.4 | 2.0 / 3.5 / 4.5 | Once |
| `tip_trip` | 25.9 / 15.6 / 9.7 | 1.9 / 4.7 / 9.7 | Average rate; count whole TIPS in a match model |
| `cell_trip` | 25.0 / 14.2 / 8.2 | 4.0 / 5.6 / 6.8 | Once, at the end; less than a TIP's worth |
| `nectar_cell_trip` | 28.7 / 16.5 / 9.6 | 4.0 / 5.6 / 6.8 | 1 NECTAR per TIP until 1:00, then all |
| `flower_nectar` | 25.0 / 15.0 / 9.0 | 2.1 / 6.6 / 11.0 | Last 60 s; bonus once per FLOWER |
| `flower_pollen` | 24.0 / 13.7 / 7.8 | 2.4 / 4.8 / 6.8 | Last 60 s; needs an owned FLOWER with room |
| `garden_trip` | 16.0 / 8.7 / 4.8 | 1.6 / 2.8 / 3.6 | Opponent may remove them |
| `park` | 9.8 / 5.5 / 3.3 | 3.0 / 4.0 / 4.8 | Once |

## Rules for using them

- **TIPS** come in whole numbers over the match. Use `match_rules.tips` in the file, not the per-trip rate.
- **Free points:** if the CELL ever TIPS, subtract the 6 for the 3 staged NECTAR (score-16, score-53). Subtract 1 for each staged own GARDEN POLLEN taken (score-08, score-56). The robot gets no credit for the 4 that sit there.
- **Holding and supply:** at most 4 (match-51); 40 POLLEN exist (score-05).
- **FLOWERS:** nothing goes in before the last 60 s (score-36). Assume a low NECTAR blocks the POLLEN above it (`gaps.md` item 3). The values do not include the opponent capping a FLOWER.
- **Partner:** assumed to do nothing.
- **NECTAR in the CELL** counts as one POLLEN toward a TIP. This is a guess; ball masses are unknown (`gaps.md` item 5).
- **Concepts** may change only which actions they do, how many pieces they hold (at most 4), and distances from `field.md`.
