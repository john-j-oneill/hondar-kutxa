# tip-nonstop: code against the rules (manual TU12)

Read from the code, not run. Strategy and assumed values taken as given.

## Faults, worst first

1. **G408 (p. 106): RT held takes the opponent's NECTAR straight back in.** After the 0.6 s eject the state goes to IDLE (`BallPath.java` 195-198) and, with RT still down, to COLLECT on the next loop (220-221). The ball it just pushed out is in front of the mouth. Repeats are "likely to be perceived as STRATEGIC". `software.md` says "then stop". The wrong-colour test ends at the eject. **Fix:** after a wrong colour, ignore `wantCollect` until RT has been let go.
2. **G407 (p. 106): AUTO forgets balls still aboard, then collects more.** `TO_GARDEN` calls `clearBalls()` (`AutoBase.java` 83) even if FIRE1 ended on two misses or its time limit with balls inside. `gardenWorthIt()` (182-185) does not look at the count, so up to 4 more can be counted. Only the full beam then stands between the robot and a 5th. The plan asks for this. **Fix:** delete line 83, so the count carries over and a full robot collects nothing.

## Rule by rule

AUTO was traced for both alliances. Blue is red turned 180 degrees (`Drive.java` 39, heading 180 at `AutoBase.java` 22-24), and the manual's GARDENS and LOADING ZONES repeat the same way.

| Rule, page | Requires | Code, or who keeps to it | Result |
|---|---|---|---|
| G303.D, G305, pp. 101, 103 | signs; OpMode inited, 30 s timer | driver; AUTO OpModes are `@Autonomous` | pass |
| G304, p. 102 | own side, on the wall, clear of FLOWER and LOADING ZONE, 4 pre-loads, still after INIT | driver places; `AutoBase.java` 27-32 assumes that spot (red x -21.7 to -4.3, blue mirrored); nothing drives in INIT | pass, driver |
| G401, p. 104 | no driver input in AUTO | `AutoBase` reads no gamepad | pass |
| G402, p. 104 | don't disrupt the other side in AUTO | Red waypoints and turns stay at x below 0 (launch turn reaches -0.3 at the corner radius); blue above 0. Each sweeps only its own GARDEN (red x -72 to -49 at the audience wall, blue 49 to 72 at the far wall) and parks in its own LOADING ZONE | pass |
| G403, p. 105 | no powered motion between periods | `AUTO_END_S` 29 (`AutoBase.java` 44, 110-112), `stop()` (`RobotOp.java` 39-42); TeleOp INIT commands no motion | pass; 29 s counts from the driver's press |
| G404, p. 105 | no powered motion after TeleOp | `TeleOpBase.java` 29-32. The 120 s counts from the driver's PLAY press, so a late press runs past 0:00 | **driver** must press stop |
| G405, p. 105 | no deliberate ejection from the FIELD | RB and LT fire or spit wherever the robot points | driver |
| G406, G412, G413, pp. 105-108 | no damage, under control, stop when told | driver; AUTO legs have time limits | driver |
| G407, p. 106 | 4 at most | `BallPath.java` 93-97, 158, 164-175, 216-221; fault 2. Back (`TeleOpBase.java` 42) switches all of it off, then the driver counts | **risk** |
| G408, p. 106 | no opponent NECTAR | `BallPath.java` 143-158; fault 1. A ball touching the one ahead may leave no gap, so it is never colour-checked: driver watches. No blue or red NECTAR of the other side starts loose near either AUTO path | **risk** |
| G409, p. 107 | don't catch a tipped HIVE's spill | Launch spot is about 37 in. from the aim point; AUTO waits 1 s (`AutoBase.java` 132-133) with the intake off; park legs miss the CELLS | pass |
| G410, G418, pp. 107, 110 | no early NECTAR in FLOWERS; FLOWER in and out rules | No code goes to a FLOWER | driver |
| G411, p. 108 | no hoarding | driver | driver |
| G415, G416, pp. 108-109 | no grabbing; size limits | Code extends nothing | pass |
| G417, p. 109 | move a HIVE only by launching into an up CELL | Aim and watch use own-alliance names only (`Aim.java` 23-25): red AUDIENCE and blue far CELL at the start, both up. `NOT UP` / `HIVE MOVING` stop feeding (103, 107). AIM2 needs an up sighting (`AutoBase.java` 187-191); FIRE1 does not, so with no tags seen it fires blind. Path keeps 10 in. from the frame, and `PARK2` is skipped if `PARK1` falls short (161, 194-196) | pass; driver for TeleOp shots with no tags |
| G421, p. 112 | 3 s pin limit | driver | driver |
| AUTO LEAVE, PARK (p. 88; scoring, not a penalty) | off the wall; partly in LOADING ZONE | Backs 4 in.; ends at (-56, 36), blue (56, -36) | met if odometry holds |

The other match rules (G301, G302, G414, G419, G420, G422-G428) rest on people or the built robot, not on this program.

**Verdict:** fixable.

**Most likely penalty:** a warning or YELLOW CARD under G408 when the driver keeps RT held and the robot takes the same opponent NECTAR in again.

**Missing information:** whether a 5th ball can physically stay in the funnel with 4 aboard; whether the colour sensor sees a gap between touching balls.
