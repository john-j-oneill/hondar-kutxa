# tip-the-hive concept: one channel, one flywheel

Marks: **[S]** sourced, **[C]** computed by script, **[A]** assumed.

## What it does

The robot collects POLLEN at its nose, holds up to 4 in a single-file ramp that climbs toward the back, and throws them up and forward into our up CELL with one flywheel and a fixed printed hood. It drives as a two-wheel tank and launches from about 29 in. [A] short of the CELL's lower lip. It has no way to score in a FLOWER or handle NECTAR.

## Sketch

See `sketch.svg`.

## Mechanisms

| Mechanism | Job and how it works | Main dimensions | Drive |
|---|---|---|---|
| Drive | Tank: two driven wheels at the rear (printed hub, TPU tyre), two bought omni wheels in front | 90 mm wheels [A]; axles about 9 in. apart [C] | 2 HD Hex with UltraPlanetary (REV-41-1600) |
| Intake roller | Soft TPU flaps at the nose pull a ball in from above; 6 in. mouth narrowing to 3.4 in. | axis 4.1 in. high, tips 3.2 in. diameter, so tips reach 2.5 in. [A]; ball top 2.8 in. [S] | 1 HD Hex, geared (REV-41-1600), through a crossed round belt |
| Ramp | A flat belt under the balls carries them up; a clear fixed plate holds them down | 12.1 in. long, 36 deg [C]; 3.4 in. wide [A] | same motor |
| Gate | A finger through the side wall holds the lead ball 1.6 in. short of the wheel (0.16 in. clear [C]) | | 1 servo (REV-41-3334) |
| Launcher | One wheel presses each ball against a curved hood; the ball turns from rearward-up to forward-up | 90 mm wheel; hood radius 4.3 in.; 0.25 in. squeeze [A]; 72 deg of contact, 3.7 in. of path [C]; exit 72 deg from level | 1 bare HD Hex (REV-41-1291), direct, plus a printed inertia disc |

Totals: 4 motors, 1 servo (limit 4 and 4, brief-05, brief-06).

## Path of a ball, and clearing a jam

| Step | What moves it | If it jams |
|---|---|---|
| 1. Floor (or FLOWER bottom) to nose | Driver drives onto it; roller pulls | Reverse intake button, back away |
| 2. Mouth to ramp | Funnel walls, roller and belt | Reverse. A NECTAR (3.6 in. [S]) is wider than the 3.4 in. throat, so it stops in the mouth and reverses out |
| 3. Ramp to gate | Belt; up to 4 wait | Reverse intake. The clear plate shows the balls and lifts off by hand, which also meets power-off removal (robot-41) |
| 4. Gate to wheel | Gate opens, belt feeds one ball | Run belt back with gate open; turn flywheel slowly backward |
| 5. Hood to CELL | Flywheel throws | A ball stopped in the hood: slow reverse, or reach in from the open rear top |

## One scoring cycle

**Driver:** drives into balls with intake held on, counting to 4; drives to the launch spot; turns to aim by sight; holds "shoot".
**Software:** keeps flywheel speed at a preset from the motor encoder; releases one ball each time the speed has recovered; runs the belt while shooting. A slow-turn mode helps aiming.

The ball exit is almost over the rear drive axle (0.2 in. ahead), so turning to aim barely moves it [C]. There is no sensor for ball count; the driver must count to stay at 4 (match-51). The ramp holds 4 with the 4th centre 2.1 in. up from the bottom; a 5th would sit under the roller [C], which is control if held.

## AUTO and end of match

- **AUTO:** start with the rear on the audience wall at X -12.75, facing +Y, 4 pre-loads in the ramp. Drive about 19 in. forward (LEAVE), shoot 4, then drive on encoders and the hub's heading sensor [A] around the HIVE frame's outer side (x below -33) to the red LOADING ZONE and stop partly inside.
- **TELEOP:** launch from the audience side or far side, whichever CELL is up.
- **End:** at about 15 s left [A], drive to the LOADING ZONE and park.

## Geometry checks

- **Size:** 16 x 17.8 x 14 in. at start and throughout [A], inside 18 x 18 x 18 and 18 x 24 x 29 [S: robot-13 to 15, 20 to 22]. Nothing unfolds.
- **Shot** (no air drag, launch 11.9 in. high, target opening from 53.5 to 65.6 in. [S: field-39, 40], ball centre kept 1.65 in. inside the lower lip and 3 in. inside the peak [A]):
  - exit speed 192 to 209 in/s, about +/-4% [C];
  - at 201 in/s, any distance from 21 to 39 in. exit-to-lip works [C];
  - ball peaks near 59 in. and enters falling about 9 deg [C];
  - lip height and position off by 2 in. need 188 to 213 in/s across cases [C], so the preset must be adjustable.
- **Sideways:** 8.6 in. of room each side for the ball centre, about 15 deg at 32 in. [C].
- **Wheel speed:** about 2200 to 2700 rpm if the ball leaves at 0.5 to 0.4 of the wheel's surface speed [A, C]. The motor must hold this with margin: **needs datasheet**.
- **Ball clears the robot:** it passes over the wheel position at about 20 in. up [C]; nothing is above the robot.
- **FLOWER:** ball centre is under a 3.55 in. ring [S: field-55]; only the flaps can reach in. The roller itself cannot. Not proven.

## How it's built

**Printed** (about 2.2 kg [A], on the Bambu P2S): side plates in halves, cross braces, funnel and ramp walls, clear top plate, hood, flywheel mounts and disc, rollers, TPU flaps, belt and tyres, pulleys, motor mounts, hub tray, two robot signs. Parts longer than the print bed are split and bolted; check the bed size against each part.

**Bought:** see `concept.json`. Motors, servo, one grip wheel, two omni wheels, hex shafts and two bearings for the flywheel, about 12 608 skateboard bearings, 8 mm rod, fasteners. Control system (Control Hub, battery, switch, driver station) is also needed and is outside the motor/filament budget. The team's parts list is empty, so all are treated as to be bought.

**Cost:** no prices are on file. To meet $350 of motors and servos (brief-09), the 5 items must average $70 or less [C]. To meet $100 of filament (brief-11), 2.2 kg must cost $46/kg or less [C], with no allowance for failed prints.

**Order** (parts printed before the practice; 2 hours each [A]):
1. Side plates, braces, drive motors, wheels. Drive it.
2. Hub, battery, switch, wiring, signs. Drive it from the gamepad.
3. Flywheel, hood, motor as one bolt-on module. Test-shoot and set the speed.
4. Ramp, rollers, belt, roller, intake motor, gate.
5. Join, clear jams, practice the shot; load the AUTO.

## What's unproven, worst first

1. **The shot.** One wheel with only 3.7 in. of contact on a light holed ball; speed must repeat within about 4%, and drag is ignored. *Test:* launcher module alone on a board, 50 POLLEN at a cardboard CELL at 53.5 in.; try squeeze 0.15 to 0.35 in.
2. **FLOWER pickup.** Without it, floor supply is only 4 pre-loads, 4 in our GARDEN, spilled and loose balls. *Test:* printed FLOWER bottom, powered flap roller on a hand-pushed cart, 20 tries.
3. **Ramp feed.** A printed TPU belt may stretch or slip; waiting balls rub on a running belt. *Test:* cardboard ramp with the real rollers, a drill, 4 balls.
4. **Flywheel recovery and double feeds.** *Test:* fire 4 in a row and log speed.
5. **Printed frame stiffness**, especially for the flywheel mount. *Test:* shake the step 3 module at speed; drive into a wall slowly.
6. **Cost and the 5-practice schedule.** *Test:* price the list; time the first build step.
