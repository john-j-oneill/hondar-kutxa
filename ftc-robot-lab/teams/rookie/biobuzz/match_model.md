# Match model: rookie team, BIOBUZZ

**Every total here is an average over many matches, not a score one match could have.** Success chances are multiplied into the points.

- Full robot, average: **26.9 / 48.8 / 136.6 points** (low / mid / high).
- Simplest robot, average: **7.7 / 10.3 / 12.2 points**. One real match scores at least **0** and at most **13**. A team with no AUTO that parks in TELEOP scores 5.

That is why fractions appear. Every time and success rate is **assumed**. Point values and limits are **sourced** (fact ids in the JSON files).

## The team and its goal

- Rookie team (brief-01). The goals are a robot in the ballpark of the REV kitbot (brief-02) with one solid way to score, not just moving or parking (brief-03).
- The team does not want to copy the kitbot, but would rather measure against it (brief-08, brief-09). The $250 and $1000 prices in the brief are only an example (brief-10, brief-11).
- The kitbot launches only POLLEN, which the team calls solid but need not copy (brief-12, brief-13).
- The model counts one scoring action, launching POLLEN into the up CELL of our HIVE, plus leaving and parking. It is a yardstick for comparing concepts. It is **not** a measurement of the kitbot: we have no timing or scoring data for it.
- The brief names no wins or ranking points as a goal. It appears to need a robot that scores reliably, match after match.

## Scoring actions

| Action | Points | Limits and timing | Facts |
|---|---|---|---|
| LEAVE | 3 | AUTO only, stop touching the wall | score-46, score-48 |
| PARK | 5 in AUTO, 5 in TELEOP | at least partly in own LOADING ZONE; judged at end of each period | score-47, score-49, score-50 |
| HIVE TIP | 20 | only by LAUNCHING into the up CELL; counts until all is at rest | score-22, score-32, score-51, score-52 |
| Ball left in up CELL | 2 each | judged at match end | score-24, score-53 |
| Ball in an owned FLOWER | 2 each | owner has the top NECTAR; NECTAR only in last 60 s | score-37, score-39, score-55, match-57 |
| Bottom NECTAR Bonus | 5 per FLOWER | lowest NECTAR | score-38, score-54 |
| Ball in own GARDEN | 1 each | judged at end; either alliance may remove | score-26, score-45, score-56 |

Limits the plan respects:

- **Holding:** at most 4 at once (match-51). Every trip is 4.
- **Supply:** 40 POLLEN exist (score-05). We start with 4; FLOWERS hold 16 and GARDENS 8, shared or partly the opponent's. The partner's 4 are not counted. The mid case launches 28 in TELEOP and the high case 48, so the high case depends on picking spilled balls up again.
- **After scoring:** balls stay in the up CELL until it TIPS, then spill. Where they land is unknown (gap 2). No catching them in the air (match-55).
- **AUTO:** no touching elements on the opponent's side (match-44). Nothing powered in the transition (match-45).
- **HIVE:** no contact or other ways of moving it (match-67).

## Distances

From `field.md`, straight lines between approximate positions, computed by script (**assumed**, about +/-2 in. or worse).

| Route | Inches |
|---|---|
| Audience wall to audience launch spot (X -12.75, Y -48) | 15 |
| Audience FLOWER to audience launch spot | 39 |
| Left FLOWER to audience launch spot | 53 |
| Far FLOWER to far launch spot (Y +48) | 16 |
| Audience launch spot to red LOADING ZONE | 97 |
| Far launch spot to red LOADING ZONE | 51 |

The launch spot, about 29 in. from the nearer edge of the CELL opening, is our assumption. The model uses 60 / 40 / 25 in. one way for a trip.

## Script output: full robot

### low: 26.9 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | drive off wall to launch spot | 0.8 | 2.7 | 3.60 |
| auto | line up | 4.0 | 0.0 | 0.00 |
| auto | launch 4 pre-loads (a TIP if enough) | 5.0 | 0.0 | 0.00 |
| auto | drive to LOADING ZONE, park | 4.8 | 2.0 | 0.41 |
| driver | collect (all cycles) | 40.0 | 0.0 | 0.00 |
| driver | drive out and back (all cycles) | 24.0 | 0.0 | 0.00 |
| driver | line up (all cycles) | 16.0 | 0.0 | 0.00 |
| driver | launch (all cycles): TIPS | 20.0 | 0.0 | 0.00 |
| driver | wait and switch sides after TIPS | 3.4 | 0.0 | 0.00 |
| driver | park | 9.8 | 3.0 | 0.30 |
| driver | end: balls left in up CELL | 0.0 | 19.2 | - |
| driver | end: staged NECTAR points given up by tipping | 0.0 | 0.0 | - |

auto: 14.6 of 30 s used

driver: 113.3 of 120 s used

### mid: 48.8 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | drive off wall to launch spot | 0.5 | 2.8 | 5.70 |
| auto | line up | 2.5 | 0.0 | 0.00 |
| auto | launch 4 pre-loads (a TIP if enough) | 3.0 | 0.0 | 0.00 |
| auto | drive to LOADING ZONE, park | 3.2 | 3.5 | 1.08 |
| driver | collect (all cycles) | 42.0 | 0.0 | 0.00 |
| driver | drive out and back (all cycles) | 18.7 | 0.0 | 0.00 |
| driver | line up (all cycles) | 17.5 | 0.0 | 0.00 |
| driver | launch (all cycles): TIPS | 21.0 | 40.0 | 1.90 |
| driver | wait and switch sides after TIPS | 9.8 | 0.0 | 0.00 |
| driver | park | 5.5 | 4.0 | 0.73 |
| driver | end: balls left in up CELL | 0.0 | 4.4 | - |
| driver | end: staged NECTAR points given up by tipping | 0.0 | -6.0 | - |

auto: 9.2 of 30 s used

driver: 114.5 of 120 s used

### high: 136.6 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | drive off wall to launch spot | 0.4 | 3.0 | 8.00 |
| auto | line up | 1.5 | 0.0 | 0.00 |
| auto | launch 4 pre-loads (a TIP if enough) | 2.0 | 0.0 | 0.00 |
| auto | drive to LOADING ZONE, park | 2.4 | 4.5 | 1.86 |
| driver | collect (all cycles) | 42.0 | 0.0 | 0.00 |
| driver | drive out and back (all cycles) | 15.0 | 0.0 | 0.00 |
| driver | line up (all cycles) | 18.0 | 0.0 | 0.00 |
| driver | launch (all cycles): TIPS | 24.0 | 120.0 | 5.00 |
| driver | wait and switch sides after TIPS | 17.5 | 0.0 | 0.00 |
| driver | park | 3.3 | 4.8 | 1.45 |
| driver | end: balls left in up CELL | 0.0 | 10.4 | - |
| driver | end: staged NECTAR points given up by tipping | 0.0 | -6.0 | - |

auto: 6.3 of 30 s used

driver: 119.8 of 120 s used

### What matters most (middle case is 48.8)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| first_need | 38.8 | 68.8 | 30.0 | assumed |
| hit | 41.6 | 57.2 | 15.6 | assumed |
| collect_s | 41.6 | 54.4 | 12.8 | assumed |
| later_extra | 44.8 | 50.8 | 6.0 | assumed |
| hit_auto | 46.8 | 50.3 | 3.6 | assumed |
| p_apark | 47.2 | 49.8 | 2.5 | assumed |
| p_tpark | 47.8 | 49.5 | 1.8 | assumed |
| speed_ips | 47.1 | 48.8 | 1.6 | assumed |
| line_s | 47.1 | 48.8 | 1.6 | assumed |
| launch_s | 47.1 | 48.8 | 1.6 | assumed |
| dist_in | 47.1 | 48.8 | 1.6 | assumed |
| p_leave | 48.6 | 48.9 | 0.3 | assumed |
| switch_s | 48.8 | 48.8 | 0.0 | assumed |
| park_slack_s | 48.8 | 48.8 | 0.0 | assumed |
| park_dist_in | 48.8 | 48.8 | 0.0 | assumed |

## Script output: simplest robot

It only drives: LEAVE and both PARKS. Every later concept has to beat it.

Its totals are averages over many matches. One real match scores from 0 to 13.

### low: 7.7 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | drive off the wall | 3.0 | 2.7 | 0.90 |
| auto | drive to LOADING ZONE, park | 4.8 | 2.0 | 0.41 |
| driver | drive to LOADING ZONE, park | 9.8 | 3.0 | 0.30 |

auto: 7.8 of 30 s used

driver: 9.8 of 120 s used

### mid: 10.3 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | drive off the wall | 3.0 | 2.8 | 0.95 |
| auto | drive to LOADING ZONE, park | 3.2 | 3.5 | 1.08 |
| driver | drive to LOADING ZONE, park | 5.5 | 4.0 | 0.73 |

auto: 6.2 of 30 s used

driver: 5.5 of 120 s used

### high: 12.2 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | drive off the wall | 3.0 | 3.0 | 1.00 |
| auto | drive to LOADING ZONE, park | 2.4 | 4.5 | 1.86 |
| driver | drive to LOADING ZONE, park | 3.3 | 4.8 | 1.45 |

auto: 5.4 of 30 s used

driver: 3.3 of 120 s used

### What matters most (middle case is 10.3)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| p_apark | 8.8 | 11.3 | 2.5 | assumed |
| p_tpark | 9.3 | 11.1 | 1.8 | assumed |
| p_leave | 10.2 | 10.5 | 0.3 | assumed |
| speed_ips | 10.3 | 10.3 | 0.0 | assumed |
| park_slack_s | 10.3 | 10.3 | 0.0 | assumed |
| park_dist_in | 10.3 | 10.3 | 0.0 | assumed |

## Points the alliance gets for doing nothing

Not credited to the robot.

- 4 POLLEN staged in our GARDEN: 4 points if nobody removes them (score-08, score-56).
- 3 NECTAR staged in our up CELL: 6 points if it never TIPS (score-16, score-53).
- Together 10 points. The full model subtracts the 6 whenever it TIPS. It does not take balls from our own GARDEN.

## What a strong match looks like

Mid case, partner does nothing. The points are averages over many matches and add to the 48.8 average. Ball counts are expected values, so a real TIP can come a trip earlier or later.

| When | Time left | What happens | Balls landed in CELL so far (expected) | Points |
|---|---|---|---|---|
| AUTO 0.0 to 0.5 s | - | drive off wall to launch spot |  | 2.8 |
| AUTO 0.5 to 3.0 s | - | line up |  | 0.0 |
| AUTO 3.0 to 6.0 s | - | launch 4 pre-loads (a TIP if enough) | 2.6 | 0.0 |
| AUTO 6.0 to 9.2 s | - | drive to LOADING ZONE, park |  | 3.5 |
| TELEOP 0:00 to 0:16 | 2:00 | trip 1: collect 4, drive, line up, launch | 5.4 | 0 |
| TELEOP 0:16 to 0:31 | 1:44 | trip 2: collect 4, drive, line up, launch; **TIP**, switch sides | 8.2 | 20 |
| TELEOP 0:31 to 0:47 | 1:29 | trip 3: collect 4, drive, line up, launch | 11.0 | 0 |
| TELEOP 0:47 to 1:02 | 1:13 | trip 4: collect 4, drive, line up, launch | 13.8 | 0 |
| TELEOP 1:02 to 1:18 | 0:58 | trip 5: collect 4, drive, line up, launch | 16.6 | 0 |
| TELEOP 1:18 to 1:33 | 0:42 | trip 6: collect 4, drive, line up, launch | 19.4 | 0 |
| TELEOP 1:33 to 1:49 | 0:27 | trip 7: collect 4, drive, line up, launch; **TIP**, switch sides | 22.2 | 20 |
| TELEOP 1:49 to 1:54 | 0:11 | drive to LOADING ZONE, park | | 4.0 |
| End | 0:00 | balls left in up CELL count; staged NECTAR points given up | 2.2 left | -1.6 |

- No AUTO TIP: 4 pre-loads are not enough in the mid case. In the high case 4 are needed and the expected number that stay is below 4, so the script counts none. If all 4 stay, that match gains a TIP worth 20 more.
- In the low case there is no TIP at all. Every point from launching is balls left in the CELL.

## Points per second

Each action on its own, computed by script. Points are averages that include success chances. The time for a TIP trip includes its share of switching sides.

### low

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| - | LEAVE | 0.8 | 2.7 | 3.60 |
| - | AUTO PARK | 4.8 | 2.0 | 0.41 |
| - | TELEOP PARK | 9.8 | 3.0 | 0.30 |
| - | 4 POLLEN launched toward a TIP | 25.9 | 1.9 | 0.07 |
| - | 4 POLLEN launched and left in up CELL | 25.0 | 4.0 | 0.16 |
| - | 1 NECTAR on a FLOWER (own it, bonus) | 25.0 | 2.1 | 0.08 |
| - | 4 POLLEN into a FLOWER already owned | 24.0 | 2.4 | 0.10 |
| - | 4 POLLEN to own GARDEN | 16.0 | 4.0 | 0.25 |

### mid

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| - | LEAVE | 0.5 | 2.8 | 5.70 |
| - | AUTO PARK | 3.2 | 3.5 | 1.08 |
| - | TELEOP PARK | 5.5 | 4.0 | 0.73 |
| - | 4 POLLEN launched toward a TIP | 15.6 | 4.7 | 0.30 |
| - | 4 POLLEN launched and left in up CELL | 14.2 | 5.6 | 0.40 |
| - | 1 NECTAR on a FLOWER (own it, bonus) | 15.0 | 6.6 | 0.44 |
| - | 4 POLLEN into a FLOWER already owned | 13.7 | 4.8 | 0.35 |
| - | 4 POLLEN to own GARDEN | 8.7 | 4.0 | 0.46 |

### high

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| - | LEAVE | 0.4 | 3.0 | 8.00 |
| - | AUTO PARK | 2.4 | 4.5 | 1.86 |
| - | TELEOP PARK | 3.3 | 4.8 | 1.45 |
| - | 4 POLLEN launched toward a TIP | 9.7 | 9.7 | 1.00 |
| - | 4 POLLEN launched and left in up CELL | 8.2 | 6.8 | 0.82 |
| - | 1 NECTAR on a FLOWER (own it, bonus) | 9.0 | 11.0 | 1.23 |
| - | 4 POLLEN into a FLOWER already owned | 7.8 | 6.8 | 0.88 |
| - | 4 POLLEN to own GARDEN | 4.8 | 4.0 | 0.84 |

### How often each can be done

| Action | Limit |
|---|---|
| LEAVE, AUTO PARK, TELEOP PARK | Once each |
| Toward a TIP | Repeats as long as time and balls last; 0 / 2 / 6 TIPS in the low / mid / high cases |
| Left in the up CELL | Once, at match end. It holds one ball less than a TIP takes: at most 28 / 14 / 6 points in the starting CELL and 40 / 22 / 12 in a later one (low / mid / high) |
| NECTAR on a FLOWER | Last 60 s only. The bonus is once per FLOWER, 4 FLOWERS; 5 NECTAR are in our ALLIANCE AREA |
| POLLEN into an owned FLOWER | Needs a FLOWER we own; capacity 5 to 9 balls (gap 7) |
| POLLEN to own GARDEN | Limited by supply and by room in the zone, which was not worked out |

### Best first

LEAVE and both PARKS come first in every case, once each. Among the rest:

| Case | Repeatable, best first | Capped: left in CELL, per second |
|---|---|---|
| low | own GARDEN 0.25, owned FLOWER 0.10, NECTAR on FLOWER 0.08, toward a TIP 0.07 | 0.16 |
| mid | own GARDEN 0.46, NECTAR on FLOWER 0.44, owned FLOWER 0.35, toward a TIP 0.30 | 0.40 |
| high | NECTAR on FLOWER 1.23, toward a TIP 1.00, owned FLOWER 0.88, own GARDEN 0.84 | 0.82 |

**The order changes** across the unknowns. A rate for leaving balls in the CELL does not make it better than tipping, because it stops at a full CELL. GARDEN pushing rates well on paper, but it is 1 point a ball and the opponent can remove them.

### When to leave balls instead of tipping

A TIP is 20 points. A CELL one ball short of tipping is worth 2 points a ball. The first TIP also gives up the 6 staged NECTAR points. Compare whole totals, not rates.

**The last TIP**, with N balls needed and R balls still able to land in that CELL (balls beyond a TIP go in the next CELL at 2 each). Computed by script for N from 7 to 22:

| CELL | Stopping short wins only if | Otherwise |
|---|---|---|
| Starting CELL (no TIP yet) | N is 9 or more, and R is from N to 2N - 9 | TIP |
| A later CELL | N is 12 or more, and R is from N to 2N - 12 | TIP |

**The whole match**, with the balls landed held at each case's total and a later TIP taking 4 more than the first. Points are averages from balls only, after giving up the NECTAR. "Never" leaves everything in the starting CELL.

| First TIP takes | Mid: always TIP | Mid: never | Mid: best | High: always TIP | High: never | High: best |
|---|---|---|---|---|---|---|
| 4 | 58.4 | 6.0 | 58.4 (3 TIPS) | 114.4 | 6.0 | 114.4 (6 TIPS) |
| 6 | 46.4 | 10.0 | 46.4 (2 TIPS) | 90.4 | 10.0 | 90.4 (4 TIPS) |
| 8 | 38.4 | 14.0 | 38.4 (2 TIPS) | 74.4 | 14.0 | 76.0 (3 TIPS) |
| 9 | 34.4 | 16.0 | 38.0 (1 TIP) | 72.4 | 16.0 | 72.4 (3 TIPS) |
| 10 | 38.4 | 18.0 | 38.4 (1 TIP) | 66.4 | 18.0 | 66.4 (3 TIPS) |
| 12 | 34.4 | 22.0 | 34.4 (1 TIP) | 54.4 | 22.0 | 64.0 (2 TIPS) |
| 15 | 28.4 | 28.0 | 28.4 (1 TIP) | 54.4 | 28.0 | 54.4 (2 TIPS) |
| 16 | 26.4 | 30.0 | 30.0 (0 TIPS) | 50.4 | 30.0 | 52.0 (1 TIP) |
| 18 | 22.4 | 34.0 | 34.0 (0 TIPS) | 42.4 | 34.0 | 56.0 (1 TIP) |

- Never tipping beats always tipping only when the balls barely cover one TIP: with the mid total, a first TIP of 16 or more; with the low total (9.6 balls), exactly 9. It does not happen in the high case up to 18.
- Sometimes the best is in between: TIP, then stop short of the last one.
- In the three main cases, always tipping is already the best choice, so the main totals stand.

**Recommendation for drivers:** keep launching and TIP. Stop short only on the last CELL, under the conditions above. That needs a counted N and a driver who counts balls. If N varies, one ball too many TIPS the CELL and swaps the held points for 20.

### Alternative: add a FLOWER ending

A second action, not in the main model: stop launching early and put NECTAR on one or two FLOWERS in the last 60 s.

### FLOWER ending, 1 flower(s) (average totals)
low total 25.0; driver 112.4/120
mid total 53.8; driver 113.9/120
high total 140.9; driver 119.1/120

### FLOWER ending, 2 flower(s) (average totals)
low total 23.1; driver 111.6/120
mid total 54.8; driver 113.3/120
high total 139.2; driver 118.3/120

It adds little at mid and high, and lowers the low case. It needs a second ability, against the "one solid way" goal. It rests on three guesses: staged POLLEN counting in the FLOWER, the opponent not capping it, and a NECTAR placement the manual does not describe in detail (gaps 3, 7).

### Alternative: a second trip in AUTO

The main model leaves **15.4 / 20.8 / 23.7 s** of AUTO unused (low / mid / high). The alternative launches the pre-loads, takes 4 POLLEN from the left FLOWER (red side, 53 in. away), launches them, then parks. It is allowed: it stays on our side (match-44), takes POLLEN from the bottom (match-71) and holds 4 (match-51). Success of the pickup is assumed at 0.3 / 0.5 / 0.8.

| Case | AUTO time | Average match total | Against the main model |
|---|---|---|---|
| low | 38.9 s, **does not fit** | 26.9 (trip skipped) | 0 |
| mid | 24.3 s | 51.4 | +2.6 |
| high | 15.9 s | 148.1 | +11.5 |

In the high case the extra balls make an AUTO TIP and a seventh TIP in the match. The gain depends on a rookie autonomous that can pick up from a FLOWER. It is not in the main model.

## Ranking points

| RP | Can one robot earn it alone? |
|---|---|
| SWARM, 16 LEAVE + PARK points (score-65) | **No.** One robot can get 13 at most. It needs the partner for at least one LEAVE or PARK. |
| POLLINATOR 1, 4 TIPS (score-66) | Only in favorable cases. The high case has 6; the mid case has 2, and 3 if a first TIP takes 4 POLLEN. |
| POLLINATOR 2, 7 TIPS (score-67) | **No** in the main model. The high case reaches 7 only with the second AUTO trip above. |
| WIN 3 RP, TIE 1 RP (score-60, score-61) | Depends on the opponent; not modelled. |

TIPS are also a ranking tiebreaker (score-86).

## What matters most

| Assumption | Why it moves the answer | Cheap test |
|---|---|---|
| **Balls per TIP** (`first_need`, with `later_extra`) | Largest swing, 30 points around the mid case. Also decides whether the last TIP is worth taking. | Count balls into a real HIVE, starting with 3 NECTAR and then empty; 10 tries each. Without one, ask a team or event that has a field, or the official Q&A. A home-made rocker would only be a guess, since the damping is unknown. |
| **Share of launches that stay in** (`hit`) | Swing 16 points | Make a 20 x 14 x 12 in. five-sided box from cardboard at 53.5 in., tilted as in `field.md`. Throw or test-launch 50 real POLLEN from about 29 in. and count what stays. Cardboard will bounce differently from the real CELL. |
| **Time to collect 4** (`collect_s`) | Swing 13 points | Buy a few POLLEN. Time picking 4 off a floor and out of a mock FLOWER bottom (3.55 in. opening) with any drive base or by hand-pushing an intake prototype. |

Drive speed matters little in these numbers, so a simple drivetrain is not the limit.
