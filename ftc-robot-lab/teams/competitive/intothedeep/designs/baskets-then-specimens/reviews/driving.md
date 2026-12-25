# Drive coach review: baskets-then-specimens

These are opinions from reading the concept. Nothing was built or driven.

The basket end is good. Two rear corners on two walls is a line-up a 12-year-old can do, and G425 makes it a MAJOR FOUL for an opponent to touch you while either robot has any part in your NET ZONE. The trouble is everything needed to get a piece there, and the hang.

## Objections, worst first

**1. The hand-over sits in every HIGH score. (test it)** Two claws each hold 1 in of a 3.5 in piece with a hollow, X-shaped section. The intake claw arrives on a belt slide and three servos, so a bumped or sagging intake presents the piece crooked. From the station you see the arm close, the piece stay behind or hang skewed, and the driver press "undo" again and again. About nine things must work in a row for one basket: reach and yaw, grab, colour check, clear the barrier, flip, hand over, lift, back in, drop. Test: two printed claws, the intake one on a loose slide, 50 tries with scuffed pieces and the claw set 5 degrees off.

**2. Picking from the SUBMERSIBLE is by eye, at the far end of the robot. (hunch)** The driver sets reach and yaw from across the field to catch a 1.5 in width in a pile. The height is fixed, so a piece lying on another is awkward. Opponents reach into the same space, which the rules expect, and a knock lands on printed wrist brackets. You see short stabs, an empty claw, a wrong colour spat out, and the clock running. Fix between matches needs spare wrist and claw assemblies, pre-built.

**3. The hang will take the three weeks. (test it)** Two hooks 12.5 in apart must both catch. At 5 degrees off, one pad touches about 1 in before the other; pushing on the RUNG should square it, but nothing tells the driver that both caught. The slides then carry the robot in bending with no rating, through two belts, couplers and a cross shaft that have no part numbers. The concept gives no way to back out of a bad catch, stop a crooked pull or release the pawl. You see one corner lift, the robot twist, and 10 seconds left. Test: two pipes at 20 and 36 in, ballasted chassis, 20 approaches at 0 and 5 degrees.

**4. The CHAMBER has no line-up aid. (test it)** Backing until the CLIP seats only works if the robot is square and the CLIP is the right way round. A HUMAN PLAYER who lays it backwards, or a driver 5 degrees off, gives a half-seated CLIP that leaves with the robot or falls. No rule protects you there except the pin count and G424. Pushing the rear against something is the obvious cure, and the LOW CHAMBER pipe is only 1.2 in behind: ask whether a bumper could use it. Test: claw on a test cart, real CLIP, 20 pushes at 0 and 5 degrees.

**5. The basket drop has 1 in of slack, with the mast up. (hunch)** The concept's own rates fall from 0.98 to 0.40-0.72 when 1 in short. The lift rises while driving, the crossbar passes 1.4 in from the lip, and no lift homing switch is described. After a hard hit or a skipped belt tooth you see the arm clip the basket or drop onto the rim. Add a switch at the bottom of the lift and check the belts every match.

## Counts for scorecard.md

**C5 Reliability.** The highest R is the climb.

| Cycle | a hand-overs | b one-time changes | d stuck points | R |
|---|---|---|---|---|
| Basket or chamber | 1 (intake claw to arm claw) | 1 (pawl engages) | 0 (each path step has a clear) | 2 |
| Climb | 0 | 1 (pawl engages) | 3 (hooks catching the RUNG; the pull; the pawl latched: no clear or undo given) | 4 |

R = 4, so **C5 = 3** (before the share).

**C6 Driving load.** The model uses 5 basket and 5 chamber cycles in TELEOP, a tie, so both are counted.

| Cycle | Commands | Lineups by eye | D |
|---|---|---|---|
| Basket | reach, yaw, grab, release = 4 | pickup = 1 (the corner is a physical locator) | 5 |
| Chamber | reach, yaw, grab, score = 4 | pickup, CHAMBER = 2 | 6 |

D = 5 or 6, so **C6 = 3** (before the share). The three own-SAMPLE chamber cycles also need a trip to drop the SAMPLE first, which is not counted here.

**C7 Can this team build it.**

| Item | B |
|---|---|
| Powered motions: lift and climb, intake slide, intake pitch, intake yaw, intake claw, arm pivot, arm wrist, arm claw, ratchet pawl | 9 |
| Printed parts carry the robot's weight (lift base brackets, ratchet and pawl) | 1 |
| Parts marked "needs part number" | 1 |
| **B** | **11** |

B = 11 gives 0. It needs an added Expansion Hub, but the score cannot go below 0. **C7 = 0.**

## Result

- **Scores:** C5 = 3, C6 = 3, C7 = 0
- **Verdict:** fix. Prove the hand-over first, and make the LEVEL 2 hang something to add only once the scoring cycle is reliable.
- **What dies first:** the claw-to-claw hand-over, on a scuffed piece held slightly crooked after the intake has taken a knock.
- **What I'd steal from this:** backing both rear corners into the two walls to place the drop over the HIGH BASKET, inside the protected NET ZONE.
