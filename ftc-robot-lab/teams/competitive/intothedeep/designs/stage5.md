# Stage 5: the whole robot, known-spots-only

**The robot is designed, fits together in CAD and can be built from the guide. But two findings matter more than that:**

1. **The scorecard would now pick a different robot.** This one can't reach the SPIKE MARK SAMPLE nearest the end wall in AUTO: the piece is about 4 in from the wall, and the claw is 8.4 in from the robot's side. With that counted, it totals about 71.0 to 79.8 for baskets-then-specimens, which is no longer a tie. The other three concepts pick up beyond their front edge with a claw that turns, so the wall doesn't rule them out in the same way.
2. **Its front wheels lift at about 21 N of push from the CHAMBER pipe.** Nobody knows how hard a CLIP is to seat. If it takes more, the robot tips instead of scoring a SPECIMEN.

The run carries on with this robot, because its purpose is to test the whole process.

## Against the limits

| | Robot | Limit |
|---|---|---|
| Start | 16.8 x 17.8 x 17.6 in | 18 x 18 x 18 |
| Largest, any pose | 16.8 x 21.0 in | 20 x 42 |
| Motors, servos | 7, 3 | 8, 12 |
| Mass | 9.8 kg | none |
| Printing | 47 parts, 1.02 kg, 38 h | fits the team's printer |
| Parts to buy | about $1,390 plus $24 of filament | none set |
| Building | about 45 person-hours: 6 sessions of 3 h with three people | none set |

`scripts/robot.py`: 0 problems, 684 parts, 21 poses, climb included.

## Points, as built

Averages over many matches, from [match_model_built.json](known-spots-only/analysis/match_model_built.json): the lift's real speed, two SPIKE MARK SAMPLES in AUTO, and time in TELEOP to nudge the third off the wall.

| | Low | Middle | High |
|---|---|---|---|
| Stage 3 estimate | 77.7 | 124.8 | 133.5 |
| As built | 75.1 | 119.1 | 126.5 |

AUTO 1+2 takes about 24.6 s standing still for each lift, 20.2 s if the lift moves while driving. Turning time is in neither.

## What the reviews changed

| Finding | Decision |
|---|---|
| The two lift motors don't fit end to end | both gear one shaft, with gears the team owns |
| Lift too slow: 3.5 s up and down | 18.9:1 instead of 27.4:1, about 2.6 s |
| Hang hooks swivel 12 degrees in their slots | tabs moved lower, so the load holds them square |
| Hooks catch the RUNG in a 0.5 in window | centred on the best guess; reach is one number to change after measuring |
| Front stubs can rest on the barrier | can no longer be set longer than the default |
| Drive motors held at one end | tied at both |
| Arm cable 50 mm short, nuts trapped, a screw no tool reaches, no drawings for the aluminium | fixed; 1:1 DXFs for all seven plates |
| Switch label too small, signs blank | fixed; team number still to add |

## Still open

- **CLIP force.** 20 N or less is fine. 20 to 30 N needs the front ballast, which lowers the balance point for the climb. Over 30 N the robot can't score SPECIMENS as designed.
- **Barrier to LOW RUNG distance.** Read off a picture. Measure before cutting the hooks.
- **Climb.** Never load tested, and the slides have no load rating. Hang 20 kg first.
- **Tipping.** Backward at about 0.3 g with the lift up. Software limits it to 0.2 g.
- **Wheel stubs.** A 10 cm drop can bend them. Carry spares.
- **LOW RUNG touch at the end of AUTO.** No pose was ever drawn for it. The software has a suggested one.
- **Loose SAMPLES** can run under the front while the claw holds one (G410). A skirt might count as herding, so it's a rule for the drivers.

## Files

[Build guide](known-spots-only/robot/build_guide.md), [what the software must do](known-spots-only/robot/software.md), [how the modules join](known-spots-only/robot/interfaces.md), [decisions](known-spots-only/robot/rulings.md), print files in `known-spots-only/robot/cad/print/`, cutting files in `cad/cross-plate.dxf` and `robot/lift/cad/dxf/`.

## Decided for the coach

1. Carry on with this robot although the scorecard would now pick another.
2. AUTO is 1+0, 1+1 and 1+2. No 1+3.
3. No skirt, and no ballast until the CLIP is measured.
