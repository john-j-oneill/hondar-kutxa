# Drive coach review: baskets-then-specimens (revised concept)

Opinions from `concept.json`, `concept.md`, `layout.md` and the sketch. Nothing was built or driven.

## The earlier five

| Earlier objection | Now |
|---|---|
| Claw-to-claw hand-over | **Changed, not gone.** The tray removes the two-claw overlap and the chamber no longer needs a hand-over, but each basket SAMPLE now changes holder twice (objection 2). |
| Pickup by eye | **Stands.** High collect helps on a pile (objection 4). |
| Hang | **Mostly fixed.** Hook sensors, hold-to-run, back-out and lower. Slide bending is still untested (objection 5). |
| CHAMBER line-up | **Fixed for driving.** Two pads that rumble, and the lift does the push. The CLIP fit is still unknown. |
| Basket slack, homing | **Mostly fixed.** Limit switch, corner bumpers, more height over the lip. 1 in short is still poor, and the taller lift brings objection 3. |

## Objections now, worst first

**1. As laid out, it does not pass sizing and barely goes together. (confident, on assumed part sizes)** `layout.md` has the start 20.09 in long against a limit of 18; `concept.md` says 17.45. Moving the intake back hits a lift motor. Other fits are 0.001 to 0.035 in, the intake pitch servo touches the arm sprocket, and motor plugs have 0.07 in. You see students filing brackets in week three, and after one hard hit something rubs with no room to bend it back. Redo the layout with working gaps before printing.

**2. The tray hand-over is in every basket. (test it)** A slide claw sets a 3.5 in piece in a V, then an arm on a chain picks it out, with 0.03 in beside the claw servo. A sagging slide or a scuffed piece lands it skewed. You see the arm come down on a crooked piece, lift nothing, and the driver press Undo. Undo "reverses the last step"; say what it does with a wedged piece. Test: tray and both claws, arm on its real chain, slide claw set 5 degrees and 0.25 in off, 50 tries.

**3. It can tip with the lift up. (test it)** The concept gives 0.27 g braking while reversing. That is the move into the BASKET. The acceleration cap limits the sticks, not a bumper hitting the wall fast, a stick released on a low battery, or a shove on the way in. You see the mast nod, then the robot on its back. Test: ballasted chassis with a weighted pole, 20 fast arrivals at the corner.

**4. Picking from the SUBMERSIBLE is still by eye. (hunch)** Driver 2 sets reach and yaw from across the field, at the end of a single slide carried right of centre. You see short stabs and empty claws while the clock runs.

**5. The hang rests on slides with no bending rating. (test it)** The figure is 16 Nm, 27 worst case. The D-pad override lets Pull run without both hook sensors, so agree who may press it. After the match two people must lift about 14 kg off the hooks. Build it last, as planned. Test: the concept's own board and two-pipe tests.

## Counts for scorecard.md

**C5 Reliability: R = a + b + d.** Highest R is the basket cycle.

| Cycle | a Hand-overs | b One-time changes | d Stuck points | R |
|---|---|---|---|---|
| Basket | 2: intake claw to tray; tray to arm claw | 1: the ratchet pawl latches | 0 | 3 |
| Chamber | 0 (wall to arm claw is picking it up) | 1: the pawl | 0 | 1 |
| Climb | 0 | 1: the pawl | 0: raise and back in (release, Hang raise, drive off); Pull (release stops); latched (Lower) | 1 |

d: every step on the piece's path has an entry under Jam. Lifting the robot off after the match is not counted. **R = 3, C5 = 4** (before the share).

**C6 Driving load: D = commands + lineups.** The model has 5 basket and 5 chamber cycles in TELEOP, a tie. I count the heavier one, the basket.

| Cycle | Commands | Lineups | D |
|---|---|---|---|
| Basket (counted) | 6: intake reach; claw yaw; Collect; Hand-over; High basket; Claw | 1: pickup. Scoring has the corner bumpers | 7 |
| Chamber (for comparison) | 4: Wall; Claw; Chamber; Score | 1: wall pickup, side to side. Scoring has the pads | 5 |

**D = 7, C6 = 2** (before the share). If the tie is settled for the chamber, D = 5 and C6 = 3.

**C7 Can this team build it: B.**

| scorecard.md item | Counted | B |
|---|---|---|
| 1 for each separately powered motion other than driving (motors or servos working together on one motion count once; from `concept.json`) | lift and climb; arm pivot; intake slide; intake pitch; intake yaw; intake claw; arm wrist; arm claw; lift ratchet pawl | 9 |
| 1 if parts the team prints carry the robot's own weight | lift base brackets; ratchet wheel and pawl | 1 |
| 1 if any part it needs is marked "needs part number" | long cables for the arm motor and 4 sensors, and a cable guide | 1 |

**B = 11**, score 0 before the hub mark. **Hub mark:** it needs an added Expansion Hub (8 motors), but the score cannot go below 0. **C7 = 0.**

## Result

- **Scores:** C5 = 4, C6 = 2, C7 = 0
- **Verdict:** fix. Make the layout start inside 18 in with real gaps, then prove the tray.
- **What dies first:** the packaging, which as laid out is 2 in too long to pass inspection.
- **What I'd steal from this:** the two touch pads that rumble when the robot is square on the CHAMBER, with the lift doing the push.
