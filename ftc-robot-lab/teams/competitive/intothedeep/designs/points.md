# Points by concept: INTO THE DEEP, competitive team

Made by `scripts/match_model.py` from each concept's `analysis/match_model.json`, for the plan in `concept.md` as changed after review, with the shared values of `action_values.json`.

**Every total is an average over many matches** (points times chance of success), not one match's score. For scale, one real match of the simplest robot can score from **0 to 38**. The partner does nothing, and no plan needs one. The alliance gets no free points, so nothing is subtracted. Point values are sourced; times, distances and success rates are assumed.

## All concepts

"AUTO once" counts pieces scored in AUTO one time only (gap 1). The low case already does. All four plan LEVEL 2.

| Concept | Low | Middle | High | Middle, AUTO once | High, AUTO once | AUTO-period points, once (low / mid / high) | Climb points (mid) |
|---|---|---|---|---|---|---|---|
| baskets-then-specimens | 76.2 | 146.6 | 207.0 | 120.2 | 177.5 | 18.0 / 29.1 / 32.4 | 12.8 |
| yellow-basket-runner | 67.0 | 139.9 | 198.9 | 113.5 | 169.4 | 18.0 / 29.1 / 32.4 | 12.8 |
| specimen-chamber-first | 53.8 | 107.1 | 165.0 | 99.6 | 156.2 | 8.2 / 10.3 / 11.8 | 12.8 |
| known-spots-only | 77.7 | 124.8 | 133.5 | 98.4 | 104.0 | 18.0 / 29.1 / 32.4 | 12.8 |
| simplest robot (baseline, no climb) | 22.3 | 32.9 | 36.6 | 24.9 | 25.8 | 7.9 / 10.9 / 13.8 | 0.0 |

## Pieces in the middle case

| Concept | AUTO | TELEOP, in order | Seconds used (AUTO of 30, TELEOP of 120) |
|---|---|---|---|
| baskets-then-specimens | 4 yellow to HIGH BASKET, LEVEL 1 | 2 off-field SPECIMENS, 3 SPIKE MARK SPECIMENS, 1 neutral to basket, 4 SUBMERSIBLE yellow to basket, LEVEL 2 | 25.9, 111.4 |
| yellow-basket-runner | 4 yellow to HIGH BASKET, LEVEL 1 | 1 neutral to basket, 9 SUBMERSIBLE yellow, LEVEL 2 | 25.9, 114.5 |
| specimen-chamber-first | preload SPECIMEN to HIGH CHAMBER, PARK | 1 off-field SPECIMEN, 3 SPIKE MARK SPECIMENS, 5 SUBMERSIBLE own-colour SPECIMENS, LEVEL 2 | 6.0, 114.2 |
| known-spots-only | 4 yellow to HIGH BASKET, LEVEL 1 | 2 off-field SPECIMENS, 3 SPIKE MARK SPECIMENS, 1 neutral to basket, retries, LEVEL 2 | 25.9, 72.2 |

The robot holds one SAMPLE or SPECIMEN at every step.

## The plan used for each

- **All.** The same shared times, poses and route method. Own SPIKE MARK SPECIMENS are delivered to the OBSERVATION ZONE, clipped by the HUMAN PLAYER and collected there. A climb starts from where the last piece leaves the robot (60 in from the basket, 41 in from the chamber) and pays the shared latch time.
- **baskets-then-specimens.** As `concept.md`, with the TELEOP order from `strategies.md`, which `concept.md` does not state.
- **yellow-basket-runner.** Yellow only, TELEOP order from `strategies.md`: any SPIKE MARK SAMPLE left from AUTO (one in the low case), the second neutral, then the SUBMERSIBLE. Pieces past a full basket score LOW (low case only).
- **specimen-chamber-first.** AUTO only hangs the preload and parks, leaving one off-field alliance SAMPLE for TELEOP. SUBMERSIBLE pieces are picked from the chamber pose: the button steps in `concept.md` go from the hang to the next pick with no drive to the barrier.
- **known-spots-only.** No SUBMERSIBLE. Spare time retries each missed TELEOP piece once, as the concept says. The retry step is not a shared action; it is built from shared times and rates.

## Changes to a shared action's steps

The shared times and rates are kept. None of these is tested.

| Concept | Step that differs | Shared value it sits in |
|---|---|---|
| baskets-then-specimens | SAMPLES for a basket are set in a tray and taken by the arm claw; SPIKE MARK deliveries skip this | `collect_floor_s`, `collect_sub_s` |
| baskets-then-specimens | the lift, not a drive, seats the CLIP | `hang_s`, `ch_ok` |
| yellow-basket-runner | the camera aims the claw; the piece drops into a bucket; the robot docks on two switches, and the lift finishes before the tip | `collect_sub_s`, `collect_floor_s`, `line_basket_s`, `lift_s` |
| specimen-chamber-first | an intake claw, aimed in 45 degree steps, replaces the roller | `collect_floor_s`, `collect_sub_s` |
| specimen-chamber-first | delivery lowers, opens, raises and retracts | `drop_s` |
| known-spots-only | the lift rises before the drive in at the basket and chamber; scoring a SPECIMEN takes two presses with a look between | `lift_s`, `line_basket_s`, `hang_s` |

## Hit rates from `scripts/flight.py`

A BASKET shot succeeds at the smaller of the shared rate (`basket_ok`, `auto_ok`) and the concept's hit rate. This is my reading of "in place of the aim part": the shared values have no separate aim share. OBSERVATION ZONE drop rates multiply the delivered SPECIMENS.

| Concept | HIGH BASKET hit rate (low / mid / high) | Condition |
|---|---|---|
| baskets-then-specimens | 0.98 / 0.98 / 0.98 | corner bumpers on both walls |
| yellow-basket-runner | 0.99 / 0.99 / 1.00 | docked on both walls, preset calibrated |
| known-spots-only | 0.98 / 0.98 / 0.98 | both stubs on the walls |
| specimen-chamber-first | none | scores no SAMPLES |

At these positions aim does not lower any total. The hit rates leave out bounce and tumble.

## Checks on my choices (low / middle / high totals)

| Check | Totals |
|---|---|
| baskets-then-specimens, basket success = shared rate x hit rate | 75.6 / 145.1 / 204.7 |
| yellow-basket-runner, the same | 66.5 / 138.8 / 198.9 |
| known-spots-only, the same | 77.1 / 123.8 / 132.5 |
| yellow-basket-runner, basket 1 in closer than calibrated | 66.5 / 134.3 / 179.9 |
| yellow-basket-runner, basket 1 in farther than calibrated | 67.0 / 139.2 / 195.8 |
| known-spots-only, without the retry step | 76.2 / 117.9 / 130.2 |
| specimen-chamber-first, driving round to the barrier as the shared row does | 53.8 / 107.1 / 155.7 |

## What a concept can't do that its plan needs

- **baskets-then-specimens:** nothing missing for the plan modelled. It has no LEVEL 3. Its drop needs the walls: 1 in short gives 0.40 / 0.60 / 0.72.
- **yellow-basket-runner:** nothing missing for the plan modelled. It cannot score SPECIMENS. It needs its basket preset calibrated at the event.
- **specimen-chamber-first:** nothing missing for the plan modelled. It cannot score in a BASKET. The pick from the chamber pose assumes enough own-colour pieces lie within reach (up to 10 in the high case), which is untested.
- **known-spots-only:** it runs out of pieces, leaving TELEOP time unused in the middle case (about 48 s) and the high case (about 73 s).
