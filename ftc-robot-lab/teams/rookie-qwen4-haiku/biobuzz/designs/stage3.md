# Stage 3: kill round and scoring

Qwen4 did the first reviews and fixes. Haiku did everything from the motor check on. The main session ran the scripts, checked the serious findings and made the picks.

**Recommendation: hive-tips, by the tie-breaker.** It and residue-park both total 52.0. The scorecard then goes to expected points: 23.0 against 18.4. It's as close as it can be, and it hangs on how long residue-park takes to build.

## Gates

| Concept | Result | Why |
|---|---|---|
| hive-tips | passes, with one fix it must have | It can hold 9 to 11 balls and the limit is 4 (G407). Its plan never needs more than 4. |
| residue-park | passes | Nothing against the rules. The open gap between the launcher wheels is up to the inspector (R202.I). |
| flower-claim | **out** | Its arm can swing to about 30 in long, and the limit is 24. Only software holds it back, which R105 doesn't allow. Two designers couldn't place a stop. |
| garden-herd | **out** | Expected points of 5.8, below the simplest robot's 8 (scorecard, section 7). |

## Scores

Points are averages over many matches, from `scripts/match_model.py`.

| | hive-tips | residue-park |
|---|---|---|
| Bad / typical / good match | 12.6 / 23.0 / 57.0 | 15.6 / 18.4 / 26.7 |
| C1 Expected points (30) | 3.5 | 3 |
| C2 Bad day (16) | 3 | 3.5 |
| C3 Biggest unknown (10) | 3 | 3 |
| C4 Rookie hands (14) | 2.5 | 3 |
| C5 Build and print (16) | 0 | 0 |
| C6 Budget (14) | 3 | 3 |
| **Total** | **52.0** | **52.0** |

What would change it (`scripts/score.py`):

- **Build time.** Three readers scored C5 without seeing each other's work. All gave hive-tips 0. For residue-park they said 3, 0 and 0. With the 3, residue-park wins 61.6 to 52.0. Their notes are in `build_score/`.
- **What counts as a second way to score.** With only field scoring, both lose 6 points, so nothing changes.
- **The bad-day hit rate.** With the flight script's figure in place of the scorecard's 0.5, residue-park drops to 50.4.

Neither robot meets the wish for four or five practices. The likely figures were 6 to 9 for hive-tips and 5 to 10 for residue-park.

## What almost killed each one

- **hive-tips:** nothing carried a ball from the intake to the launcher. Two rounds by its designer didn't solve it. A new designer replaced the chute with a chain lift. Whether a ball rolls onto the lift is untested.
- **residue-park:** its launcher motor turned at 125 rpm and the job needed about 1,270. Qwen's designer and reviewer both missed it. `check_concept.py` now compares every motor with the vendor's figures. The launcher wheels' gears also couldn't reach each other.
- **flower-claim:** by eye, about 7 drops in 100 go in. Lining up on the FLOWER's backstop could make it 62, if angled guides are added.

## Worth keeping

- **residue-park:** the whole scoring match from one parked spot, with four button presses.
- **flower-claim:** let the target line the robot up, so the driver feels it before letting go.

## Decided without the coach

- The arm limit near the wall (`nearest_x`) is an assumption, so it didn't count against flower-claim.
- After two failed tries at the same fault, the pipeline moves to a bigger model. This run is Haiku only, so a new Haiku designer got one try. hive-tips and flower-claim each had one.
- C2 uses the scorecard's own hit rate, 0.5. C1 uses the flight script's.
- For C3, parking counts as a second way to score, for every concept alike.
- The scorecard has the main session score C5. By then it knew the other scores were tied, so three separate readers did it. The score that two of them gave counts.
- Parking was added to each concept's points where the rules and the time allow it. The concepts don't mention it yet.

## Questions for the coach

1. How many students build at once, and is a practice two full working hours? That decides C5, and so the winner.
2. Can you weigh a POLLEN ball? Both launchers need it.
3. In a typical match, a TIP is worth 2 points less than leaving the same balls in the CELL. Is tipping still the goal?

Prices still missing: the POLLEN and NECTAR test balls, and a fuse holder.
