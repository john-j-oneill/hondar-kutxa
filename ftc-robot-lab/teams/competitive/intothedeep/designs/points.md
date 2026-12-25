# Points by concept: INTO THE DEEP, competitive team

Made by `scripts/match_model.py` from each concept's `analysis/match_model.json` (main) and `match_model_level2.json` (alternative), with the shared values of `action_values.json`.

**Every total is an average over many matches** (points times chance of success), not one match's score. For scale, one real match of the simplest robot can score from **0 to 38**. The partner does nothing, and no plan needs one. The alliance gets no free points, so nothing is subtracted. Point values are sourced; times, distances and success rates are assumed.

## All concepts

"AUTO once" counts pieces scored in AUTO one time only (gap 1). The low case already does.

| Concept | Case | Climb | Low | Middle | High | Middle, AUTO once | High, AUTO once | AUTO-period points, once (low / mid / high) | Climb points (mid) |
|---|---|---|---|---|---|---|---|---|---|
| baskets-then-specimens | main | LEVEL 2 | 76.2 | 146.6 | 207.0 | 120.2 | 177.5 | 18.0 / 29.1 / 32.4 | 12.8 |
| yellow-basket-runner | main | LEVEL 3 | 68.3 | 141.5 | 203.7 | 115.1 | 174.2 | 18.0 / 29.1 / 32.4 | 21.6 |
| yellow-basket-runner | alternative | LEVEL 2 | 67.0 | 139.9 | 198.9 | 113.5 | 169.4 | 18.0 / 29.1 / 32.4 | 12.8 |
| specimen-chamber-first | main | LEVEL 3 | 58.3 | 107.4 | 177.4 | 99.9 | 168.6 | 8.2 / 10.3 / 11.8 | 21.6 |
| specimen-chamber-first | alternative | LEVEL 2 | 53.8 | 107.1 | 165.0 | 99.6 | 156.2 | 8.2 / 10.3 / 11.8 | 12.8 |
| known-spots-only | main | LEVEL 3 | 78.1 | 133.6 | 146.0 | 107.2 | 116.5 | 18.0 / 29.1 / 32.4 | 21.6 |
| known-spots-only | alternative | LEVEL 2 | 77.7 | 124.8 | 133.5 | 98.4 | 104.0 | 18.0 / 29.1 / 32.4 | 12.8 |
| simplest robot | baseline | none | 22.3 | 32.9 | 36.6 | 24.9 | 25.8 | 7.9 / 10.9 / 13.8 | 0.0 |

baskets-then-specimens has no LEVEL 3 alternative: its hooks reach LEVEL 2 only, and `concept.md` says LEVEL 3 needs a second hook mechanism that is not designed.

## Pieces in the middle case

| Concept | AUTO | TELEOP, in order | Seconds used (AUTO of 30, TELEOP of 120) |
|---|---|---|---|
| baskets-then-specimens | 4 yellow to HIGH BASKET, LEVEL 1 | 2 off-field SPECIMENS, 3 SPIKE MARK SPECIMENS, 1 neutral to basket, 4 SUBMERSIBLE yellow to basket, LEVEL 2 | 25.9, 111.4 |
| yellow-basket-runner (main) | 4 yellow to HIGH BASKET, LEVEL 1 | 1 neutral to basket, 8 SUBMERSIBLE yellow (9 with LEVEL 2), climb | 25.9, 111.1 |
| specimen-chamber-first (main) | preload SPECIMEN to HIGH CHAMBER, PARK | 1 off-field SPECIMEN, 3 SPIKE MARK SPECIMENS, 4 SUBMERSIBLE own-colour SPECIMENS (5 with LEVEL 2), climb | 6.0, 108.6 |
| known-spots-only (main) | 4 yellow to HIGH BASKET, LEVEL 1 | 2 off-field SPECIMENS, 3 SPIKE MARK SPECIMENS, 1 neutral to basket, retries, climb | 25.9, 79.2 |

The robot holds one SAMPLE or SPECIMEN at every step.

## The plan used for each

- **All.** The same shared times, poses and route method. Own SPIKE MARK SPECIMENS are delivered to the OBSERVATION ZONE, clipped by the HUMAN PLAYER and collected there. A climb starts from where the last piece leaves the robot (60 in from the basket, 41 in from the chamber). Every climb pays the shared latch time, because every hold must work unpowered.
- **baskets-then-specimens.** As `concept.md`, with the TELEOP order from `strategies.md`, which `concept.md` does not state. The LEVEL 2 climb replaces the LEVEL 3 in that strategy.
- **yellow-basket-runner.** Yellow only. Any SPIKE MARK SAMPLE left from AUTO (one in the low case), then the second neutral, then the SUBMERSIBLE. A failed LEVEL 3 can end at LEVEL 2. Pieces past a full basket score LOW (low case only).
- **specimen-chamber-first.** AUTO only hangs the preload and parks, leaving one off-field alliance SAMPLE for TELEOP. SUBMERSIBLE pieces are picked from the chamber pose with the intake reaching under the LOW CHAMBER, so there is no drive to the barrier.
- **known-spots-only.** No SUBMERSIBLE. Spare time retries each missed TELEOP piece once, as the concept says: a SPECIMEN is re-hung, a SAMPLE that missed the NET ZONE is picked up and dropped again. The retry step is not a shared action; it is built from shared times and rates.

## Hit rates from `scripts/flight.py`

A BASKET shot succeeds at the smaller of the shared rate (`basket_ok`, `auto_ok`) and the concept's hit rate. This is my reading of "in place of the aim part": the shared values have no separate aim share. OBSERVATION ZONE drop rates multiply the delivered SPECIMENS.

| Concept | HIGH BASKET hit rate (low / mid / high) | Condition |
|---|---|---|
| baskets-then-specimens | 0.98 / 0.98 / 0.98 | both rear corners on the walls |
| yellow-basket-runner | 0.99 / 0.99 / 0.99 | held on an AprilTag |
| known-spots-only | 0.98 / 0.98 / 0.98 | both front stubs on the walls |
| specimen-chamber-first | none | scores no SAMPLES |

At these positions aim does not lower any total. The hit rates leave out bounce and tumble.

## Checks on my choices (low / middle / high totals, not saved as alternatives)

| Check | Totals |
|---|---|
| baskets-then-specimens, basket success = shared rate x hit rate | 75.6 / 145.1 / 204.7 |
| yellow-basket-runner, the same | 67.8 / 140.5 / 202.3 |
| known-spots-only, the same | 77.6 / 132.6 / 145.0 |
| yellow-basket-runner, basket aimed by odometry only (0.50 / 0.82 / 0.99) | 51.5 / 137.7 / 203.7 |
| known-spots-only, without the retry step | 74.3 / 126.7 / 142.6 |
| specimen-chamber-first, driving round to the barrier as the shared row does | 58.3 / 107.4 / 168.1 |

## What a concept can't do that its plan needs

- **baskets-then-specimens:** LEVEL 3, which its strategy in `strategies.md` names. The 1 in position tolerance also matters: 1 in short of the walls gives 0.40 / 0.60 / 0.72.
- **yellow-basket-runner:** nothing missing for the plan modelled. It relies on the AprilTag hold at the basket (see the odometry check), and it cannot score SPECIMENS.
- **specimen-chamber-first:** nothing missing for the plan modelled. It cannot score in a BASKET. The pick from the chamber pose assumes enough own-colour pieces lie within the intake's reach (up to 10 in the high case), which is untested.
- **known-spots-only:** it runs out of pieces. It leaves about 41 s of TELEOP unused in the middle case and about 69 s in the high case (120 s less the seconds used).
