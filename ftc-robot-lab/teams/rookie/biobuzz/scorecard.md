# Scorecard: rookie team, BIOBUZZ

Written before any concept exists, against `brief.jsonl` brief-01 to brief-11. Frozen once the coach approves it. Weights and anchor cut-offs are **assumed** (judgment) unless a brief id is given.

## 1. Gates (pass or fail, before scoring)

| Gate | Rule | Who decides |
|---|---|---|
| Legal | Every manual rule the concept touches. Any **fail** is out. | `rules-inspector` |
| Size | R102: starts within 18 x 18 x 18 in (p.119). R105, G416: at most 18 x 24 x 29 in after the start, physically limited (p.120). The concept states its sizes. | `rules-inspector` |
| Parts we can get | Every bought part has a vendor page showing it can be bought, and is legal (R501, R503, R601, R603, R701). Every printed part fits the Bambu P2S (brief-08) by the maker's published build volume. | `parts-researcher` (availability, sizes), `rules-inspector` (legality) |
| brief-05 | At most 4 motors, all mechanisms together. | `rules-inspector` counts the actuator list (a script should replace this) |
| brief-06 | At most 4 servos, all mechanisms together. | Same |
| Beats the simplest robot | Mid-case total more than 2 points above 10.3, and scorecard total above the baseline's (section 5). | `scripts/match_model.py`, then the scorecard sum |

A `rules-inspector` answer of **risk** or **can't tell** is not a fail. The concept states the missing detail once and is checked again.

## 2. Scores

The goal is one meaningful way to score (brief-02), for a rookie team (brief-01). So scoring points and scoring them match after match carry the most together (A + B = 40). Building and driving it come next (F + E = 30). C and D check that the points hold up (15). Cost is 15: a strong wish, but cheapness is worth nothing on a robot that does not score.

Total = sum of weight x score / 5, out of 100.

| | Criterion | Weight | Serves |
|---|---|---|---|
| A | Scoring points, mid case | 20 | brief-02 |
| B | Scores match after match (hardware) | 20 | brief-02 |
| C | Bad day | 8 | brief-02 |
| D | The biggest unknown goes the wrong way | 7 | brief-02 |
| E | Driving difficulty for this team | 10 | brief-01 |
| F | This team can build it | 20 | brief-01, brief-03, brief-07 |
| G1 | Cost of motors and servos | 9 | brief-09, brief-04 |
| G2 | Cost of filament | 3 | brief-11, brief-04 |
| G3 | Shafts, bearings and other bought hardware | 3 | brief-10, brief-07 |

G1 to G3 are one cost criterion worth 15.

**No scoring action other than LEAVE and PARK means 0 on everything, A to G3.**

**Scoring points** = the script's total minus its LEAVE and PARK rows. Balls left at the end and NECTAR points given up are included.

### Same assumptions for every concept

- Shared values come from `match_model.json`, unchanged: speed, collect, line-up and launch times, success rates, parking and HIVE counts. A concept's own speed or accuracy claims are not used.
- A concept changes only what follows from its design: which action it does, how many pieces it holds (at most 4), and distances from `field.md`.
- Before any concept is scored, `match-modeler` writes one shared set of values for actions not yet modelled (FLOWER, GARDEN, NECTAR), starting from the times behind "Points per second" in `match_model.md`.
- Before any concept is scored, `parts-researcher` fixes one price list, one filament price per kg, one filament density and one print fill fraction, each with its source or marked assumed.

## 3. Anchors

### A. Scoring points, mid case (weight 20)

| 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 or less | above 0, under 10 | 10 to under 20 | 20 to under 30 | 30 to under 40 | 40 or more |

### B. Scores match after match (weight 20)

Count the **hardware steps** that must all work to score once: picking up, each hand-over of a piece from one part of the robot to another, and each placing or sending. Driving and aiming are in E. Hit rates are in the model.

| Score | Hardware steps |
|---|---|
| 5 | 1 or 2 |
| 4 | 3 |
| 3 | 4 |
| 2 | 5 |
| 1 | 6 or more |
| 0 | no scoring action |

Take off 1 (not below 0) if a likely jam cannot be cleared from the driver station. Name where it jams.

### C. Bad day (weight 8)

Run the **low** case with the HIVE counts (`first_need`, `later_extra`) held at **mid**, so they are not counted again in D. Score the share of mid-case scoring points that survives.

### D. The biggest unknown goes the wrong way (weight 7)

Run the **mid** case with only the bad event for the concept's action changed. Score the share of mid-case scoring points that survives.

| Action | Bad event |
|---|---|
| HIVE | `first_need` and `later_extra` at low: 15 balls for the first TIP, 21 for later ones (gap 1) |
| GARDEN | opponent removes half the balls (share **assumed**; removal allowed, score-45) |
| FLOWER or NECTAR | opponent takes away half of those points (share **assumed**; gaps 3, 4; score-37) |

A concept with two actions applies each event to its own points.

### Shares for C and D

| 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| under 10% | 10 to under 30% | 30 to under 50% | 50 to under 70% | 70 to under 85% | 85% or more |

If mid-case scoring points are under 10, C and D are capped at 2: keeping most of very little is not a good bad day.

### E. Driving difficulty (weight 10)

Count two things. **Aim room:** how far off the robot can be and still score, estimated the same way for all from `field.md` (half of target width minus piece width, and the heading error that allows at that distance). **Driver actions:** button presses or timed decisions per scoring attempt, beyond steering, including counting pieces.

| Score | Aim room | Driver actions |
|---|---|---|
| 5 | 6 in. and 15 degrees or more | 0 or 1 |
| 3 | about 3 in. and 8 degrees | 3 |
| 0 | 1 in. or 3 degrees or less, or no scoring action | 5 or more |

Score each column and take the lower. Values between rows score between.

### F. This team can build it (weight 20)

Estimated 2-hour practices for kids to assemble it, without programming, by this fixed table (all **assumed**):

| Item | Practices |
|---|---|
| Drive base with control system and wiring | 2.5 |
| Each powered moving assembly beyond the drive | 1 |
| Each unpowered assembly | 0.5 |
| Each step that cuts, drills or glues a made part instead of 3D printing it (brief-07) | 0.5 |

| Score | Estimate (brief-03 asks for about 4-5) |
|---|---|
| 5 | 5 or fewer |
| 4 | 5.5 |
| 3 | 6 |
| 2 | 6.5 or 7 |
| 1 | 7.5 or 8 |
| 0 | more than 8, or no scoring action |

### G. Cost (weight 15)

Counted: motors, servos, filament, shafts, bearings, and other bought hardware. **Not counted:** robot controller, battery and driver station (the brief does not mention them). Field items and game pieces are not counted either. `parts.csv` lists nothing, so nothing is treated as owned.

| Score | G1: motors and servos (brief-09: $250-350) | G2: filament (brief-11: $50-100) |
|---|---|---|
| 5 | $250 or less | $50 or less |
| 4 | over $250, to $300 | over $50, to $75 |
| 3 | over $300, to $350 | over $75, to $100 |
| 2 | over $350, to $425 | over $100, to $125 |
| 1 | over $425, to $550 | over $125, to $150 |
| 0 | over $550 | over $150 |

Filament = printed mass of all the concept's parts, including a rough allowance for supports and one spare of each part likely to break, at the shared price.

**G3: shafts, bearings and other hardware** (brief-10: "a few"; the counts are **assumed**)

| Score | Bought shafts plus bearings |
|---|---|
| 5 | 8 or fewer |
| 4 | 9 to 12 |
| 3 | 13 to 16 |
| 2 | 17 to 20 |
| 1 | 21 to 24 |
| 0 | more than 24 |

Take off 1 (not below 0) if a bought bearing is used where a skateboard bearing would fit (brief-10). Take off 1 if something is bought that could be printed (brief-07).

Always report the dollar sum of motors, servos and filament next to brief-04's $300-450.

## 4. Who scores

No agent scores a concept it designed. Each reviewer scores one concept per run, without the designer's notes or other reviews.

| Criterion | Who |
|---|---|
| A, C, D | `match-modeler` writes the concept's model file from the shared values; `scripts/match_model.py` computes; the bands are read off |
| B, E, F | `drive-coach`, showing its counts |
| G1 to G3 | `parts-researcher` lists parts, masses and prices with sources; a script adds them (not yet written) |

## 5. Baseline: the simplest robot

It drives: LEAVE and both PARKS. Script totals: 7.7 / 10.3 / 12.2 points (low / mid / high), averages over many matches (`match_model.md`).

| | A | B | C | D | E | F | G1 | G2 | G3 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| Score | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0 / 100** |

It has no scoring action beyond moving and parking, so it gets no credit for being reliable, easy to drive, easy to build or cheap. A concept that does not beat it is out (section 1).

## 6. Close calls

Totals **5 points or less** apart are a tie (one band on a weight-20 criterion is 4 points). Break it in this order:

1. Higher B.
2. Lower sum of motors, servos and filament (brief-04: the cheaper the better).
3. Fewer practices in F.
4. The coach decides.

## For the coach

**Unclear lines in the brief:** none are marked `unclear`.

**Check these before approving:**

- The cost score leaves out the robot controller, battery and driver station, because the brief does not mention them. They still have to be bought or owned.
- Wheels, fasteners, wiring and the power switch are not named in the brief either. They are not in the dollar figures; G3 only penalizes buying what could be printed.
- `parts.csv` is empty. If you own motors or servos, say so: this card prices all of them.

**The two weights I am least sure of:**

1. **Cost (15).** "The cheaper the better" could justify 25. If the extra 10 came from A, a cheaper robot that scores fewer points could overtake a dearer one that scores more: one motor-and-servo band would be worth 3 points and one points band only 2. At 5, cost would do little beyond breaking ties.
2. **F, build time (20).** brief-03 is a wish, not a limit. At 10, with the other 10 moved to A, a concept with one more powered assembly that scores a points band higher would clearly win. At 20, those two roughly cancel.

Also weak: D's "half the points" for GARDEN, FLOWER and NECTAR is a guess, while the HIVE event uses the range in `gaps.md`. This could tilt D for or against HIVE concepts.
