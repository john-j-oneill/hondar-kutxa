# BIOBUZZ match model — team rookie

Stage 1, step B2. Two models in this folder, both run through `scripts/match_model.py`:

- `match_model_simple.json` — the simplest robot that could score at all: drive-only chassis, LEAVE + TELEOP PARK. **8 points in every case.** Every later concept has to beat it.
- `match_model.json` — the full rookie plan: leave the wall in AUTO, then collect-and-launch cycles in TELEOP that tip the alliance's HIVE. **11 / 19 / 57 points (low / mid / high).**

**Every total is an average over many matches played this way.** Points are multiplied by success chances (`hit_rate`) and threshold checks use expected landed counts, so a single real match will land on one discrete outcome near these numbers, not exactly on them. "Low" is the pessimistic case: time parameters hold their LARGEST seconds there. The brief describes no times anywhere, so **every time is an assumed, rookie-calibrated value** (coach notes: "Assume rookie drivers", "keep the assumed ranges"). The TIP thresholds are the gaps.md ranges used exactly as given (gap #1), identically for every team.

Partner robot does nothing in both models. Which results would need a partner: see "Partner" below. Ranking points are excluded from all totals (coach notes: "Match points only, no ranking points"); they are discussed separately.

## Script output — full plan (`match_model.json`)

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

## mid: 19.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | cycles | 114.0 | 20.0 | 0.18 |
| driver | cell_residue | 0.0 | 2.0 | - |
| driver | cell_free_given_up | 0.0 | -6.0 | - |

auto: 5.0 of 30 s used

driver: 114.0 of 120 s used

## high: 57.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 3.0 | 3.0 | 1.00 |
| driver | cycles | 115.0 | 60.0 | 0.52 |
| driver | cell_residue | 0.0 | 0.0 | - |
| driver | cell_free_given_up | 0.0 | -6.0 | - |

auto: 3.0 of 30 s used

driver: 115.0 of 120 s used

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

## Script output — simple plan (`match_model_simple.json`)

```
## low: 8.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 8.0 | 3.0 | 0.38 |
| driver | park_loading_zone | 20.0 | 5.0 | 0.25 |
| driver | hold_in_zone | 10.0 | 0.0 | 0.00 |

auto: 8.0 of 30 s used

driver: 30.0 of 120 s used

## mid: 8.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 5.0 | 3.0 | 0.60 |
| driver | park_loading_zone | 14.0 | 5.0 | 0.36 |
| driver | hold_in_zone | 5.0 | 0.0 | 0.00 |

auto: 5.0 of 30 s used

driver: 19.0 of 120 s used

## high: 8.0 points on average

| Period | Action | Seconds | Points | Points/s |
|---|---|---|---|---|
| auto | leave_wall | 3.0 | 3.0 | 1.00 |
| driver | park_loading_zone | 8.0 | 5.0 | 0.62 |
| driver | hold_in_zone | 2.0 | 0.0 | 0.00 |

auto: 3.0 of 30 s used

driver: 10.0 of 120 s used

## What matters most (middle case is 8.0)

One parameter changes at a time. Time limits aren't checked here.

| Parameter | At low | At high | Swing | Status |
|---|---|---|---|---|
| park_s | 8.0 | 8.0 | 0.0 | assumed |
| leave_s | 8.0 | 8.0 | 0.0 | assumed |
| hold_s | 8.0 | 8.0 | 0.0 | assumed |
```

## Single-match most and least (beside the averages)

- **Simplest robot:** points are deterministic (no success-rate action), so one real match scores **most 8** (LEAVE 3 + PARK 5, score-48/score-50) and **least 0** (fails to leave the wall, fails to reach and stay in the LOADING ZONE, or is DISQUALIFIED → 0 points, score-76). The 8/8/8 average is an execution risk, not a probability.
- **Full plan:** within the model's assumed ranges one real match scores **most 57** and **least 0** (DQ, score-76, or nothing works). Averages are 11 / 19 / 57. Even beyond the assumptions the ceiling is small: a 4th TIP would need 25 balls landed under the friendliest gaps #1 thresholds (4 + 3×7) but only 20 balls of supply exist for one robot, and post-TIP spills cannot be assumed recoverable (gaps #2; catching them early is banned by match-55/G409). At perfect accuracy — better than the assumed hit_rate high of 0.9 — with those friendliest thresholds the most a single match could reach is 61 (3 TIPs + 2 residue balls), verified by script.

## What the brief's goal needs

`brief-02`: "score in one meaningful way (not just move or park)". The coach loosens "meaningful" to any field scoring (coach notes), but the wording still rules out move-or-park-only: the simple robot's 8 points are exactly LEAVE + PARK, i.e. "just move or park", so it is the floor every concept must beat, not a sufficient answer. The full plan satisfies the goal with on-field scoring (balls launched into the CELL: TIPs at 20 each, score-51/52, plus residue at 2 each, score-53). No wins or ranking points are required by the brief; the coach excluded RPs.

## What a strong match looks like (full plan, mid case)

Match clock: AUTO 0:00–0:30 (score-02), 8 s transition excluded from the plan — no powered movement allowed in it (match-45/G403; score-03/match-04), TELEOP 0:38–2:38 (score-04/match-05). Times below are T+seconds from the start of TELEOP.

- **Pre-match.** Robot starts contacting the perimeter wall on its own half with its 4 pre-load POLLEN (score-10/11), outside the LOADING ZONE (match-37/G304). Partner does nothing.
- **AUTO, T−38 to T−8 (30 s).** Drive off the wall in the first seconds: 3–8 s (leave_s). LEAVE = no longer contacting the wall (score-46), assessed at end of AUTO (score-27), worth 3 (score-48). The rest of AUTO is unused: rookie auto is drive-only, no autonomous scoring is modelled. (Slack here could be used to pre-position nearer a FLOWER to save TELEOP seconds; not modelled.)
- **Transition, 8 s.** Coast to a stop; nothing powered (match-45). Not counted.
- **TELEOP cycle 1, T+0:00–0:38 (38 s).** From the launch spot ~4 ft beyond the up-CELL opening (red up CELL faces the audience side at start; opening lower edge ~19 in from Y=0 at Z=53.5, field.md), shoot the 4 pre-loads already held. Collect time is charged anyway (conservative). Align on the CELL — the only AprilTags move with the hive and swap height and side at every TIP (gaps #11). Launch; expected ~3 of 4 land (hit_rate 0.75).
- **Cycle 2, T+0:38–1:16.** Pull 4 POLLEN from a FLOWER bottom opening — allowed: robots may remove POLLEN, never NECTAR, only from the bottom (match-71/G418); pull-out force is the coach-sanctioned gaps #6 assumption. Drive 3–12 ft to the launch spot, align, shoot 4, return. Cumulative landed ~6, still under the first-TIP threshold (mid: 8).
- **Cycle 3, T+1:16–1:54.** Collect 4 more, drive, align, shoot. The 8th landed ball triggers the first TIP (+20, score-52; TIP conditions score-31/32; launching into the upward-facing CELL is the only allowed way to move the hive, match-67/G417). The 3 staged NECTAR leave the up CELL and are not assumed back (gaps #2) → the alliance gives up its free 6 CELL points (subtracted in the model). The up CELL flips to the far side, so the launch spot moves (gaps #2) and re-alignment happens mid-cycle (covered by align_s). One further ball lands but stays below the next threshold (mid: 12 from an empty CELL).
- **T+1:54–2:00 (6 s slack).** Stop launching early enough that everything is at rest before 0:00 — TIPS and residue are assessed after rest (score-22, score-24, score-29).
- **End state.** Hive stays put (1 ball < next threshold). Robot: 3 + 20 + 2 − 6 = **19 average**. Alliance keeps its free GARDEN 4; gave up the CELL 6 to enable the TIP.

Case shapes: **low** — same plan at 60 s cycles, only 2 fit in 120 s, 8 collected, 4 land < 15 needed → no TIP; the score is carried by residue (4 × 2 = 8) + LEAVE = 11, and the alliance keeps its free CELL 6. **high** — 23 s cycles, all 5 fit, all 20 balls collected, 18 land, thresholds 4/7/7 → 3 TIPs (60) − 6 + 3 = 57.

## Points per second, best action first

Full plan (mid case rates from the script; low/high in brackets):

1. **leave_wall** — 0.60 pts/s [0.38 low, 1.00 high]. Once only: LEAVE is scored in AUTO only (score-48, TELEOP column blank), assessed at end of AUTO (score-27). Its high rate reflects a few seconds of driving, not a scalable investment — do not rank it above the cycles on rate alone.
2. **cycles (collect → drive → align → shoot → return)** — 0.18 pts/s [0.00 low, 0.52 high]. Repeatable, but capped three ways: hold limit 4 per trip (match-51/G407), supply 20 balls (score-06/07/10), and 120 s of TELEOP; max 5 trips (max_trips). Each TIP additionally needs its landing threshold (gaps #1). In the low case it earns 0 — residue carries the score.
3. **cell_residue** — +2 per landed-but-unconsumed ball (score-53), no time of its own; it is the end state of the cycles, so a rate is meaningless. Marginal value: every ball that lands and does not tip is +2.
4. **cell_free_given_up** — −6 once if any TIP happens (score-16 × score-53): opportunity cost booked against the plan, no time.

Simple plan (mid): leave_wall 0.60 pts/s (once only), park_loading_zone 0.36 pts/s [0.25 low, 0.62 high] (once only: PARK TELEOP assessed at end of MATCH, score-28/50), hold_in_zone 0 (waiting so the robot is still partially in the zone at the end).

**Does the order change across the unknowns?** No tested parameter flips the ranking: leave_wall stays first on rate in every case of both models (its points are fixed and its time is short), and cycles stay second whenever they earn anything. What changes across the ranges is *how much* cycles earns — `first_tip_pollen` (swing 8.0) and `hit_rate` (swing 7.6) decide whether TIPs happen at all, and each time parameter (swing 4.0 each in mid) can flip the cycle count by one. Note the non-obvious direction: at the pessimistic `first_tip_pollen` (15) the mid-case total *rises* to 21, because failing to TIP avoids the −6 giveaway and turns landed balls into 2-point residue instead (3 + 9×2 = 21 > 19). At gaps #1's mid and low first-TIP thresholds a single TIP earns the robot fewer points than leaving the same balls in the CELL: one TIP nets 20 − 6 = 14, while the 8 balls it consumes would be worth 16 as residue (script check: at L = 9, one-TIP path 16 vs residue-only 18, difference −2; the gap is −2×first_tip_pollen + 14, so only the high threshold of 4 makes a single TIP clearly pay, +6). Once thresholds force tips, though, every further TIP adds a full 20 with no extra giveaway — a second TIP at mid thresholds needs 20 balls landed, i.e. all 20 of supply at perfect accuracy. That is why the two tip parameters dominate the swing table, and why the low case (11) still beats the simple robot (8) without any TIP.

## Scoring inventory — every action, points, limits, fact ids

| Action | Points | Limits / conditions | Fact ids | In plan? |
|---|---|---|---|---|
| LEAVE (AUTO) | 3 | once; no longer contacting perimeter wall; assessed end of AUTO; TELEOP column blank | score-48, score-46, score-27 | both models ✓ |
| PARK (AUTO) | 5 | once; at least partially in LOADING ZONE; assessed end of AUTO | score-49, score-47, score-27 | ✗ left out (below) |
| HIVE TIP | 20 each | repeatable (hive has two stable states); only by LAUNCHING into the upward-facing CELL; needs enough balls landed (gaps #1: no official count); counted all match until rest; tips complete before TELEOP count as AUTO | score-51/52, score-31/32, match-67/G417, score-22, score-23 | full plan ✓ (TELEOP) |
| PARK (TELEOP) | 5 | once; at least partially in LOADING ZONE; assessed end of MATCH | score-50, score-47, score-28 | simple plan ✓; full plan ✗ (slack is 0 / 6 / 5 s in low / mid / high — only low uses all 120 s; every slack value is below the optimistic park_s of 8 s, and the checker's scratch model that hands each case's leftover seconds to a park attempt scores 0.0 in all three, totals unchanged) |
| CELL residue | 2 per POLLEN/NECTAR | assessed after rest at MATCH end; upward-facing CELL only | score-53, score-34, score-24 | full plan ✓ (every case) |
| FLOWER element (owned) | 2 each | owner = alliance with top-most qualifying NECTAR; elements must be at least partially between top and middle rings; entered only into the top; FLOWER scoring cannot begin until 1:00 remains | score-55, score-39, score-35, score-37, match-70, score-36/match-57 | ✗ left out (below) |
| Bottom NECTAR Bonus | 5 | alliance with the bottom-most scoring NECTAR of its color; TELEOP column | score-54, score-38 | ✗ left out (below) |
| GARDEN element | 1 each | at least partially in the GARDEN; points go to the GARDEN's alliance; assessed end of TELEOP after rest | score-56, score-43/44, score-26 | ✗ as an action (own GARDEN's 4 staged stay = free points, below) |
| SWARM RP | 1 RP | ≥ 16 combined LEAVE + PARK points (Regional values; may change) | score-57, score-62/65 | ✗ (coach: match points only) |
| POLLINATOR 1 / 2 RP | 1 RP each | ≥ 4 / ≥ 7 TIPS | score-58/59, score-63–67 | ✗ (coach) |
| WIN / TIE RP | 3 / 1 RP | alliance MATCH points vs opponent | score-60/61 | ✗ (coach) |
| Fouls | −5 minor / −20 major (credited to opponent), per instance | avoid; STRATEGIC variants carry cards, RED CARD = DQ = 0 points | score-71/72, score-78, score-74/76 | avoided, not planned |

Hold and supply rules the plan respects: a robot may CONTROL at most 4 SCORING ELEMENTS at once (match-51/G407; control defined by match-98; repeated over-limit control is likely strategic even with a sorter, match-53) → each trip carries ≤ 4. Total POLLEN on the field is 40 (score-05): 16 pre-loads (score-10), 16 in the 4 FLOWERS (score-06/07), 8 in the 2 GARDENs (score-08/09). One robot's reachable supply is 20 (its 4 pre-loads + the 16 flower balls; FLOWERS have no alliance, field.md). The plan never counts spilled post-TIP balls as supply (gaps #2; match-55/G409 bans catching them before they touch something else).

## Distances (worked from field.md, by script)

Launch spot: ~4 ft beyond the up-CELL opening edge, aligned with the red hive centre X = −12.75 in. Before the first TIP the red up CELL faces the audience side (opening lower edge ~19 in from Y=0, Z=53.5); after each TIP the up CELL flips sides, so there are two launch spots, (−12.75, −67) and (−12.75, +67). All distances in ft, computed from field.md coordinates (±2 in figure-read tolerance, gaps #9):

| From → to | Audience-side spot | Far-side spot |
|---|---|---|
| FLOWER audience (+24, −69) | 3.1 | 11.7 |
| FLOWER left (−69, −24) | 5.9 | 8.9 |
| FLOWER far (−24, +69) | 11.4 | 1.0 |
| FLOWER right (+69, +24) | 10.2 | 7.7 |
| red GARDEN centre (−60.5, −71) | 4.0 | 12.2 |
| blue GARDEN centre (+60.5, +71) | 13.0 | 6.1 |
| LOADING ZONE centre (−66.5, +36) | 9.7 | 5.2 |

So collection sources sit ~3–12 ft from the launch spot depending on which spot and which FLOWER — the range the `drive_s`/`return_s` assumptions cover. Robot start positions are not given numerically (field.md "Not given"); Figure 11-1 draws legal starts on all four walls of the robot's own half, wrapped around a FLOWER and notched around a LOADING ZONE (gaps.md, Minor), so a start next to a collection source is plausible; the first cycle's positioning from the AUTO end point is not separately timed and the mid case's 6 s of slack absorbs it.

## Action breakdown: collect / drive / align / score / return

The brief describes no times at all, so every value below is **assumed**, rookie-calibrated per the coach notes; no measured or sourced times exist for this team. Low = pessimistic (largest seconds). Each cycle = one trip of ≤ 4 balls (match-51):

| Phase | Low | Mid | High | Basis |
|---|---|---|---|---|
| collect (pull ≤ 4 POLLEN from a FLOWER bottom, match-71/G418) | 16 s | 10 s | 6 s | fumbled scoops vs clean intake; pull-out force itself is gaps #6 (coach assumption, untested) |
| drive (collection spot → launch spot) | 10 s | 7 s | 5 s | the 3–12 ft legs above; rookie paths and turns |
| align (aim at the 20 × 14 in CELL opening) | 10 s | 6 s | 3 s | moving AprilTags that swap height and side each TIP (gaps #11); launch spot moves after each TIP (gaps #2) |
| score (spin up, feed 4 balls from ~4 ft) | 16 s | 10 s | 6 s | spin-up waits, jams, re-feeds; no rebound/capacity data (gaps #8) |
| return (launch spot → next collection spot) | 8 s | 5 s | 3 s | similar 3–12 ft leg |
| **cycle total** | **60 s** | **38 s** | **23 s** | → cycles that fit in 120 s: 2 / 3 / 5 (capped by max_trips = 5) |
| hit_rate (share of launched balls that land in the CELL) | 0.5 | 0.75 | 0.9 | large opening helps; ball properties unknown (gaps #5), CELL rebound/capacity unknown (gaps #8) |

Success rates multiply points: `landed = gathered × hit_rate`, TIPs pay only when landed passes the thresholds, and balls that land but do not tip are counted as residue (2 each, score-53) in every case. Balls that miss entirely (1 − hit_rate) go somewhere unknown and are counted nowhere (gaps #8: do not assume).

## Free alliance points (listed separately, never credited to the robot)

Points the alliance gets for doing nothing, worth 10 in total:

- **Own GARDEN: 4 POLLEN staged × 1 point = 4** (score-08 staging; score-56 value; score-43/44 rules; assessed end of TELEOP, score-26). Both plans keep the GARDEN untouched → these 4 are kept, not given up, and are **not** counted in either robot's total.
- **Own up-CELL: 3 NECTAR staged × 2 points = 6** (score-16; score-53; upward CELL only, score-34; after rest at MATCH end, score-24). The simple plan and the full plan's low case keep these (no TIP happens). The full plan's mid/high cases give them up when the hive tips — the NECTAR leave the up CELL and are not assumed back anywhere (gaps #2) — so the model subtracts them once (`cell_free_given_up`, −6). They remain alliance points, listed here, not robot points.

The gaps.md GARDEN-herding share range (0.4 / 0.7 / 0.9) is deliberately **not used**: neither plan pushes any ball towards a GARDEN, so the unknown never enters either model. Where a concept does use it, it must be the same range for every team.

## Partner

Both models assume the partner robot does nothing (score-01: two robots per alliance). Every number above is one robot's. Results that would need a partner or the drive team:

- **POLLINATOR RPs** (≥ 4 / ≥ 7 TIPS, score-63–67): one robot in this plan tops out at 3 TIPs (high case; supply and time cap it), so 4+ TIPs need the partner's pre-loads or more balls than one robot can reach. Spilled-ball reuse cannot be assumed (gaps #2).
- **SWARM RP** (≥ 16 combined LEAVE + PARK, score-62/65): one robot can contribute at most 3 (LEAVE) + 5 (TELEOP PARK) = 8.
- **WIN / TIE RPs** (score-60/61): depend on the alliance total.
- **The FLOWER-claim strategy** (if a later concept adds it): NECTAR must be entered onto the field by own-color drive team members, touching the LOADING ZONE tile first (match-90/G427), and only into a FLOWER top in the last 60 s (match-57/G410) — that needs drive-team coordination, and humans may never score into a HIVE or FLOWER themselves (match-91).

Nothing in the two models themselves needs a partner.

## Ranking points (context only — coach excluded them from the totals)

One robot alone can earn: 3 (LEAVE) + 5 (TELEOP PARK) = 8 of the 16 combined LEAVE+PARK points toward SWARM RP, and at most 3 TIPs toward POLLINATOR. It **cannot** earn any RP alone in this plan: 8 < 16 for SWARM, 3 < 4 for POLLINATOR 1 (and far below 7 for POLLINATOR 2), and WIN/TIE depend on the alliance. RP thresholds are Regional values that "will be announced in Team Updates" (score-68/69; gaps.md Minor notes they failed fact-check) — treat them as soft.

## Left out — every scoring fact the plan doesn't count

| Fact(s) | What | Why left out |
|---|---|---|
| score-49 (+ score-47, score-27) | PARK in AUTO, 5 pts | Neither plan does it: the robot must be at least partially in the LOADING ZONE at end of AUTO; rookie auto is drive-only with no tested path to enter and hold the zone. (LEAVE + AUTO PARK are compatible in principle — the zone is 11 in deep, score-46/47 — but unmodelled.) The full plan spends AUTO on LEAVE and TELEOP on cycles instead (its 0 / 6 / 5 s of leftover slack is too short for any park attempt anyway). |
| score-55, score-39, score-35, score-37, match-70 | FLOWER elements, 2 pts each in an owned FLOWER | Needs an owner: the alliance with the top-most qualifying NECTAR (score-39), entered only into the top (match-70), and FLOWER scoring cannot begin until 1:00 remains (score-36 note; G410 itself bans only early NECTAR, match-57 — the ambiguity is noted in gaps.md). One rookie robot cannot run this and hive tipping in the same match. The plan instead *removes* staged POLLEN from the bottoms (match-71/G418 allows: POLLEN only, from the bottom), which destroys no points: staged POLLEN sit at retrieval height below the scoring volume (score-35; gaps #6 geometry) and no FLOWER has an owner without NECTAR. |
| score-54, score-38 | Bottom NECTAR Bonus, 5 pts | Same chain as above: needs NECTAR in a FLOWER, enterable only in the last 60 s (match-57), and gaps #3 says a low NECTAR may lock the POLLEN above it. Out of scope for this plan. |
| score-56 as an action (+ gaps garden-share range 0.4/0.7/0.9) | GARDEN herding, 1 pt per element | Herding is unpredictable (the gaps range exists for it) and would destroy the own GARDEN's guaranteed free 4 points. Neither plan pushes balls towards any GARDEN, so the range is deliberately unused; where used it must be identical for every team. Missed launches landing in a GARDEN would be +1 for that alliance (score-43/44/56) but are not assumed (gaps #8: don't assume where balls go). |
| score-20, score-21, score-17/18, match-89/90 | NECTAR entry rules (1 per TIP; all after 1:00; human entry via LOADING ZONE tile) | Enablers for the FLOWER strategy above; not used. |
| score-23 | TIPs completed before TELEOP count as AUTO | Alternative noted in the model, not the main case: shooting the 4 pre-loads during AUTO could complete a TIP at the same 20 pts — no gain, only risk (an early TIP flips the up CELL and moves the launch spot, gaps #2; rookie auto is drive-only). |
| score-57–61, score-62–67 | SWARM / POLLINATOR / WIN / TIE RPs | Coach: match points only. See ranking section for what one robot can earn alone. |
| score-71, score-72, score-78 (+ match-55/G409, match-58) | Fouls: −5/−20 to opponent | Not a planning target. The plan avoids the nearby traps: no catching/deflecting spilled balls before they touch something else (match-55), no early NECTAR (match-58, MAJOR FOUL per NECTAR), hive moved only by launching into the up CELL (match-67). |
| Post-TIP spilled balls as supply | — | Not counted: gaps #2 says do not assume where they land; match-55/G409 bans catching them early. max_trips = 5 counts only the 20 known balls. |
| Missed launches (1 − hit_rate) | — | Counted nowhere: destination unknown (gaps #5, #8). If one ends in a GARDEN it would be +1 for that alliance; not assumed. |

**Early-POLLEN alternative (required by gaps.md):** the main case puts nothing into a FLOWER before the last 60 s, as gaps.md instructs every model to do. The alternative it asks to show: stage POLLEN into a FLOWER top early, then add NECTAR at 1:00 remaining to claim ownership (score-39) and score 2 per element (score-55) plus possibly the Bottom Bonus (score-54). It needs drive-team NECTAR hand-off at the LOADING ZONE (match-90/G427), a placement mechanism accurate to ~0.2 in clearance (gaps #7), and it competes for both time and balls with hive tipping — not modelled for a rookie single robot.

## What matters most

1. **The TIP thresholds and the hit rate** (`first_tip_pollen`, swing 8.0; `hit_rate`, swing 7.6 — together they decide whether the plan tips at all, and the whole 11-vs-57 spread rides on them). The mid case sits right on a threshold boundary (9 landed vs 8 needed), where the −6 CELL giveaway makes a single TIP marginally worse than hoarding residue. **Cheap test:** gaps #1 "Find out" — count balls on a real HIVE (POLLEN only; NECTAR only; starting from the 3 staged NECTAR), about 10 trials, filmed from above so the same session also films where balls spill (gaps #2) and whether they stay in the tilted CELL (residue assumption). Buy the real balls first (am-5851/5852; gaps #5: weigh, measure, drop-test) and do launch tests into a real or mock CELL from ~4 ft to measure the landing share directly (gaps #8).
2. **FLOWER pull-out** (the supply assumption behind all 16 non-preload balls; if it fails, supply drops to 4 and the whole cycle plan collapses to residue-only). **Cheap test:** gaps #6 — build a printed FLOWER test rig from the Figure 9-12 sizes (lower ring hole 2.79 in vs 2.8 in ball; 0.3 in under the middle ring) and pull a full stack of 4 with a prototype intake; also check whether a bottom NECTAR blocks the stack (gaps #3).
3. **Rookie cycle times** (each of collect/drive/align/score/return swings 4.0 in mid by flipping one cycle; together they set whether 2, 3 or 5 trips fit). **Cheap test:** time the team's own drivers running mock collect-and-launch cycles in the gym during normal practices — no field needed for the intake/launch motions — and compare against the 16/10/6 s bounds used here.

Secondary: whether balls stay put in a tilted CELL (residue assumption, gaps #8) — covered by the same filmed tip tests; and AprilTag behaviour at both CELL heights (gaps #11) — covered by a camera test from the two launch spots.