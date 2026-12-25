# INTO THE DEEP match model: competitive team

Made by `scripts/match_model.py` from `match_model.json` and `match_model_simple.json`.

**Read every total as an average over many matches** (points times chance of success), not a score one match would have. Point values are sourced; times, distances and success rates are assumed.

| Model | Low | Middle | High | If AUTO pieces count once (low / mid / high) |
|---|---|---|---|---|
| Strong match | 73.6 | 145.8 | 209.6 | 73.6 / 120.2 / 180.8 |
| Simplest robot | 18.4 | 29.7 | 34.8 | 18.4 / 21.7 / 24.0 |

For the simplest robot, one real match could score from **0** (everything fails) to **38** (everything works on the high-case times; 36 on the middle times; 26 if AUTO pieces count once).

The low column already counts AUTO pieces once, because that is the low value in `gaps.md`.

**Goal** (brief-01): reach the playoffs at the MN State Championship. That needs wins in qualification: RP come only from winning or tying (score-23, 24). The tiebreakers are average alliance AUTO points, then TELEOP ASCENT points (score-26, 27). So total points matter first, then AUTO, then the climb.

| Strong match | Low | Middle | High |
|---|---|---|---|
| AUTO-period points (the tiebreaker) | 18.0 | 28.3 | 31.7 |
| ASCENT points | 14.2 | 21.2 | 26.6 |

The AUTO rows in the script tables are higher than this in the middle and high cases because they include the second count of the same pieces at the end of TELEOP.

The partner is assumed to do nothing. Nothing here needs a partner. The alliance gets **no points for doing nothing**: no preloaded or staged piece scores until it is moved, and a ROBOT cannot start in the NET ZONE or OBSERVATION ZONE (match-35). Nothing is subtracted.

## Script tables: strong match

### low: 73.6 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Preload yellow SAMPLE to HIGH BASKET | 5.7 | 5.2 | 0.92 |
| auto | Yellow SPIKE MARK SAMPLES to HIGH BASKET (up to 3) | 18.6 | 10.4 | 0.56 |
| auto | Touch LOW RUNG (LEVEL 1 ASCENT) | 5.0 | 2.4 | 0.48 |
| driver | Leftover yellow SPIKE MARK SAMPLES to HIGH BASKET | 8.8 | 6.4 | 0.72 |
| driver | Drive to the OBSERVATION ZONE end | 4.6 | 0.0 | 0.00 |
| driver | SPECIMENS from off-field stock to HIGH CHAMBER | 25.0 | 14.0 | 0.56 |
| driver | Own SPIKE MARK SAMPLES delivered, clipped, hung on HIGH CHAMBER | 54.1 | 21.0 | 0.39 |
| driver | SUBMERSIBLE yellow SAMPLES to HIGH BASKET | 0.0 | 0.0 | - |
| driver | Overflow: pieces past a full HIGH CHAMBER or BASKET score at the LOW one | 0.0 | 0.0 | - |
| driver | LEVEL 3 ASCENT | 24.9 | 14.2 | 0.57 |

auto: 29.2 of 30 s used

driver: 117.4 of 120 s used

### mid: 145.8 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Preload yellow SAMPLE to HIGH BASKET | 3.8 | 12.8 | 3.35 |
| auto | Yellow SPIKE MARK SAMPLES to HIGH BASKET (up to 3) | 18.4 | 38.4 | 2.08 |
| auto | Touch LOW RUNG (LEVEL 1 ASCENT) | 3.6 | 2.7 | 0.74 |
| driver | Leftover yellow SPIKE MARK SAMPLES to HIGH BASKET | 0.0 | 0.0 | - |
| driver | Drive to the OBSERVATION ZONE end | 3.3 | 0.0 | 0.00 |
| driver | SPECIMENS from off-field stock to HIGH CHAMBER | 15.3 | 17.0 | 1.11 |
| driver | Own SPIKE MARK SAMPLES delivered, clipped, hung on HIGH CHAMBER | 33.7 | 25.5 | 0.76 |
| driver | SUBMERSIBLE yellow SAMPLES to HIGH BASKET | 45.0 | 28.2 | 0.63 |
| driver | Overflow: pieces past a full HIGH CHAMBER or BASKET score at the LOW one | 0.0 | 0.0 | - |
| driver | LEVEL 3 ASCENT | 17.2 | 21.2 | 1.23 |

auto: 25.9 of 30 s used

driver: 114.4 of 120 s used

### high: 209.6 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Preload yellow SAMPLE to HIGH BASKET | 2.4 | 14.4 | 5.99 |
| auto | Yellow SPIKE MARK SAMPLES to HIGH BASKET (up to 3) | 12.0 | 43.2 | 3.59 |
| auto | Touch LOW RUNG (LEVEL 1 ASCENT) | 2.6 | 2.9 | 1.14 |
| driver | Leftover yellow SPIKE MARK SAMPLES to HIGH BASKET | 0.0 | 0.0 | - |
| driver | Drive to the OBSERVATION ZONE end | 2.5 | 0.0 | 0.00 |
| driver | SPECIMENS from off-field stock to HIGH CHAMBER | 10.3 | 18.6 | 1.81 |
| driver | Own SPIKE MARK SAMPLES delivered, clipped, hung on HIGH CHAMBER | 22.5 | 27.9 | 1.24 |
| driver | SUBMERSIBLE yellow SAMPLES to HIGH BASKET | 72.2 | 76.0 | 1.05 |
| driver | Overflow: pieces past a full HIGH CHAMBER or BASKET score at the LOW one | 0.0 | 0.0 | - |
| driver | LEVEL 3 ASCENT | 10.3 | 26.6 | 2.57 |

auto: 17.0 of 30 s used

driver: 117.8 of 120 s used

### What matters most (middle case is 145.8)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| auto_counts | 120.2 | 145.8 | 25.6 | assumed |
| auto_ok | 136.2 | 152.2 | 16.0 | assumed |
| spd | 138.7 | 152.8 | 14.1 | assumed |
| collect_sub_s | 138.7 | 152.8 | 14.1 | assumed |
| asc3_s | 138.7 | 152.8 | 14.1 | assumed |
| ch_ok | 138.3 | 149.8 | 11.5 | assumed |
| asc3_ok | 140.9 | 150.7 | 9.8 | assumed |
| hp_s | 138.7 | 145.8 | 7.0 | assumed |
| basket_ok | 143.2 | 148.0 | 4.8 | assumed |
| asc2_fallback | 144.4 | 146.8 | 2.4 | assumed |
| asc1_ok | 145.5 | 146.0 | 0.5 | assumed |
| touch_s | 145.8 | 145.8 | 0.0 | assumed |
| powered_hold | 145.8 | 145.8 | 0.0 | assumed |
| neutral_share | 145.8 | 145.8 | 0.0 | assumed |
| line_ch_s | 145.8 | 145.8 | 0.0 | assumed |
| line_basket_s | 145.8 | 145.8 | 0.0 | assumed |
| lift_s | 145.8 | 145.8 | 0.0 | assumed |
| latch_s | 145.8 | 145.8 | 0.0 | assumed |
| hang_s | 145.8 | 145.8 | 0.0 | assumed |
| early_clip | 145.8 | 145.8 | 0.0 | assumed |
| drop_s | 145.8 | 145.8 | 0.0 | assumed |
| collect_wall_s | 145.8 | 145.8 | 0.0 | assumed |
| collect_floor_s | 145.8 | 145.8 | 0.0 | assumed |
| chamber_cap | 145.8 | 145.8 | 0.0 | assumed |
| basket_cap | 145.8 | 145.8 | 0.0 | assumed |
| auto_spd | 145.8 | 145.8 | 0.0 | assumed |
| asc_slots | 145.8 | 145.8 | 0.0 | assumed |

## Script tables: simplest robot

The simplest robot is a drive base with flat bumpers and no mechanism. It pushes SAMPLES into the NET ZONE and parks. It never controls more than one. It needs the HUMAN PLAYER to hand in the off-field SAMPLES, and that time is not modelled; it has spare TELEOP time and runs out of reachable pieces.

### low: 18.4 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Push preload into NET ZONE | 2.6 | 1.3 | 0.49 |
| auto | Push yellow SPIKE MARK SAMPLES into NET ZONE | 15.6 | 3.9 | 0.25 |
| auto | Push own SPIKE MARK SAMPLES the length of the field | 0.0 | 0.0 | - |
| auto | Park in OBSERVATION ZONE | 5.7 | 2.7 | 0.48 |
| driver | Push leftover yellow SPIKE MARK SAMPLES | 0.0 | 0.0 | - |
| driver | Push off-field SAMPLES (handed in at the OBSERVATION ZONE) | 36.1 | 3.9 | 0.11 |
| driver | Push own SPIKE MARK SAMPLES the length of the field | 37.3 | 3.9 | 0.10 |
| driver | Park in OBSERVATION ZONE | 4.5 | 2.7 | 0.60 |

auto: 23.9 of 30 s used

driver: 78.0 of 120 s used

### mid: 29.7 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Push preload into NET ZONE | 1.8 | 3.2 | 1.76 |
| auto | Push yellow SPIKE MARK SAMPLES into NET ZONE | 10.7 | 9.6 | 0.90 |
| auto | Push own SPIKE MARK SAMPLES the length of the field | 10.4 | 3.2 | 0.31 |
| auto | Park in OBSERVATION ZONE | 4.0 | 2.8 | 0.71 |
| driver | Push leftover yellow SPIKE MARK SAMPLES | 0.0 | 0.0 | - |
| driver | Push off-field SAMPLES (handed in at the OBSERVATION ZONE) | 25.4 | 4.8 | 0.19 |
| driver | Push own SPIKE MARK SAMPLES the length of the field | 17.5 | 3.2 | 0.18 |
| driver | Park in OBSERVATION ZONE | 3.2 | 2.8 | 0.88 |

auto: 27.0 of 30 s used

driver: 46.1 of 120 s used

### high: 34.8 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Push preload into NET ZONE | 1.1 | 3.6 | 3.26 |
| auto | Push yellow SPIKE MARK SAMPLES into NET ZONE | 6.5 | 10.8 | 1.67 |
| auto | Push own SPIKE MARK SAMPLES the length of the field | 14.4 | 7.2 | 0.50 |
| auto | Park in OBSERVATION ZONE | 3.0 | 3.0 | 1.01 |
| driver | Push leftover yellow SPIKE MARK SAMPLES | 0.0 | 0.0 | - |
| driver | Push off-field SAMPLES (handed in at the OBSERVATION ZONE) | 18.1 | 5.4 | 0.30 |
| driver | Push own SPIKE MARK SAMPLES the length of the field | 6.2 | 1.8 | 0.29 |
| driver | Park in OBSERVATION ZONE | 2.5 | 3.0 | 1.19 |

auto: 25.0 of 30 s used

driver: 26.8 of 120 s used

### What matters most (middle case is 29.7)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| auto_counts | 21.7 | 29.7 | 8.0 | assumed |
| push_ok | 25.2 | 32.7 | 7.5 | assumed |
| push_gather_s | 28.1 | 29.7 | 1.6 | assumed |
| auto_spd | 28.1 | 29.7 | 1.6 | assumed |
| park_ok | 29.4 | 30.0 | 0.6 | assumed |
| spd | 29.7 | 29.7 | 0.0 | assumed |
| drop_s | 29.7 | 29.7 | 0.0 | assumed |

## What a strong match looks like

Middle case. Times are seconds from the start of each period.

| When | What happens | Pieces |
|---|---|---|
| AUTO 0 to 3.8 | Preloaded yellow SAMPLE into the HIGH BASKET | 1 |
| AUTO 3.8 to 22.2 | The three yellow SPIKE MARK SAMPLES into the HIGH BASKET | 3 |
| AUTO 22.2 to 25.9 | Touch the LOW RUNG (LEVEL 1) | |
| TELEOP 0 to 3.3 | Drive to the OBSERVATION ZONE end | |
| 3.3 to 18.5 | Two off-field alliance SAMPLES, clipped by the HUMAN PLAYER, onto the HIGH CHAMBER | 2 |
| 18.5 to 52.2 | Three own-colour SPIKE MARK SAMPLES: deliver, have clipped, hang | 3 |
| 52.2 to 97.2 | Four yellow SAMPLES from the SUBMERSIBLE into the HIGH BASKET | 4 |
| 97.2 to 114.4 | LEVEL 3 ASCENT (starts with 23 s left, inside the G427 protection window) | |

The robot holds at most one SAMPLE or SPECIMEN at every step (G410). That is 8 SAMPLES in the BASKET and 5 SPECIMENS on the CHAMBER, inside the middle capacities of 14 and 10.

In the low case AUTO manages only two SPIKE MARK SAMPLES (the third is scored early in TELEOP) and there is no time for any SUBMERSIBLE piece. In the high case ten SUBMERSIBLE pieces fit.

**Alternative AUTO** (preload a SPECIMEN to the HIGH CHAMBER, then the yellow SAMPLES): 69.6 / 148.5 / 212.1. It gains 2.7 in the middle but uses 28.3 of 30 s, against 25.9, and loses 4.0 in the low case. It is not the main plan for that reason. It is worth testing once the robot drives.

## Points per second

Each action on its own, from the same parameters. Points are the average per attempt.

| Action, best first at middle | Low | Middle | High | Limit |
|---|---|---|---|---|
| AUTO yellow SPIKE MARK SAMPLE to HIGH BASKET | 0.56 | 2.08 | 3.59 | 3 pieces |
| LEVEL 2 ASCENT | 0.72 | 1.26 | 2.24 | once |
| LEVEL 3 ASCENT | 0.57 | 1.23 | 2.57 | once |
| Yellow SPIKE MARK SAMPLE to HIGH BASKET, TELEOP | 0.72 | 1.21 | 1.99 | same 3 pieces |
| SPECIMEN from off-field stock | 0.56 | 1.11 | 1.81 | 2 pieces |
| SPECIMEN from own SPIKE MARK | 0.39 | 0.76 | 1.24 | 3 pieces |
| SUBMERSIBLE yellow to HIGH BASKET | 0.42 | 0.68 | 1.09 | 10 to 20 pieces, basket holds 8 to 20 |
| SPECIMEN from SUBMERSIBLE | 0.29 | 0.55 | 1.06 | 15 own-colour |
| SUBMERSIBLE yellow to LOW BASKET (same time assumed) | 0.21 | 0.34 | 0.55 | |

The preload is left out of the table because its drive is shorter; it is 3.35 points/s in the middle.

Does the order change across the unknowns? Changed one `gaps.md` range at a time, from the middle:

- **AUTO counted once:** AUTO BASKET SAMPLES fall below both climbs, the TELEOP spike SAMPLE and the off-field SPECIMEN. They are still worth doing first, because nothing else can be done in AUTO as fast and AUTO points are the first tiebreaker.
- **HUMAN PLAYER slow (10 s):** SUBMERSIBLE yellow to HIGH BASKET passes the SPECIMEN from own SPIKE MARK.
- **The other ranges** do not change the order.
- **LEVEL 3 against LEVEL 2:** the rate is about equal, and each can be done once. LEVEL 3 gives 8.4 more points per match in the middle for 7 s more. In the whole plan that is only 1.4 ahead (145.8 against 144.4). LEVEL 2 is ahead if the LEVEL 3 climb is slow (20 s, by 5.7) or unreliable (30%, by 3.5). LEVEL 3 is in the main plan partly because ASCENT points are a tiebreaker. Treat it as open.
- **Order in TELEOP:** SPIKE MARK SPECIMENS before SUBMERSIBLE SAMPLES gives 145.8, the other way round 141.4. A few single changes (slow HUMAN PLAYER, slow climb, or fast SUBMERSIBLE pickup and lift) reverse it by about 2.7, which is within the effect of counting whole pieces.
- **SPECIMENS instead of BASKETS from the SUBMERSIBLE:** 143.1 against 145.8 in the middle. No single change reverses it.

## Left out

| Fact | What | Why not counted |
|---|---|---|
| score-07, 14 | PARK, 3 | The strong robot ascends instead, and only the highest counts (score-49). The simplest robot does park. |
| score-08, 15 | NET ZONE, 2 | Far below a BASKET for the same piece. The simplest robot uses it. |
| score-09, 11, 16, 18 | LOW BASKET, LOW CHAMBER | Only used if the HIGH one fills; it never does in the plan. |
| score-20 | LEVEL 1 in TELEOP | Lower than LEVEL 2 or 3; highest only. |
| score-21 | LEVEL 2 | Counted only as the fallback from a failed LEVEL 3 (score-51). A whole plan built on LEVEL 2 gives 70.2 / 144.4 / 197.2. |
| score-23, 24 | RP for win or tie | Not match points. |
| score-26 to 30 | tiebreakers, playoffs, league averaging | Not match points. |
| score-34, 35 | pieces in the opponent's NET or BASKET; any colour scores | Only our own BASKET and NET are used. |
| score-36, 38 | clipped neutral, SPECIMEN in NET or BASKET: 0 | Worth nothing. |
| score-60 | second off-field neutral SAMPLE | One is preloaded. The other would be a 114 in drive to the BASKET. |
| score-63 | red SAMPLES in the SUBMERSIBLE | Opponent colour (G411). |
| score-64 | own-colour SAMPLES in the SUBMERSIBLE | Slower than yellow to BASKET (table above). |
| score-67 to 69 | Championship extras | Not the State event. |
| score-89 to 92 | fouls, DISABLED, DISQUALIFIED | No fouls assumed. |

Also not counted: a second robot's climb (needs a partner), and spare AUTO time (4 s in the middle, 13 s in the high case) that could start on another piece.

Pieces that miss: a missed yellow SAMPLE could still be worth 2 if it lands in the NET ZONE under the BASKET. This is not counted, so BASKET results are slightly low.

## Ranking points

- One robot can earn **no RP on its own**. RP depend on beating or tying the other alliance (score-23, 24). There are no score thresholds.
- What it controls is its own points, then AUTO points and ASCENT points as tiebreakers.
- A second LEVEL 2 or 3 climb, and more pieces in the same BASKET and CHAMBER, need a partner. A partner making SPECIMENS would also share the one HUMAN PLAYER and OBSERVATION ZONE, which would slow these cycles.

## What matters most

Swings move in whole-piece steps, because a cycle that doesn't fit scores nothing. That is why many parameters show 0.0 when changed alone.

1. **Whether AUTO pieces count twice** (gap 1): 25.6 points. Test: find an official Q&A answer, scoring sheet or score breakdown.
2. **AUTO success** (`auto_ok`, 0.65 to 0.9): 16.0 points, more if pieces count twice. Test: tape the BASKET corner and SPIKE MARKS on a floor, run the four-SAMPLE routine 20 times with any drive base, and count.
3. **Cycle speed** (`spd`, `collect_sub_s`: 14.1 each) and **the climb** (`asc3_s` 14.1, `asc3_ok` 9.8). Test: time a driver doing 10 SUBMERSIBLE-to-BASKET trips with 60 printed SAMPLES in a taped 42.75 x 27.5 in box; before designing around LEVEL 3, hang a prototype lift from a braced 1 in bar and time it.

SPECIMEN plans also rest on a clip force nobody has measured (gap 6, `ch_ok` 11.5). Test with real CLIPS on a 1.05 in pipe.
