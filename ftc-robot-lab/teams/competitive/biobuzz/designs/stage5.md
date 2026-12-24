# Stage 5 results: competitive team, BIOBUZZ

The whole `tip-nonstop` robot as printable CAD. A full-width roller picks up POLLEN and NECTAR, a ramp carries up to four POLLEN, and two motors spin the wheels that throw them out the back. A camera aims it. Nothing has been printed, built or driven.

![The competitive robot](tip-nonstop/robot/picture.jpg)

**The main risk is shaking.** At the planned 2370 rpm the launch wheels turn 39.5 times a second. The computed frame shakes naturally at 32, 50 and 51 Hz. The goal was nothing closer than 25%, and 32 Hz is 20% away. Real joints are softer than the model, which could bring 50 Hz closer. Do the slow spin-up in the build guide before the first shot.

`scripts/robot.py` finds no parts running into each other in 17 positions. That means the parts fit together. It doesn't show that the robot works.

## Against the brief and the rules

| Asked | Now | Met |
|---|---|---|
| Strong enough for the state playoffs | TIP rates are taken as given; nothing measured | not tested |
| Uses the motors and servos they own | 8 of 11 motors, 1 servo | yes, 3 spare motors |
| Uses the 3.1 starter kit | Gears, sprockets, chain, shafts, bearings and extrusion come from it | yes, but all four 15-tooth sprockets are used |
| Printed on an H2D in PLA, PETG or TPU | 153 parts, 3.7 kg, about 135 h; two parts need supports | yes; the launcher's side plates only just fit |
| Camera, sensors and mecanum allowed | one of each camera and colour sensor, two beam sensors, mecanum wheels | yes |
| Expansion Hub is a small mark against | needs one | **small mark** |
| 18 in cube at the start | 17.5 x 17.7 x 15.0 in | yes, **with 7 mm to spare in length** |

The must-buy list has $962.53 of priced items. That includes a $375 Control Hub, the $170 wheel set and $170 of filament. Cables could add $76.50, and priced playoff spares $221.35. A second battery, the square tube, long power cables and a few small things have no price yet.

It weighs about 11.4 kg (estimate). Building it takes about 52 person-hours (estimate), or six 3-hour meetings with three people.

## What the checks found

| Found by | Problem | Done |
|---|---|---|
| Structures review | Wheel axles bent too easily in a hit | Wheel hub moved: they take about 1.7 to 2 times the load |
| Mechanism review | The gate pushed into the waiting ball | It opens the other way |
| Mechanism review | The ramp stopped before the ball reached the launch wheels | It runs until the wheels slow down |
| Rules review | Balls could ride on top of the intake; sign digits were too small | Roller cover; bigger digits |
| Vibration model | A shake at 37.5 Hz, almost at shooting speed | Launcher tied to the frame: now 32 and 50 Hz |
| Last joint check | Tie screws had no spare depth; the power cable between hubs was too short | Deeper holes; longer cable on the list |
| Build guide's author | Three screws no straight driver could reach | Holes in the battery tray; one screw moved |

## Still open

- **A small POLLEN can rest 9 mm deep on the hood.** It's in the shooting path, so nothing can fill it. The wheels should throw it out.
- **A 5th ball isn't blocked by anything solid.** Software backs the intake up when it's full. Test it with 8 balls.
- **A hard side hit is close to the plastic's limit** at the front corners: 22 mm of flex under 600 N in the model.
- **Slow repairs:** a front drive motor takes 12 to 18 minutes and a rear one 8 to 10, so neither fits between matches. The ramp motor hasn't been timed, and without it the robot can't score.
- **The rear sign screws sit about 2 mm from the wheel.** Try one on the real robot.
- **Two cable routes aren't designed:** the right "full" sensor and the right launch motor.
- **AUTO after a tip:** the concept doesn't say what to do if the first four balls tip the HIVE. The software list says to skip the second volley.

## Do first

1. Print the test pieces and try the real parts in them, the switch included.
2. Measure the camera, beam sensors, chain and plugs. Those sizes are assumed.
3. Push a shaft into each motor by hand and check it goes 10 mm deep.
4. Set the team number (`TEAM_NUMBER` in `robot/drive/cad/model.py`, now `00000`) before printing the signs.
5. Run the launcher's first tests on a plywood rig (`cad/test_plan.md`) before the long prints.

## Files

All in `tip-nonstop/robot/`: `build_guide.md` (with a one-page pit card), `software.md` (what the program must do; no code is written), `bom.csv`, `cad/print/` (print only from here), `joining.md`, `measured.md`, `reviews/`. The tables at the end of each `cad.md` answer every finding.

## Next

Both teams' robots are designed. The coach reviews them, then builds one or picks the next team or game.
