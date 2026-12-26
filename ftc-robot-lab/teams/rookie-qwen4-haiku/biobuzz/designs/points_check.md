# points_check.md — model check (concepts mode) and C1–C3 score check

Team rookie, game biobuzz. Read: `games/biobuzz/facts/scoring.jsonl`, `games/biobuzz/gaps.md`, `action_values.json`,
`designs/points.md`, `scorecard.md`, `designs/scores_model.md`, and for each concept `analysis/match_model.json` and
`concept.md`. Not read: `notes.md`, reviews other than `reviews/mechanism.md` (so flower-claim's R105 gate is **not**
checked here), other teams' or games' folders, git history, `memory.md`. garden-herd is left out, as instructed.
Scratch files (variant models, binomial check): `/tmp/claude-0/s/510045132956/scratchpad/qh/check/`.
Nothing in the models or the scores was changed.

Main runs (`scripts/match_model.py`, exit 0 on all three): hive-tips 7.6 / 17.3 / 61.0; residue-park 10.6 / 13.4 / 15.9;
flower-claim 4.6 / 4.6 / 4.6. These match `points.md`.

---

## 1. Scoring facts and what each plan counts

| Fact | Worth | hive-tips | residue-park | flower-claim |
|---|---|---|---|---|
| score-48 LEAVE (AUTO) | 3 | counted | counted | counted |
| score-49 PARK (AUTO) | 5 | not in plan; concept says "timed straight, no PARK" (no reason) | not in plan; concept: "deliberately not attempted", because 38 s > 30 s at low times | not in plan; concept: "no PARK in AUTO" (cites a list not read here) |
| score-50 PARK (TELEOP) | 5 | not in plan; no reason given | counted | not in plan; no reason given |
| score-51/52 HIVE TIP | 20 | counted (mid 1 TIP, high 3) | in plan, 0 TIPs in every case in the model (see P2) | n/a |
| score-53/34 CELL POLLEN/NECTAR | 2 each | counted (residue) | counted (residue) | n/a, no CELL |
| score-16 × 53 CELL NECTAR (free) | 6 | given up when a TIP happens | kept, not credited | kept, not credited |
| score-54 Bottom NECTAR Bonus | 5 | n/a | n/a | **not counted** (lone NECTAR is both TOP and BOTTOM, score-41; see P3) |
| score-55 FLOWER element | 2 each | not placed (FLOWER POLLEN is supply only) | not placed | counted: 1 element × 0.82 |
| score-56 GARDEN element | 1 each | none pushed; own 4 staged POLLEN kept, not credited | same | same |

## 2. Piece counts per case (from the script runs)

| Concept | Case | POLLEN used (held + staged) | Landed (expected) | TIPs | Driver time used |
|---|---|---|---|---|---|
| hive-tips | low | 8 (4 pre-loads + 4) | 2.32 | 0 | 102 s |
| hive-tips | mid | 12 (4 + 8) | 8.16 | 1 | 115 s |
| hive-tips | high | 20 (4 + 16) | 20.0 | 3 | 119 s |
| residue-park | low / mid / high | 4 (pre-loads) | 1.28 / 2.72 / 3.96 | 0 / 0 / 0 | 66 / 42 / 24 s |
| flower-claim | low / mid / high | 0 POLLEN; 1 NECTAR from LZ (assumed) | 0.82 seat, 1 element | 0 | 46 / 29 / 17 s |

Supply is tagged correctly: the 16 FLOWER POLLEN and the LZ NECTAR are `assumed`; the 4 pre-loads (score-10) and the
3 CELL NECTAR (field-79) are `sourced`. No place is counted twice. The flower-claim POLLEN line is wrong (P4).

## 3. Problems, biggest first

**P1. hive-tips: re-park charged once, but the CELL swaps sides after every TIP. Rules and time. Size: high 61.0 → 47.0 (−14.0).**
Fact ids: gaps #2; concept.md step 9 ("After every TIP the robot re-parks"). The plan books one `repark_after_tip`
after all cycles. Variant V1 (one re-park per TIP that is followed by a launch) puts the high case at 124 s of driver
time, which is over by 4 s, so the script exits 1. In high the first TIP can come from the pre-load shot, so the first
re-park is needed before trip 1, not after the cycles. Variant V2 (3 trips, which is the most high can fit): high 47.0,
about 99 s with both re-parks counted (the script shows 94 because it charges one). Mid and low do not change: mid has
its one TIP on the last launch, so no re-park is needed after it.

**P2. residue-park: the expected-count threshold misses a TIP that happens 96% of the time at high. Size: high 15.9 → 21.7 (+5.8).**
At high, the four pre-loads land at 0.99 each. Expected landed is 3.96, below the 4 the first TIP needs at high (gaps #1),
so the model books no TIP. The probability that all four land is 0.99^4 = 0.96. Under the shared 0.9 rate, the chance is
0.66, which moves residue's shared high (15.2) to about 19. Low and mid are not affected (no TIP is possible).
`points.md` says "no TIP occurs in any case the shared or flight.py rates allow". That is false for high.
High is not a scored case (C1 is mid, C2 is low), so this is a model-accuracy item.

**P3. flower-claim: Bottom NECTAR Bonus omitted. Size: +4.1 in every case (4.6 → 8.7; variant V6).**
Fact ids: score-54, score-38, score-41. The one NECTAR is both TOP and BOTTOM, so it is the bottom-most NECTAR of its
colour if it scores (hit 0.82 × 5). Two caveats: ownership is unpriced (as elsewhere), and gaps.md (Minor) says the
bottom-NECTAR wording "can read as one winner per colour". C1 stays at 0 either way: 8.7 is still in the 0 band.

**P4. flower-claim: control count and pieces line. Rules (G407, match-51). Size: 0 points; a legality issue.**
The pieces line says the robot holds 4 pre-loads at the start and places none, and the claim trip controls 1 NECTAR. That
is 5 controlled at once, against a limit of 4. The concept avoids this by dropping the lane pre-load in staging
(concept.md line 8 and line 53: 3 held plus the lane ball on the tiles). The model has no such step. Fix the pieces line:
3 held at the start, and 1 sent in the staging drop, so the POLLEN `used` count is 4, not 0.

**P5. flower-claim: TELEOP PARK omitted. Size: +5 at mid and high (9.6 in variant V7).**
Fact ids: score-50, score-47, score-36 (the claim must start in the last 60 s). By hand: claim plus park is 29 + 19 = 48 s
at mid and 17 + 10 = 27 s at high, both inside 60 s. At low it is 46 + 30 = 76 s, which does not fit. The script does not
check the 60 s window, so the window check above is by hand.

**P6. flower-claim: AUTO PARK omitted. Size: +5 at mid and high, by hand (not run).**
Fact id: score-49. Leave 5 + park 19 = 24 s at mid and 3 + 10 = 13 s at high, inside 30 s. At low, 8 + 30 = 38 s, which does not fit.
It would also put the robot in the LZ at the start of TELEOP, where the claim begins, so it may cost little.

**P7. hive-tips: both PARK options omitted with no comparison in the files. Size: +5 (AUTO, V3 mid 22.3); TELEOP trade-off +1.6 at mid.**
AUTO PARK: 24 s at mid, 13 s at high, 38 s at low (over). The TELEOP start from the zone adds a leg to the launch spot,
which is not priced (about return_s, 5 s at mid; mid would still fit at 120 s).
TELEOP PARK: two trips plus park is over time at every case (V4: 134 s at mid). One trip plus park (V4b) scores 18.9 at
mid, against 17.3 for two trips without park, so the no-PARK choice is not obviously the better one at mid. At low, one
trip plus park is over by 12 s. The concept says "no PARK" with no reason. The files should show this comparison.

**P8. residue-park: AUTO PARK omitted. Size: +5 at mid (18.4 in variant V5); not at low.**
The concept's reason is that the combined leave and park needs 38 s at low, which is right for low. At mid it is 24 s and
at high 13 s, both inside 30 s. The reason given does not apply to C1, which is scored at mid. V5 includes the leg back
from the zone to the launch spot (5 s at mid).

**P9. hive-tips: at mid, the TIP is worth less than leaving the same balls in the CELL. Finding, not an error. Size: −2.**
At mid, the first TIP takes 8 landed balls. Those would otherwise score 2 each as residue (−16), and the 3 CELL NECTAR are
given up (−6). Against leaving the same balls in the CELL, the TIP nets 20 − 16 − 6 = −2. The model gets this right
(`remaining = landed − consumed`, and the −6 step), so 17.3 stands. The mid points come from the second trip's residue
more than from the TIP.

**P10. hive-tips: expected-count shortcut at mid. Size: +0.7 (not a change in band).**
Binomial check (12 gathered, p 0.68, threshold 8): P(TIP) = 0.67, mean 17.98 against the model's 17.32. C1 stays at 2.5.

**Checked and correct:**
- Unknown ranges match gaps.md exactly: first TIP 15 / 8 / 4, later TIP 21 / 12 / 7, GARDEN share 0.4 / 0.7 / 0.9 (not used
  in these three). flower_capacity 5 and 9 come from gaps #7; its mid of 7 is the modeler's midpoint, not in gaps.md.
- Worst value of the biggest unknown, set by hand at mid: hive hit rate 0.29 gives 10.0 (no TIP, 3 + 2 × 3.48), which
  makes sense: the TIP is what is lost and LEAVE stays. Residue hit 0.32 gives 10.6 (the low case). Flower seat 0.08
  (mechanism review, no chamfer, 1.0 in aim error) gives 3.2. Flower ownership at 0 gives 3.0.
- Each action is in the period it is planned for. The TIP ordering problem is P1.

**Corrections to `points.md`:**
- "The plan fits in 120 s in every case" (hive-tips): not once re-park is counted per TIP (P1).
- "no TIP occurs in any case the shared or flight.py rates allow" (residue-park): false at high (P2).
- hive-tips "no PARK" is listed without the comparison in P7.

---

## 4. C1, C2 and C3 in `scores_model.md` against the `scorecard.md` anchors

Anchors (scorecard §3): C1 0 at ≤ 8, 3 at about 19, 5 at ≥ 40, linear between, nearest half. C2 pessimistic run as
§3 defines it (largest seconds, low ends, `hit_rate` 0.5), 0 at ≤ 8 or a single failure to 0, 3 at about 11–16,
5 at ≥ 20. C3 0 / 3 / 5 as worded in §3.

### C1 (weight 30)

| Concept | Score given | Value (mid) | What the anchor words give | Agree? |
|---|---|---|---|---|
| hive-tips | 2.5 | 17.3 | 3 × (17.3 − 8) / 11 = 2.54 → 2.5 | Yes. The card's "about 19" equals the shared-hit mid (19.0, which gives 3.0). The card does not say which hit rate C1 uses, so the choice moves this between 2.5 and 3.0. |
| residue-park | 1.5 | 13.4 | 3 × 5.4 / 11 = 1.47 → 1.5 | Yes. With the AUTO PARK in P8, 18.4 gives 2.8 → 3.0. |
| flower-claim | 0 | 4.6 | ≤ 8 → 0 | Yes. With P3 (8.7) it is still 0; with P5 (9.6) it would be 0.5. |

### C2 (weight 16)

| Concept | Score given | Value | What the anchor words give | Agree? |
|---|---|---|---|---|
| hive-tips | 0 | 7.6 (flight.py low, 0.29) | The card's setting is `hit_rate` 0.5: low 11.0, which is the start of "about 11–16", so **3**. The zero path does not apply: a jam that stops every cycle leaves LEAVE (3). | **No.** The scores_model uses the match-modeler's flight.py rate for C2, but the card defines C2 at 0.5. The card's own spread "11 / 19 / 57" is the shared-hit result, so the card was written with 0.5. |
| residue-park | 2.5 | 10.6 (flight.py low) | Arithmetic on 10.6 is right: 3 × (10.6 − 8) / 3 = 2.6 → 2.5. At the card's 0.5, low is 12.0, which gives **3**. | Arithmetic yes; setting no (3 on the card's setting). |
| flower-claim | 0 | 4.6 (4.0 at 0.5) | ≤ 8 → 0 | Yes |

The zero path needs a note. §3 names "a foul (score-71/72) or a DQ (score-76)" as the zero path. Read literally, a DQ zeroes
every concept, so no concept can be told apart. The scores_model treats DQ as common to all three and does not use it,
which applies one reading to all three. That reading should be written into the card.

### C3 (weight 10)

| Concept | Score given | What the anchor words give | Agree? |
|---|---|---|---|
| hive-tips | 0 | 0: "its only scoring route rests on an untested gap with no fallback". The only field route is the TIP (gaps #1, #6, #5/#8). LEAVE is not a field mode, which is the scores_model's own reason here. | **Yes.** This is the reason to apply to the others. |
| residue-park | 3 | 3 needs "a second mode still pays". The second mode is LEAVE 3 plus PARK 5. The card calls that move and park: C1's 0 anchor says LEAVE + PARK = 8 "which brief-02 rules out", and C2's 3 anchor says "better than move/park". By hive's reason, residue has no second field mode, so **0**. | **No.** Also, the 5 clause names "filmed launch trials into a real or mock CELL" as a cheap test. Residue names a 20-shot mock-CELL test, which is the card's own example. The scores_model does not say why that does not give 5, and it is not clear the test settles gap #8. |
| flower-claim | 1.5 | Not an anchor value, and no rule gives 1.5. By hive's reason (LEAVE is not a field mode), its only field route rests on the seat and ownership with no fallback, so **0**. Read literally, the 5 clause says "its main points do not rest on gaps #1/#5/#6/#8". Flower's points rest on #4 and #7, which the clause does not list, so the words give **5**. | **No.** The 1.5 rests on "a weak fallback" (LEAVE) and on the seat and ownership, which are not in the anchor words. |

**What this means for C3.** Read strictly (LEAVE and PARK are not field modes): hive 0, residue 0, flower 0 (residue
could reach 5 if its mock-CELL test counts). Read leniently (LEAVE and PARK count as a second mode): hive 3 (it names a
mock-FLOWER test), residue 3, flower 3 (if the seat test counts). The current 0 / 3 / 1.5 mixes the two readings. The
coach has to pick one. The anchor's gap list also needs #4 and #7, because flower's exposure is invisible to the swing
table (flat at 0 in the script output).

**Not decided here.** Scores and models are unchanged. Open for the coach: the C2 hit rate (0.5 per the card, flight.py
per the instructions), the C3 reading, and whether the omitted PARK and bottom-bonus steps (P3, P5 to P8) belong in the
plans before scoring.
