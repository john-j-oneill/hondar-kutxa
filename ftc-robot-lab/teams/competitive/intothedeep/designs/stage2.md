# Stage 2: four concepts, INTO THE DEEP, competitive team

Points are averages over many matches, from one set of shared times and success rates, all assumed. The partner does nothing. The scorecard isn't used here: that's stage 3. Details: [points.md](points.md), [strategies.md](strategies.md).

| | [baskets-then-specimens](baskets-then-specimens/concept.md) | [yellow-basket-runner](yellow-basket-runner/concept.md) | [specimen-chamber-first](specimen-chamber-first/concept.md) | [known-spots-only](known-spots-only/concept.md) |
|---|---|---|---|---|
| Play | 4 SAMPLES in the HIGH BASKET in AUTO, then SPECIMENS, then SAMPLES from the SUBMERSIBLE | the same AUTO, then only yellow SAMPLES to the HIGH BASKET | 1 SPECIMEN and PARK in AUTO, then only SPECIMENS | the same AUTO, then only pieces whose place is known |
| How | claw on a forward slide hands over to a claw on a leaning lift | camera-aimed claw on a slide fills a tipping bucket on a tilting lift | roller intake on a slide; separate claw on a lift | one claw on an arm on a tilting tower |
| Climb | LEVEL 2 | LEVEL 3 | LEVEL 3 | LEVEL 3 |
| Points, low / middle / high | 76.2 / 146.6 / 207.0 | 68.3 / 141.5 / 203.7 | 58.3 / 107.4 / 177.4 | 78.1 / 133.6 / 146.0 |
| Middle, AUTO pieces counted once | 120.2 | 115.1 | 99.9 | 107.2 |
| Middle, with LEVEL 2 | 146.6 | 139.9 | 107.1 | 124.8 |
| Motors / servos | 7 / 8 | 8 / 5 | 7 / 5 | 8 / 3 |
| Added Expansion Hub | yes | yes | yes | yes |
| Worst unproven part | seating a CLIP by driving backwards | two-stage climb | two-pull climb | two-stage climb |

The simplest robot averages 22.3 / 32.9 / 36.6.

## What to know

- **LEVEL 3 or LEVEL 2** changes the middle total by 0.3 to 1.6 points for two concepts, and by 8.8 for known-spots-only, which has time to spare. The LEVEL 2 values were worked back from totals already published in stage 1, so they aren't independent evidence.
- **known-spots-only runs out of pieces**, leaving 41 of 120 TELEOP seconds unused in the middle case. Its total includes a retry step that no other concept has. Without it: 74.3 / 126.7 / 142.6.
- **Drops into the HIGH BASKET** succeed 98 to 99% of the time in `flight.py` when the robot is held against the walls or on an AprilTag. Without that, the middle case is 60% (1 in short of the walls) to 82% (yellow-basket-runner, by odometry). Bouncing out isn't modelled.
- Every position on the BASKETS and RUNGS was read off a picture.

## Checks

- `check_concept.py`: 0 problems on all four.
- `flight.py`: run on the three concepts that drop pieces. The fourth sets them down.
- The main session looked at every sketch.
- **One concept was sent back.** baskets-then-specimens hooked the HIGH RUNG while standing on the TILES, so its climb didn't count as LEVEL 3 (score-47). The designer changed it to LEVEL 2, and also fixed an AUTO touch that started with the CHASSIS inside the SUBMERSIBLE ZONE (score-46). Designers are now told to list the conditions on every scoring action first.
- Every match model was rerun by the main session with the same totals.

## Decided for the coach

All four go on to stage 3, with the climbs their designers chose.

## Questions for the coach

1. Could you measure where the BASKETS and RUNGS really are, or get the official field CAD?
2. Can you test how hard a real CLIP is to push on?
3. Would you rather have the simpler LEVEL 2 climb if the points are about the same?
