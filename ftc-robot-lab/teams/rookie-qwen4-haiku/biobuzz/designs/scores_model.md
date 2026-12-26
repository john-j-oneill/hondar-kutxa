# scores_model — team rookie, game biobuzz (stage 3 kill round, scorecard mode, after the model check)

Scores **C1** (expected match points, mid case), **C2** (bad-day points, pessimistic case) and **C3** (exposure to the biggest
unknown) for **hive-tips, residue-park and flower-claim**, from `scripts/match_model.py` on the files in each
`designs/<concept>/analysis/`. Values come from the frozen shared `action_values.json`. No designer claim entered (scorecard
rule 1). **No totals, no winner. C4, C5, C6 are not scored here.** flower-claim **fails a gate** (R105): scored for
comparison only.

Anchors, read from `scorecard.md` §3, scored linearly between them and rounded to the nearest half point:
- **C1** (mid): 0 at ≤ 8, 3 at about 19, 5 at ≥ 40.
- **C2** (pessimistic run): 0 at ≤ 8, 3 at about 11–16, 5 at ≥ 20. Scores flat at 3 from 11 to 16.
- **C3**: the anchor words, applied to the gaps each concept's main points rest on (§C3 below).

Every run exits 0 (no case over time, no parameter marked NOT USED):

```
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips/analysis/match_model.json
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips/analysis/match_model_shared_hit.json
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips/analysis/match_model_alt_park.json            (labelled alternative, not scored)
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/residue-park/analysis/match_model.json
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/residue-park/analysis/match_model_shared_hit.json
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/flower-claim/analysis/match_model.json                   (fails R105)
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/flower-claim/analysis/match_model_shared_hit.json       (fails R105)
```

---

## 1. Hit rate: C1 on flight.py, C2 on the scorecard's 0.5

**Conflict.** `scorecard.md` §3 C2 pins `hit_rate` at 0.5 (frozen). The match-modeler instructions use flight.py's hit rate
for a concept's own flying piece. Decision in this update: **C1 uses flight.py** (instructions); **C2 is scored on the
scorecard's 0.5** (card). Both are shown under both hit rates below.

| Concept | flight.py hit rate (low / mid / high) | Scorecard hit rate (low / mid / high) |
|---|---|---|
| hive-tips | 0.29 / 0.68 / 1.00 | 0.5 / 0.75 / 0.9 |
| residue-park | 0.32 / 0.68 / 0.99 | 0.5 / 0.75 / 0.9 |
| flower-claim | 0.82 / 0.82 / 0.82 (seated drop) | 0.5 / 0.75 / 0.9 |

**What moved the numbers in this update (not the hit rate):** TIP payouts are chances of whole-ball landings (checker P2);
re-park per TIP (P1); AUTO PARK added (P6, P7, P8); TELEOP PARK where time allows (P5, P7); flower bottom bonus (P3).

---

## 2. Scores at a glance (per criterion; no totals)

| Concept | C1 mid, flight.py (score) | C1 mid, scorecard rate (score) | C2 low, scorecard 0.5 (score, scored) | C2 low, flight.py (score) | C3 lenient (scored) | C3 strict (scored) |
|---|---|---|---|---|---|---|
| hive-tips | 23.0 → **3.5** | 24.3 → **3.5** | 16.0 → **3.0** | 12.6 → 3.0 | **3** | 0 |
| residue-park | 18.4 → **3.0** | 19.0 → **3.0** | 17.0 → **3.5** | 15.6 → 3.0 | **3** | 0 |
| flower-claim (fails R105) | 18.7 → **3.0** | 18.2 → **3.0** | 11.5 → **3.0** | 13.7 → 3.0 | **1.5** | 0 |

Scores in bold are the scored values. C1 and C2 are shown under both hit rates, as asked.

---

## 3. hive-tips

Plan: AUTO leave + park (one move, 3 + 5). Fire the 4 pre-loads (no trip). Trips per case 1 / 2 / 3 (low / mid / high), with
re-park per expected TIP. TIP 20 each; residue 2 each; −6 give-up with the chance of a TIP. TELEOP PARK at high only.

Script, mid case (main; flight.py): AUTO 8; fire_preloads 23 s; cycles 2 trips, 84 s, expected TIPs 0.67, 20 × 0.67 = 13.4;
repark 5.4 s; residue (landed 8.16, minus 8 × 0.67) 5.6; give-up −6 × 0.67 = −4.0. Total 23.0.

### C1 (weight 30): mid **23.0** → score **3.5** (flight.py). Scorecard rate: 24.3 → **3.5**.

### C2 (weight 16): low **16.0** on the scorecard's 0.5 → score **3.0**. Flight.py low: 12.6 → 3.0.
The zero path is common to all three concepts (a DQ or foul), so it is not used to change the band.

### C3 (weight 10): see §C3 below. Lenient **3**, strict **0**.

---

## 4. residue-park

Plan: AUTO leave + park (one move, 8). One launch-spot visit fires the 4 pre-loads. Residue 2 per ball that lands and stays;
TIP 20 with the chance that all 4 land at high (0.96 at flight.py's rate); TELEOP PARK 5.

Script, mid case (flight.py): AUTO 8; fire 23 s; residue 2 × 2.72 = 5.4; TELEOP park 19 s, 5. Total 18.4.

### C1 (weight 30): mid **18.4** → score **3.0** (flight.py). Scorecard rate: 19.0 → **3.0**.

### C2 (weight 16): low **17.0** on the scorecard's 0.5 → score **3.5**. Flight.py low: 15.6 → 3.0.

### C3 (weight 10): see §C3. Lenient **3**, strict **0**.

---

## 5. flower-claim — FAILS A GATE (R105), for comparison only

Plan: AUTO leave + park (one move, 8); staging drop of one pre-load (robot only); one claim trip in the last 60 s (2 × hit rate
for one NECTAR); Bottom NECTAR Bonus (5 × hit rate); TELEOP PARK where the time left in the last 60 s allows it (mid, high).

Script, mid case (flight.py): AUTO 8; claim 29 s, 1.6 (0.82 × 2); bottom bonus 4.1; TELEOP park 19 s, 5. Total 18.7.

### C1 (weight 30): mid **18.7** → score **3.0** (flight.py). Scorecard rate: 18.2 → **3.0**.
The change from 0 in the last version is from the corrected plan (bottom bonus, AUTO and TELEOP PARK), not the hit rate.

### C2 (weight 16): low **11.5** on the scorecard's 0.5 → score **3.0**. Flight.py low: 13.7 → 3.0.

### C3 (weight 10): see §C3. Lenient **1.5**, strict **0**.

---

## C3 — exposure to the biggest unknown, one reading for everyone

**Readings.** Lenient (the coordinator's reading): a *second mode* is any other step of the plan that still earns points when
the gap breaks, PARK and LEAVE included. Strict: only field scoring (TIP, CELL, FLOWER, GARDEN) counts.

**Anchors, word for word** (`scorecard.md` §3):
- 0: "its only scoring route rests on an untested gap with no fallback, or it has no field-scoring route at all."
- 3: "one gap decides its main points, but a second mode still pays when that gap breaks, and the concept names the gap and the test."
- 5: "its main points do not rest on gaps #1/#5/#6/#8, or it carries a named cheap test ... that settles the riskiest gap before the mechanism is committed."

**What "breaks" means:** the gap moves to its bad end (balls do not stay, balls do not pull out, the count is higher, the ball bounces
off). A step pays if it still scores at that end.

### hive-tips

| Gap | Main points that rest on it | What breaks | Step that still pays (lenient / strict) | Named test |
|---|---|---|---|---|
| #1 TIP count | TIP 20 each | the TIP needs more balls | residue of landed balls, 2 each (strict and lenient); LEAVE + AUTO PARK 8 (lenient) | count balls on a real HIVE (gaps #1 "Find out") |
| #5 ball properties | landing share (hit rate) | balls land less | residue at the lower rate (strict and lenient) | weigh and drop-test the balls (concept unproven #13) |
| #6 FLOWER pull-out | the supply: 16 staged POLLEN | pull-out fails; supply is 4 | residue of the 4 pre-loads (strict and lenient) | pull test on a real or printed FLOWER; measure the opening at T405 (concept unproven #4) |
| #8 CELL entry and retention | every TIP and every residue point | balls bounce out and do not stay | **none in the field**; LEAVE + AUTO PARK + TELEOP PARK (lenient only) | launch into a real or mock CELL (gaps #8; concept unproven #6 counts landings, not retention) |

- **Strict:** the only route rests on #8, which has no field step that still pays. Anchor 0: **0**.
- **Lenient:** every gap has a second mode that still pays (LEAVE and PARK), and each gap names a test. Anchor 3 applies; not 5,
  since main points rest on #1, #5, #6 and #8, and no test settles #1 or #8 before commitment. **3**.

### residue-park

| Gap | Main points that rest on it | What breaks | Step that still pays (lenient / strict) | Named test |
|---|---|---|---|---|
| #8 CELL retention | every residue point and the high TIP | balls do not stay | **none in the field**; LEAVE + AUTO PARK + TELEOP PARK, 13 (lenient only) | ~20 shots at a true-size mock CELL (concept, "the strategy's own cheapest test"); counts landings, does not settle the real CELL's rebound or capacity (gaps #8) |
| #5 ball properties | the hit rate | balls land less | residue at the lower rate (strict and lenient) | weigh and drop-test (concept) |
| #1 TIP threshold | the high-case TIP only (threshold 4) | threshold higher | residue unaffected (strict and lenient) | count balls on a real HIVE |

- **Strict:** #8 leaves no field step: **0**.
- **Lenient:** the second mode pays (13 points), the gap and test are named. Not 5: the named test does not settle retention in
  the real CELL. **3**.

### flower-claim (fails R105; for comparison)

| Gap | Main points that rest on it | What breaks | Step that still pays (lenient / strict) | Named test |
|---|---|---|---|---|
| #4 opponent and LZ | the LZ NECTAR is not protected; ownership is contested (score-39) | the claim is lost or the NECTAR is taken | **none in the field**; LEAVE + AUTO PARK 8, and TELEOP PARK where the window allows (lenient only) | Official Q&A (gaps #4 "Find out"); a rules question, not a field test |
| #7 FLOWER top | the one NECTAR's landing | it bounces off the backstop | **none in the field** (lenient: LEAVE + PARK) | printed top ring and backstop, real balls (gaps #7) |
| the seat (mechanism, not a gap) | the one element | first-try seat 8–26 % without a chamfer (mechanism review) | none in the field (lenient: LEAVE + PARK) | fifty rookie approaches, with and without a chamfer (mechanism review) |

- **Strict:** the only field route rests on #4 and #7, and neither has a paying field step: **0**.
- **Lenient:** the second mode pays, and two gaps decide the points. Anchor 3 says "one gap decides", so this is between 0 and 3,
  and the #4 test is a rules question, not a test. **1.5**.

---

## 6. Missing — reported, not estimated

1. **flower-claim: ownership of the FLOWER is unpriced** (no shared range; gaps #4 silent). The points assume it is won.
2. **flower-claim: the seat rate** is the mechanism review's 8–26 % without a chamfer; the model uses flight.py's 0.82 for a stand it
   flags as too close.
3. **hive-tips: the lift can hold more than 4 balls.** Not priced; the model counts 4 per trip (match-51).
4. **hive-tips and residue-park: a total gaps #8 failure** has no shared range (gaps #8: "Don't assume a bounce-out limit").
5. **Time for PARK** is the rookie `park_s` + `hold_s` and is untested. The AUTO leave-and-park move assumes the robot can be partly
   in the zone and off the wall (not tested).
6. **All concepts: no real-field testing is possible** (coach notes); every time and rate is an assumed shared value.

## 7. What this file does not do

- **No totals, no winner, no ranking.** `scripts/score.py` with `weights.json` is the main session's step. C4 (drive-coach),
  C5 and C6 (main session) are not scored here.
- The swing tables are C3's input as the script printed them. The C3 scores rest on the gap tables above, which use the mechanism
  reviews as evidence, as the scorecard asks.

---

## 8. garden-herd (unchanged from the previous run; not re-run in this update)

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
