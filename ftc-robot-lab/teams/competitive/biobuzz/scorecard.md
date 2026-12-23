# BIOBUZZ scorecard, competitive team

Written before any concept existed. **Draft until the coach approves it; then frozen.**

**Goal:** reach the playoffs at the MN State Championship (brief-01). Teams are ranked by average ranking points (score-84), then match points without fouls (score-85), TIPS (score-86) and AUTO points (score-87). A win is worth 3 ranking points (score-60). SWARM (score-62) and the two POLLINATOR thresholds, 4 and 7 TIPS (score-63, 64), are worth 1 each.

**How the goal sets the weights.** The actions that lead to bonus ranking points (TIPS, LEAVE, PARK) get their own criterion, with the largest weight (30). All other points, which help win matches, get 15. The bad day (15) and the biggest unknown (10) test whether that scoring holds up. Reliability, driving and building make up the last 30. All weights and anchor numbers are **assumed** (chosen for this scorecard).

## 1. Gates

Pass or fail, checked before any scoring. A fail ends it; no score makes up for it.

| Gate | Passes when | Rules | Who decides |
|---|---|---|---|
| G1 Legal | Verdict is "legal", or every "fixable" item has been fixed and rechecked. Includes at most 8 motors and 8 servos, allowed motors, bought mechanisms, and holding at most 4 elements | R501, R502, R503, R301, R303, R506, R801, match-51, and any game rule the inspector finds | `rules-inspector` |
| G2 Size | Fits 18 x 18 x 18 in. at the start; stays within 18 x 24 x 29 in. after, held there physically and not by software | R102, R103, R105 | `rules-inspector` |
| G3 Parts we can get | Every bought part is in `parts.csv` in enough quantity, or has a vendor part number and page. Every made part can be printed in PLA, PETG or TPU on the Bambu H2D (brief-07, brief-08), or is cut or drilled from stock in the parts list | R302 for modified stock | `inventory-clerk` |
| G4 Brief `must` lines | The brief has **none**, so there is nothing to check | - | - |
| G5 Fits the clock | The concept's plan uses no more than 30 s of AUTO and 120 s of driver control in its main model and both variants (section 4). No "OVER TIME" line | match periods as in the match model | `scripts/match_model.py` |

A "can't tell" on G1 or G2 is not a pass. The concept supplies the missing detail or fails.

Two open items apply to every concept that uses these parts, so they don't separate concepts: the motor inside REV-41-1600 must be confirmed as REV-41-1291 (R501), and REV-41-3334 servos need a datasheet check (R502).

## 2. Scores

Each criterion is scored 0 to 5. Total = sum of (weight x score / 5), out of 100.

| # | Criterion | Weight | What is measured |
|---|---|---|---|
| C1 | Other expected points | 15 | Middle-case points **not** from TIPS, LEAVE or PARK |
| C2 | Ranking-point actions | 30 | TIPS, and LEAVE and PARK toward SWARM. Their match points are counted here, not in C1 |
| C3 | Bad day | 15 | All points when the robot and drivers perform at their low values and the field is as in the middle case |
| C4 | Biggest unknown goes wrong | 10 | TIPS still made when the HIVE needs 15 POLLEN for the first TIP and 21 for later ones (gap 1) |
| C5 | Reliability | 15 | How many things must work, and whether a stuck element can be cleared |
| C6 | Driving difficulty | 5 | How many different line-ups the drivers must do by hand |
| C7 | Can this team build it | 10 | How many new things the team has to make work |

Every middle-case point is in C1 or C2, never both. C3 changes only how well the robot performs; C4 changes only the HIVE.

## 3. Anchors

### The scoring share (used by C5, C6 and C7)

A robot gets no credit for being reliable, easy to drive or easy to build at something it doesn't do. So the C5, C6 and C7 scores from the tables below are each multiplied by:

**share = (middle-case total points - 18.1) / (55 - 18.1)**, held between 0 and 1.

18.1 is the simplest robot (section 5). From 55 points up the share is 1 and changes nothing. Round each final score to one decimal.

### C1: other expected points

Take the middle-case total and subtract the TIP points, LEAVE and both PARKs, as the script's rows show them. Points given up for tipping (the staged NECTAR) stay in. A straight line between anchors, capped at 0 and 5.

| Score | 0 | 3 | 5 |
|---|---|---|---|
| Points | 5.6 or less | 30 | 45 or more |

### C2: ranking-point actions

Add three parts. TIPS are the script's TIP points divided by 20.

| Part | Value |
|---|---|
| TIPS in the middle case | 0 TIPS: 0. 1: 0.5. 2: 1.5. 3: 2. 4 or more: 3 |
| TIPS in the high case | add 1 if 7 or more |
| SWARM help | add (points for the LEAVE, AUTO PARK and PARK in the plan) / 13, using the full 3, 5 and 5 |

Anchors: **0** is no TIPS and no LEAVE or PARK. **3** is, for example, 2 TIPS in the middle case, all of LEAVE and both PARKs, and fewer than 7 TIPS in the high case (2.5), or 3 TIPS with the same (3). **5** is 4 TIPS in the middle case, 7 in the high case, and all of LEAVE and both PARKs.

One robot gets at most 13 of the 16 points for SWARM, so the partner must add at least a LEAVE.

### C3 and C4: from the variants

| Criterion | 0 | 3 | 5 |
|---|---|---|---|
| C3 bad-day total points (straight line between anchors) | 14.2 or less | 35 | 55 or more |
| C4 TIPS in the heavy-HIVE variant (whole steps: 2 TIPS scores 4) | 0 | 1 | 3 or more |

### C5: reliability

A **powered function** is anything a motor or servo does, other than driving, that must work for the concept's main scoring action. Count each separately driven job once, even if two motors share it. One drive that does two jobs counts once.

| Powered functions | 0 or 1 | 2 | 3 | 4 | 5 | 6 or more |
|---|---|---|---|---|---|---|
| Starting score | 5 | 4 | 3 | 2 | 1 | 0 |

Then take off 1 for each place an element can get stuck that the drivers can't clear from the drive station (by running something backwards or moving the robot). Not below 0. Then multiply by the scoring share. Before the share, 5 is at most one function and no such place, and 3 is three functions, or two with one such place.

### C6: driving difficulty

Count the **different kinds** of hand line-up in the concept's plan: for example, stopping to aim, collecting from a fixed spot, collecting loose elements, placing into a small opening. PARK and LEAVE don't count. A line-up done by software counts as zero only if the concept names the sensor and includes it in its parts.

| Hand line-ups | 0 or 1 | 2 | 3 | 4 | 5 | 6 or more |
|---|---|---|---|---|---|---|
| Starting score | 5 | 4 | 3 | 2 | 1 | 0 |

Then take off 1 (once) if any hand line-up must be closer than 1 in. with nothing to guide it, such as a wall, hard stop or funnel. Not below 0. Then multiply by the scoring share.

The team calls itself competitive (brief-02). Driver skill and practice time are not measured.

### C7: can this team build it

Add up:

- each moving assembly the team has to build, other than the drive base. Count it whether it is designed from scratch or copied from anyone's guide
- each software feature that relies on a sensor (aiming, localisation, element detection, and so on)
- each kind of bought part not in `parts.csv`, leaving out control, power and wiring parts that every robot needs

| New things | 0 to 2 | 3 or 4 | 5 or 6 | 7 or 8 | 9 or 10 | 11 or more |
|---|---|---|---|---|---|---|
| Starting score | 5 | 4 | 3 | 2 | 1 | 0 |

Then multiply by the scoring share.

## 4. Who scores it

No agent that designed a concept scores any part of it. Scoring runs get the concept file, this scorecard, the game folder, `brief.jsonl` and `parts.csv`. They don't get `notes.md` or other reviews.

| Criterion | Who |
|---|---|
| C1 to C4, and the scoring share | `match-modeler` writes the model files (one run covering all concepts together); `scripts/match_model.py` gives the numbers |
| C5, C6, C7 before the share | `drive-coach`, one fresh run per concept, showing each count item by item |
| Sums, the share, totals and ties | Arithmetic from the tables above, done by the main session and shown to the coach |

**Model files, per concept,** in `designs/<concept>/analysis/`:

1. `match_model.json`: used for C1, C2 and the scoring share.
2. `match_model_badday.json`: the same, with each robot and driver value's `mid` set to its `low` (`speed`, `park_ok`, `collect`, `lineup`, `shoot`, `hit`, `npick`, `place`, `place_ok`, and any like them). C3 is its middle-case total.
3. `match_model_heavy.json`: the same as file 1, with the `mid` of `first` set to 15 and of `later` set to 21. C4 counts the TIPS in its middle case.

**Same assumptions for every concept:**

- Start from the values in `match_model.json` and the ranges in `gaps.md`.
- A concept's own claimed speeds, times and success rates are not used unless they were measured.
- A value differs between concepts only if the concept does the action in a structurally different way. The modeler writes why, and gives every concept with the same feature the same value.
- Don't lower success rates for complexity. C5 counts that.
- The plan is the concept's middle-case plan. It is not re-planned for the two variants.
- The partner does nothing, as in the match model.

## 5. Baseline

The simplest robot: a drive base only. LEAVE, PARK in AUTO and at the end, and push POLLEN into the GARDEN. Points are from `match_model.md` (script output from **assumed** inputs; points values **sourced**). It scores 18.1 points in the middle case, so its scoring share is 0.

| Criterion | Value | Score | Weighted |
|---|---|---|---|
| C1 | 5.6 points from the GARDEN | 0 | 0 |
| C2 | no TIPS; LEAVE and both PARKs (13 of 13) | 1 | 6 |
| C3 | 14.2 points (its low case; it has no HIVE values) | 0 | 0 |
| C4 | 0 TIPS | 0 | 0 |
| C5 | 0 powered functions: 5, times share 0 | 0 | 0 |
| C6 | 1 kind of line-up: 5, times share 0 | 0 | 0 |
| C7 | 0 new things: 5, times share 0 | 0 | 0 |
| **Total** | | | **6** |

**A concept is out unless its total is more than 12** (the baseline plus the tie margin) **and its middle-case total is above 18.1 points.**

## 6. Benchmark: the vendor's starter robot

The brief does not name a robot to measure against; it only says the team owns the v3.1 starter bot kit (brief-06). `CLAUDE.md` says to use a vendor's starter robot as a yardstick, so this table is here. **It is not scored and is not a gate. Looking like the starter robot earns nothing.**

| Measure | Concept | Starter robot | Source needed for the starter robot |
|---|---|---|---|
| Expected points, middle case | | | Its build guide (vendor page), then the same model and assumptions as section 4 |
| Bad-day points | | | Same |
| Cost of bought parts | | | Vendor price pages, with the date read. Price every part at list price, owned or not, for both robots |
| New money for this team | | | The same prices, only for parts not in `parts.csv` |
| Number of bought parts | | | Vendor's bill of materials for the robot (pieces, not packs) |
| Motors and servos | | | Vendor's build guide |

`inventory/kits/rev-ftc-starter-v3.1.csv` lists what is in the kit, not what the built robot uses, so the blanks stay blank. No file read for this scorecard says which game the v3.1 starter robot was designed for. Confirm that from the vendor before comparing points.

## 7. Close calls

Totals **6 points or less apart are a tie.** Two scorers can differ by one on each of C5, C6 and C7, which is at most 6 points.

Break a tie in this order, following the ranking order (score-84 to 87):

1. Higher C2 score.
2. Higher middle-case total points, if more than 5 points apart.
3. More TIPS in the middle case.
4. More AUTO points in the middle case.
5. The coach.

The ranking-point thresholds may change (score-69). If they do, the coach decides whether to reopen C2.

## Brief lines

- `prefer`: **none** in `brief.jsonl`.
- `unclear`: **none**.

## For the coach

**The two weights I'm least sure of:**

1. **C2 ranking-point actions, 30.** If you move 10 to C1 (C2 20, C1 25), points left in the CELL and FLOWERS count for more against TIPS, the baseline drops to 4 and the "out" line to 10.
2. **C5 reliability, 15.** If you move 10 to C2 (C5 5, C2 40), concepts that tip more with more moving parts gain on simpler ones. The baseline rises to 8, the tie margin falls to 4 and the "out" line stays 12.

**Also check before approving:**

- **TIPS matter in C2 and C4 (40 of the weight).** A concept that never tips can get little from either. That follows the goal, but it does lean toward robots that launch into the HIVE.
- **The scoring share** is my way of giving no credit for things a robot doesn't do. A concept under 55 middle-case points loses part of its C5, C6 and C7 scores.
- **The "out" line is low** now that the baseline is 6. The 18.1-point condition and the comparison between concepts do most of the work.
- **The bad day and heavy HIVE overlap with C1 and C2**, since a stronger scorer usually also does better under them.
- **Cost and part count** are reported (section 6) but not scored, because the brief doesn't ask for low cost. If it should count, add it to the brief as a `prefer` line before this is frozen.
- **Control, power and wiring parts** (robot controller, main switch, fuse, signs, wire) are not in `parts.csv`. Does the team have them? G3 assumes it can get them.
