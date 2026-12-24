# Mechanism recheck: tip-the-hive (after fix round)

[S] sourced, [C] computed by my script from `layout.json`, [A] assumed.

## Earlier findings
| Finding | Status |
|---|---|
| 1 Ramp cannot lift small balls | **Fixed** on paper: bed supports the belt [C]; sprung 2.50-3.00 gap squeezes a 2.65 ball 0.15. Feed untested |
| 2 Flaps miss the FLOWER ball | **Not fixed** (below) |
| 3 Shot spread | **Unchanged**, unproven: about +/-4% speed with squeeze varying 0.10-0.40 [C, A] |
| 4 Flywheel shaft short | **Fixed**: 135 mm shaft [S: kit list]; the 5.31 in. stack just fits |
| 5 Lower roller below floor | **Fixed**: bare rod, about 0.2-0.3 clear [C] |
| 6 Tips back | **Fixed**: about 1.0 g [C, A masses] |

## Still wrong, worst first
1. **FLOWER pickup fails as drawn.** (a) The ring hole is 2.79 and the ball 2.8, but the ball cannot rest on a 0.43 ring: it drops inside and sits on the TILE (centre 1.4) [C]. The flaps then miss by 0.02 at the stated stop. (b) The 1.0 hub, axis 4.1, hits the middle ring (underside 3.55 [S]); clearing it needs the axis 2.83 from the ball, past the 2.67 reach limit [C; ring radius 2.4 A]. (c) The NECTAR bar meets the second stacked POLLEN about 0.6-1.1 before the flaps reach the bottom one, so it must wedge under the stack and lift it. It passes the ring by only 0.08.
   **Small change:** flaps on the bare 8 mm axle (no hub), axis 3.15 high and 0.7 further forward, 3.8 dia.; delete the bar and narrow the mouth to 3.3 so NECTAR cannot enter. Axle top is 3.31, under the ring at any distance; reach is 2.8; floor ball passes 0.19 under the axle; length 17.95 [C]. Costs capture width; untested.
2. **Last small ball may stall before the wheel.** Plate pressure ends 0.5 in. of travel before the wheel touches a 2.65 ball (none for 2.8 or more) [C]; earlier balls are pushed by the next. Extend the plate about 0.5 rearward, checking it clears the wheel.

## Layout clashes (none breaks the concept)
| Clash | Small change |
|---|---|
| Intake motor into right side plate, 0.45 | Hole in the plate and space the sign out 0.1 (motor length is a placeholder) |
| Clear plate and lip inside flap circle, 0.7-1.0 | Cleared by change 1 (axis is then 2.7 from the plate end, flaps 1.9 radius) |
| Flaps and hub into middle ring; flaps and bar into stacked ball | Change 1; soft flaps only brush the stack |
| Drive output 0.6 short of wheel | Hex shaft. The fix round dropped the 90 mm shaft pack from the parts list: put it back |

Also tight: flywheel motor 0.30 from the side plate (motor length assumed; a hole clears it). Flaps folded 1.6 into the fourth ball on the same motor as the belt: watch for stall.

**Old verdict:** fix. **New verdict:** fix.

**Most likely failure:** the intake cannot take POLLEN from a FLOWER, leaving only pre-loads and floor balls.

**Cheapest test that would settle it:** a printed FLOWER bottom and three stacked POLLEN, with the flap roller on a hand-pushed cart at both axis heights, 20 tries each; then 4-ball ramp feed with mixed sizes and 50 launcher shots.
