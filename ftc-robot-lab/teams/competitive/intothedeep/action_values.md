# INTO THE DEEP shared action values: competitive team

One set of values for every scoring action, so all concepts are judged the same way. Data is in `action_values.json` (parameters, then each action's seconds, points, limit and reason) and `flight_shared.json`.

**All points are averages over many matches** (points times chance of success), not what one match would score. For scale, the simplest robot averages 22.3 / 32.9 / 36.6 (low / mid / high), and one real match of it can score from 0 to 38.

## How to read it

- Each row is one piece, or one ascent or park, from the starting pose in its name. "Basket and back" and "chamber, ..., chamber" are loops. "ONE WAY" and "from ..." are not. A concept with other poses changes only the distances.
- AUTO rows include `auto_counts`. It is 1 in the low column and 2 in the middle and high columns (gaps 1), so halve the middle and high AUTO points to see them counted once.
- Limits are shared between rows that use the same pieces: one preload; 3 yellow and 3 own SPIKE MARK SAMPLES; 2 neutral and 2 own off-field SAMPLES, one of which is the preload; `neutral_share` and `sub_own` in the SUBMERSIBLE. The limit column is the middle case for that row alone.
- A robot holds one SAMPLE or SPECIMEN (score-110), so every row moves one piece.
- Past `basket_cap` or `chamber_cap`, a piece goes to the LOW one and scores the `-lb` or `-lc` points.
- AUTO lasts `auto_s_total` and TELEOP `teleop_s_total`. No row uses these two; a plan's periods do.
- Only the highest of the ASCENT and PARK rows counts for a period (score-49).
- Nothing is free: no piece scores until moved, so nothing is subtracted.

## Every action

Made by script from `action_values.json`.

| Id | Action | Seconds low / mid / high | Points low / mid / high | Points/s low / mid / high | Limit (mid) |
|---|---|---|---|---|---|
| a-pre-hb | Preload SAMPLE (from start) to HIGH BASKET | 5.7 / 3.8 / 2.4 | 5.2 / 13.2 / 14.7 | 0.92 / 3.45 / 6.12 | 1 |
| a-pre-lb | Preload SAMPLE (from start) to LOW BASKET | 4.7 / 3.1 / 1.9 | 2.6 / 6.8 / 7.5 | 0.56 / 2.18 / 3.95 | 1 |
| a-spike-hb | Yellow SPIKE MARK SAMPLE (basket and back) to HIGH BASKET | 9.3 / 6.1 / 4.0 | 5.2 / 13.2 / 14.7 | 0.56 / 2.15 / 3.67 | 3 |
| a-spike-lb | Yellow SPIKE MARK SAMPLE (basket and back) to LOW BASKET | 8.3 / 5.4 / 3.5 | 2.6 / 6.8 / 7.5 | 0.31 / 1.25 / 2.14 | 3 |
| a-sub-hb | SUBMERSIBLE SAMPLE (basket and back) to HIGH BASKET | 16.5 / 11.3 / 7.5 | 3.2 / 10.4 / 12.8 | 0.19 / 0.92 / 1.72 | 14 |
| a-sub-lb | SUBMERSIBLE SAMPLE (basket and back) to LOW BASKET | 15.5 / 10.6 / 7.0 | 1.6 / 5.6 / 6.8 | 0.10 / 0.53 / 0.98 | 14 |
| a-own-hb | Own-colour SPIKE MARK SAMPLE (basket to mark to basket) to HIGH BASKET | 18.9 / 13.0 / 9.1 | 5.2 / 13.2 / 14.7 | 0.28 / 1.02 / 1.62 | 3 |
| a-own-lb | Own-colour SPIKE MARK SAMPLE (basket to mark to basket) to LOW BASKET | 17.9 / 12.3 / 8.6 | 2.6 / 6.8 / 7.5 | 0.15 / 0.55 / 0.88 | 3 |
| a-prespec-hc | Preload SPECIMEN (from start) to HIGH CHAMBER | 6.0 / 4.1 / 2.5 | 5.5 / 15.0 / 17.6 | 0.92 / 3.68 / 7.07 | 1 |
| a-prespec-lc | Preload SPECIMEN (from start) to LOW CHAMBER | 6.0 / 4.1 / 2.5 | 3.3 / 9.0 / 10.6 | 0.55 / 2.21 / 4.24 | 1 |
| a-stock-hc | Off-field SPECIMEN clipped before the visit (chamber, zone, chamber) to HIGH CHAMBER | 12.5 / 8.4 / 5.6 | 5.5 / 15.0 / 17.6 | 0.44 / 1.78 / 3.15 | 2 |
| a-stock-lc | Off-field SPECIMEN clipped before the visit (chamber, zone, chamber) to LOW CHAMBER | 12.5 / 8.4 / 5.6 | 3.3 / 9.0 / 10.6 | 0.26 / 1.07 / 1.89 | 2 |
| a-stockw-hc | Off-field SPECIMEN clipped during the visit to HIGH CHAMBER | 12.5 / 8.4 / 5.6 | 5.5 / 15.0 / 17.6 | 0.44 / 1.78 / 3.15 | 2 |
| a-stockw-lc | Off-field SPECIMEN clipped during the visit to LOW CHAMBER | 12.5 / 8.4 / 5.6 | 3.3 / 9.0 / 10.6 | 0.26 / 1.07 / 1.89 | 2 |
| a-ownspec-hc | Own SPIKE MARK SAMPLE delivered, clipped, hung to HIGH CHAMBER | 18.4 / 12.3 / 8.1 | 5.5 / 15.0 / 17.6 | 0.30 / 1.22 / 2.17 | 3 |
| a-ownspec-lc | Own SPIKE MARK SAMPLE delivered, clipped, hung to LOW CHAMBER | 18.4 / 12.3 / 8.1 | 3.3 / 9.0 / 10.6 | 0.18 / 0.73 / 1.30 | 3 |
| a-pre-net | Preload SAMPLE into NET ZONE (from start) | 2.6 / 1.8 / 1.1 | 1.3 / 3.2 / 3.6 | 0.49 / 1.76 / 3.26 | 1 |
| a-push-yellow | Push yellow SPIKE MARK SAMPLE into NET ZONE | 5.2 / 3.6 / 2.2 | 1.3 / 3.2 / 3.6 | 0.25 / 0.90 / 1.67 | 3 |
| a-push-own | Push own SPIKE MARK SAMPLE into NET ZONE | 14.8 / 10.4 / 7.2 | 1.3 / 3.2 / 3.6 | 0.09 / 0.31 / 0.50 | 3 |
| a-l1 | Touch LOW RUNG (from basket) | 5.0 / 3.6 / 2.6 | 2.4 / 2.7 / 2.9 | 0.48 / 0.74 / 1.14 | 1 |
| a-park | PARK (from basket end) | 5.7 / 4.1 / 3.0 | 2.7 / 2.8 / 3.0 | 0.47 / 0.70 / 1.00 | 1 |
| a-subown-hb | SUBMERSIBLE own-colour SAMPLE (basket and back) to HIGH BASKET | 16.5 / 11.3 / 7.5 | 3.2 / 10.4 / 12.8 | 0.19 / 0.92 / 1.72 | 14 |
| a-subown-lb | SUBMERSIBLE own-colour SAMPLE (basket and back) to LOW BASKET | 15.5 / 10.6 / 7.0 | 1.6 / 5.6 / 6.8 | 0.10 / 0.53 / 0.98 | 14 |
| a-hand-hb | Off-field neutral or own SAMPLE handed in (ONE WAY, zone to basket) to HIGH BASKET | 12.7 / 8.6 / 5.8 | 5.2 / 13.2 / 14.7 | 0.41 / 1.54 / 2.54 | 3 |
| a-hand-lb | Off-field neutral or own SAMPLE handed in (ONE WAY, zone to basket) to LOW BASKET | 11.7 / 7.9 / 5.3 | 2.6 / 6.8 / 7.5 | 0.22 / 0.86 / 1.42 | 3 |
| a-subspec-hc | SUBMERSIBLE own-colour SAMPLE delivered, clipped, hung (chamber, sub, zone, chamber) to HIGH CHAMBER | 21.9 / 14.8 / 9.6 | 3.0 / 10.0 / 13.6 | 0.14 / 0.68 / 1.42 | 10 |
| a-subspec-lc | SUBMERSIBLE own-colour SAMPLE delivered, clipped, hung (chamber, sub, zone, chamber) to LOW CHAMBER | 21.9 / 14.8 / 9.6 | 1.8 / 6.0 / 8.2 | 0.08 / 0.41 / 0.85 | 10 |
| a-selfown-hc | Own SPIKE MARK SAMPLE, robot clips it (chamber, mark, chamber) to HIGH CHAMBER | 22.4 / 14.8 / 9.6 | 3.3 / 12.0 / 16.2 | 0.15 / 0.81 / 1.69 | 3 |
| a-selfown-lc | Own SPIKE MARK SAMPLE, robot clips it (chamber, mark, chamber) to LOW CHAMBER | 22.4 / 14.8 / 9.6 | 2.0 / 7.2 / 9.7 | 0.09 / 0.49 / 1.01 | 3 |
| a-selfsub-hc | SUBMERSIBLE own-colour SAMPLE, robot clips it (chamber and back) to HIGH CHAMBER | 22.2 / 14.6 / 9.1 | 1.8 / 8.0 / 12.5 | 0.08 / 0.55 / 1.37 | 10 |
| a-selfsub-lc | SUBMERSIBLE own-colour SAMPLE, robot clips it (chamber and back) to LOW CHAMBER | 22.2 / 14.6 / 9.1 | 1.1 / 4.8 / 7.5 | 0.05 / 0.33 / 0.82 | 10 |
| a-net-spike | Carry a SPIKE MARK yellow SAMPLE into NET ZONE | 6.3 / 4.1 / 2.7 | 1.8 / 3.8 / 4.0 | 0.29 / 0.93 / 1.46 | 3 |
| a-net-sub | Carry a SUBMERSIBLE SAMPLE into NET ZONE | 13.5 / 9.3 / 6.2 | 0.8 / 2.4 / 3.0 | 0.06 / 0.26 / 0.49 | 30 |
| t-pre-none | Drive from AUTO RUNG pose to OBSERVATION ZONE (move only) | 3.8 / 2.7 / 2.1 | 0.0 / 0.0 / 0.0 | 0.00 / 0.00 / 0.00 | 1 |
| t-ch-sub | Drive from CHAMBER to +Y SUBMERSIBLE pickup (move only) | 1.6 / 1.2 / 0.9 | 0.0 / 0.0 / 0.0 | 0.00 / 0.00 / 0.00 | 1 |
| t-spike-hb | Leftover yellow SPIKE MARK SAMPLE (basket and back) to HIGH BASKET | 8.8 / 5.8 / 3.8 | 6.4 / 7.2 / 7.7 | 0.72 / 1.23 / 2.01 | 3 |
| t-spike-lb | Leftover yellow SPIKE MARK SAMPLE (basket and back) to LOW BASKET | 7.8 / 5.1 / 3.3 | 3.2 / 3.6 / 3.9 | 0.41 / 0.71 / 1.17 | 3 |
| t-sub-hb | SUBMERSIBLE yellow SAMPLE (basket and back) to HIGH BASKET | 15.3 / 10.4 / 7.0 | 6.4 / 7.2 / 7.7 | 0.42 / 0.69 / 1.10 | 14 |
| t-sub-lb | SUBMERSIBLE yellow SAMPLE (basket and back) to LOW BASKET | 14.3 / 9.7 / 6.5 | 3.2 / 3.6 / 3.9 | 0.22 / 0.37 / 0.60 | 14 |
| t-subown-hb | SUBMERSIBLE own-colour SAMPLE (basket and back) to HIGH BASKET | 15.3 / 10.4 / 7.0 | 6.4 / 7.2 / 7.7 | 0.42 / 0.69 / 1.10 | 14 |
| t-subown-lb | SUBMERSIBLE own-colour SAMPLE (basket and back) to LOW BASKET | 14.3 / 9.7 / 6.5 | 3.2 / 3.6 / 3.9 | 0.22 / 0.37 / 0.60 | 14 |
| t-own-hb | Own-colour SPIKE MARK SAMPLE (basket to mark to basket) to HIGH BASKET | 16.5 / 11.3 / 8.1 | 6.4 / 7.2 / 7.7 | 0.39 / 0.63 / 0.95 | 3 |
| t-own-lb | Own-colour SPIKE MARK SAMPLE (basket to mark to basket) to LOW BASKET | 15.5 / 10.6 / 7.6 | 3.2 / 3.6 / 3.9 | 0.21 / 0.34 / 0.51 | 3 |
| t-hand-hb | Off-field neutral or own SAMPLE handed in (ONE WAY, zone to basket) to HIGH BASKET | 11.6 / 7.8 / 5.3 | 6.4 / 7.2 / 7.7 | 0.55 / 0.92 / 1.44 | 3 |
| t-hand-lb | Off-field neutral or own SAMPLE handed in (ONE WAY, zone to basket) to LOW BASKET | 10.6 / 7.1 / 4.8 | 3.2 / 3.6 / 3.9 | 0.30 / 0.52 / 0.80 | 3 |
| t-stock-hc | Off-field SPECIMEN clipped before the visit (chamber, zone, chamber) to HIGH CHAMBER | 11.4 / 7.6 / 5.1 | 7.0 / 8.5 / 9.3 | 0.61 / 1.11 / 1.81 | 2 |
| t-stock-lc | Off-field SPECIMEN clipped before the visit (chamber, zone, chamber) to LOW CHAMBER | 11.4 / 7.6 / 5.1 | 4.2 / 5.1 / 5.6 | 0.37 / 0.67 / 1.08 | 2 |
| t-stockw-hc | Off-field SPECIMEN clipped during the visit to HIGH CHAMBER | 12.5 / 7.6 / 5.1 | 7.0 / 8.5 / 9.3 | 0.56 / 1.11 / 1.81 | 2 |
| t-stockw-lc | Off-field SPECIMEN clipped during the visit to LOW CHAMBER | 12.5 / 7.6 / 5.1 | 4.2 / 5.1 / 5.6 | 0.34 / 0.67 / 1.08 | 2 |
| t-ownspec-hc | Own SPIKE MARK SAMPLE delivered, clipped, hung to HIGH CHAMBER | 18.0 / 11.2 / 7.5 | 7.0 / 8.5 / 9.3 | 0.39 / 0.76 / 1.24 | 3 |
| t-ownspec-lc | Own SPIKE MARK SAMPLE delivered, clipped, hung to LOW CHAMBER | 18.0 / 11.2 / 7.5 | 4.2 / 5.1 / 5.6 | 0.23 / 0.45 / 0.75 | 3 |
| t-subspec-hc | SUBMERSIBLE own-colour SAMPLE delivered, clipped, hung (chamber, sub, zone, chamber) to HIGH CHAMBER | 21.5 / 13.7 / 9.0 | 7.0 / 8.5 / 9.3 | 0.33 / 0.62 / 1.04 | 10 |
| t-subspec-lc | SUBMERSIBLE own-colour SAMPLE delivered, clipped, hung (chamber, sub, zone, chamber) to LOW CHAMBER | 21.5 / 13.7 / 9.0 | 4.2 / 5.1 / 5.6 | 0.20 / 0.37 / 0.62 | 10 |
| t-selfown-hc | Own SPIKE MARK SAMPLE, robot clips it (chamber, mark, chamber) to HIGH CHAMBER | 20.9 / 13.7 / 9.0 | 4.2 / 6.8 / 8.6 | 0.20 / 0.50 / 0.95 | 3 |
| t-selfown-lc | Own SPIKE MARK SAMPLE, robot clips it (chamber, mark, chamber) to LOW CHAMBER | 20.9 / 13.7 / 9.0 | 2.5 / 4.1 / 5.1 | 0.12 / 0.30 / 0.57 | 3 |
| t-selfsub-hc | SUBMERSIBLE own-colour SAMPLE, robot clips it (chamber and back) to HIGH CHAMBER | 21.5 / 14.1 / 8.8 | 4.2 / 6.8 / 8.6 | 0.20 / 0.48 / 0.97 | 10 |
| t-selfsub-lc | SUBMERSIBLE own-colour SAMPLE, robot clips it (chamber and back) to LOW CHAMBER | 21.5 / 14.1 / 8.8 | 2.5 / 4.1 / 5.1 | 0.12 / 0.29 / 0.58 | 10 |
| t-net-spike | Carry a SPIKE MARK yellow SAMPLE into NET ZONE | 5.8 / 3.8 / 2.5 | 1.8 / 1.9 / 2.0 | 0.31 / 0.50 / 0.79 | 3 |
| t-net-sub | Carry a SUBMERSIBLE SAMPLE into NET ZONE | 12.3 / 8.4 / 5.7 | 1.8 / 1.9 / 2.0 | 0.15 / 0.23 / 0.35 | 30 |
| t-push-yellow | Push yellow SPIKE MARK SAMPLE into NET ZONE | 4.8 / 3.3 / 2.0 | 1.3 / 1.6 / 1.8 | 0.27 / 0.49 / 0.91 | 3 |
| t-push-hand | Push handed-in SAMPLE from zone to NET ZONE and return | 12.0 / 8.5 / 6.0 | 1.3 / 1.6 / 1.8 | 0.11 / 0.19 / 0.30 | 3 |
| t-push-own | Push own SPIKE MARK SAMPLE into NET ZONE and return | 12.4 / 8.7 / 6.2 | 1.3 / 1.6 / 1.8 | 0.10 / 0.18 / 0.29 | 3 |
| t-l3 | LEVEL 3 ASCENT (from basket) | 24.9 / 17.2 / 10.3 | 15.1 / 21.6 / 26.6 | 0.61 / 1.25 / 2.58 | 1 |
| t-l2 | LEVEL 2 ASCENT (from basket) | 14.9 / 10.2 / 6.3 | 10.6 / 12.8 / 14.2 | 0.71 / 1.25 / 2.24 | 1 |
| t-l1 | LEVEL 1 ASCENT touch (from basket) | 4.4 / 3.2 / 2.3 | 2.4 / 2.7 / 2.9 | 0.55 / 0.84 / 1.26 | 1 |
| t-park | PARK (from basket end) | 4.6 / 3.3 / 2.5 | 2.7 / 2.8 / 3.0 | 0.59 / 0.87 / 1.18 | 1 |
| t-park-ch | PARK (from CHAMBER) | 2.2 / 1.6 / 1.2 | 2.7 / 2.8 / 3.0 | 1.23 / 1.81 / 2.45 | 1 |

## Values kept from the stage 1 models

All are unchanged from `match_model.json` or `match_model_simple.json`.

| Name | Low / mid / high (or value) | Status | Source or reason |
|---|---|---|---|
| `pts_high_basket` | 8 | sourced | score-10, score-17 |
| `pts_low_basket` | 4 | sourced | score-09, score-16 |
| `pts_high_chamber` | 10 | sourced | score-12, score-19 |
| `pts_low_chamber` | 6 | sourced | score-11, score-18 |
| `pts_asc1` | 3 | sourced | score-13, score-20 |
| `pts_asc2` | 15 | sourced | score-21 |
| `pts_asc3` | 30 | sourced | score-22 |
| `auto_s_total` | 30 | sourced | score-01 |
| `teleop_s_total` | 120 | sourced | score-03 |
| `spike_yellow` | 3 | sourced | score-59 (one per mark, gaps 13); our half is the blue side, score-103 |
| `spike_own` | 3 | sourced | score-57 (one per mark, gaps 13) |
| `outside_own` | 2 | sourced | score-61 |
| `clips` | 20 | sourced | score-62 |
| `auto_counts` | 1 / 2 / 2 | assumed | gaps.md range, used exactly: times an AUTO element left in place is counted (gap 1) |
| `hp_s` | 10 / 6 / 3 | assumed | gaps.md range, used exactly: HUMAN PLAYER, zone clear to SPECIMEN staged (gap 2) |
| `early_clip` | 0 / 2 / 2 | assumed | gaps.md range, used exactly: off-field SAMPLES clipped before a zone visit (gap 2) |
| `chamber_cap` | 7 / 10 / 15 | assumed | gaps.md range, used exactly: SPECIMENS per CHAMBER |
| `basket_cap` | 8 / 14 / 20 | assumed | gaps.md range, used exactly: SAMPLES per BASKET |
| `asc_slots` | 1 / 2 / 2 | assumed | gaps.md range, used exactly: alliance robots that can ASCEND L2/L3 (gap 3); partner does nothing, so ours takes one |
| `powered_hold` | 0 / 0 / 1 | assumed | gaps.md range, used exactly: powered holding counts (gap 4); if not, the hang needs a latch step |
| `neutral_share` | 10 / 15 / 20 | assumed | gaps.md range, used exactly: share of the 30 SUBMERSIBLE neutrals |
| `d_start_basket` | 23 | assumed | inches; start touching -X wall below NET ZONE tape (match-36, match-35) near (-63,36) to scoring pose (-59,59) by BASKET at (-65.5,65.5), field.md |
| `d_basket_spike` | 23 | assumed | inches; basket pose (-59,59) to pickup pose (-36,58) beside the B6 SPIKE MARKS (field.md, picture-read) |
| `d_basket_sub` | 60 | assumed | inches; basket pose to pickup pose (-8,27) at the +Y barrier of the SUBMERSIBLE (field.md) |
| `d_obs_spike` | 19 | assumed | inches; OBSERVATION ZONE pose (-55,-55) to pickup pose (-36,-58) at B1 SPIKE MARKS (field.md) |
| `d_obs_ch` | 55 | assumed | inches; OBSERVATION ZONE pose to hanging pose (-33,-5) facing the blue CHAMBERS at X=-23.4 (field.md) |
| `d_basket_obs` | 114 | assumed | inches; basket pose to OBSERVATION ZONE pose, the length of the blue side (field.md) |
| `d_basket_rung` | 60 | assumed | inches; basket pose to (-8,28) outside the SUBMERSIBLE ZONE by the blue-banded +Y RUNGS (field.md); longest approach, so used for the endgame |
| `spd` | 25 / 35 / 45 | assumed | average in/s on short TELEOP hops including accelerating and stopping; competitive team with mecanum wheels (brief-02, brief-10) on a 12 ft field |
| `auto_spd` | 20 / 28 / 38 | assumed | autonomous paths run slower than driven ones to stay accurate |
| `collect_floor_s` | 2.5 / 1.5 / 1 | assumed | one loose SAMPLE at a known SPIKE MARK, 3.5 x 1.5 x 1.5 in |
| `collect_sub_s` | 6 / 4 / 2.5 | assumed | pick an allowed colour out of 60 randomly placed pieces over a barrier (score-63 to 65, gaps 9) |
| `collect_wall_s` | 2.5 / 1.5 / 1 | assumed | SPECIMEN staged by the HUMAN PLAYER in a chosen orientation (score-88) |
| `drop_s` | 1.5 / 1 / 0.5 | assumed | set a SAMPLE down anywhere in the 36.6 x 13.1 in OBSERVATION ZONE |
| `line_basket_s` | 1.5 / 1 / 0.5 | assumed | 8.85 x 5.5 in opening (score-78, 79) in a fixed corner |
| `lift_s` | 3 / 2 / 1.3 | assumed | raise to above the 43 in high lip, release, lower (field.md) |
| `line_ch_s` | 1.5 / 1 / 0.5 | assumed | 26.5 in of pipe to aim at, square to the frame |
| `hang_s` | 3 / 2 / 1.2 | assumed | push a CLIP onto the 1.05 in pipe at 26 in; force unknown (gaps 6) |
| `auto_ok` | 0.65 / 0.8 / 0.9 | assumed | chance each AUTO BASKET piece scores; practised routine by a competitive team, fixed positions |
| `basket_ok` | 0.8 / 0.88 / 0.95 | assumed | chance a TELEOP BASKET attempt scores, driven, fixed target |
| `ch_ok` | 0.7 / 0.85 / 0.93 | assumed | chance a SPECIMEN ends fully supported (score-37); CLIP forces unknown (gaps 6) |
| `touch_s` | 2 / 1.5 / 1 | assumed | reach to contact the LOW RUNG at 20 in in AUTO |
| `asc1_ok` | 0.8 / 0.9 / 0.98 | assumed | contact only (score-40) |
| `pts_net` | 2 | sourced | score-08, score-15 |
| `miss_net` | 0 / 0.5 / 0.8 | assumed | share of missed yellow SAMPLES that stay at least partly in the NET ZONE (score-31): the BASKET stands about 6 to 7 in from the walls, well inside the 22.75 in zone (field.md), but bounce is unknown (gaps 5) |
| `outside_neutral` | 2 | sourced | score-60 |
| `auto_sub_ok` | 0.4 / 0.6 / 0.75 | assumed | chance an AUTO piece picked from the SUBMERSIBLE scores: colour and position are random (score-63 to 65, gaps 9), unlike a SPIKE MARK |
| `d_rung_obs` | 95 | assumed | inches; AUTO ends at the +Y RUNG pose (-8,28); to the OBSERVATION ZONE pose (-55,-55) (field.md) |
| `d_ch_suby` | 41 | assumed | inches; CHAMBER pose (-33,-5) to the +Y barrier pickup pose (-8,27) (field.md) |
| `asc3_s` | 20 / 14 / 9 | assumed | two-stage climb from the floor to above the LOW RUNG (score-42, 47, 48); the longest and least practised action |
| `asc3_ok` | 0.3 / 0.55 / 0.8 | assumed | hardest task in the game; load rating and sway of the SUBMERSIBLE unknown (gaps 3) |
| `latch_s` | 2.5 / 1.5 / 1 | assumed | extra time to set a hold that works unpowered |
| `asc2_fallback` | 0.5 / 0.7 / 0.85 | assumed | chance a failed LEVEL 3 still ends supported at LEVEL 2 (score-51) |
| `pts_park` | 3 | sourced | score-07, score-14 |
| `d_start_net` | 23 | assumed | inches; start pose to just inside the NET ZONE pushing the preload (field.md) |
| `d_spike_net` | 22 | assumed | inches; yellow SPIKE MARKS to the NET ZONE corner (field.md) |
| `d_own_net` | 118 | assumed | inches; own SPIKE MARKS on B1 to the NET ZONE (field.md) |
| `d_obs_net` | 113 | assumed | inches; OBSERVATION ZONE to NET ZONE (field.md) |
| `push_gather_s` | 3 / 2 / 1 | assumed | get behind one loose SAMPLE and square up, with a flat bumper and no mechanism |
| `push_ok` | 0.65 / 0.8 / 0.9 | assumed | a pushed SAMPLE ends at least partly in the NET ZONE (score-31); long pushes can lose it |
| `park_ok` | 0.9 / 0.95 / 1 | assumed | partly inside the zone is enough (score-39) |

## Values added here

| Name | Low / mid / high (or value) | Status | Source or reason |
|---|---|---|---|
| `sub_own` | 15 | sourced | score-64 (blue, our side); Championship extras (score-68) not counted |
| `preload` | 1 | sourced | score-66 |
| `asc2_s` | 10 / 7 / 5 | assumed | one climb from the floor onto the LOW RUNG (20 in) until fully supported (score-41): about half the LEVEL 3 time, no transfer to the HIGH RUNG. Same values behind the LEVEL 2 figures in match_model.md |
| `asc2_ok` | 0.65 / 0.82 / 0.93 | assumed | chance a LEVEL 2 attempt ends fully supported: one stage, more often than LEVEL 3 (0.55 mid), less often than a touch (0.9); sway and load rating unknown (gaps 3). Same values behind the LEVEL 2 figures in match_model.md |
| `lift_low_s` | 2 / 1.3 / 0.8 | assumed | raise to above the 25.75 in LOW BASKET lip, release, lower: about two thirds of the high lift time |
| `auto_ch_ok` | 0.55 / 0.75 / 0.88 | assumed | chance an AUTO SPECIMEN ends fully supported: below the driven ch_ok because alignment has no driver; CLIP force unknown (gaps 6) |
| `auto_sub_ch_ok` | 0.3 / 0.5 / 0.68 | assumed | chance an AUTO SPECIMEN made from a SUBMERSIBLE piece ends supported: random position and colour (as auto_sub_ok) and no driver to hang it (as auto_ch_ok) |
| `net_ok` | 0.9 / 0.96 / 0.99 | assumed | chance a carried SAMPLE set down in the NET ZONE ends at least partly inside (score-31); 22.75 in triangle |
| `clip_get_s` | 2 / 1 / 0.5 | assumed | per SPECIMEN share of time collecting loose CLIPS that the HUMAN PLAYER has put in the OBSERVATION ZONE (CLIPS are unlimited, score-110) |
| `clip_self_s` | 6 / 4 / 2.5 | assumed | robot attaches a CLIP to the SAMPLE it holds (manual p54 allows it); force and fit unknown (gaps 6) |
| `clip_self_ok` | 0.6 / 0.8 / 0.92 | assumed | chance the self-attached CLIP makes a SPECIMEN that can be hung; no force data (gaps 6) |
| `d_start_ch` | 30 | assumed | inches; start touching -X wall near (-63,-10) to CHAMBER pose (-33,-5) (field.md) |
| `d_own_basket` | 119 | assumed | inches; own SPIKE MARK pickup pose (-36,-58) to basket pose (-59,59), passing outside the CHAMBER face (field.md) |
| `d_ch_subn` | 37 | assumed | inches; CHAMBER pose (-33,-5) to the -Y barrier pickup pose (-8,-27), a little over the straight 33 in to clear the frame corner (field.md) |
| `d_sub_obs` | 55 | assumed | inches; -Y barrier pickup pose (-8,-27) to OBSERVATION ZONE pose (-55,-55) (field.md) |

## LEVEL 2 against LEVEL 3

`match_model.md` compared the two without stating LEVEL 2's values. They are `asc2_s` 10 / 7 / 5 s and `asc2_ok` 0.65 / 0.82 / 0.93. A script search found these as the values that give its published LEVEL 2 rates (0.71 / 1.25 / 2.24 points/s) and whole-match averages (76.4 / 146.6 / 219.8, against 74.5 / 155.4 / 224.6 with LEVEL 3). They are assumed, like the LEVEL 3 ones, and have no test behind them. A failed LEVEL 2 is credited with a touch only (`asc1_ok`).

## One difference from `match_model.md`

Its "SPECIMEN from SUBMERSIBLE" rate (0.29 / 0.55 / 1.06) and its two alternative SPECIMEN totals used values it did not state and the JSON does not hold. The `t-subspec-hc` row here replaces that rate, with the route and values written out. Those alternative totals should not be used to compare concepts.

## Pieces in the air (`flight_shared.json`)

- LAUNCHING is not allowed (score-122, 123). The file covers drops and short expulsions into the HIGH and LOW BASKET, the NET ZONE and the OBSERVATION ZONE. SPECIMENS are hung by contact, so they have no flight target.
- The manual gives no SAMPLE mass or drag, so both are wide assumed ranges. The ball size is assumed too.
- The post-side lip is set 2 in above the field-side lip. That and the BASKET position are uncertain (gaps 8).
- A shot counts only if the whole piece enters without touching an edge. This is stricter than the rule for the NET ZONE, and it ignores bounces that still drop in.
- A test run of a straight drop into either BASKET gave hit rates of 0.45 / 0.80 / 0.98. `basket_ok` is 0.80 / 0.88 / 0.95. Where a concept has a `flight.json`, use its own hit rate in place of the aim part of `basket_ok` or `auto_ok`.

## Left out

| What | Why |
|---|---|
| Moving your own scored piece (NET ZONE to BASKET, LOW to HIGH CHAMBER) | The manual is silent (gaps 16) |
| Red SAMPLES, and the marks on the red half | Opponent's (G411, G404) |
| Championship extra SAMPLES (score-67, 68) | Not the State event |
| A partner's climb or pieces | Not this robot |
| Neutral SPECIMEN, or SPECIMEN in a BASKET or NET ZONE | Worth 0 (score-36, 38) |
| Ranking points and tiebreakers (score-23 to 28) | Not match points |
| Fouls | None assumed |
