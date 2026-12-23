# BIOBUZZ match model, competitive team

Inputs are in `match_model.json` and `match_model_simple.json`. Points and limits are sourced. Times, distances and success rates are assumed. Nothing here is measured.

**Every total here is an average over many matches**, because points are multiplied by success chances. No single match scores exactly 73.5.

**The team and its goal.** The brief calls the team competitive (brief-02) but says nothing about driver skill or practice time. The goal is the playoffs at the MN State Championship (brief-01). Teams are ranked by average ranking points (score-84), then match points without fouls (score-85), TIPS (score-86) and AUTO points (score-87). So the goal seems to need wins first, then the SWARM and POLLINATOR ranking points. The threshold values used here may change (score-69).

The partner does nothing. The ball counts for a TIP (`first`, `later`) are the shared ranges in `gaps.md`. No opponent is modeled except through `keep` (their NECTAR on top of ours).

## Scoring actions

| Action | Points | Limits and timing | Facts |
|---|---|---|---|
| LEAVE | 3 | AUTO only, off the wall at end of AUTO | score-46, 48, 27 |
| AUTO PARK | 5 | partly in LOADING ZONE at end of AUTO | score-47, 49, 27 |
| TELEOP PARK | 5 | counted at end of match | score-50, 28 |
| HIVE TIP | 20 | only by launching into the up CELL; one finished in the 8 s transition counts as AUTO | score-31, 32, 51, 52, 23 |
| Element left in own up CELL | 2 each | counted at rest after the match | score-53, 34, 24 |
| Element in an owned FLOWER | 2 each | owner is the top-most NECTAR; NECTAR only in last 60 s; counted at end | score-55, 39, 25, match-57 |
| Bottom NECTAR Bonus | 5 per FLOWER | bottom-most scoring NECTAR | score-54, 38 |
| Element in own GARDEN | 1 each | counted at end; either alliance may remove | score-56, 44, 45 |

**Limits.** A robot holds at most 4 (match-51). There are 40 POLLEN, including 4 pre-loads per robot (score-05, 10). On the robot's own half before any TIP, that is 4 pre-loads, 8 in two FLOWERS and 4 in the GARDEN (score-06, 08; `field.md`). Longer plans rely on recovering spilled balls, and where they land is unknown (gap 2). Each alliance has 8 NECTAR: 3 in the up CELL and 5 off the field, entered one per TIP, or all of them in the last 60 s (score-16, 17, 20, 21).

**After scoring.** A TIP empties the CELL onto the floor (assumed). The next launch is from the other side of the HIVE. Balls in a FLOWER stay, except POLLEN taken from the bottom. A NECTAR may not be removed (match-71).

**Free points, not credited to the robot.**

- 4: the POLLEN already staged in the own GARDEN, if nobody removes them.
- 6: the 3 NECTAR already in the up CELL, if that HIVE never TIPS. The first TIP gives them up, so the full model subtracts 6 in every case where the HIVE TIPS. The first TIP is therefore worth 14 net.

In the middle and high cases the extra AUTO trips can use the left FLOWER and leave the GARDEN alone.

## Full model: script tables

## low: 36.2 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | LEAVE (earned on the first drive) | 0.0 | 3.0 | - |
| auto | Drive to launch spot, launch 4 pre-loads | 7.7 | 0.0 | 0.00 |
| auto | Extra collect-and-launch trips (GARDEN, left FLOWER) | 0.0 | 0.0 | - |
| auto | AUTO TIP (only if enough POLLEN landed) | 0.0 | 0.0 | - |
| auto | Drive to LOADING ZONE, AUTO PARK | 5.8 | 4.0 | 0.69 |
| driver | Drive from LOADING ZONE back to the launch side | 4.8 | 0.0 | 0.00 |
| driver | TIP cycles (collect, drive, aim, launch, return, swap sides) | 0.0 | 0.0 | - |
| driver | Give up the 3 staged NECTAR (only if the HIVE TIPPED) | 0.0 | 0.0 | - |
| driver | Leftover launches, left in the up CELL | 62.4 | 19.2 | 0.31 |
| driver | Pick up NECTAR (after 1:00) | 10.0 | 0.0 | 0.00 |
| driver | One NECTAR into each of 2 FLOWERS | 22.3 | 6.0 | 0.27 |
| driver | PARK | 3.0 | 4.0 | 1.32 |

auto: 13.5 of 30 s used

driver: 102.5 of 120 s used

## mid: 73.5 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | LEAVE (earned on the first drive) | 0.0 | 3.0 | - |
| auto | Drive to launch spot, launch 4 pre-loads | 4.5 | 0.0 | 0.00 |
| auto | Extra collect-and-launch trips (GARDEN, left FLOWER) | 12.7 | 0.0 | 0.00 |
| auto | AUTO TIP (only if enough POLLEN landed) | 0.0 | 0.0 | - |
| auto | Drive to LOADING ZONE, AUTO PARK | 4.0 | 4.8 | 1.19 |
| driver | Drive from LOADING ZONE back to the launch side | 3.0 | 0.0 | 0.00 |
| driver | TIP cycles (collect, drive, aim, launch, return, swap sides) | 62.9 | 40.0 | 0.64 |
| driver | Give up the 3 staged NECTAR (only if the HIVE TIPPED) | 0.0 | -6.0 | - |
| driver | Leftover launches, left in the up CELL | 26.9 | 12.8 | 0.48 |
| driver | Pick up NECTAR (after 1:00) | 6.0 | 0.0 | 0.00 |
| driver | One NECTAR into each of 2 FLOWERS | 13.9 | 14.2 | 1.02 |
| driver | PARK | 2.3 | 4.8 | 2.09 |

auto: 21.1 of 30 s used

driver: 114.9 of 120 s used

## high: 170.4 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | LEAVE (earned on the first drive) | 0.0 | 3.0 | - |
| auto | Drive to launch spot, launch 4 pre-loads | 2.6 | 0.0 | 0.00 |
| auto | Extra collect-and-launch trips (GARDEN, left FLOWER) | 8.3 | 0.0 | 0.00 |
| auto | AUTO TIP (only if enough POLLEN landed) | 0.0 | 20.0 | - |
| auto | Drive to LOADING ZONE, AUTO PARK | 3.2 | 5.0 | 1.58 |
| driver | Drive from LOADING ZONE back to the launch side | 0.9 | 0.0 | 0.00 |
| driver | TIP cycles (collect, drive, aim, launch, return, swap sides) | 96.9 | 120.0 | 1.24 |
| driver | Give up the 3 staged NECTAR (only if the HIVE TIPPED) | 0.0 | -6.0 | - |
| driver | Leftover launches, left in the up CELL | 0.0 | 0.0 | - |
| driver | Pick up NECTAR (after 1:00) | 4.0 | 0.0 | 0.00 |
| driver | One NECTAR into each of 2 FLOWERS | 8.9 | 23.4 | 2.64 |
| driver | PARK | 1.9 | 5.0 | 2.59 |

auto: 14.1 of 30 s used

driver: 112.6 of 120 s used

## What matters most (middle case is 73.5)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| collect | 60.8 | 87.2 | 26.4 | assumed |
| first | 60.8 | 80.0 | 19.2 | assumed |
| hit | 60.8 | 75.2 | 14.4 | assumed |
| speed | 67.2 | 80.0 | 12.8 | assumed |
| shoot | 67.2 | 80.0 | 12.8 | assumed |
| place_ok | 68.8 | 76.4 | 7.6 | assumed |
| later | 79.2 | 80.8 | 7.2 | assumed |
| staged | 69.0 | 75.8 | 6.8 | assumed |
| place | 67.2 | 73.5 | 6.4 | assumed |
| lineup | 67.2 | 73.5 | 6.4 | assumed |
| d_cycle | 67.2 | 73.5 | 6.4 | assumed |
| keep | 71.3 | 75.8 | 4.5 | assumed |
| park_ok | 72.0 | 74.0 | 2.0 | assumed |
| npick | 73.5 | 73.5 | 0.0 | assumed |

## Simplest robot: script tables

A drive base only: LEAVE, PARK twice, and push POLLEN into the GARDEN. Every later concept has to beat it. In the middle case most of its total is LEAVE and PARK.

| Case | Average over many matches | Least one real match could score | Most one real match could score |
|---|---|---|---|
| Low | 14.2 | 0 | 21 |
| Middle | 18.1 | 0 | 21 |
| High | 20.2 | 0 | 21 |

The most is LEAVE 3, AUTO PARK 5, TELEOP PARK 5 and 8 POLLEN in the GARDEN.

## low: 14.2 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | LEAVE | 0.0 | 3.0 | - |
| auto | Drive to LOADING ZONE, AUTO PARK | 5.4 | 4.0 | 0.74 |
| driver | Push 4 pre-loads into own GARDEN (drive back first) | 15.2 | 1.6 | 0.11 |
| driver | Fetch opponent's 4 GARDEN POLLEN to own GARDEN | 34.7 | 1.6 | 0.05 |
| driver | PARK | 5.4 | 4.0 | 0.74 |

auto: 5.4 of 30 s used

driver: 55.3 of 120 s used

## mid: 18.1 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | LEAVE | 0.0 | 3.0 | - |
| auto | Drive to LOADING ZONE, AUTO PARK | 3.8 | 4.8 | 1.27 |
| driver | Push 4 pre-loads into own GARDEN (drive back first) | 9.2 | 2.8 | 0.30 |
| driver | Fetch opponent's 4 GARDEN POLLEN to own GARDEN | 21.2 | 2.8 | 0.13 |
| driver | PARK | 3.8 | 4.8 | 1.27 |

auto: 3.8 of 30 s used

driver: 34.2 of 120 s used

## high: 20.2 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | LEAVE | 0.0 | 3.0 | - |
| auto | Drive to LOADING ZONE, AUTO PARK | 3.0 | 5.0 | 1.67 |
| driver | Push 4 pre-loads into own GARDEN (drive back first) | 6.4 | 3.6 | 0.57 |
| driver | Fetch opponent's 4 GARDEN POLLEN to own GARDEN | 14.7 | 3.6 | 0.25 |
| driver | PARK | 3.0 | 5.0 | 1.67 |

auto: 3.0 of 30 s used

driver: 24.1 of 120 s used

## What matters most (middle case is 18.1)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| herd | 15.7 | 19.7 | 4.0 | assumed |
| park_ok | 16.6 | 18.6 | 2.0 | assumed |
| speed | 18.1 | 18.1 | 0.0 | assumed |
| gather | 18.1 | 18.1 | 0.0 | assumed |

## What a strong match looks like

This is the middle case (an average of 73.5 points over many matches). Times are seconds from the start of each period, taken from the script's rows.

| When | What happens | Points |
|---|---|---|
| AUTO 0 to 4.5 | Leave the wall, go to the audience-side launch spot, launch 4 pre-loads | LEAVE 3 |
| AUTO 4.5 to 17.1 | Collect 4 more and launch them. No TIP yet, but the balls stay in the CELL | 0 |
| AUTO 17.1 to 21.1 | Drive round the HIVE to the LOADING ZONE | 4.8 |
| TELEOP 0 to 3 | Drive from the LOADING ZONE back to the launch side | 0 |
| TELEOP 3 to 65.8 | One volley makes the first TIP. Swap sides, then four volleys make the second | 40, less 6 for the staged NECTAR |
| TELEOP 65.8 to 92.7 | Swap sides, then two volleys that stay in the up CELL | 12.8 |
| TELEOP 92.7 to 98.7 | Pick up 2 NECTAR at the LOADING ZONE | 0 |
| TELEOP 98.7 to 112.6 | One NECTAR into each of two FLOWERS | 14.2 |
| TELEOP 112.6 to 114.9 | PARK | 4.8 |

The points shown are averages that include misses, so some are not whole numbers. The high case (average 170.4) TIPS in AUTO and reaches 7 TIPS in all. The low case (average 36.2) gets no TIP: it needs 6 TELEOP volleys for the first one and has time for 3. Its points come from leftover balls, PARK, LEAVE and FLOWERS.

## Points per second

Computed from the model's inputs, as averages. LEAVE costs no extra time, so it is always free. A TIP row is charged the whole collect-and-launch time for its volleys. How often an action can be done matters as much as its rate: PARK counts once per period, a FLOWER bonus once per FLOWER, and balls left in the CELL once, at the end. A TIP can be repeated for as long as balls and time last.

| Action | Low | Mid | High |
|---|---|---|---|
| TELEOP PARK | 1.32 | 2.09 | 2.59 |
| AUTO PARK | 0.69 | 1.19 | 1.58 |
| First TIP, net of the 6 staged NECTAR points | 0.13 | 1.17 | 1.94 |
| FLOWER NECTAR run | 0.19 | 0.72 | 1.82 |
| Balls left in the CELL at the end (once) | 0.23 | 0.53 | 1.00 |
| Later TIP, including the side swap | 0.10 | 0.39 | 1.21 |

The first TIP row assumes two AUTO volleys are already in the CELL. The low case banks only one, so it is optimistic there, and in the high case the first TIP already happens in AUTO. The FLOWER figure includes the NECTAR pickup time, so it is lower than the script's row.

**Does the order change?** Yes.

- **Across cases, best first.** Low: PARK, AUTO PARK, leftover, FLOWER, first TIP, later TIP. Middle: PARK, AUTO PARK, first TIP, FLOWER, leftover, later TIP. High: PARK, first TIP, FLOWER, AUTO PARK, later TIP, leftover.
- **One unknown at a time, from the middle case.** AUTO PARK and the first TIP are nearly tied, so a slower `speed` or less sure parking, or a faster `collect`, `lineup`, `shoot` or `d_cycle`, puts the first TIP ahead. A low `hit` drops the first TIP below the FLOWER run, and 15 balls for `first` drops it to the bottom, level with a later TIP. A low `place_ok` or `staged` drops the FLOWER run below leftover balls.

**Tip every time you can.** The rate for leftover balls is not a reason to stop. It applies to one CELL, once, at the end of the match. The up CELL can only hold balls short of its TIP count: at most 20, 11 or 6 POLLEN in the low, middle and high cases for a later TIP, worth 40, 22 or 12 points. One more ball tips it. A robot that stopped tipping would get that once and give up every further 20-point TIP, and the TIP ranking points with them. For one robot, 4 TIPS take 78, 44 or 25 landed POLLEN (low, middle, high) and 7 TIPS take 141, 80 or 46.

**A heavier HIVE is not a better one.** The sensitivity table shows a higher middle-case average with 21 balls per later TIP (79.2, 1 TIP) than with 12 (73.5, 2 TIPS). That is not a choice the robot has: the ball count is a property of the field. With 21, the second TIP is not reached in time, and its unfinished balls (19.2 on average, under the 20 the CELL can hold without tipping) score 2 each. It also leaves the robot further from 4 TIPS. Whether the CELL has room for that many is unknown (gap 8).

**FLOWERS against TIPS.** The second plan drops the FLOWER run and keeps launching (`nflow`, `d_flowers` and `npick` set to 0).

| Case | With FLOWERS: average points, TIPS | More TIPS: average points, TIPS |
|---|---|---|
| Low | 36.2, 0 | 39.8, 0 |
| Middle | 73.5, 2 | 66.5, 3 |
| High | 170.4, 7 | 167.0, 8 |

In the low case the second plan scores more, though it is still one volley short of a TIP.

**Which plan fits the goal.** Make the FLOWER plan the default. Teams are ranked by ranking points, a win is worth 3 and each other RP 1, and match points are the first tiebreaker. In the middle case the FLOWER plan averages 7 more points, and neither plan earns a POLLINATOR RP alone: 2 TIPS or 3, against 4 needed. It stays ahead on average points in every one-at-a-time change to the middle case. The exception to plan for is a partner that also launches. When one more TIP would reach 4 or 7, skip the FLOWERS and make the TIP, which the other plan is better placed to do. The drive team needs to count TIPS and make that call near 1:00. Both plans are far ahead of the simplest robot.

## Ranking points

| Ranking point | Needs | Can one robot earn it alone? |
|---|---|---|
| Win, 3 RP (score-60) | more points than the opponent | Not decided by this model, since opponent scores are unknown |
| SWARM (score-62) | 16 LEAVE + PARK | **No.** One robot gets at most 13. The partner must add at least a LEAVE |
| POLLINATOR 1 (score-63) | 4 TIPS | Only in the high case. Low gets 0 and middle gets 2 (3 without the FLOWER run) |
| POLLINATOR 2 (score-64) | 7 TIPS | Only in the high case (7, or 8 without the FLOWER run), which depends on getting spilled balls back quickly |

## What matters most

The script's largest one-at-a-time swings in the middle-case average are below. Changing `collect`, `hit`, `d_cycle`, `speed`, `lineup` and `shoot` together moves it between 45.5 and 100.8.

1. **Time to collect 4 POLLEN** (`collect`, swing 26.4). Cheap test: with real balls, time a driver gathering 4 loose ones with any stand-in robot, 10 times. Do the same from a printed FLOWER bottom.
2. **Balls needed to TIP** (`first`, swing 19.2; `later`, swing 7.2 in points but 1 to 3 TIPS). It decides whether 4 or 7 TIPS are possible. Cheap test: get time on any real HIVE and count, both from 3 NECTAR and from empty. Check the Field Acceptance Checklist first.
3. **Share of launches that stay in** (`hit`, swing 14.4). Cheap test: a cardboard CELL opening, 20 x 14 in. with its lower edge at 53.5 in. and leaning 30 degrees. Throw or launch 40 balls from the likely spot and count.

`speed` and `shoot` follow at 12.8 each.
