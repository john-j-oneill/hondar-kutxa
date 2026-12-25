# Match model check: INTO THE DEEP, competitive team

Totals reproduce: strong 73.6 / 145.8 / 209.6 and simplest 18.4 / 29.7 / 34.8 (low / mid / high). Sizes below are against the strong model, from changed copies run through `scripts/match_model.py`.

## Scoring facts

| Fact | Worth | Counted by the plan? |
|---|---|---|
| score-07, 14 | PARK 3 | Simplest: yes, AUTO and TELEOP. Strong: ascends instead (score-49), reason holds |
| score-08, 15 | NET ZONE 2 | Simplest: yes. Strong: no. The reason holds for chosen pieces, not for misses (problem 3) |
| score-09, 16 | LOW BASKET 4 | Overflow only; HIGH never fills, reason holds |
| score-10, 17 | HIGH BASKET 8 | Yes |
| score-11, 18 | LOW CHAMBER 6 | Overflow only; reason holds |
| score-12, 19 | HIGH CHAMBER 10 | Yes |
| score-13 | AUTO LEVEL 1, 3 | Yes |
| score-20 | TELEOP LEVEL 1, 3 | No. The reason fails when the climb fails (problem 4) |
| score-21 | LEVEL 2, 15 | As the fallback from LEVEL 3; reason holds |
| score-22 | LEVEL 3, 30 | Yes |
| score-23, 24 | RP | Not match points |
| score-49 to 51 | highest ascent only; retry or lower level | Highest only is respected; the LEVEL 1 fallback is missing |
| score-59, 61 | 3 spike yellows, 2 own off-field | Yes |
| score-57 | 3 own spike SAMPLES | Yes |
| score-60 | 2 off-field neutrals | 1 preloaded; second left out on a reason that does not hold (problem 2) |
| score-63 to 65 | SUBMERSIBLE pieces | Yellow used; own colour left, reason holds (slower) |
| score-36, 38 | 0 | Nothing paid |
| score-89, 90 | fouls | None assumed |

## Pieces, strong plan (low / mid / high)

| | Low | Middle | High |
|---|---|---|---|
| Yellow sent to HIGH BASKET: preload + spike | 1 + 3 | 1 + 3 | 1 + 3 |
| Yellow from SUBMERSIBLE | 0 | 4 | 10 |
| Basket attempts / expected arrivals | 4 / 2.75 | 8 / 6.72 | 14 / 13.1 |
| SPECIMENS: off-field + spike | 2 + 3 | 2 + 3 | 2 + 3 |
| Expected on HIGH CHAMBER | 3.5 | 4.25 | 4.65 |
| CLIPS used / left (of 20) | 5 / 15 | 5 / 15 | 5 / 15 |
| Left: off-field neutral | 1 | 1 | 1 |
| Left: yellow share of SUBMERSIBLE | 10 | 11 | 10 |
| Most held at once | 1 | 1 | 1 |

Spike marks are emptied in all cases (in the low case the third yellow goes in TELEOP). No piece is used that does not exist, and capacities are not exceeded.

Simplest robot: 1 preload + 3 yellow spike + 3 own spike + 3 off-field = 10 pieces pushed in every case, never more than 1 held. Nothing else is reachable.

## Problems, biggest first

### 1. High case leaves 13 s of AUTO idle: +14.4 high (0 low, 0 mid)
score-10, gap 1. AUTO ends at 17.0 of 30 s. One more SUBMERSIBLE yellow to the HIGH BASKET takes 7.5 s with the model's own parameters and still leaves the LEVEL 1 touch (AUTO 24.5 s). TELEOP loses nothing, since 20 neutrals are available and 10 are used. High goes 209.6 to 224.0. `match_model.md` only says the spare time "could start on another piece". Caveat: picking from a random pile in AUTO is harder than the rest of the routine; if that is the reason to skip it, the document should say so.

### 2. Second off-field neutral left behind: +7.0 mid (0 low, 0 high)
score-60, score-17. It is left out because it "would be a 114 in drive to the BASKET". The plan already drives that 114 in empty (the `back` term of the SUBMERSIBLE step), from the OBSERVATION ZONE where the piece would be handed in. Carrying it adds only pickup, line-up and lift. Mid: 145.8 to 152.8, 118.9 of 120 s. High: it does not fit without dropping one SUBMERSIBLE piece (net 0). Low: no time.

### 3. Missed yellows paid nothing: at most +2.5 / +4.2 / +2.6
score-08, 15, 31. A miss under the BASKET may stay in the NET ZONE and earn 2 (twice for AUTO pieces where `auto_counts` is 2). These figures assume every miss lands there, so they are an upper bound. The document calls this "slightly low"; no share is estimated.

### 4. No LEVEL 1 when LEVEL 3 and the LEVEL 2 fallback both fail: +0.8 / +0.4 / +0.1
score-20, 50, 51. A robot that falls back to the floor can still end touching the LOW RUNG for 3.

## Checked, nothing wrong
- All eight ranges match `gaps.md` exactly.
- Biggest unknown at its worst (`auto_counts` = 1, middle): 145.8 - (12.8 + 38.4) / 2 = 120.2, matching the script and the document.
- AUTO pieces are paid twice only where `auto_counts` is 2. Each ascent is paid once per period.
- Actions are legal in their periods, the order works (the HUMAN PLAYER clipping can be interleaved as planned), and all cases are within time.
- No free alliance points are given up.
