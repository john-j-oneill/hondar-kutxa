# INTO THE DEEP match model: competitive team

Made by `scripts/match_model.py` from `match_model.json` and `match_model_simple.json`.

**Read every total as an average over many matches** (points times chance of success), not a score one match would have. Point values are sourced; times, distances and success rates are assumed.

| Model | Low | Middle | High | If AUTO pieces count once (low / mid / high) |
|---|---|---|---|---|
| Strong match | 74.5 | 155.4 | 224.6 | 74.5 / 129.0 / 188.7 |
| Simplest robot | 22.3 | 32.9 | 36.6 | 22.3 / 24.9 / 25.8 |

For the simplest robot, one real match could score from **0** (everything fails) to **38** (everything works on the high-case times; 36 on the middle times; 26 if AUTO pieces count once).

The low column already counts AUTO pieces once, because that is the low value in `gaps.md`.

**Goal** (brief-01): reach the playoffs at the MN State Championship. That needs wins in qualification: RP come only from winning or tying (score-23, 24). The tiebreakers are average alliance AUTO points, then TELEOP ASCENT points (score-26, 27). So total points matter first, then AUTO, then the climb.

| Strong match | Low | Middle | High |
|---|---|---|---|
| AUTO-period points (the tiebreaker) | 18.0 | 29.1 | 38.8 |
| ASCENT points | 15.1 | 21.6 | 26.6 |

The AUTO rows in the script tables are higher than this in the middle and high cases because they include the second count of the same pieces at the end of TELEOP.

The partner is assumed to do nothing. Nothing here needs a partner. The alliance gets **no points for doing nothing**: no preloaded or staged piece scores until it is moved, and a ROBOT cannot start in the NET ZONE or OBSERVATION ZONE (match-35). Nothing is subtracted.

## Script tables: strong match

### low: 74.5 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Preload yellow SAMPLE to HIGH BASKET | 5.7 | 5.2 | 0.92 |
| auto | Yellow SPIKE MARK SAMPLES to HIGH BASKET (up to 3) | 18.6 | 10.4 | 0.56 |
| auto | SUBMERSIBLE yellow SAMPLE to HIGH BASKET, if time | 0.0 | 0.0 | - |
| auto | Touch LOW RUNG (LEVEL 1 ASCENT) | 5.0 | 2.4 | 0.48 |
| driver | Leftover yellow SPIKE MARK SAMPLES to HIGH BASKET | 8.8 | 6.4 | 0.72 |
| driver | Drive to the OBSERVATION ZONE end | 4.6 | 0.0 | 0.00 |
| driver | SPECIMENS from off-field stock to HIGH CHAMBER | 25.0 | 14.0 | 0.56 |
| driver | Own SPIKE MARK SAMPLES delivered, clipped, hung on HIGH CHAMBER | 54.1 | 21.0 | 0.39 |
| driver | Second off-field neutral SAMPLE (handed in) to HIGH BASKET | 0.0 | 0.0 | - |
| driver | SUBMERSIBLE yellow SAMPLES to HIGH BASKET | 0.0 | 0.0 | - |
| driver | Overflow: pieces past a full HIGH CHAMBER or BASKET score at the LOW one | 0.0 | 0.0 | - |
| driver | LEVEL 3 ASCENT | 24.9 | 15.1 | 0.61 |

auto: 29.2 of 30 s used

driver: 117.4 of 120 s used

### mid: 155.4 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Preload yellow SAMPLE to HIGH BASKET | 3.8 | 13.2 | 3.45 |
| auto | Yellow SPIKE MARK SAMPLES to HIGH BASKET (up to 3) | 18.4 | 39.6 | 2.15 |
| auto | SUBMERSIBLE yellow SAMPLE to HIGH BASKET, if time | 0.0 | 0.0 | - |
| auto | Touch LOW RUNG (LEVEL 1 ASCENT) | 3.6 | 2.7 | 0.74 |
| driver | Leftover yellow SPIKE MARK SAMPLES to HIGH BASKET | 0.0 | 0.0 | - |
| driver | Drive to the OBSERVATION ZONE end | 2.7 | 0.0 | 0.00 |
| driver | SPECIMENS from off-field stock to HIGH CHAMBER | 15.3 | 17.0 | 1.11 |
| driver | Own SPIKE MARK SAMPLES delivered, clipped, hung on HIGH CHAMBER | 33.7 | 25.5 | 0.76 |
| driver | Second off-field neutral SAMPLE (handed in) to HIGH BASKET | 7.8 | 7.2 | 0.92 |
| driver | SUBMERSIBLE yellow SAMPLES to HIGH BASKET | 41.7 | 28.6 | 0.69 |
| driver | Overflow: pieces past a full HIGH CHAMBER or BASKET score at the LOW one | 0.0 | 0.0 | - |
| driver | LEVEL 3 ASCENT | 17.2 | 21.6 | 1.25 |

auto: 25.9 of 30 s used

driver: 118.4 of 120 s used

### high: 224.6 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Preload yellow SAMPLE to HIGH BASKET | 2.4 | 14.7 | 6.12 |
| auto | Yellow SPIKE MARK SAMPLES to HIGH BASKET (up to 3) | 12.0 | 44.2 | 3.67 |
| auto | SUBMERSIBLE yellow SAMPLE to HIGH BASKET, if time | 7.5 | 12.8 | 1.72 |
| auto | Touch LOW RUNG (LEVEL 1 ASCENT) | 2.6 | 2.9 | 1.14 |
| driver | Leftover yellow SPIKE MARK SAMPLES to HIGH BASKET | 0.0 | 0.0 | - |
| driver | Drive to the OBSERVATION ZONE end | 2.1 | 0.0 | 0.00 |
| driver | SPECIMENS from off-field stock to HIGH CHAMBER | 10.3 | 18.6 | 1.81 |
| driver | Own SPIKE MARK SAMPLES delivered, clipped, hung on HIGH CHAMBER | 22.5 | 27.9 | 1.24 |
| driver | Second off-field neutral SAMPLE (handed in) to HIGH BASKET | 5.3 | 7.7 | 1.44 |
| driver | SUBMERSIBLE yellow SAMPLES to HIGH BASKET | 62.7 | 69.1 | 1.10 |
| driver | Overflow: pieces past a full HIGH CHAMBER or BASKET score at the LOW one | 0.0 | 0.0 | - |
| driver | LEVEL 3 ASCENT | 10.3 | 26.6 | 2.58 |

auto: 24.5 of 30 s used

driver: 113.2 of 120 s used

### What matters most (middle case is 155.4)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| auto_counts | 129.0 | 155.4 | 26.4 | assumed |
| spd | 141.1 | 155.4 | 14.3 | assumed |
| auto_ok | 147.0 | 161.0 | 14.0 | assumed |
| ch_ok | 147.9 | 159.4 | 11.5 | assumed |
| asc3_ok | 150.7 | 160.1 | 9.3 | assumed |
| line_ch_s | 148.2 | 155.4 | 7.2 | assumed |
| line_basket_s | 148.2 | 155.4 | 7.2 | assumed |
| lift_s | 148.2 | 155.4 | 7.2 | assumed |
| hp_s | 148.2 | 155.4 | 7.2 | assumed |
| hang_s | 148.2 | 155.4 | 7.2 | assumed |
| collect_wall_s | 148.2 | 155.4 | 7.2 | assumed |
| collect_sub_s | 148.2 | 155.4 | 7.2 | assumed |
| collect_floor_s | 148.2 | 155.4 | 7.2 | assumed |
| asc3_s | 148.2 | 155.4 | 7.2 | assumed |
| basket_ok | 152.6 | 157.8 | 5.2 | assumed |
| miss_net | 153.2 | 156.7 | 3.5 | assumed |
| basket_cap | 151.9 | 155.4 | 3.5 | assumed |
| asc2_fallback | 154.3 | 156.2 | 1.9 | assumed |
| asc1_ok | 155.0 | 155.7 | 0.6 | assumed |
| touch_s | 155.4 | 155.4 | 0.0 | assumed |
| powered_hold | 155.4 | 155.4 | 0.0 | assumed |
| neutral_share | 155.4 | 155.4 | 0.0 | assumed |
| latch_s | 155.4 | 155.4 | 0.0 | assumed |
| early_clip | 155.4 | 155.4 | 0.0 | assumed |
| drop_s | 155.4 | 155.4 | 0.0 | assumed |
| chamber_cap | 155.4 | 155.4 | 0.0 | assumed |
| auto_sub_ok | 155.4 | 155.4 | 0.0 | assumed |
| auto_spd | 155.4 | 155.4 | 0.0 | assumed |
| asc_slots | 155.4 | 155.4 | 0.0 | assumed |

## Script tables: simplest robot

The simplest robot is a drive base with flat bumpers and no mechanism. It pushes SAMPLES into the NET ZONE and parks, and pushes again any SAMPLE that missed. It never controls more than one. It needs the HUMAN PLAYER to hand in the off-field SAMPLES, and that time is not modelled; it has spare TELEOP time (about 56 s in the middle) and runs out of reachable pieces.

### low: 22.3 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Push preload into NET ZONE | 2.6 | 1.3 | 0.49 |
| auto | Push yellow SPIKE MARK SAMPLES into NET ZONE | 15.6 | 3.9 | 0.25 |
| auto | Push own SPIKE MARK SAMPLES the length of the field | 0.0 | 0.0 | - |
| auto | Park in OBSERVATION ZONE | 5.7 | 2.7 | 0.48 |
| driver | Push leftover yellow SPIKE MARK SAMPLES | 0.0 | 0.0 | - |
| driver | Push off-field SAMPLES (handed in at the OBSERVATION ZONE) | 36.1 | 3.9 | 0.11 |
| driver | Push own SPIKE MARK SAMPLES the length of the field | 37.3 | 3.9 | 0.10 |
| driver | Push again the SAMPLES that missed | 37.3 | 3.9 | 0.10 |
| driver | Park in OBSERVATION ZONE | 4.5 | 2.7 | 0.60 |

auto: 23.9 of 30 s used

driver: 115.3 of 120 s used

### mid: 32.9 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Push preload into NET ZONE | 1.8 | 3.2 | 1.76 |
| auto | Push yellow SPIKE MARK SAMPLES into NET ZONE | 10.7 | 9.6 | 0.90 |
| auto | Push own SPIKE MARK SAMPLES the length of the field | 10.4 | 3.2 | 0.31 |
| auto | Park in OBSERVATION ZONE | 4.0 | 2.8 | 0.71 |
| driver | Push leftover yellow SPIKE MARK SAMPLES | 0.0 | 0.0 | - |
| driver | Push off-field SAMPLES (handed in at the OBSERVATION ZONE) | 25.4 | 4.8 | 0.19 |
| driver | Push own SPIKE MARK SAMPLES the length of the field | 17.5 | 3.2 | 0.18 |
| driver | Push again the SAMPLES that missed | 17.5 | 3.2 | 0.18 |
| driver | Park in OBSERVATION ZONE | 3.2 | 2.8 | 0.88 |

auto: 27.0 of 30 s used

driver: 63.6 of 120 s used

### high: 36.6 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | Push preload into NET ZONE | 1.1 | 3.6 | 3.26 |
| auto | Push yellow SPIKE MARK SAMPLES into NET ZONE | 6.5 | 10.8 | 1.67 |
| auto | Push own SPIKE MARK SAMPLES the length of the field | 14.4 | 7.2 | 0.50 |
| auto | Park in OBSERVATION ZONE | 3.0 | 3.0 | 1.01 |
| driver | Push leftover yellow SPIKE MARK SAMPLES | 0.0 | 0.0 | - |
| driver | Push off-field SAMPLES (handed in at the OBSERVATION ZONE) | 18.1 | 5.4 | 0.30 |
| driver | Push own SPIKE MARK SAMPLES the length of the field | 6.2 | 1.8 | 0.29 |
| driver | Push again the SAMPLES that missed | 6.2 | 1.8 | 0.29 |
| driver | Park in OBSERVATION ZONE | 2.5 | 3.0 | 1.19 |

auto: 25.0 of 30 s used

driver: 33.1 of 120 s used

### What matters most (middle case is 32.9)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| auto_counts | 24.9 | 32.9 | 8.0 | assumed |
| push_ok | 29.8 | 34.5 | 4.8 | assumed |
| push_gather_s | 31.3 | 32.9 | 1.6 | assumed |
| auto_spd | 31.3 | 32.9 | 1.6 | assumed |
| park_ok | 32.6 | 33.2 | 0.6 | assumed |
| spd | 32.9 | 32.9 | 0.0 | assumed |
| drop_s | 32.9 | 32.9 | 0.0 | assumed |

## What a strong match looks like

Middle case. Times are seconds from the start of each period.

| When | What happens | Pieces |
|---|---|---|
| AUTO 0 to 3.8 | Preloaded yellow SAMPLE into the HIGH BASKET | 1 |
| AUTO 3.8 to 22.2 | The three yellow SPIKE MARK SAMPLES into the HIGH BASKET | 3 |
| AUTO 22.2 to 25.9 | Touch the LOW RUNG (LEVEL 1) | |
| TELEOP 0 to 2.7 | Drive to the OBSERVATION ZONE end | |
| 2.7 to 18.0 | Two off-field alliance SAMPLES, clipped by the HUMAN PLAYER, onto the HIGH CHAMBER | 2 |
| 18.0 to 51.7 | Three own-colour SPIKE MARK SAMPLES: deliver, have clipped, hang | 3 |
| 51.7 to 59.4 | The second off-field neutral SAMPLE, handed in, carried to the HIGH BASKET | 1 |
| 59.4 to 101.2 | Four yellow SAMPLES from the SUBMERSIBLE into the HIGH BASKET | 4 |
| 101.2 to 118.4 | LEVEL 3 ASCENT (inside the last 30 s, G427 protection) | |

The robot holds at most one SAMPLE or SPECIMEN at every step (G410). That is 9 SAMPLES sent to the BASKET and 5 SPECIMENS to the CHAMBER, inside the middle capacities of 14 and 10.

In the low case AUTO manages only two SPIKE MARK SAMPLES (the third is scored early in TELEOP), and there is no time for the second neutral or any SUBMERSIBLE piece. In the high case one SUBMERSIBLE piece fits in AUTO and nine more in TELEOP, with 7 s spare, just short of another.

**Alternative AUTO start** (preload a SPECIMEN to the HIGH CHAMBER, then the yellow SAMPLES): 70.5 / 150.7 / 226.8. Behind the main plan in the low and middle cases, slightly ahead in the high case. Many single changes swap the middle order by 2.5, so it is worth testing once the robot drives.

**Alternative AUTO finish** (PARK in the OBSERVATION ZONE instead of touching the RUNG, same 3 points, so TELEOP starts at the right end): 73.9 / 155.4 / 232.2. See "Left out".

## Points per second

Each action on its own, from the same parameters. Points are the average per attempt.

| Action, best first at middle | Low | Middle | High | Limit |
|---|---|---|---|---|
| AUTO yellow SPIKE MARK SAMPLE to HIGH BASKET | 0.56 | 2.15 | 3.67 | 3 pieces |
| LEVEL 3 ASCENT | 0.61 | 1.25 | 2.58 | once |
| LEVEL 2 ASCENT | 0.71 | 1.25 | 2.24 | once |
| Yellow SPIKE MARK SAMPLE to HIGH BASKET, TELEOP | 0.72 | 1.23 | 2.01 | same 3 pieces |
| SPECIMEN from off-field stock | 0.56 | 1.11 | 1.81 | 2 pieces |
| Second off-field neutral to HIGH BASKET | 0.55 | 0.92 | 1.44 | 1 piece |
| AUTO SUBMERSIBLE yellow to HIGH BASKET | 0.19 | 0.92 | 1.72 | fits only in the high case |
| SPECIMEN from own SPIKE MARK | 0.39 | 0.76 | 1.24 | 3 pieces |
| SUBMERSIBLE yellow to HIGH BASKET | 0.42 | 0.69 | 1.10 | 10 to 20 pieces, basket holds 8 to 20 |
| SPECIMEN from SUBMERSIBLE | 0.29 | 0.55 | 1.06 | 15 own-colour |

The preload is left out of the table because its drive is shorter; it is 3.45 points/s in the middle.

Does the order change across the unknowns? Changed one `gaps.md` range at a time, from the middle:

- **AUTO counted once:** AUTO BASKET SAMPLES fall below both climbs, the TELEOP spike SAMPLE and the off-field SPECIMEN. They are still worth doing first, because nothing else in AUTO is as fast and AUTO points are the first tiebreaker.
- **HUMAN PLAYER slow (10 s):** SUBMERSIBLE yellow to HIGH BASKET passes the SPECIMEN from own SPIKE MARK, and the second neutral passes the off-field SPECIMEN.
- **LEVEL 3 against LEVEL 2:** the whole-match totals are 74.5 / 155.4 / 224.6 with LEVEL 3 and 76.4 / 146.6 / 219.8 with LEVEL 2. LEVEL 3 leads by 8.8 in the middle, but about half of that is whole-piece counting: LEVEL 2 leaves 8.6 s idle, just short of another cycle. Crediting the spare time as part of a cycle, the lead is about 4. LEVEL 2 comes within 1.6 if its climb takes 5 s, leads by 3.0 if the LEVEL 3 climb is both slow (20 s) and unreliable (30%), and leads in the low case. It leans to LEVEL 3 but is not settled.
- **Order in TELEOP:** SPIKE MARK SPECIMENS before SUBMERSIBLE SAMPLES gives 155.4, the other way round 151.4 (and 79.1 against 74.5 in the low case, where the other order is better). Many single changes swap the middle order by about 3, which is within the effect of counting whole pieces.
- **SPECIMENS instead of BASKETS from the SUBMERSIBLE:** 143.7 against 155.4 in the middle. Only a slow drive (25 in/s) reverses it, by 2.7.

## Left out

| Fact | What | Why not counted |
|---|---|---|
| score-07, 14 | PARK, 3 | The strong robot ascends at the end, and only the highest counts (score-49). In AUTO it touches the RUNG for the same 3. Parking there instead would start TELEOP at the OBSERVATION ZONE: 73.9 / 155.4 / 232.2 against 74.5 / 155.4 / 224.6. It gains only in the high case (one more piece) and loses a little in the low case, so it is left as a choice to make once cycle times are measured. The simplest robot does park. |
| score-08, 15 | NET ZONE, 2 | Never chosen by the strong robot. Counted only for missed yellow SAMPLES that stay there (`miss_net`, my assumption, not a `gaps.md` range). The simplest robot uses it. |
| score-09, 11, 16, 18 | LOW BASKET, LOW CHAMBER | Only used if the HIGH one fills; it never does in the three cases. |
| score-20 | TELEOP LEVEL 1 | Counted only as the fallback when a climb fails (score-51). |
| score-21 | LEVEL 2 | Counted only as the fallback from a failed LEVEL 3. |
| score-23, 24 | RP for win or tie | Not match points. |
| score-26 to 30 | tiebreakers, playoffs, league averaging | Not match points. |
| score-34, 35 | pieces in the opponent's NET or BASKET; any colour scores | Only our own BASKET and NET are used. |
| score-36, 38 | clipped neutral, SPECIMEN in NET or BASKET: 0 | Worth nothing. |
| score-59 (tile E1) | 3 neutral SAMPLES on the red half | Expected to be taken by the red alliance in AUTO, when we may not touch them (G404). |
| score-63 | red SAMPLES in the SUBMERSIBLE | Opponent colour (G411). |
| score-64 | own-colour SAMPLES in the SUBMERSIBLE | Slower than yellow to BASKET (table above). |
| score-67 to 69 | Championship extras | Not the State event. |
| score-89 to 92 | fouls, DISABLED, DISQUALIFIED | No fouls assumed. |

Also not counted:

- A second robot's climb (needs a partner).
- Trying a missed SPECIMEN or BASKET SAMPLE again. The strong plan has 1.6 s spare in the middle, too little for another trip. Moving a missed AUTO SAMPLE from the NET ZONE to the BASKET later is also not counted (gap 16).
- Spare AUTO time of 4 s in the middle and 5.5 s in the high case: too little for another piece.
- The AUTO SUBMERSIBLE piece in the high case **is** counted, at its own lower success rate (`auto_sub_ok`), because picking from a random pile with no driver is harder than the rest of AUTO.

## Ranking points

- One robot can earn **no RP on its own**. RP depend on beating or tying the other alliance (score-23, 24). There are no score thresholds.
- What it controls is its own points, then AUTO points and ASCENT points as tiebreakers.
- A second LEVEL 2 or 3 climb, and more pieces in the same BASKET and CHAMBER, need a partner. A partner making SPECIMENS would also share the one HUMAN PLAYER and OBSERVATION ZONE, which would slow these cycles.

## What matters most

Swings move in whole-piece steps, because a cycle that doesn't fit scores nothing. That is why many parameters show 0.0 when changed alone.

1. **Whether AUTO pieces count twice** (gap 1): 26.4 points. Test: find an official Q&A answer, scoring sheet or score breakdown.
2. **Driving speed** (`spd`): 14.3 points. Test: time a drive base on a taped field between the BASKET corner, the SUBMERSIBLE and the OBSERVATION ZONE.
3. **AUTO success** (`auto_ok`, 0.65 to 0.9): 14.0 points, more if pieces count twice. Test: run the four-SAMPLE routine 20 times on a taped floor and count.

Close behind: `ch_ok` 11.5 and `asc3_ok` 9.3. Before designing around LEVEL 3, hang a prototype lift from a braced 1 in bar and time it.

SPECIMEN plans also rest on a clip force nobody has measured (gap 6, `ch_ok` 11.5). Test with real CLIPS on a 1.05 in pipe.
