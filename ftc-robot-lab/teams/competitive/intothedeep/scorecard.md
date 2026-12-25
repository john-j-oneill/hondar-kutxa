# INTO THE DEEP scorecard: competitive team

Written before any concept exists. It needs the coach's approval, and is frozen after that.

**Goal** (brief-01): reach the playoffs at the MN State Championship. Ranking points come only from winning or tying (score-23, 24), so expected points, the bad day and reliability carry 30 + 15 + 17 = 62 of the 100. The first tiebreaker is AUTO points (score-26), which the total does not show by itself, so it has its own small criterion (C4). The team is competitive (brief-02), so driving difficulty weighs little. The brief gives no budget, so cost is not scored.

## Gates

Pass or fail, before any scoring. A fixable fault goes back to the designer once.

| Gate | Passes if | Rule | Decided by |
|---|---|---|---|
| G1 Legality | verdict is not "illegal", and a "fixable" verdict has been fixed and rechecked. Includes control system, actuator and part types, wheels, launching and holding | R201, R501, R502, R503, R701, G410, G417 and the rest of the manual | `rules-inspector` |
| G2 Size | starts inside 18 x 18 x 18 in; every extension, including anything that rotates or slides, stays inside a 20 x 42 in box fixed to the chassis | R101, R104 | `check_concept.py`, then `rules-inspector` |
| G3 Counts | at most 8 motors and 12 servos; holds 1 | R503, G410 (`limits.json`) | `check_concept.py` |
| G4 Parts we can get | every part is owned (`parts.csv`), printed on the team's printer (brief-07, 08), or has a vendor source. The brief allows buying a camera, sensors and mecanum wheels (brief-09, 10). Unowned servos and motors need a datasheet that meets Tables 12-1 and 12-2 | R501, R502 | `check_concept.py` (source), `parts-researcher` price mode (can be bought) |
| G5 Brief `must` lines | there are none | - | - |
| G6 Can work | verdict is not "kill" | - | `mechanism-skeptic` |

## Scores

Each is 0 to 5. Total = sum of weight x score / 5 (`scripts/score.py`).

| | Criterion | Weight | Scored by |
|---|---|---|---|
| C1 | Expected match points | 30 | `match-modeler`, scorecard mode |
| C2 | Bad day | 15 | `match-modeler`, scorecard mode |
| C3 | One big unknown goes wrong | 10 | `match-modeler`, scorecard mode |
| C4 | AUTO tiebreaker | 8 | `match-modeler`, scorecard mode |
| C5 | Reliability (shared) | 17 | `drive-coach` |
| C6 | Driving load (shared) | 8 | `drive-coach` |
| C7 | Can this team build it | 12 | `drive-coach` |

No concept's designer scores anything. C1 to C4 use `action_values.json`, the same route method, and `scripts/match_model.py`, for the plan in `concept.md`. A concept's own speed or success claims don't count. The partner does nothing.

**Shared criteria.** C5 and C6 are multiplied by the concept's share, so a robot gets no credit for the reliability or easy driving of things it does not do: share = the smaller of 1 and (C1's middle total / 120). The main session puts `"shared": ["C5", "C6"]` and each share (2 decimals) in `scores.json`.

## Anchors

### C1 Expected match points: middle-case total

| 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| under 40 | 40 to under 65 | 65 to under 90 | 90 to under 115 | 115 to under 140 | 140 or more |

0 is about the pushing robot. 3 is about two thirds of the strong match in `match_model.md`. 5 is close to that strong match or above it.

### C2 Bad day: low-case total

The low case takes every low value at once, and counts AUTO pieces once.

| 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| under 25 | 25 to under 37 | 37 to under 49 | 49 to under 61 | 61 to under 73 | 73 or more |

### C3 One big unknown goes wrong: lowest of five middle-case totals

Each variant changes only the parameters listed, starting from the middle case. The plan is not rewritten. Time-limited piece counts recalculate as the formulas do.

| Variant | gaps.md | Change |
|---|---|---|
| V1 AUTO counts once | 1 | `auto_counts` = 1 |
| V2 HUMAN PLAYER slow | 2 | `hp_s` = 10, `early_clip` = 0 |
| V3 SPECIMENS hard to clip | 6 | `ch_ok` and `hang_s` at low |
| V4 SUBMERSIBLE won't take a hanging robot | 3 | success of every LEVEL 2 and LEVEL 3 climb, and any fallback to LEVEL 2, = 0; LEVEL 1 stays if the robot can touch the RUNG |
| V5 SAMPLES and the pile hard to handle | 5, 9 | `collect_floor_s`, `collect_wall_s`, `collect_sub_s`, `basket_ok` at low |

If a concept names these quantities differently, the matching parameter changes. A concept that depends on powered holding already pays for that in the middle case (`powered_hold` = 0).

| 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| under 35 | 35 to under 55 | 55 to under 75 | 75 to under 95 | 95 to under 115 | 115 or more |

### C4 AUTO tiebreaker: AUTO-period points, counted once, middle case

The second count at the end of TELEOP is left out here, because the tiebreaker is AUTO points.

| 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| under 12 | 12 to under 16 | 16 to under 20 | 20 to under 24 | 24 to under 28 | 28 or more |

### C5 Reliability: R = a + b + d (lower is better)

Count on the scoring cycle that has the highest R among the cycles in the concept's plan, climb included.

- **a** Hand-overs: each time a game piece passes from one part of the robot to another. Picking it up and the final release don't count.
- **b** One-time changes: each thing that must unfold, latch, shift or change mode once in the match for the plan to work. Count each once.
- **d** Stuck points: each place on the piece's path, or step of the climb, where `concept.md` gives no way for the driver to clear or undo it without touching the robot.

| Score | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| R | 0 to 2 | 3 | 4 or 5 | 6 or 7 | 8 or 9 | 10 or more |

So 5 is at most two risky steps, 3 is four or five, and 0 is ten or more.

### C6 Driving load: D = commands + lineups (lower is better)

Count on the TELEOP cycle used most often in the plan. Joystick driving itself is not counted.

- **Commands:** each separate button press or manual mechanism adjustment the driver or operator makes in one cycle. A software sequence started by one press counts as 1.
- **Lineups:** each time the robot must be placed by eye, with no sensor, software assist or physical locator described in the concept (pickup and scoring each count).

| Score | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| D | 0 to 2 | 3 or 4 | 5 or 6 | 7 or 8 | 9 or 10 | 11 or more |

### C7 Can this team build it: B (lower is better)

- 1 for each separately powered motion other than driving (motors or servos working together on one motion count once; from `concept.json`).
- 1 if parts the team prints carry the robot's own weight.
- 1 if any part it needs is marked "needs part number".

| Score before the hub mark | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| B | 0 to 2 | 3 | 4 or 5 | 6 or 7 | 8 or 9 | 10 or more |

**Hub mark (brief-12):** take 1 off (not below 0) if the robot needs an Expansion Hub added to its robot controller. It is worth 2.4 total points. Needing none keeps the full score. Port counts are not in the facts: until a datasheet is checked, assume (not sourced) that one controller drives 4 motors and 6 servos, and more than that needs the added hub.

## Baseline

The pushing robot of `match_model_simple.json`: drive base and flat bumpers, no mechanism.

| | Number | Score | Weighted |
|---|---|---|---|
| C1 | 32.9 | 0 | 0 |
| C2 | 22.3 | 0 | 0 |
| C3 | 24.9 (V1) | 0 | 0 |
| C4 | 10.8 | 0 | 0 |
| C5 | R = 0; share 0.27 | 5 x 0.27 = 1.4 | 4.8 |
| C6 | D = 2 (two lineups); share 0.27 | 5 x 0.27 = 1.4 | 2.2 |
| C7 | B = 0, no added hub | 5 | 12.0 |
| **Total** | | | **19.0** |

A concept whose total is not above 19.0 is out.

## Close calls

Totals **6 points or less** apart are a tie (one step on the heaviest criterion). Break it in this order:

1. Higher low-case total (C2's number, not its band).
2. Lower R (C5).
3. The coach chooses.

For any C1 to C4 number within 3 points of a band edge, `scores_model.md` says so, and the main session shows in `what_if` how the total moves with the next band.

## For the coach

**The two weights I'm least sure of**

- **C5 reliability, 17.** It is a count of risky steps, not a measured success rate, because every concept gets the same success values in the model. At 10, with the 7 moved to C1, a robot that does more jobs with more hand-overs gains on a simpler one: up to 7 total points from C5's side alone, enough to turn a tie into a win.
- **C4 AUTO tiebreaker, 8.** AUTO points are already inside C1, so this counts them a second time on purpose. It matters only when teams are level on ranking score. At 0, with the 8 moved to C1, a weak-AUTO concept can lose up to 8 points less. If official scoring counts AUTO pieces only once (gaps 1), AUTO is worth less in matches and this weight is the first to question.

**Questions**

- Is there a budget? None is in the brief, so cost is not scored.
- Which robot controller will you use: a Control Hub, or a listed phone with an Expansion Hub? No controller is in the parts list. With a phone, every robot has one Expansion Hub already, and I read brief-12 as being about a second one. Is that what you meant?
- Partner fit (whether another team would want this robot beside theirs) is not scored, because the model assumes the partner does nothing. Should it be?
- The brief has no `must` or `unclear` lines.
