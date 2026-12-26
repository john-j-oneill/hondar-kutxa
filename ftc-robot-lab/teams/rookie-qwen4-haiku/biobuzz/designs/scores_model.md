# scores_model — team rookie, game biobuzz (stage 3 kill round, scorecard mode)

Scores **C1** (expected match points, mid case) and **C2** (bad-day points, pessimistic case + zero path)
for the four concepts, from `scripts/match_model.py` runs on the model files already in each
`designs/<concept>/analysis/`. Values come from the frozen shared `action_values.json`; no concept was
re-planned and no designer claim entered (scorecard rule 1). **No totals are computed here, no winner
is picked, and C3/C4/C5/C6 are not scored in this file** (C3's input — the swing tables — is recorded
per concept; C4 is drive-coach's; C5/C6 are the main session's). Gates G1–G6 are checked before
scoring by `check_concept.py` / `rules-inspector` (scorecard §1) — outside this file's scope.

All runs from repo root `/work/ftc-robot-lab`, all **exit 0** (no case over time, no parameter marked
NOT USED):

```
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips/analysis/match_model.json
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/residue-park/analysis/match_model.json
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/flower-claim/analysis/match_model.json
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/flower-claim/analysis/match_model_alt_bottom_bonus.json      (labelled alt — not scored)
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/garden-herd/analysis/match_model.json
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/designs/garden-herd/analysis/match_model_alt_deterministic_drop.json (labelled alt — not scored)
python3 scripts/match_model.py teams/rookie-qwen4-haiku/biobuzz/match_model_simple.json                                               (baseline floor: 8.0 / 8.0 / 8.0)
```

Every points total quoted below is an **average over many matches** played that way, per the models'
own convention ("low" is the pessimistic case: time parameters hold their LARGEST seconds, rates their
smallest — `action_values.md`).

---

## 1. C2 variant files — none needed; every model's `low` case already IS the C2 setting

Scorecard §3 C2 defines the pessimistic run as "**largest seconds, the low end of every gaps.md range,
`hit_rate` 0.5**". The audit below (script run; checks every ranged parameter of every model against
those settings) shows each main model's existing `low` case already matches exactly, so **no variant
file was written** — the C2 numbers are each model's `low` case, pasted per concept.

```
=== C2 pessimistic-settings audit of each model's 'low' case ===
hive-tips: low-case total 11.0 | audit: OK - low case IS the C2 setting
   ranged params at low: collect_s=16 (largest), drive_s=10 (largest), align_s=10 (largest), score_s=16 (largest), return_s=8 (largest), hit_rate=0.5, first_tip_pollen=15 (gaps low 15), later_tip_pollen=21 (gaps low 21), leave_s=8 (largest)
residue-park: low-case total 12.0 | audit: OK - low case IS the C2 setting
   ranged params at low: leave_s=8 (largest), hit_rate=0.5, first_tip_pollen=15 (gaps low 15), later_tip_pollen=21 (gaps low 21), drive_s=10 (largest), align_s=10 (largest), score_s=16 (largest), park_s=20 (largest), hold_s=10 (largest)
flower-claim: low-case total 11.0 | audit: OK - low case IS the C2 setting
   ranged params at low: leave_s=8 (largest), drive_s=10 (largest), place_s=20 (largest), flower_capacity=5 (gaps low 5)
garden-herd: low-case total 4.6 | audit: OK - low case IS the C2 setting
   ranged params at low: leave_s=8 (largest), herd_s=30 (largest), garden_share=0.4 (gaps low 0.4)
```

Cross-check from the script's own low-case tables (§2–§5 below): hive-tips `cycles` runs 120.0 s =
2 × 60 s with collect/drive/align/score/return at 16/10/10/16/8 s (all largest); residue-park
`fire_preloads` 36.0 s = drive 10 + align 10 + score 16 and `park_zone` 30.0 s = park 20 + hold 10;
flower-claim `claim_trip` 30.0 s = drive 10 + place 20; garden-herd `garden_pass` 30.0 s. `hit_rate`
is 0.5 wherever it exists (flower-claim and garden-herd launch nothing). The gaps.md ranges table
(first TIP 15/8/4, later TIPs 21/12/7, garden_share 0.4/0.7/0.9) and gap #7 capacity (5–9) enter each
model at its low end, used exactly as given (`action_values.md` "Neutrality").

**Zero-path facts used in §2–§5** (quoted from `games/biobuzz/facts/scoring.jsonl`):

- score-71: "A MINOR FOUL credits 5 points to the opponent." (Table 10-4, p. 90)
- score-72: "A MAJOR FOUL credits 20 points to the opponent." (Table 10-4, p. 90)
- score-76: "A DISQUALIFIED team gets 0 MATCH points and 0 RP in a Qualification MATCH; in Playoffs
  the whole ALLIANCE gets 0 MATCH points." (Table 10-4, p. 91)

So a **foul credits the opponent** (score-71/72) — it can out-score these totals (+20 beats every
concept's pessimistic case) but does not zero our own score; only a **DQ (score-76) literally zeroes
our match total**, and that is generic to every robot including the baseline. "One single failure takes
the whole match to 0" is therefore read as: does a failure of the concept's own plan/mechanism take
its match total to 0? Generic DQ risk applies equally to all four concepts and, applied alone, would
make C2 unscoreable (anchors 3 and 5 exist), so it is not counted as a concept-specific zero path.

Band arithmetic used for C1 (anchors 0 @ ≤8, 3 @ ~19, 5 @ ≥40; linear between anchors, rounded to the
nearest half point — script run):

```
hive-tips: mid 19.0 -> raw band score 3.000 -> nearest half 3.0
residue-park: mid 14.0 -> raw band score 1.636 -> nearest half 1.5
flower-claim: mid 11.0 -> raw band score 0.818 -> nearest half 1.0
garden-herd: mid 5.8 -> raw band score 0.000 -> nearest half 0.0
```

---

## 2. hive-tips

Plan (from its `match_model_notes.md`): LEAVE in AUTO, then collect-and-launch cycles tipping the
hive; landed-but-un tipped POLLEN scores as CELL residue; the 6 free CELL points are given up exactly
when a TIP happens. Shared `launch_cycle` route method. Partner does nothing; no result needs it.

### C1 — expected match points (weight 30): mid case = **19.0** → score **3**

Script output (mid case):

```
## mid: 19.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | cycles | 114.0 | 20.0 | 0.18 |
| driver | cell_residue | 0.0 | 2.0 | - |
| driver | cell_free_given_up | 0.0 | -6.0 | - |

auto: 5.0 of 30 s used
driver: 114.0 of 120 s used
```

Every counted action is on C1's list (LEAVE 3 score-48; TIP 20 score-51/52; CELL residue 2/element
score-53/34; the −6 give-up is endorsed by anchor 3's own wording "3 + one TIP 20 + residue 2 − 6 CELL
given up"). High case: `## high: 57.0 points on average`; low case §C2 below.

**Band:** the card's anchor-3 number *is* this concept's mid case — 3 + 20 + 2 − 6 = 19.0, exactly the
script's total ("**3** — about 19: the full rookie plan's mid case"). Raw interpolation 3.000.
**Score: 3.**

### C2 — bad-day points (weight 16): pessimistic case = **11.0** → score **3**

Script output (low case — the C2 setting, §1):

```
## low: 11.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | cycles | 120.0 | 0.0 | 0.00 |
| driver | cell_residue | 0.0 | 8.0 | - |
| driver | cell_free_given_up | 0.0 | 0.0 | - |

auto: 8.0 of 30 s used
driver: 120.0 of 120 s used
```

At the pessimistic setting (hit_rate 0.5, first-TIP threshold 15) only 8 balls are gathered, 4 land,
no TIP triggers, and residue alone pays 8 — a second mode still pays when the TIP fails, which is
exactly anchor 3's example ("residue at 2 per ball").

**Can one single failure zero the whole match? No.** The C2 text's own candidate — "a jam that stops
every cycle" — was checked: no balls launch → tips 0 *and* residue 0 → **LEAVE 3 only**, not 0 (its
notes name this path: "One real match scores most 57 and least 3 + whatever residue survives; a jam
that stops every cycle leaves LEAVE 3 only"). DQ (score-76) would zero it but is generic to every
robot (§1); fouls (score-71/72) credit the opponent, they do not zero our total. The anchor-5 "two
scoring modes that cannot fail together" clause does **not** apply: TIP and residue share one launch
chain — a total jam kills both at once.

**Band:** 11.0 is in the "**3** — …about 11-16 … no one failure zeroes the match" band; the zero veto
does not fire. **Score: 3.**

### Swing table (recorded for C3 — which parameters move the mid case most)

```
## What matters most (middle case is 19.0)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| first_tip_pollen | 21.0 | 27.0 | 8.0 | assumed |
| hit_rate | 15.0 | 22.6 | 7.6 | assumed |
| score_s | 15.0 | 19.0 | 4.0 | assumed |
| return_s | 15.0 | 19.0 | 4.0 | assumed |
| drive_s | 15.0 | 19.0 | 4.0 | assumed |
| collect_s | 15.0 | 19.0 | 4.0 | assumed |
| align_s | 15.0 | 19.0 | 4.0 | assumed |
| leave_s | 19.0 | 19.0 | 0.0 | assumed |
| later_tip_pollen | 19.0 | 19.0 | 0.0 | assumed |
```

Largest swings: `first_tip_pollen` (gaps #1) 8.0, then `hit_rate` (gaps #5/#8) 7.6; the five cycle
times each swing 4.0 through the cycle count. Free alliance points (never credited to the robot): own
GARDEN 4 POLLEN kept; CELL nectar 6 kept while no TIP happens, subtracted (−6) exactly when one does.

---

## 3. residue-park

Plan (from its `match_model_notes.md`): LEAVE in AUTO and stop; ONE visit to the launch spot fires the
4 pre-loads into the up CELL; landed balls score as residue; then PARK in the LOADING ZONE and hold.
`tips_k` = 0 in every case (max landed 4 × 0.9 = 3.6 < best first-TIP threshold 4), so the free CELL 6
are never given up. Partner does nothing; no result needs it.

### C1 — expected match points (weight 30): mid case = **14.0** → score **1.5**

Script output (mid case):

```
## mid: 14.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | fire_preloads | 23.0 | 0.0 | 0.00 |
| driver | cell_residue | 0.0 | 6.0 | - |
| driver | cell_free_given_up | 0.0 | 0.0 | - |
| driver | park_zone | 19.0 | 5.0 | 0.26 |

auto: 5.0 of 30 s used
driver: 42.0 of 120 s used
```

Counted actions all on C1's list (LEAVE 3; residue 6 = 3 landed × 2, score-53; PARK 5, score-50). High
case: `## high: 15.2 points on average` — the spread is narrow because the hive can never tip in this
plan.

**Band:** between the 0 anchor (≤ 8, the move/park floor) and the 3 anchor (~19). Linear interpolation
between (8 → 0) and (19 → 3): 3 × (14 − 8) / (19 − 8) = **1.636 raw** → nearest half point **1.5**.
**Score: 1.5.**

### C2 — bad-day points (weight 16): pessimistic case = **12.0** → score **3**

Script output (low case — the C2 setting, §1):

```
## low: 12.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | fire_preloads | 36.0 | 0.0 | 0.00 |
| driver | cell_residue | 0.0 | 4.0 | - |
| driver | cell_free_given_up | 0.0 | 0.0 | - |
| driver | park_zone | 30.0 | 5.0 | 0.17 |

auto: 8.0 of 30 s used
driver: 66.0 of 120 s used
```

**Can one single failure zero the whole match? No.** The one uncertain action is the launcher visit;
if it fails outright (gaps #8: balls neither enter nor stay), residue → 0 but LEAVE 3 + PARK 5 = **8**
remain — its notes name this fallback: "If balls neither enter nor stay, the score falls back to
LEAVE + PARK = 8, exactly the floor brief-02 rules out." That is the floor, not zero. DQ (score-76) is
generic (§1). No single failure of the plan takes the match total to 0.

**Band:** 12.0 is in the "**3** — …about 11-16 … no one failure zeroes the match" band; at hit_rate
0.5 the residue mode still pays 4, so it is "better than move/park". **Score: 3.**

**Flag for C3 (not deducted here — C2 owns this number):** every uncertain point rests on gaps #8 alone
(swing table: `hit_rate` 3.2 is the only parameter that moves the total at all), and a *total* gaps #8
failure — below the shared hit_rate low of 0.5, which no shared range bounds (gaps #8: "Don't assume a
bounce-out limit") — drops the concept to the 8-point floor brief-02 rules out. C3's anchor-0 wording
("its only scoring route rests on an untested gap with no fallback") is where that structure is judged.

### Swing table (recorded for C3)

```
## What matters most (middle case is 14.0)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| hit_rate | 12.0 | 15.2 | 3.2 | assumed |
| score_s | 14.0 | 14.0 | 0.0 | assumed |
| park_s | 14.0 | 14.0 | 0.0 | assumed |
| leave_s | 14.0 | 14.0 | 0.0 | assumed |
| later_tip_pollen | 14.0 | 14.0 | 0.0 | assumed |
| hold_s | 14.0 | 14.0 | 0.0 | assumed |
| first_tip_pollen | 14.0 | 14.0 | 0.0 | assumed |
| drive_s | 14.0 | 14.0 | 0.0 | assumed |
| align_s | 14.0 | 14.0 | 0.0 | assumed |
```

Free alliance points: own GARDEN 4 kept; CELL nectar 6 **kept** (the hive never tips in this model, so
nothing is given up — the plan's stated advantage over hive-tips).

---

## 4. flower-claim

Plan (from its `match_model_notes.md`): LEAVE in AUTO; stage beside the LOADING ZONE tile before the
chime for a human-placed NECTAR (match-90/G427 — a human action, not robot time); after the chime one
trip carrying 3 POLLEN + the NECTAR enters last, so our NECTAR is the top-most qualifying one of our
colour and we own the FLOWER (score-39); every element in an owned FLOWER scores 2 (score-55), capped
by the gaps #7 capacity. Ownership is **binary and not probabilised** (action_values decision 1).
Partner robot does nothing; the plan does need one human drive-team action (the LZ-tile NECTAR
hand-off) — legal, outside the model.

### C1 — expected match points (weight 30): mid case = **11.0** → score **1.0**

Script output (mid case):

```
## mid: 11.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | stage_at_lz | 7.0 | 0.0 | 0.00 |
| driver | claim_trip | 19.0 | 8.0 | 0.42 |

auto: 5.0 of 30 s used
driver: 26.0 of 120 s used
```

Counted actions on C1's list (LEAVE 3; owned-FLOWER elements 8 = min(max_control 4, capacity 5…9) × 2,
score-55). Low and high cases are **identical** (`## low: 11.0`, `## high: 11.0`): no uncertain
parameter reaches the points — only times vary, and time is not scored.

**Band:** between the 0 anchor (≤ 8) and the 3 anchor (~19): 3 × (11 − 8) / (19 − 8) = **0.818 raw** →
nearest half point **1.0**. **Score: 1.0.** Caveat carried from §C2: the flat 11 books the ownership
contest as certain; the script cannot price a lost contest, so 11.0 is the model's book value, not a
probabilised expectation.

### C2 — bad-day points (weight 16): pessimistic case = **11.0** → score **3** (flagged — bottom of band)

Script output (low case — the C2 setting, §1):

```
## low: 11.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | stage_at_lz | 10.0 | 0.0 | 0.00 |
| driver | claim_trip | 30.0 | 8.0 | 0.27 |

auto: 8.0 of 30 s used
driver: 40.0 of 120 s used
```

**Can one single failure zero the whole match? Not the total — but one failure zeroes ALL of its field
points at once.** No single failure takes the match *total* to 0: the worst structural case is LEAVE 3
(its notes: "One real match scores most 11 and least 3 (leave succeeds, claim trip fails or ownership
is contested); DQ zeroes it (score-76)" — DQ generic, §1). But the whole 8-point claim rests on one
binary condition — keeping our NECTAR the top-most qualifying one of our colour (score-39) — which is
contestable because nothing protects a FLOWER (gaps #4) and an opponent may place higher in the same
last-60 s window; or the LZ-tile NECTAR scoop into the nest fails outright. Either failure drops all 8
points together, leaving 3. **The model cannot express that outcome** — ownership is booked as certain
with no parameter (action_values decision 1: "Ownership stays binary… The contest is flagged as the top
unmodelled risk") — so it is reported **missing**, not estimated here.

**Band and score:** under the strict reading of anchor 0's veto ("one single failure takes the *whole
match* to 0"), the veto does not fire, and 11.0 sits in the "**3** — …about 11-16" band → **score 3**,
at the very bottom of it. Under a loose reading ("all meaningful points rest on one do-or-die
condition"), this concept would drop to anchor 0. Both readings are recorded so the main session can
see exactly where the judgement sits; C3's anchors ("one gap decides its main points" vs "its only
scoring route rests on an untested gap with no fallback") are the right home for the fragility, and
the concept's real bad day (ownership lost → 3) is outside the script's reach. Note also that anchor 3's
"second mode still pays" language fits hive-tips/residue-park (residue pays when TIPs fail);
flower-claim has one uncertain mode plus deterministic LEAVE only.

### Swing table (recorded for C3)

```
## What matters most (middle case is 11.0)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| place_s | 11.0 | 11.0 | 0.0 | assumed |
| leave_s | 11.0 | 11.0 | 0.0 | assumed |
| flower_capacity | 11.0 | 11.0 | 0.0 | assumed |
| drive_s | 11.0 | 11.0 | 0.0 | assumed |
```

**Every swing is 0.0** — the swing table is blind to this concept's real risk (the ownership contest),
which no parameter carries. C3 must read the concept's notes alongside the table. Free alliance
points: own GARDEN 4 kept; CELL nectar 6 kept (no launches at any CELL, hive never moves).

### Labelled alternative present — NOT scored

`match_model_alt_bottom_bonus.json` adds the Bottom NECTAR Bonus (5, score-54): script totals
**16.0 / 16.0 / 16.0** (low/mid/high; `claim_trip` points 13.0 = 8 + 5). Not scored: bottom status is
contested like ownership (gaps #4) and gaps #3 says assume a bottom NECTAR blocks the POLLEN above it —
the analysis folder itself labels it "a labelled alternative, not the main case", and scorecard rule 1
bars designer claims from the main numbers.

---

## 5. garden-herd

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

## 6. Missing — reported, not estimated

1. **flower-claim: the ownership-contest outcome is unmodelled.** No parameter carries it (action_values
   decision 1: gaps #4 silent, no shared range exists). The script cannot answer "what if we lose the
   contest or the NECTAR scoop fails" — the documented worst case (3 points) comes from the model's own
   notes, not from a script run. C2 above is scored from the script's 11.0 with that gap flagged.
2. **garden-herd: the GARDEN free-point give-up is unpriced.** Herding near own strip can dislodge its
   staged 4 POLLEN (score-45), costing the alliance 4 free points — plan-dependent, no gaps range
   (action_values decision 2). Booked as narrative risk in the model, not a number; neither C1 nor C2
   above adjusts for it.
3. **hive-tips / residue-park: a *total* gaps #8 failure is outside every shared range.** hit_rate's low
   (0.5) is the scorecard-pinned pessimistic setting; gaps #8 gives no bounce-out/retention range
   ("Don't assume a bounce-out limit"), so no shared number exists to price balls never landing or never
   staying. residue-park's documented fallback (LEAVE + PARK = 8) and hive-tips' jam path (LEAVE 3) are
   from the models' notes, used in §3/§2 only as zero-path answers, never as scored totals. C3 owns this.
4. **All concepts: no real-field testing is possible** (coach_notes via scorecard §8 item 6), so every
   time and rate is an assumed shared value by design (scorecard rule 1). This is not a modelling error;
   it is the season's condition.

## 7. What this file does not do

- **No totals.** `scripts/score.py` with `weights.json` is the main session's step; C3 (with the
  mechanism reviews as K4 evidence), C4 (drive-coach), C5 and C6 (main session) are not scored here.
- **No winner picked**, no ranking between concepts. The swing tables in §2–§5 are recorded as C3's
  input, exactly as the script printed them.
- The baseline floor for reference only: `match_model_simple.json` runs **8.0 / 8.0 / 8.0** (quoted
  from its run above), matching scorecard §6; every concept total here is an average over many matches,
  and the floor's "most 8 / least 0" characterisation stays the card's.
