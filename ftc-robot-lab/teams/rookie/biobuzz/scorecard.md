# Scorecard: rookie team, BIOBUZZ

Written before any concept existed. **Draft until the coach approves it. After that it is frozen.**

Total = sum of (weight x score / 5), out of 100.

The brief's goals are one solid way to score, not just moving or parking (brief-03), in the ballpark of the REV kitbot (brief-02). So:

- "Solid" puts 45 of the 100 points on the bad day, the unknown and reliability.
- "In the ballpark" means expected points stop earning credit at the yardstick.
- "Rookie team" (brief-01) gives weight to driving and building.
- The brief names no wins or ranking points, so neither is scored.

## What each concept must state

A missing item makes that gate or criterion fail or score 0.

- Each scoring action, and its match plan in order, including the last TIP or ending if any.
- The path of a scoring element from field to scored, step by step, and how each jam is cleared.
- What the driver must do by hand and judgment in one cycle.
- Every motor, servo and sensor, and every software feature the claimed points need.
- A parts list: each part marked bought or printed; bought parts with vendor part number, quantity, price and page.
- Starting size and largest size.
- For each major mechanism, where the design came from.

## 1. Gates

Pass or fail, checked before scoring. "Unclear" goes to the coach and is not a pass.

| Gate | Pass if | Rule | Who decides |
|---|---|---|---|
| G1 Legal | No rule broken by the robot or its match plan | R101, R301, R503, R801, game rules | `rules-inspector` |
| G2 Size | Starts within 18 x 18 x 18 in; stays within 18 x 24 x 29 in, limited physically | R102, R105, G416 | `rules-inspector` |
| G3 Parts we can get | Every bought part has a vendor part number and page, and is allowed where the manual lists allowed parts | R501, R601, R603, R701 and related | `inventory-clerk` |
| G4 Motors | 4 or fewer on the whole robot | brief-04 | `inventory-clerk` |
| G5 Servos | 4 or fewer on the whole robot | brief-05 | `inventory-clerk` |

- No script checks these yet. If one is written, it decides instead.
- `parts.csv` is empty, so no gate asks what the team already owns.
- A concept that uses a bought StarterBot mechanism is "unclear" on G1 until someone confirms it is an official StarterBot (R301).

## 2. Criteria, weights and anchors

| # | Criterion | Weight | Brief |
|---|---|---|---|
| C1 | Expected points | 25 | brief-02, brief-03 |
| C2 | Bad-day result | 20 | brief-03 |
| C3 | If the biggest unknown goes wrong | 10 | brief-03 |
| C4 | Reliability of the scoring action | 15 | brief-03 |
| C5 | Driving difficulty | 10 | brief-01 |
| C6 | Can this team build it | 10 | brief-01 |
| C7 | Team's wishes: printed, own design, leaner than the kitbot | 10 | brief-06, brief-08, brief-09 |

### Rules for every concept's numbers

- All concepts use `match_model.json`'s shared values (all **assumed**) for drive speed, collect, line-up, launch, success rates and field unknowns.
- A concept may differ only in structure: what it does, how many it holds, how far it travels, what runs in AUTO.
- An action the model lacks gets low, mid and high values set once, then used for every concept with that action.
- A concept's own claim replaces a shared value only after a measured test. The same test result then applies to every concept it fits.
- "Yardstick" below means the model's launch-only full robot. It is **not** a measurement of the kitbot.

### C1 Expected points (mid-case total)

| Score | Mid-case total |
|---|---|
| 0 | 10.3 or less (simplest robot) |
| 1 | over 10.3, under 20 |
| 2 | 20 to under 30 |
| 3 | 30 to under 40 |
| 4 | 40 to under 48.8 |
| 5 | 48.8 or more (yardstick) |

### C2 Bad-day result

The total with robot and driver values at **low** and field unknowns at **mid**. Robot and driver values are success rates, speeds, times and distances. Field unknowns are tested in C3, so they are not counted twice.

| Score | Bad-day total |
|---|---|
| 0 | 7.7 or less (simplest robot) |
| 1 | over 7.7, under 13 |
| 2 | 13 to under 18 |
| 3 | 18 to under 22 |
| 4 | 22 to under 24.9 |
| 5 | 24.9 or more (yardstick) |

The 24.9 and 7.7 were checked with `scripts/match_model.py`.

### C3 If the biggest unknown goes wrong

Set one field unknown to **low** and everything else to mid. Field unknowns are balls per TIP (`first_need` and `later_extra` together), the wait and switch after a TIP, and any unknown an added action depends on, such as the opponent removing balls. Use whichever hurts that concept most.

Share kept = (wrong-way total - 10.3) / (mid total - 10.3).

| Score | Share kept |
|---|---|
| 0 | under 0.25, or mid total less than 5 above 10.3 |
| 1 | 0.25 to under 0.40 |
| 2 | 0.40 to under 0.55 |
| 3 | 0.55 to under 0.70 |
| 4 | 0.70 to under 0.85 |
| 5 | 0.85 or more |

The yardstick keeps 0.74 (38.8 against 48.8), so it scores 4.

### C4 Reliability of the scoring action

This covers failures the points model does not: jams, stuck elements and breakage. It does not cover misses.

Count **hand-offs**: each place an element passes from one surface or moving part to another, from the field until it is scored. Count **traps**: places an element or the robot can stick that the driver cannot clear from the drive station.

| Score | What it looks like |
|---|---|
| 0 | No scoring action beyond LEAVE and PARK; or 6 or more hand-offs; or 2 or more traps |
| 1 | 5 hand-offs, at most 1 trap |
| 2 | 4 hand-offs and 1 trap |
| 3 | 4 hand-offs and no trap; or 3 or fewer and 1 trap |
| 4 | 3 hand-offs, no trap |
| 5 | 2 or fewer hand-offs, no trap |

Then take off 1 (not below 0) if a part needed to score sticks out past the frame unguarded when it can be hit.

### C5 Driving difficulty

Count the judgments the driver makes in one scoring cycle:

1. Stop on a spot, within less than 6 in.
2. Aim a heading, within less than 10 degrees.
3. Time a release or action.
4. Choose a speed, height or angle.
5. Count elements held or scored.
6. Move to a different scoring spot as the field changes.

A judgment does not count if hardware or software does it. Software that does it counts in C6. The 6 in. and 10 degree limits are **assumed**; a concept claiming looser ones must say why.

| Score | Judgments |
|---|---|
| 0 | 5 or more, or no scoring action |
| 1 | 4 |
| 2 | 3 |
| 3 | 2 |
| 4 | 1 |
| 5 | 0 |

### C6 Can this team build it

Burden = moving assemblies besides the drive base (powered or not) + sensor-based software features the claimed points need (for example camera aiming, odometry, held wheel speed).

| Score | Burden |
|---|---|
| 0 | 6 or more |
| 1 | 5 |
| 2 | 4 |
| 3 | 3 |
| 4 | 2 |
| 5 | 1 or 0 |

### C7 Team's wishes (add the three parts)

| Part | 2 | 1 | 0 |
|---|---|---|---|
| **Printed** (brief-06): share of structure, brackets, hoods, guides and intake parts that are printed, by count; fasteners, wheels, shafts, bearings, motors and electronics left out | 80% or more | 50% to under 80% | under 50%, or no such parts |
| **Own design** (brief-08): major mechanisms taken from the kitbot's files or bought as its kit mechanisms | none | some, but not the scoring one | the scoring one |

| Part | 1 | 0 |
|---|---|---|
| **Leaner than the kitbot** (brief-09): cost of bought parts, both figures from vendor pages | below the kitbot's | equal or higher, or either figure unsourced |

So 0 is all three at 0, 3 is for example printed 2 + own design 1, and 5 is all three at full. Looking like the kitbot, or launching POLLEN as it does (brief-12, brief-13), costs nothing: only where the design came from matters. No score is given for looking different.

## 3. Who scores it

No one scores a concept they wrote or filled in the design of.

| Criteria | Scorer |
|---|---|
| C1, C2, C3 | `scripts/match_model.py`, on a model file that a fresh `match-modeler` run writes from the concept under the shared values. C2 and C3 need variant files with the values fixed as above |
| C4, C5, C6 | `drive-coach`, reporting the counted items as a list, not only the score |
| C7 | `inventory-clerk`, from the concept's parts list |

## 4. Baseline: the simplest robot

It only drives: LEAVE and both PARKS. It passes the gates if built legally with 4 or fewer motors and servos.

| Criterion | Basis | Score | Points |
|---|---|---|---|
| C1 | mid 10.3 | 0 | 0 |
| C2 | bad day 7.7 | 0 | 0 |
| C3 | nothing above 10.3 | 0 | 0 |
| C4 | no scoring action | 0 | 0 |
| C5 | no scoring action | 0 | 0 |
| C6 | burden 0 | 5 | 10 |
| C7 | own design 2, no printed mechanism parts, cost not compared | 2 | 4 |
| **Total** | | | **14** |

**A concept is out** unless its total is more than 19 (the baseline plus the tie margin) **and** its mid-case total is above 10.3. A concept with no way to score beyond LEAVE and PARK is out (brief-03).

## 5. Benchmark: the REV kitbot

Reported beside the total. Nothing here is scored except cost, through C7. The $250 and $1000 in the brief are examples only and are not used (brief-11).

| Measure | Concept | Kitbot | Source the kitbot figure needs |
|---|---|---|---|
| Expected points, low / mid / high | | | The kitbot's mechanism from REV's build guide, run through the same model. Measured match data, if the coach has it, is better |
| Cost of bought parts | | | REV's vendor page prices for the kitbot's full bill of materials |
| Number of bought parts | | | REV's kitbot bill of materials |
| Motors / servos | | | REV's kitbot bill of materials |

`inventory/kits/rev-ftc-starter-v3.1.csv` lists a REV starter kit, not the BIOBUZZ kitbot's parts, so it is not used to fill this table.

Compare like with like: state whether each cost includes the control system, battery and drive base.

## 6. Close calls

Totals **5 points or less apart are a tie** (one step on the heaviest criterion). Break it in this order:

1. Higher bad-day total.
2. Lower C6 burden.
3. Lower cost of bought parts.
4. The coach.

## For the coach

**The two weights I am least sure of**

- **C1 Expected points, 25.** If it drops to 15 and C4 rises to 25, a simple low-scoring robot could pass one that reaches the yardstick. If it rises to 35 (taken from C4 and C6), a harder robot with more points gains, and the team takes on more build and tuning risk.
- **C7 Team's wishes, 10.** If it drops to 5, printing and cost mostly decide ties. If it rises to 20, a cheaper, more printed concept could beat one that scores more reliably.

**To check before approving**

- The brief has no `unclear` lines. These readings are mine, so please confirm them:
  - "In the ballpark of the REV kitbot" (brief-02) is read as points near the yardstick, with no extra credit above it. It could also mean similar cost or complexity.
  - "3D print everything else if possible" (brief-06) is read as a wish, so it is not a gate.
  - "Own design" (brief-08) allows the same strategy as the kitbot, as long as its mechanisms are not copied.
- There is no budget in the brief. If there is one, add it as a gate.
- "Leaner than the kitbot" scores 0 for every concept until the kitbot's cost is sourced. Get that figure before concepts are scored.
- The C2, C4, C5 and C6 cut-offs are judgment calls (**assumed**). They have not been tried on a real concept.
- Balls per TIP is the largest unknown. A test there is worth more than any change to these weights.
