# Match model check — team rookie, game biobuzz

Stage 1, step B2 audit of `match_model.json`, `match_model_simple.json` and `match_model.md` against
`games/biobuzz/facts/` (scoring.jsonl, match.jsonl), `gaps.md`, `field.md` and the coach notes.
Both models re-run through `scripts/match_model.py`: **exit 0**, outputs identical to the md embeds.
Independent piece-level trace: `scratch/pieces.py`. Distance/citation re-check: `scratch/citations.py`.

**Verdict: PASS — 0 remaining problems.** The first audit found one problem (a documentation error in
`match_model.md`, worth 0 points in every case; history kept in §3). It was fixed by the match-modeler
(prose-only edit) and re-verified below.
The two model JSONs are arithmetically correct and were not touched by the fix: every total reproduces exactly
(full plan 11 / 19 / 57, simple plan 8 / 8 / 8), piece tracking is legal and complete, nothing is
double-counted, every action is legal in its planned period, and the unknown ranges match `gaps.md` verbatim.

## 1. Scoring facts — every way to score

| Fact(s) | Points | In the plan? | Check result |
|---|---|---|---|
| score-48 LEAVE (AUTO) | 3 | both models ✓, counted once in AUTO | ✓ conditions met: no wall contact at end of AUTO (score-46, score-27); leave_wall step legal in AUTO |
| score-51/52 HIVE TIP | 20 each | full plan ✓ (TELEOP), tips_k × 20 | ✓ only by launching into the up CELL (score-32, match-67/G417); repeatable; cumulative thresholds per gaps #1. The AUTO-TIP alternative (score-23) is documented as no-gain/only-risk — arithmetic checked: at high thresholds an auto tip still leaves 22 landed → 3 tips either way |
| score-53 CELL residue (+ score-34 up-facing only, score-24 after rest) | 2 per element | full plan ✓, every case | ✓ paid even when the big payout never comes (low: 4 landed balls, no TIP → 8). consumed + residue = landed exactly in all cases |
| score-50 PARK (TELEOP) | 5 | simple ✓; full ✗ | exclusion reason was misstated for high (§3, problem 1); **fixed and re-verified** — md now states slack 0 / 6 / 5 s, every value below the optimistic park_s of 8 s. The exclusion itself is correct |
| score-49 PARK (AUTO) | 5 | both ✗ | ✓ reason holds in all three cases: drive-only rookie auto has no tested path to enter and hold the LOADING ZONE (11 in deep, score-46/47); compatibility and slack noted in md. Not the disallowed "don't know what happens next" kind — nothing staged is forfeited |
| score-55 FLOWER element (+ score-39/35/37, match-70) | 2 each | ✗ | ✓ reason holds in all cases: needs an owner (top-most qualifying NECTAR), top-only entry, scoring only with 1:00 left. One rookie robot cannot run this and hive tipping. The early-POLLEN alternative gaps.md requires **is** shown (md "Left out" section) |
| score-54 Bottom NECTAR Bonus (+ score-38) | 5 | ✗ | ✓ reason holds: same NECTAR chain (match-57 last-60-s entry; gaps #3 low-NECTAR lock risk) |
| score-56 GARDEN element (+ score-43/44, score-26) | 1 each | ✗ as an action | ✓ reason holds: herding unpredictable and would destroy the own GARDEN's free 4. The gaps share range 0.4/0.7/0.9 is correctly **unused** with that reason stated; the 4 staged free points are kept and listed, never credited to the robot |
| score-57…61 RP values; score-62…67 thresholds | 1–3 RP | ✗ | ✓ coach: match points only. Citations verified against scoring.jsonl: score-58/59 = POLLINATOR 1/2 values, score-63–67 = ≥4 / ≥7 TIPS. md's one-robot RP ceilings check out (LEAVE+PARK ≤ 8 < 16 SWARM; ≤ 3 TIPs < 4) |
| score-71/72 fouls, score-78, score-76 DQ | −5 / −20, 0 | avoided, not planned | ✓ nearby traps documented and respected: no catching spilled balls (match-55/G409), no early NECTAR (match-57/58), hive moved only by up-CELL launch (match-67), carry ≤ 4 (match-51/G407) |
| score-89…102 advancement points | 2–60 | not mentioned in md | out of scope, not a problem: tournament placement/award points, not earned by any in-match action — same category as the RPs the coach excluded. Noted here only so the inventory is complete |
| supply facts score-05/06/07/08/10/16 | — | parameters | ✓ 40 POLLEN = 16 pre-loads + 16 flowers + 8 gardens (score-05); reachable supply 20 = 4 + 16; NECTAR 8 = 5 + 3 (score-15) — recomputed by script |

## 2. Piece counts per case (scratch/pieces.py, independent of the model JSONs)

| | low | mid | high |
|---|---|---|---|
| held at start (pre-loads; match-39, score-10) | 4 | 4 | 4 |
| trips (cycle = collect→drive→align→shoot→return) | 2 × 60 s | 3 × 38 s | 5 × 23 s (max_trips and supply both cap at 5) |
| collected / launched | 8 / 8 | 12 / 12 | 20 / 20 |
| landed (hit_rate 0.5 / 0.75 / 0.9) | 4 | 9 | 18 |
| consumed by TIPs | 0 — no TIP (4 < 15) | 8 — one TIP at threshold 8 | 18 — three TIPs at cumulative 4 / 11 / 18 |
| residue balls → points | 4 → 8 | 1 → 2 | 0 → 0 |
| left over at MATCH end | hive as staged; 4 balls in up CELL | tipped once; 1 ball in new up CELL | tipped 3×; nothing left in CELL |
| alliance free CELL nectar (6) | kept | given up, −6 once | given up, −6 once |
| robot total (LEAVE + TIPs + residue − given up) | **11** | **19** | **57** |

Checks: never holds more than 4 at once (match-51/G407; cycle 1 shoots the pre-loads before collecting) ✓;
never uses balls that don't exist — supply capped at the 20 real ones, GARDEN and post-TIP spills untouched ✓;
every arrival is paid what the facts say even when no TIP ever happens (low: 4 × 2 = 8, score-53/34/24) ✓.

Unknowns: ranges match gaps.md exactly (first TIP 15/8/4, later 21/12/7; garden share 0.4/0.7/0.9 unused
with reason). Biggest unknown = `first_tip_pollen` (swing 8.0). Set to its worst value (15) on the mid plan:
landed 9, no TIP, residue 18 + LEAVE 3 = **21** — recomputed independently; the counter-intuitive direction
(a higher threshold can *raise* the average because it avoids the −6 giveaway) is explained in the md and
the formula checks out (single-TIP net = 14 − 2×first; at L=9: one-TIP 16 vs residue-only 18, −2).
Ceiling (all 20 land, thresholds 4/7/7): 61 ✓. Swing table reproduces exactly (8.0 / 7.6 / 4.0×5 / 0.0×2).

## 3. Problems found and their resolution (history kept)

### Problem 1 — md line 165 misstates the high case's time slack (documentation error; **0 points** in all three cases)

- **Where:** `match_model.md`, scoring-inventory table, PARK (TELEOP) row: *"full plan ✗ (no slack: cycles use
  all 120 s in low/high, 6 s in mid < optimistic park_s 8)"*.
- **What's wrong:** the high case does **not** use all 120 s. The plan's own embedded output (md line 52, and a
  fresh run) shows `driver: 115.0 of 120 s used` — 5 cycles × 23 s, leaving **5 s of slack**. Only low uses all
  120 s (2 × 60). Real slack per case: **0 / 6 / 5 s**. The sentence contradicts the document's own evidence.
- **Fact ids:** score-50 (the excluded 5 pts); the contradiction is with the model's own `cycles` step
  (`match_model.json`: n_cycles × cycle_s = 115 in high).
- **Size: 0 points low / 0 mid / 0 high.** Correcting the number changes no total: every slack value
  (0/6/5 s) is below the only park-time estimate that exists in this folder (the simple model's optimistic
  `park_s` = 8 s), so PARK TELEOP stays correctly excluded from the full plan. Demonstrated with a changed copy,
  `scratch/match_model_slackpark.json`, which gives every leftover driver second to a park attempt and pays
  score-50 at most once, only if the slack reaches 8 s: the step consumes 0/6/5 s but scores **0.0 in all three
  cases**; totals stay 11 / 19 / 57; script exit 0.
- **Fix:** reword to "slack 0 / 6 / 5 s, all < optimistic park_s 8".
- **Resolution — FIXED and re-verified (pass 2).** The match-modeler edited `match_model.md` only; both JSONs
  are unchanged (their mtimes predate the edit). Line 165 now reads: *"full plan ✗ (slack is 0 / 6 / 5 s in
  low / mid / high — only low uses all 120 s; every slack value is below the optimistic park_s of 8 s, and the
  checker's scratch model that hands each case's leftover seconds to a park attempt scores 0.0 in all three,
  totals unchanged)"* — every clause matches a fresh run. A second parenthetical was added to the PARK (AUTO)
  row (line 237): *"(its 0 / 6 / 5 s of leftover slack is too short for any park attempt anyway)"* — also
  accurate (0/6/5 < 8, the optimistic `park_s`, the only park-time estimate in the folder). Re-verification:
  re-ran both models plus `scratch/match_model_slackpark.json`, all exit 0 — full plan 11 / 19 / 57 with driver
  usage 120.0 / 114.0 / 115.0, identical to the md embeds; the demo's park step still consumes 0 / 6 / 5 s and
  scores 0.0 in all three cases, totals unchanged. Grepped the whole md for any other zero-slack claim ("no
  slack", "all 120", "uses all", "no room", "zero slack"): none remains; the only other slack mentions (line
  140 "T+1:54–2:00 (6 s slack)", line 191 "the mid case's 6 s of slack") correctly describe the mid case.
  Housekeeping note, not a problem: the fixed line cross-references the checker's scratch model in
  `scratch/match_model_slackpark.json` — accurate as of this re-verification; if `scratch/` is cleaned up in a
  later stage, that pointer goes stale.

Remaining problems: **none**. Nothing in the models' arithmetic, piece tracking, rule compliance or unknown
handling is wrong, and the md no longer contradicts its own script output anywhere.

## 4. Verified correct (checked, no issue)

- **Rules and time:** periods right (AUTO 30 s score-02; TELEOP 120 s score-04/match-05); the 8 s transition is
  excluded with verified citations (match-04; match-45/G403 bans powered movement in it). Order is feasible
  (leave in AUTO, cycles in TELEOP, pollen pulled from FLOWER bottoms only per match-71/G418). Low uses exactly
  120.0 s — no overrun — and the md stops launching early enough that everything is at rest before 0:00
  (score-22/24/29). AUTO actions stay on the robot's own side, so match-44/G402 (disruption) is not implicated.
- **Counted twice:** nothing. consumed + residue partition `landed` exactly; the −6 nectar giveaway is applied
  at most once even with 3 TIPs (`min(tips_k, 1)`); the GARDEN's free 4 are in no total; LEAVE is counted once
  per model; the two models are alternatives for comparison, never stacked.
- **Points lost:** the alliance's free 10 points (GARDEN 4 + CELL nectar 6) are fully accounted — kept when no
  TIP happens, subtracted exactly once when one does. Removing staged FLOWER pollen destroys nothing (no FLOWER
  has an owner without NECTAR; staged pollen sits below the scoring volume). Nothing else is given up.
- **Simple plan:** legal in all cases, 8 points everywhere; the full plan beats it in every case (11/19/57).

## 5. Observations — not problems

- The mid case's residue +2 assumes the 9th ball stays in the **new** up-facing CELL after the TIP (gaps #8 has
  no retention data). The md flags this threshold boundary as the top risk and proposes the cheap filmed test;
  if the ball instead ends in the down CELL or spills, mid would be 17. A documented assumption, not an error.
- The fixed plan structure leaves strictly better lines unexplored: low with 1 cycle + TELEOP PARK = 12 > 11,
  and mid with 2 cycles + park = 20 > 19 (both feasible even at pessimistic park/hold times: 60+20 and 76+20
  fit in 120 s). The model evaluates a committed plan and claims no optimality, and the md already lists
  unmodelled slack uses — a note for the designer, not a flaw. (high is unaffected: 4 cycles + park ≈ 48.8 < 57.)
- Partner-section wording: *"4+ TIPs need the partner's pre-loads or more balls than one robot can reach"* —
  the partner's 4 pre-loads alone bring the alliance to 24 landed, still short of the 25 needed for a 4th TIP at
  high thresholds (4/11/18/25); the partner would have to collect and launch as well. The second disjunct is
  necessarily true, so the sentence holds as written; noted only because the first disjunct alone would not
  suffice. RP context only — 0 points.