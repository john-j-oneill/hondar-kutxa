# Stage 5 results: rookie team, BIOBUZZ

The whole `tip-the-hive` robot as printable CAD. It picks up POLLEN at the front, carries up to four up a ramp and throws them with one spinning wheel. Nothing has been printed, built or driven.

![The rookie robot](tip-the-hive/robot/picture.jpg)

**One part of the brief is missed: it takes about 6 practices, not 4 to 5.** That's an estimate, with two groups working at once and the coach printing and cutting rods in between. It leaves no time for reprints or tests.

`scripts/robot.py` finds no parts running into each other in 10 positions. That means the parts fit together. It doesn't show that the robot works.

## Against the brief and the rules

| Asked | Now | Met |
|---|---|---|
| Scores in one meaningful way | Throws POLLEN to tip the HIVE (success rates taken as given) | not tested |
| 4 to 5 two-hour practices | about 6 (estimate) | **no** |
| 4 motors and 4 servos at most | 4 motors, 1 servo | yes |
| Motors and servos $250 to $350 | $232.50 | yes, under |
| A few shafts and bearings, cheap | $163.27 for every other priced part: wheels, shafts, bearings, belt, servo arm, screws and inserts | coach's call |
| Filament $50 to $100 | about $43 used; $98.96 for the four spools to buy | yes |
| Printed where possible, on a P2S | 68 parts, 2.0 kg, about 72 h, none needs supports | yes |
| 18 in cube at the start | 15.7 x 17.2 x 12.8 in | yes |

Priced parts come to $395.77. The Control Hub, battery and switch are another $448. Grub screws, two long screws, rubber bands, a strap and cable ties have no price yet. Weight is about 5.5 kg (estimate).

## What the checks found

| Found by | Problem | Done |
|---|---|---|
| Measuring REV's files | Gate servo couldn't be screwed on; launch wheel could slide 9 mm; shafts went too deep into the motors; bearing rims were too big | All redrawn to the real parts |
| Vibration model | Launcher towers shook at 41 Hz, inside the wheel's 37 to 45 Hz | Stiffer: 51 Hz. **Small margin** |
| Reviewers | Switch was the first thing a wall would hit | Snaps into the side plate, no bracket |
| Reviewers | The disc's insert couldn't be fitted; motors sagged on two screws; a ball could wedge under the tail | Fixed |
| Build guide's author | The feed step moved a ball only half far enough | Belt runs about 120 mm to move a ball 60 |
| Build guide's author | Drive motor's set screw was hidden before it could be tightened | New order |
| Last joint check | One disc-guard screw went into an empty hole | Fixed, and `scripts/cad.py` now looks for it |

## Still open

- **The towers may shake.** Do the slow spin-up in the build guide before the first shot.
- **The flaps still touch a NECTAR**, overlapping it by 15 to 17 mm. Controlling the opponent's is a penalty (G408).
- **The mouth is narrow:** it catches a ball 12 to 16 mm off centre.
- **A dropped ball can rest in small gaps at the sides.** A lid would close them, for more parts and screws. The coach decides.
- **Lead lengths and plug sizes** are in no file. Measure them and order extensions.
- **Changing the ramp belt** means taking off the launcher and the right side. It can't be done between matches.
- **It tips backward at about 0.93 g**, so the program has to speed up gently.

## Do first

1. Print the three test pieces and try the real parts in them, the switch included.
2. Push a shaft into a motor by hand, with and without cartridges. The CAD expects 4 mm past the motor's face.
3. Measure POLLEN and NECTAR.
4. Set the team number (`TEAM_NUMBER` in `robot/drive/cad/model.py`, now `00000`) before printing the signs.

The rest of the list is in the build guide.

## Files

All in `tip-the-hive/robot/`: `build_guide.md`, `software.md` (what the program must do; no code is written), `bom.csv`, `cad/print/` (print only from here), `joining.md`, `measured.md`, `reviews/`. The tables at the end of each `cad.md` answer every finding.

## Next

The coach builds it, or picks the next team.
