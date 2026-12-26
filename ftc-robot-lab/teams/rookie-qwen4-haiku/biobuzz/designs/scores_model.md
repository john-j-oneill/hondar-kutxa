# scores_model — team rookie, game biobuzz (stage 3 kill round, scorecard mode, updated)

Scores **C1** (expected match points, mid case), **C2** (bad-day points, pessimistic case) and **C3** (exposure to the
biggest unknown, with `reviews/mechanism.md` as evidence) for the three concepts **hive-tips, residue-park and
flower-claim**, from `scripts/match_model.py` runs on the model files in each `designs/<concept>/analysis/`. Values come
from the frozen shared `action_values.json` (now with `turn_s` and `repark_s`, added in the concept update); the hit
rate is the flight.py result for each concept's own shot (see §1). No concept was re-planned, and no designer claim
entered (scorecard rule 1). **No totals are computed, no winner is picked, and C4, C5 and C6 are not scored here.**
flower-claim **fails a gate** in its rules review (R105): it is scored below for comparison only.

Band reading: C1 anchors are 0 at 8 or fewer, 3 at about 19, 5 at 40 or more; C2 anchors are 0 at 8 or fewer, 3 at about
11 to 16, 5 at 20 or more. Scores are linear between the anchors, to the nearest half point (scorecard §3).

Runs (exit 0 on all, no case over time, no parameter marked NOT USED):

```
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips/analysis/match_model.json
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips/analysis/match_model_shared_hit.json   (second result, labelled)
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/residue-park/analysis/match_model.json
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/residue-park/analysis/match_model_shared_hit.json   (second result, labelled)
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/flower-claim/analysis/match_model.json                 (fails R105; comparison only)
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/flower-claim/analysis/match_model_shared_hit.json    (fails R105; second result, labelled)
python3 scripts/flight.py teams/rookie-qwen4-haiku/biobuzz/designs/<concept>/flight.json teams/rookie-qwen4-haiku/biobuzz/flight_shared.json   (exit 1 on all three; §1)
```

Every points total below is an **average over many matches** played that way.

---

## 1. The C2 setting, and the hit-rate conflict

**Conflict.** scorecard.md §3 C2 defines the pessimistic run as "largest seconds, the low end of every gaps.md range,
`hit_rate` 0.5". The match-modeler instructions say that concept models use flight.py's hit rates, because they fly.
Main case: **flight.py** (the instructions). Labelled second result: **shared hit_rate 0.5 / 0.75 / 0.9** (the scorecard).
The C2 score below is from the main case, and the scorecard's own setting is shown beside it.

| Concept | flight.py hit rate (low / mid / high) | Shared hit rate (low / mid / high) |
|---|---|---|
| hive-tips | 0.29 / 0.68 / 1.00 (tail to wall, 232 in/s tuned) | 0.5 / 0.75 / 0.9 |
| residue-park | 0.32 / 0.68 / 0.99 (preset 70, trim 0, design spot, 238 in/s tuned) | 0.5 / 0.75 / 0.9 |
| flower-claim | 0.82 / 0.82 / 0.82 (seated drop, 0 in/s) | 0.5 / 0.75 / 0.9 |

The flight.py hit rates use each shot's tuned speed. The planned speeds miss at some drag (hive-tips at the most drag;
residue-park at least and most drag at the design spot; flower-claim's seated stand is flagged 1.5 in too close to the
target). These are reported in `designs/points.md`. Nothing here is changed to fit the scorecard.

---

## 2. hive-tips

**Plan priced:** AUTO leave (3 pts, LEAVE). TELEOP: the 4 pre-loads fired from the tail-to-wall spot first, then trips
of collect at a FLOWER bottom, two 180° turns, drive, align, fire 4, return. One re-park is reserved and charged after
a TIP. Points: TIP 20 each, CELL residue 2 each, −6 CELL give-up when a TIP happens.

### C1 — expected match points (weight 30): mid case = **17.3** → score **2.5**

Script, mid case (main):

| Period | Action | Seconds | Points |
|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 |
| driver | fire_preloads | 23.0 | 0.0 |
| driver | cycles (2 trips, 12 POLLEN gathered, landed 8.2, one TIP) | 84.0 | 20.0 |
| driver | repark_after_tip | 8.0 | 0.0 |
| driver | cell_residue | 0.0 | 0.3 |
| driver | cell_free_given_up | 0.0 | −6.0 |

Band: between the 0 anchor (8) and the 3 anchor (19), so 3 × (17.3 − 8) / 11 = 2.5.
Labelled second result (shared hit rate): mid **19.0** → score **3**.

### C2 — bad-day points (weight 16): pessimistic (low) case = **7.6** → score **0**

Script, low case (main): leave 3.0; fire_preloads 36 s; cycles 1 trip, 66 s, 0 points; cell_residue 4.6; no TIP.
7.6 is at or below the 0 anchor (8). Zero path: a jam that stops every cycle leaves LEAVE (3); a DQ or foul is common to
every concept and is not used to change this band.
Labelled second result (shared hit rate 0.5): low **11.0** → score **3** (scorecard's own C2 setting).

### C3 — exposure to the biggest unknown (weight 10): score **0**

Evidence: `designs/hive-tips/reviews/mechanism.md` (the untested grip-wheel roll-over onto the lift, the lift holding
more than 4 balls, the FLOWER interface, and the POLLEN mass). The model's swing table, mid case, top rows: hit rate
(swing 15.0, low 10.0 / high 25.0), first-TIP threshold (`first_tip_pollen`, swing 8.0), then the five time parameters
at 3.4 each. Its main points rest on gaps #1, #5/#8 (landing share) and #6 (FLOWER pull-out). Its only scoring route is
the TIP route: LEAVE is not a field mode and cannot pay for a missed TIP. Anchor 0 is "its only scoring route rests on
an untested gap with no fallback", which this is. A named test exists (20 balls from a mock FLOWER through the grip wheel,
mechanism review), but the anchor for 3 needs a second scoring mode, and there is none.

---

## 3. residue-park

**Plan priced:** AUTO leave (3 pts). TELEOP: one launch-spot visit firing the 4 pre-loads, then the drive to the
LOADING ZONE, end inside it and hold. Points: CELL residue 2 each (balls that land and stay), PARK 5. No turn, no FLOWER.

### C1 — expected match points (weight 30): mid case = **13.4** → score **1.5**

Script, mid case (main): leave 3.0; fire_preloads 23 s, 0 points (tips_k 0); cell_residue 5.4 (2.7 landed, 2 each);
park_zone 19 s, 5.0. Total 13.4.

Band: 3 × (13.4 − 8) / 11 = 1.47 → 1.5. Labelled second result (shared hit rate): mid **14.0** → score **1.5**.

### C2 — bad-day points (weight 16): pessimistic (low) case = **10.6** → score **2.5**

Script, low case (main): leave 3.0; fire_preloads 36 s; cell_residue 2.6; park_zone 30 s, 5.0. Total 10.6, between the 0
anchor (8) and the 3 anchor (11): 3 × (10.6 − 8) / 3 = 2.6 → 2.5. The 5 anchor's second clause (two modes that cannot
fail together) is not met: the launcher and the drive that parks share the driver and the same battery. No zero path
here that a single failure reaches; LEAVE and PARK both survive a launcher jam.
Labelled second result (shared hit rate 0.5): low **12.0** → score **3**.

### C3 — exposure to the biggest unknown (weight 10): score **3**

Evidence: `designs/residue-park/reviews/mechanism.md`. Its main points rest on gap #8 (whether balls stay in the tilted
CELL) through the launcher hit rate (swing 5.4 in the mid case, low 10.6 / high 15.9). Gap #8 is named in the concept,
and so is a cheap test: a bench shot series at a true-size mock CELL (about 20 shots), plus the wheels-off nip test in the
mechanism review. A second mode still pays when the gap breaks: LEAVE 3 and PARK 5, 8 in all. Anchor 3 is met. Its
mechanism finding (the nip ball rolls forward with nothing in front of it) is a build risk, not a gap in the points, and
it is noted here without moving the band.

---

## 4. flower-claim — FAILS A GATE (R105), for comparison only

**Plan priced:** AUTO leave (3 pts). One claim trip in the last 60 s: capture one LOADING ZONE NECTAR, drive to the FLOWER
backstop, seat, release, place (2 pts × hit rate). One NECTAR per trip, one trip. The 3 pre-loads stay controlled and are
not placed. No PARK, no CELL.

### C1 — expected match points (weight 30): mid case = **4.6** → score **0**

Script, mid case (main): leave 3.0; claim_trip 29 s, 1.6 (0.82 × 1 × 2). Total 4.6. At or below the 0 anchor (8).
Labelled second result (shared hit rate): mid **4.5** → score **0**.

### C2 — bad-day points (weight 16): pessimistic (low) case = **4.6** → score **0**

Script, low case (main): leave 3.0; claim_trip 46 s, 1.6. Total 4.6. Labelled second result: low **4.0** → score **0**.

### C3 — exposure to the biggest unknown (weight 10): score **1.5**

Evidence: `designs/flower-claim/reviews/mechanism.md`. Its one element rests on two untested things: the first-try seat
(0.26, 0.16 and 0.08 at 0.3, 0.5 and 1.0 in aim sigma without a chamfer; 0.62 with one, the mechanism review's number) and
the FLOWER's ownership (gaps #4: the manual is silent, and the model does not price it). The points also rest on the LZ
scoop (rehearsal required). The model's own swing table (main, mid) shows nothing: the hit rate's low, mid and high are equal
(0.82), so every parameter in the table has zero swing: the script shows no uncertainty in the points at all. The seat and ownership risks are therefore not visible in the
script, and the review is the evidence for C3. A fallback exists (LEAVE 3),
but it is a weak one, and no test is named for ownership. The band lies between the 0 anchor (one untested gap, no
fallback) and the 3 anchor (one gap, a second mode, a named test): **1.5**.

---

## 5. garden-herd (unchanged from the previous run; not re-run in this update)

Plan (from its `match_model_notes.md`): LEAVE in AUTO carrying all 4 pre-loads (control = 4, exactly
the match-51 cap); one TELEOP pass putting those 4 POLLEN into our own GARDEN strip, priced with the
shared `herd_to_garden` expression verbatim (`garden_share × max_control × garden_pts`, gaps range used
exactly as given). Partner does nothing; no result needs it.

### C1 — expected match points (weight 30): mid case = **5.8** → score **0**

Script output (mid case):

```
## mid: 5.8 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | garden_pass | 20.0 | 2.8 | 0.14 |

auto: 5.0 of 30 s used
driver: 20.0 of 120 s used
```

Counted actions on C1's list (LEAVE 3; GARDEN elements 2.8 = garden_share 0.7 × 4 × 1, score-56). High
case: `## high: 6.6 points on average`.

**Band:** "**0** — ≤ 8 points expected" — 5.8 ≤ 8. Raw interpolation 0.000. **Score: 0.**
Factual note for the main session (not a decision made here): scorecard §7 says "Out regardless of
total: any concept with C1 = 0". The anchor-0 condition that fires is numeric (≤ 8); unlike the
baseline, this concept does have a field-scoring route from C1's list (GARDEN elements — 2.8 of its
5.8), so it is not "just move or park", it simply yields less than the 8-point floor in expectation.
Whether §7's exclusion applies is the main session's / coach's call.

### C2 — bad-day points (weight 16): pessimistic case = **4.6** → score **0**

Script output (low case — the C2 setting, §1):

```
## low: 4.6 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | garden_pass | 30.0 | 1.6 | 0.05 |

auto: 8.0 of 30 s used
driver: 30.0 of 120 s used
```

**Band:** "**0** — the pessimistic case scores ≤ 8" — 4.6 ≤ 8. The veto clause is moot. Zero paths,
named for completeness: at the low garden_share (0.4) the pass can score nothing → LEAVE 3 only (its
notes: "One real match scores most 6.6 and least 3 (pass scores nothing at the pessimistic share); DQ
zeroes it (score-76)" — DQ generic). Its uncertainty is per-ball probabilistic (`garden_share`), so a
partial failure pays partial points — not an all-or-nothing structure, just a low-yield one.
**Score: 0.**

### Swing table (recorded for C3)

```
## What matters most (middle case is 5.8)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| garden_share | 4.6 | 6.6 | 2.0 | assumed |
| leave_s | 5.8 | 5.8 | 0.0 | assumed |
| herd_s | 5.8 | 5.8 | 0.0 | assumed |
```

`garden_share` (the gaps range used exactly as given) is the whole spread. Free alliance points: CELL
nectar 6 kept (hive never touched); own GARDEN staged 4 POLLEN = 4 kept **in principle** — herding near
the strip can knock them out (score-45), but that give-up has no shared rate and is booked as a risk in
narrative, not a number (action_values decision 2) — see Missing below.

### Labelled alternative present — NOT scored

`match_model_alt_deterministic_drop.json` replaces pushing with a gravity drop claiming
`garden_share` is not consumed: script totals **7.0 / 7.0 / 7.0** (flat; `garden_pass` points 4.0 =
share 1.0 × 4 × 1). Not scored: that claim is a designer accuracy claim about its own unmeasured
mechanism, which scorecard rule 1 bars ("anything a designer claims about its own speed or accuracy
does not count"); the analysis folder itself excludes it from the main case for this reason.

---



---

## 6. Missing — reported, not estimated

1. **flower-claim: ownership of the FLOWER is unpriced.** The model books the two points as if owned. gaps #4 is silent,
   and no shared range exists (action_values decision 1). If another alliance places a higher NECTAR, the points go.
2. **flower-claim: the seat rate is a flight.py number for a stand the script flags as too close.** The mechanism review's
   0.08 to 0.26 first-try seat (without a chamfer) is not in the model. The model uses 0.82 per seated release.
3. **hive-tips: the lift can hold more than 4 balls.** The model counts 4 per trip, the match-51 limit. The mechanism
   review finds the lift can hold a fifth (finding 1). Not priced.
4. **hive-tips and residue-park: a total gaps #8 failure is outside every shared range.** No bounce-out or retention range
   exists (gaps #8: "Don't assume a bounce-out limit"), so no shared number prices balls that never stay.
5. **All concepts: no real-field testing is possible** (coach notes), so every time and rate is an assumed shared value.
   The new `turn_s` and `repark_s` values are assumed in the same way.

## 7. What this file does not do

- **No totals**, no winner, no ranking between concepts. `scripts/score.py` with `weights.json` is the main session's step.
  C4 (drive-coach), C5 and C6 (main session) are not scored here.
- The swing tables are recorded as C3's input, exactly as the script printed them. C3 scores above rest on the mechanism
  reviews as evidence, as the scorecard asks.
- `match_model_simple.json` is the baseline floor (8.0 / 8.0 / 8.0); it was not rerun in this update.
