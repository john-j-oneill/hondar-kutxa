# Scorecard — team rookie, game biobuzz

Stage 1, step B3. Written 2026-12-25 from `teams/rookie-qwen4-haiku/brief.md`, `brief.jsonl`, `coach_notes.md`,
`games/biobuzz/gaps.md`, `limits.json`, `facts/`, and this team's `match_model.md` / `inventory_check.md`.
The coach approves it; after approval it is frozen (stage3.md: don't adjust it to fit a result).
Totals are added with `scripts/score.py teams/rookie-qwen4-haiku/biobuzz/weights.json` — total = Σ weight × score / 5.

## How the weights follow the brief's goal

The brief's one `goal` is **brief-02**: "score in one meaningful way (not just move or park)".
The coach loosens "meaningful" to *any* field scoring and rules out ranking points (coach_notes.md),
so the goal is measured in match points from `facts/scoring.jsonl` only.

That sets the shape of the card: **56 of 100 points sit on criteria that measure match points**
(C1 expected, C2 bad day, C3 what happens when the biggest unknown goes wrong). The other 44 are
team-capacity criteria that decide whether those points can actually be delivered by these kids in
this season's budget: build and print (C5, 16 — brief-03/07/08), cost (C6, 14 — brief-04/09/10/11)
and running the job in rookie hands (C4, 14 — coach_notes "assume rookie drivers"). No criterion
names a mechanism, so no kind of robot is favoured.

## 1. Gates — pass/fail, checked before any score

A concept that fails a gate is **out**, not low-scoring. `scripts/check_concept.py` decides the
counts and sizes; `rules-inspector` (stage 3 K1) decides legality against the manual. No agent can
overrule a failed script check.

| # | Gate | Rule / brief id | Decided by |
|---|---|---|---|
| G1 | **≤ 4 motors** | brief-05 (`must`, max). Game limit is 8 (robot-93, R503 p. 131); the brief is stricter | `check_concept.py` counts `motors` in `concept.json` against `limits.json` and every brief `must` with `op: max` |
| G2 | **≤ 4 servos** | brief-06 (`must`, max). Game limit is 8 (robot-94, R503 p. 131) | same script, `servos` |
| G3 | **Size** | start: self-contained in an 18 × 18 × 18 in cube (robot-13/14/15, R102 p. 119); after start: 18 × 24 in horizontal, 29 in vertical (robot-20/21/22, R105/G416 p. 120); anything that must pass under the HIVE kept ≤ 28 in (gaps.md #10) | `check_concept.py` on `start_in` / `max_in`; from stage 4, `scripts/cad.py` and `scripts/robot.py` measure the real CAD |
| G4 | **Bought parts are legal** | motors only from Table 12-1 (robot-70…82, R501 p. 129); servos ≤ 8 W output and ≤ 4 A stall at 6 V, rotary, or ≤ 1 A linear (robot-86/87/88, R502 p. 130) — a datasheet is required, no part may be filled in from memory (inventory_check.md unknown 1); exactly 1 battery from Table 12-4 (robot-105…114, R601 p. 132); exactly 1 main switch from Table 12-5 (robot-119…125, R603 pp. 132-133); exactly 1 controller, +0-1 Expansion Hub (robot-150/151, R701 p. 136); no relays, electromagnets or solenoids (robot-104, R506 p. 131); no pneumatics, vacuum or airflow devices (robot-165…167, R801 p. 141); no scoring elements or replicas as construction material (robot-52, R305 p. 125); wire gauges per R609 (robot-137…141, p. 135) | `rules-inspector` checks each named part against the manual; `check_concept.py` fails any `bought` entry with no `source`. A servo or bearing whose datasheet or legality cannot be verified is **reported missing**, not failed (stage3.md), and the total is shown with the range it could move |
| G5 | **The play is legal** | every action its points depend on must be allowed: control ≤ 4 elements at once (match-51/G407, meaning of control match-98); POLLEN only, from the bottom of a FLOWER (match-71/G418); no catching or deflecting spilled balls before they touch something else (match-55/G409); the hive moves only by launching into an upward-facing CELL (match-67/G417); no NECTAR into a FLOWER before the last 60 s (match-57/G410); no catching of elements released by a tipped hive | `rules-inspector`, cited to fact ids. A concept whose points rest on an action the manual bans is out — its model would be wrong. Where the manual is *silent or unclear* (gaps.md #4), that is not a gate: it is scored under C3 |
| G6 | **Parts we can get** | the team owns nothing (`parts.csv` is header-only; coach_notes "we own no parts"), so every rule-required item must be bought or printed: 1 legal battery + fuse, 1 switch, 1 controller, legal motors/servos, R609/R610 wiring, and 2 robot signs ≥ 6.5 × 2.5 in (inventory_check.md §2) | `check_concept.py` fails a bought part with no source; `parts-researcher` in price mode must return a price for every line in stage 3 K1, and a missing price is reported as missing |

brief-05 and brief-06 are the only two `must` lines in the brief. `check_concept.py` reads every
`must` with `op: max` whose `unit` matches a counted key, so a `must` added to the brief later is
picked up by the same gate without editing this card.

## 2. Criteria and weights

| id | Criterion | Weight | What it measures | Why this weight |
|---|---|---|---|---|
| C1 | Expected match points | **30** | The average points one robot scores over many matches, mid case, from `scripts/match_model.py` | It is the goal (brief-02) and the coach's "any field scoring" reading. Nothing else on the card makes up for not scoring |
| C2 | Bad-day points | **16** | The pessimistic case from the same run, plus whether one failure can zero the match | The model's own spread (11 / 19 / 57) shows the plan only pays when things go well; rookie matches are lost on bad days |
| C3 | Exposure to the biggest unknown | **10** | How much of the expected points rest on gaps no file can settle, and whether it still scores when they break | The coach cannot test on a real field (coach_notes), so exposure is real — but it is a discount on C1/C2, not a score of its own, so it stays the smallest weight |
| C4 | Runs in rookie hands | **14** | Repeatability of the scoring action and the driver workload its cycles demand | coach_notes "assume rookie drivers"; the model's five time parameters each swing 4.0 points, and that is rookie-execution risk |
| C5 | Build and print plan | **16** | Whether kids can build it in ~4-5 two-hour practices, printing everything not bought on the Bambu P2S without supports | brief-03 is the team's second stated want; brief-07/08 set how parts get made. A robot they cannot build scores 0 whatever C1 says |
| C6 | Budget fit | **14** | The bought-parts plan against the brief's cost bands | brief-04/09/11 are wishes, not gates; brief-12 says doing the job within budget beats doing less for less, so this rewards fitting, not spending little |

Weights add to 100 (30 + 16 + 10 + 14 + 16 + 14). Same numbers in `weights.json`.

## 3. Anchors — 0, 3 and 5 for each criterion

Score 0-5, whole or half points, interpolating between the anchors. Two people reading the same
concept file should land within one point. Numbers come from `match_model.md`, `gaps.md` and the
brief; anything a designer claims about its own speed or accuracy does not count (stage2.md: shared
values only).

### C1 — Expected match points (30)

Counts every in-match action worth points: LEAVE 3 (score-48), each HIVE TIP 20 (score-52), each
element left in the upward CELL 2 (score-53, score-34), each element in an owned FLOWER 2
(score-55), Bottom NECTAR Bonus 5 (score-54), each GARDEN element 1 (score-56), PARK 5
(score-49/50). Ranking points and advancement points are excluded (coach_notes).

- **0** — ≤ 8 points expected: at or below the simplest robot (LEAVE 3 + PARK 5 = 8), which brief-02
  rules out ("not just move or park").
- **3** — about 19: the full rookie plan's mid case (3 + one TIP 20 + residue 2 − 6 CELL given up).
- **5** — ≥ 40: two TIPs' worth in expectation (2 × 20 = 40) net of the one-time −6.

### C2 — Bad-day points (16)

The same model run at its pessimistic settings: largest seconds, the low end of every gaps.md range,
`hit_rate` 0.5. Plus the zero path: a jam that stops every cycle, a foul (score-71/72) or a DQ
(score-76).

- **0** — the pessimistic case scores ≤ 8, or one single failure takes the whole match to 0.
- **3** — the pessimistic case scores about 11-16: better than move/park because a second mode still
  pays (for example residue at 2 per ball), and no one failure zeroes the match.
- **5** — the pessimistic case scores ≥ 20, or the concept has two scoring modes that cannot fail together.

### C3 — Exposure to the biggest unknown (10)

Structural: which untested gaps the expected points rest on, and what pays when they break. Do not
re-score the pessimistic number here — C2 owns it. The gaps that matter, from `gaps.md` and the
model's swing table: **#1** how many balls it takes to TIP a HIVE (largest swing, 8.0); **#6** whether
POLLEN pulls out of a FLOWER bottom at all (if not, supply falls from 20 balls to 4); **#5/#8** ball
and CELL behaviour behind the landing share (swing 7.6).

- **0** — its only scoring route rests on an untested gap with no fallback, or it has no field-scoring
  route at all.
- **3** — one gap decides its main points, but a second mode still pays when that gap breaks, and the
  concept names the gap and the test that would settle it.
- **5** — its main points do not rest on gaps #1/#5/#6/#8, or it carries a named cheap test (a printed
  FLOWER rig from the Figure 9-12 sizes, filmed launch trials into a real or mock CELL) that settles
  the riskiest gap before the mechanism is committed — stage 4 builds the riskiest mechanism first.

### C4 — Runs in rookie hands (14)

The scoring action's failure modes and the driver's workload: aligning at a launch spot that moves
after every TIP (gaps #2), repeating 2-5 cycles inside 120 s of TELEOP, recovering from a miss.
Judged against the shared rookie-calibrated phase bounds below, not the designer's claims. brief-01
(the team is a rookie team) and coach_notes "assume rookie drivers" set the bar.

- **0** — no repeatable scoring action (a one-shot, or nothing at all), or the action needs more
  speed, precision or driving skill than these rookies have.
- **3** — the action repeats inside the model's mid-case cycle bounds (collect 10 s, drive 7 s,
  align 6 s, score 10 s, return 5 s = 38 s per trip) and a rookie driver can run it after one
  demonstration.
- **5** — it repeats inside the high-case bounds (6 / 5 / 3 / 6 / 3 s = 23 s per trip), a miss is
  recoverable without stopping the match, and no phase needs hand-eye skill beyond driving to a spot.

### C5 — Build and print plan (16)

Evidence: `concept.json`'s `path` step count and `printed` list, the sketch, and
`mechanism-skeptic`'s notes on joints and printed parts. Printer: Bambu P2S, 256 × 256 × 256 mm bed
(brief-08, `printer.json`). Print rule: no supports, overhangs at least 30° from horizontal
(CLAUDE.md; `scripts/cad.py` checks it from stage 4).

- **0** — more than about 5 practices for these kids (brief-03 asks ~4-5), or a printed part needs
  supports, or is larger than 256 mm in any direction with no split-and-join plan.
- **3** — the step count fits ~4-5 practices and most printed parts fit the bed and print without
  supports, but at least one part is split, hand-fitted or untried.
- **5** — every printed part fits the bed and prints without supports, joints and fastener types are
  minimised, the plan names what is printed and what is bought, and the step count fits inside about
  3 practices — leaving a practice of margin for debugging.

### C6 — Budget fit (14)

Bands from the brief: motors and servos $250-350 (brief-09), filament $50-100 (brief-11), the two
together with a few cheap shafts and bearings about $450 (brief-04, brief-10). Scored from
`teams/rookie-qwen4-haiku/biobuzz/prices.csv` once `parts-researcher` has priced it (stage 3 K1); at stage 1 no
price exists anywhere (inventory_check.md unknown 2), so this criterion is reported missing then.

- **0** — over a band by more than 20%; or the plan drops a part the robot needs in order to fit the
  bands (brief-12: doing the job within budget beats doing less for less); or the spend buys no field
  scoring at all (brief-02's goal is to score, and brief-12 ranks doing the job above spending less).
- **3** — inside every band but at least one line has no price yet, or one band is missed by up to
  20%, or the shaft/bearing list is missing (brief-10 unaddressed).
- **5** — inside every band: motors + servos ≤ $350, filament ≤ $100, total ≤ $450, with every bought
  part priced and a source named for each shaft and bearing (brief-10 met as worded — "cheap
  skateboard bearings if possible", so an unverified skateboard-bearing choice is not penalised;
  inventory_check.md unknown 4).

## 4. Who scores it

| Criterion | Scores it | Evidence it reads | It does not score |
|---|---|---|---|
| C1, C2 | `match-modeler` in scorecard mode (stage 3 K1/K4) | its own `scripts/match_model.py` run on the concept's plan, `designs/scores_model.md` | any concept it did not model; never the designer |
| C3 | `match-modeler` in scorecard mode, with `mechanism-skeptic`'s review as evidence | the plan's scoring routes, the swing table, `gaps.md` | its own models' arithmetic errors are caught by `model-checker`, not by itself |
| C4 | `drive-coach` (stage 3 K1) | `reviews/driving.md`, written with the scorecard counts that are its job (stage3.md) | the designer's own time or accuracy claims |
| C5 | main session | `check_concept.py` output (`path` steps, printed grams), the sketch, `mechanism-skeptic`'s notes on joints and printed parts | the designer's build claims |
| C6 | main session | `prices.csv` from `parts-researcher` in price mode; `check_concept.py` for missing sources | prices it did not receive |

Rules: no agent scores its own work, and no designer scores its own concept. The main session puts
the scores in `designs/scores.json` and runs `scripts/score.py`, which stops if the weights differ
from the frozen `weights.json`. A missing price or detail is reported as missing; score the rest and
show how far the total could move (stage3.md).

## 5. Scoring rules applied to every concept

1. **One model, same assumptions for all.** Every concept's points come from `scripts/match_model.py`
   with the gaps.md ranges used verbatim (first TIP 15/8/4, later TIPs 21/12/7) and the same
   rookie-calibrated times. A designer's own numbers never enter.
2. **No credit for a function it doesn't do.** Reliability and easy driving are scored only for the
   action the concept actually performs.
3. **No extra credit for saving motors or servos** (brief-12). Using 4 motors and 4 servos inside the
   bands scores the same as using 2 and 0. What brief-12 does cost: dropping a part the robot needs
   to fit the bands loses points on C6, and the dropped part must be named.
4. **A cost inside the brief's budget gets full marks; spending less earns nothing more.** C6 = 5 is
   reachable at exactly $350 / $100 / $450, for a robot that does the job.
5. **Gates first.** A concept that fails G1-G6 is not scored at all.

## 6. Baseline — the simplest robot, scored as an example

From `match_model_simple.json`: a drive-only chassis that leaves the wall in AUTO and parks in the
LOADING ZONE in TELEOP. **8 points in every case** (LEAVE 3 + PARK 5); one real match scores most 8
and least 0 (fails to leave or park, or DQ, score-76). Every concept has to beat this, and per
brief-02 it has to beat it with real field scoring, not with move-and-park points.

| C1 | C2 | C3 | C4 | C5 | C6 | Total |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 4 | 0 | **12.8** |

- C1 = 0: 8 points is exactly LEAVE + PARK, the floor brief-02 rules out.
- C2 = 0: pessimistic case 8, and a real match can be 0.
- C3 = 0: no field-scoring route, so nothing to protect.
- C4 = 0: no repeatable scoring action to run; its driving is easy, but ease of driving is not credit
  for a robot whose job is to score (brief-02, rule 2 above).
- C5 = 4: a chassis prints and assembles well inside the wish — honest, but it exercises none of the
  team's real build risk, so it is not a 5. Even at 5 the total stays at 16.
- C6 = 0: no price exists at stage 1 (inventory_check.md unknown 2), and on top of that the spend buys
  no field scoring at all, which C6's 0 anchor excludes (brief-02, brief-12). This is the criterion
  where a real concept will differ most from the floor: a robot that does the job inside the bands
  takes 5 here, worth the 14 points this robot cannot reach.

**12.8 of 100 is the floor.** A concept that does not beat this total, or that scores 0 on C1, is out.

## 7. Close calls

- **Tie:** two concepts whose totals differ by **3 points or less**.
- **What breaks it, in order:** C1 (expected points), then C2 (bad-day points), then C4 (runs in
  rookie hands), then the coach decides. `scripts/score.py`'s `what_if` list shows how far a total
  could move if one score changes.
- **Out regardless of total:** any concept with C1 = 0 — no meaningful field scoring, so it fails the
  brief's goal (brief-02) however cheap, simple or well-built it is.
- **Out on the floor:** any concept within 3 points of the baseline's total.
- **A gate fail beats every score.** A concept that is 5 points clear on C1 but carries 5 motors is
  out at G1.

## 8. Unclear — for the coach, no meaning chosen here

`brief.jsonl` contains no lines of kind `unclear`, so nothing had to be interpreted away. These are
the open items that would otherwise need a meaning picked; each is listed instead:

1. **Prices.** No file in the workspace contains any price (inventory_check.md unknown 2). C6 cannot
   be scored until `parts-researcher` returns `prices.csv`. Is $250-350 realistic for legal motors
   and servos, or should the band be treated as unachievable?
2. **What the ~$450 wish covers.** brief-04 sums motors, servos and filament "plus a few cheap shafts
   and bearings". The battery, controller, switch, wiring and two signs that every robot needs
   (inventory_check.md §2) are in no band. Do they count against the ~$450, or sit outside it?
3. **Servo legality.** No servo part-number list exists; legality is spec-based and every candidate
   needs a datasheet (robot-86…92, R502 p. 130). The pre-approved servo list is in an "Inspection
   Quick Reference" document that is not in this workspace.
4. **Skateboard bearings** (brief-10): no rule mention anywhere in the available manual text, and
   legality, fit and the "cheap" claim are all unverified (inventory_check.md unknown 4).
5. **Controller architecture:** Control Hub or phone + Expansion Hub depends on whether the team owns
   a compatible Android device — unknown (inventory_check.md unknown 3).
6. **No real-field testing** (coach_notes: "we can't test on a real field, so keep the assumed
   ranges"). C3's tests are printed rigs and gym trials only.

## 9. For the coach

The two weights I am least sure of:

- **C3, exposure to the biggest unknown — 10.** It is the smallest weight on a card whose team cannot
  test on a real field. If you think an untestable assumption should cost more, raise C3 to 15-20
  (take it from C1): concepts with a second scoring mode or a named pre-build test move up, and a
  single-route concept that only pays if the TIP threshold lands kindly moves down. At 10 the effect
  is real but never decisive; at 20 it can decide a kill round on its own.
- **C5, build and print plan — 16.** The brief lists assembly by kids second, after scoring, but it
  gives no number of practices beyond "~4-5" and says nothing about print risk. If you would rather
  protect the build than the points, raise C5 to 22 (take it from C1 and C6): simpler robots with
  fewer printed parts move up and a high-point concept with a complex printed structure moves down.
  If you think cost is the tighter constraint for this team, the same 6 points are better taken from
  C6 than from C1.

A note that is about scores, not weights: C6 cannot be checked at all until `prices.csv` exists, so
the first kill round may have to run with that criterion reported missing and its 14 points shown as
a range.

Approve, and the card is frozen. Changes after approval go in `weights.json` and this file together,
then `scripts/score.py` is re-run.
