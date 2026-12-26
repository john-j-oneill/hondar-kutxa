# Stage 1 — team rookie, game biobuzz

Stage 1 is finished. Part A (the game) was already done and its checks were re-run and all pass.
Part B (the team) was run in this session: brief check, inventory check, match model + check,
scorecard. All checks pass; nothing is blocked going into stage 2.

## Part A: the game (done before this session; checks re-verified)

- Facts: [scoring](../../../games/biobuzz/facts/scoring.jsonl) (108), [match](../../../games/biobuzz/facts/match.jsonl)
  (128), [robot](../../../games/biobuzz/facts/robot.jsonl) (178), [field](../../../games/biobuzz/facts/field.jsonl) (99) — 513 facts, every one
  marked measured / sourced / assumed with its rule or page cited.
- Field geometry: [field.md](../../../games/biobuzz/field.md). Limits: [limits.json](../../../games/biobuzz/limits.json) — motors and servos max 8
  (R503), control max 4 elements at once, start inside an 18 in cube, after start 24 in horizontal /
  29 in vertical.
- What the manual leaves open: [gaps.md](../../../games/biobuzz/gaps.md), worst first. The two that could change
  strategy: how many balls TIP a HIVE (#1) and whether POLLEN pulls out of a FLOWER bottom at all (#6).
  Ranges every model must use are in gaps.md's last table (all **assumed**).
- Memory kept separate from analysis: [memory.md](../../../games/biobuzz/memory.md) — the witness does **not** recognize
  BIOBUZZ; nothing here comes from memory.

Checks, all run by the main session and all passing: `quotes` (428 quotes, 0 problems), `coverage`
(115 rules, 0 problems), `blind` (67 questions), `compare` (67 figure facts, 0 problems),
`limits` (5 limits, 0 problems). No check failed in part A.

## Part B: the team

### B1 — the brief ([brief.md](../../brief.md), [brief.jsonl](../../brief.jsonl))

Rookie team, owns no parts. Goal: score in one meaningful way (not just move or park). Wishes:
assembly by kids in ~4-5 two-hour practices; motors+servos $250-350, filament $50-100, ~$450 total;
cheap skateboard bearings if possible; print everything else on a Bambu P2S. Musts: max 4 motors,
max 4 servos (stricter than the game's 8+8). Don't drop needed motors just to save money.
Coach refinements in [coach_notes.md](../../coach_notes.md): any field scoring counts as meaningful,
match points only, rookie drivers assumed, practices are a wish not a gate, keep assumed ranges.
`check_facts.py brief`: 12 lines, 0 problems. `parts.csv` is empty by design (team owns nothing);
no kit was added, so `build_parts.py` and `parts-researcher` were not needed here.

### B2 — inventory and match model

- [inventory_check.md](inventory_check.md): no brief/rule conflicts. Required-but-unowned items listed
  (battery+fuse, switch, controller, wiring, signs). Unknowns: servo legality needs datasheets (no
  whitelist in the manual text), no price source anywhere, Control Hub vs phone+Expansion Hub unknown.
  No stage-2 blockers.
- [match_model.md](match_model.md) + [match_model.json](match_model.json) / [match_model_simple.json](match_model_simple.json):
  a strong rookie match = LEAVE (3) plus collect-and-launch cycles tipping the HIVE (20/TIP) plus
  residue in the CELL (2/ball), giving up the alliance's 6 free CELL points on each TIP.
  **Averages: low 11 / mid 19 / high 57 points.** The simple move-and-park robot scores 8 in every
  case — the floor every concept must beat (and brief-02 says beating it with move/park alone is not
  enough). Biggest swings: TIP thresholds (gaps #1, swing 8.0) and ball landing share (#5/#8, 7.6).
  `scripts/match_model.py` passes on both models (no over-time, no unused parameters).
- [match_model_check.md](match_model_check.md): one problem found (a doc claim of "no slack" contradicted
  the script's own numbers; worth 0 points), sent back to the modeler, fixed, re-verified: **pass,
  0 remaining problems**.

### B3 — scorecard ([scorecard.md](scorecard.md), [weights.json](weights.json))

Six criteria, weights add to 100, `scripts/score.py` passes and the md matches the json:

| id | Criterion | Weight |
|---|---|---|
| C1 | Expected match points | 30 |
| C2 | Bad-day points | 16 |
| C3 | Exposure to the biggest unknown | 10 |
| C4 | Runs in rookie hands | 14 |
| C5 | Build and print plan | 16 |
| C6 | Budget fit | 14 |

Gates (out, not low-scoring): ≤4 motors, ≤4 servos, size limits, legal bought parts, legal play,
parts obtainable. Baseline floor: the move-and-park robot totals 12.8/100; a concept within 3 points
of it, or with C1 = 0, is out. No extra credit for saving motors (brief-12). The card is approved
as written and frozen.

## Checks that failed

None. Every script check in this stage passes (part A re-verified above; `brief`, both
`match_model.py` runs, `score.py`). The one model-checker problem was fixed and re-checked within
the stage.

## Decided without the coach

The coach pre-approved the scorecard as written and each choice below; nobody was available to ask.

1. **Scorecard weights kept as written.** The scorecard-writer suggested possibly raising C3 to
   15-20 or C5 to 22; the card as written (C3 = 10, C5 = 16) is approved and frozen unchanged.
2. **No kit research in B1.** The brief names no specific kit and the team owns no parts, so
   `parts-researcher` was not run and `build_parts.py` was not re-run; `parts.csv` stays empty.
3. **"Meaningful scoring" read as any field scoring**, per coach_notes — the match model's TIP/CELL/
   residue plan and the scorecard's C1/C2 both follow that reading, match points only.
4. **Assumed ranges kept everywhere** (no real-field testing available): gaps.md's TIP-threshold and
   garden-share ranges are used verbatim in the model; nothing was tightened to look better.
5. **C6 (budget) reported missing at stage 1** — no price exists anywhere yet; it becomes scoreable
   when `parts-researcher` returns `prices.csv` in stage 3.

## Questions for the coach

Carried over from [gaps.md](../../../games/biobuzz/gaps.md) and the inventory/scorecard reports; none block
stage 2, all affect stage 3+ confidence:

1. Can you get real POLLEN and NECTAR (am-5851, am-5852) to weigh, measure and drop-test?
2. Any access to a HIVE (yours, another team's, practice site) to count balls to a TIP and film spill?
3. Can someone read the official field CAD for the FLOWER middle-ring hole, CELL positions, frame base
   and wall height?
4. Q&A account: launch into the opponent's CELL? Protection for shooting or the LOADING ZONE?
5. A FLOWER to test pull-out force, or plan to print a test copy?
6. Do you have a compatible Android device (Control Hub vs phone + Expansion Hub)?
7. What does the ~$450 wish cover — battery, controller, switch, wiring and signs sit in no band?
8. Is $250-350 realistic for legal motors and servos, or should the band be treated as unachievable?

Stage 1 complete. Stop here; stage 2 starts on the coach's go.
