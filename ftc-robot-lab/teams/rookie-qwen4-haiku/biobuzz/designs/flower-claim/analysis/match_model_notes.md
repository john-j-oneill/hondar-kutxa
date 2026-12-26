# flower-claim — match model notes (v2.1, after the kill round)

Models in this folder:
- `match_model.json` — the main case. Run:
  `python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/flower-claim/analysis/match_model.json`
- `match_model_alt_bottom_bonus.json` — a **labelled alternative**, not the main case.

Shared parameters are copied **verbatim** from `teams/rookie-qwen4-haiku/biobuzz/action_values.json` and gaps.md
ranges are used exactly as given (`flower_capacity` 5/7/9 from gaps #7). **One new local parameter,
`stage_s` (6/4/2 s, assumed)**, replaces the old priced staging DRIVE leg: v2.1 stages in place, so
the only pre-chime robot time is the D drop, the A offload and the re-align to the capture line —
none of which any shared parameter prices. It carries 0 points and its swing is 0 by construction;
it exists so the model does not pretend staging is free.

## The plan the model prices (main case)

1. **AUTO — leave_wall** (`leave_s` → `auto_leave_pts`): first drop preload D straight ahead at the
   start pose (head extends to the drop pose, panels open, D falls 1.80 in onto tiles and is no
   longer controlled [match-98]; those few seconds sit inside the AUTO margin), then leave the wall
   only; no PARK in AUTO (dropped-list #2 keeps it to plays 2/4, strategies.md).
2. **TELEOP — stage_in_place** (`stage_s` → 0 points): pre-chime staging without moving: the driver
   hand-lifts rack preload A onto a tile beside the robot — **LEGALITY FLAG**, no fact covers
   post-start handling of preloads, ask the coach (match-90 is the NECTAR analogue) — while an
   own-colour drive-team member places N1 and N2 on the LZ tile before any robot contact
   (match-90/G427). Fits the 60 s pre-chime window with ≥54 s margin at pessimistic values. Nothing
   enters any FLOWER before 1:00 remains (score-36 per G410; gaps.md instruction kept strictly — the
   G410 contradiction is a Q&A item, gaps.md line 114).
3. **TELEOP — claim_trip** (`drive_s + place_s` → `min(2, flower_capacity)*flower_pts`): post-chime
   trip = reverse double-capture (~11.3 in total, ~2.3 s at 5 in/s — **unpriced**, rehearsal item) +
   forward run clear of the abandoned D (min chassis-to-D clearance 0.80 in [C geometry sec 6]) +
   park 10.0 in field-side of one chosen FLOWER bore on our own half + place. Carries exactly **2**
   elements: N1 drops in FIRST through the open trap panels (bottom-most qualifying NECTAR of our
   colour), then the blade pushes N2 over the aperture and N2 stacks on N1 (N-on-N). Figure 10-5's
   release order — first element in, second after — is matched; both rest at least partly between the
   top and middle rings (score-35/field-69), so both score 2 each (score-55) = **flat 4**. Controlled
   count peaks at exactly 4 = `max_control` cap during capture (match-51); a stray ball would be a
   5th control. The gaps #7 capacity cap never binds at 2 placed.

What follows from the design and nothing else: the action set (FLOWER claim only — no CELL launches,
no GARDEN, no PARK), holds = 2 per trip (4 preload contacts at setup are match-39 compliance, not a
carry), and the dropping of `collect_s`: this plan collects nothing from a FLOWER bottom (both NECTARs
come from the LZ tile via the human hand-off). Times are the shared `drive_s`/`place_s` plus the local
`stage_s`; the concept claims no times of its own.

## Why the v1 "carry 3 POLLEN + 1 NECTAR = flat 8" model is gone

The kill round killed the hopper/crescent-nest mechanism and, with it, the POLLEN queue. The
routing law that replaced it: match-39 requires exactly 4 preload contacts at setup and match-51 caps
control at 4, so **every preload still on the robot blocks one NECTAR capture**. The head lane holds
the 2-ball N-on-N chain; preloads B and C stay in the rack as contact insurance and are never placed.
Placing only the 2 NECTARs is what flat 4 prices. If bench tests later prove a rack ejection, the
model can be revisited — nothing here claims it.

## Why the total is flat across low/mid/high

No uncertain parameter reaches the points: `flower_pts`, `flower_capacity` (5/7/9, all ≥ 2 placed) and
the trip size (2 elements) are fixed; only times vary, and time is not scored. So every case is
3 + 4 = 7 (12 in the alt). This is an **average over many matches** in form, but the average carries
no probability here — see the ownership caveat below, which is the real risk the flat number hides.

## What the points rest on

- **Ownership (score-39), binary and NOT probabilised** (action_values.md decision 1: gaps #4 is
  silent on contests and no shared range exists; inventing a probability would favour whichever
  concept guessed it). The 4 points exist only if our NECTARs stay the top-most qualifying ones of
  our colour in that FLOWER at the end-of-TELEOP assessment (score-25) — contestable because nothing
  protects a FLOWER (gaps #4) and an opponent may place higher in the same last-60 s window. This is
  the top unmodelled risk; the plan's answer is own-half flower + N-on-N with N1 bottom-most.
- **The N-on-N stack itself** rests on the gaps #3 assumption (middle-ring hole blocks a low NECTAR,
  so N2 rests on N1) — Figure 10-5 depicts POLLEN stacked on a middle-ring NECTAR, not N-on-N. Bench
  item #2; if the stack fails, the trip degrades to flat 2 (N1 only) and the alt bonus becomes the
  lone-NECTAR case (score-41).
- **gaps #7** — FLOWER top capacity and whether a ball dropped with error rolls in: a ball that
  bounces off the ring or perches above the volume does not count (score-42) and is lost supply.
- The score-36/G410 early-scoring contradiction (gaps.md line 114): the main case honours score-36
  strictly; nothing enters a FLOWER before the chime while the penalty note stands unresolved.

## Unpriced / assumed, flagged

- **The reverse double-capture has no shared parameter** — the concept itself says rehearsal
  required (geometry_check sec 6 checks the geometry, not the driver). If the capture fails there is
  no NECTAR, no ownership, and the trip pays 0; the model books neither contingency.
- **The A offload legality flag** (stage_in_place): if the coach rules driver handling of preloads
  illegal mid-match, the FALLBACK plan runs — skip the offload and the second capture, score flat 2
  (+5 alt). Both plans peak at exactly the control cap; the fallback keeps every step legal under the
  facts as written (geometry_check sec 7 timelines).
- `place_s` (20/12/6 s) is a rookie-calibrated assumption for the placing motion (two drops: panel
  open, then blade push); no success rate is claimed or multiplied in.
- The concept's rejected variants are recorded with their numbers in concept.md and notes.md. None is
  modelled here.
- One real match scores most 7 and least 3 (leave succeeds, claim trip fails or ownership is
  contested); DQ zeroes it (score-76).

## Free points (listed separately, never credited to the robot)

- Own GARDEN 4 staged POLLEN = 4 points: kept — never touched.
- CELL nectar 6 points: kept — no launches at any CELL, hive never moves.

## Bottom NECTAR Bonus — labelled alternative

`match_model_alt_bottom_bonus.json` adds `bottom_bonus_pts` (5, score-54) to the claim trip: in the
N-on-N scheme our bottom-most scoring NECTAR is N1 (a lone qualifying NECTAR is labelled both TOP and
BOTTOM, score-41), so one well-placed pair can bank the bonus. It is NOT in the main case because
bottom status is contested like ownership (gaps #4 — an opponent placing a LOWER NECTAR takes it) and
gaps #3 says assume a bottom NECTAR blocks what rests above it — a trade-off, not free points. Run:
`python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/flower-claim/analysis/match_model_alt_bottom_bonus.json`

## Partner

Partner robot does nothing in every case. No result here needs the partner robot. The plan does need
one **human** drive-team action (placing N1/N2 on the LZ tile, match-90/G427) — legal, and not robot
time, but a real dependency outside the model.

---

## Script output (verbatim, exit 0)

```

## low: 7.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | stage_in_place | 6.0 | 0.0 | 0.00 |
| driver | claim_trip | 30.0 | 4.0 | 0.13 |

auto: 8.0 of 30 s used

driver: 36.0 of 120 s used

## mid: 7.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | stage_in_place | 4.0 | 0.0 | 0.00 |
| driver | claim_trip | 19.0 | 4.0 | 0.21 |

auto: 5.0 of 30 s used

driver: 23.0 of 120 s used

## high: 7.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 3.0 | 3.0 | 1.00 |
| driver | stage_in_place | 2.0 | 0.0 | 0.00 |
| driver | claim_trip | 11.0 | 4.0 | 0.36 |

auto: 3.0 of 30 s used

driver: 13.0 of 120 s used

## What matters most (middle case is 7.0)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| stage_s | 7.0 | 7.0 | 0.0 | assumed |
| place_s | 7.0 | 7.0 | 0.0 | assumed |
| leave_s | 7.0 | 7.0 | 0.0 | assumed |
| flower_capacity | 7.0 | 7.0 | 0.0 | assumed |
| drive_s | 7.0 | 7.0 | 0.0 | assumed |
```

---

## Alternative script output (verbatim, exit 0) — flower-claim bottom bonus

```

## low: 12.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | stage_in_place | 6.0 | 0.0 | 0.00 |
| driver | claim_trip | 30.0 | 9.0 | 0.30 |

auto: 8.0 of 30 s used

driver: 36.0 of 120 s used

## mid: 12.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | stage_in_place | 4.0 | 0.0 | 0.00 |
| driver | claim_trip | 19.0 | 9.0 | 0.47 |

auto: 5.0 of 30 s used

driver: 23.0 of 120 s used

## high: 12.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 3.0 | 3.0 | 1.00 |
| driver | stage_in_place | 2.0 | 0.0 | 0.00 |
| driver | claim_trip | 11.0 | 9.0 | 0.82 |

auto: 3.0 of 30 s used

driver: 13.0 of 120 s used

## What matters most (middle case is 12.0)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| stage_s | 12.0 | 12.0 | 0.0 | assumed |
| place_s | 12.0 | 12.0 | 0.0 | assumed |
| leave_s | 12.0 | 12.0 | 0.0 | assumed |
| flower_capacity | 12.0 | 12.0 | 0.0 | assumed |
| drive_s | 12.0 | 12.0 | 0.0 | assumed |
```