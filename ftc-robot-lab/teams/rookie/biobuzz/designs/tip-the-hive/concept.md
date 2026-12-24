# tip-the-hive concept: one channel, one flywheel

Marks: **[S]** sourced, **[C]** computed by script, **[A]** assumed.

## Changes after review

| Finding (reviewer) | Change | Still open |
|---|---|---|
| Ramp may not lift balls (mech 1) | Bed under belt, sprung plate (gap 2.50 to 3.00 in.), flexible lip [A] | Feed test |
| Flaps miss FLOWER ball; weak floor grip (mech 2, drive 1, 4) | Flaps 4.8 dia (were 3.2): overlap floor ball 1.1 in., FLOWER ball 0.27 [C] | Marginal; ring and pipes unknown |
| Flywheel shaft short (mech 4) | 135 mm shaft and coupler; need 5.0 in., have 5.3 [C, A] | Wheel bore, width |
| Lower roller has no room (mech 5) | Bare 8 mm rod in bushings, thin floor lip | 0.7 in. lip step; TILE seams |
| Tips back (mech 6) | Rear axle 2 in. further back, battery under ramp, acceleration ramp: front lifts at 1.0 g, was 0.4 [C, A masses] | Weigh parts |
| Fifth ball (rules G407, drive 5) | Gate holds lead ball further back, so the 4th sits at the nose and blocks a 5th [C] | Flaps can still touch a 5th (up to 0.5 in.); driver stops |
| NECTAR enters mouth (rules G408, drive 5) | Rod across the mouth, 3.35 in. up; flaps graze a NECTAR by 0.16 in. at worst [C] | **Tight:** 0.08 in. under the FLOWER ring; may foul it |
| Gate timing (drive 2) | Belt is still; it steps one ball per shot and the finger closes into empty space | Step accuracy |
| Crossed belt (drive 4) | Gear pair and open belt | |
| Signs, switch (R401-403, R603) | 7 x 3 in. plates on both sides, red and blue sets, white 2.25 in. numbers; switch rear outer side, away from flywheel | Layout in CAD |
| Exposed disc, flywheel left on (R202, G403/404) | Printed guard; OpModes stop motors | |
| Length margin, AUTO path (R102, G417) | 17.6 in. long; route out to x -40, 1.9 in. or more from frame [C] | Drift |
| Shot scatter (mech 3, drive 3) | None; test. Preset to about 250 in/s if drag is high (about 3400 rpm) [C] | Motor datasheet |
| Ball supply (drive 1) | Only the flap change | Rests on FLOWER pickup |
| Build 6.5 practices (drive F) | None; fixes add small parts | **Likely over** 4 to 5 (brief-03) |

## What it does

The robot collects POLLEN at its nose, holds up to 4 in a single-file ramp that climbs toward the back, and throws them up and forward into our up CELL with one flywheel and a fixed printed hood. It drives as a two-wheel tank and launches from about 29 in. [A] short of the CELL's lower lip.

## Sketch

See `sketch.svg`.

## Mechanisms

| Mechanism | Job and how it works | Main dimensions | Drive |
|---|---|---|---|
| Drive | Tank: two driven wheels at the rear (printed hub, TPU tyre), two bought omni wheels in front | 90 mm wheels [A]; axles 11 in. apart, rear at y 2.5 [C] (y is inches from the back of the start box) | 2 HD Hex with UltraPlanetary (REV-41-1600) |
| Intake roller | Soft TPU flaps at the nose pull balls in from above; 6 in. mouth narrowing to 3.4 in. between 1.6 in. high funnel walls | axis at y 15.35, 4.1 high; flaps 4.8 dia, 3.2 wide; tips reach 1.7 high [A] | 1 HD Hex, geared (REV-41-1600), through a gear pair and open round belt |
| NECTAR bar | 3 mm rod across the mouth, just ahead of the flaps | underside 3.35 high at y 17.95 [A] | fixed |
| Ramp | Flat belt on a printed bed under the balls; sprung clear plate holds them down | belt 10.5 in. long, 36 deg [C]; 3.4 wide [A]; gap 2.50 to 3.00 | same motor |
| Gate | Finger through the side wall holds the lead ball 2.9 in. back from the wheel entry (0.94 in. clear [C]) | | 1 servo (REV-41-3334) |
| Launcher | One wheel presses each ball against a curved hood; the ball turns from rearward-up to forward-up | 90 mm wheel; hood radius 4.3 in.; 0.25 in. squeeze [A]; 72 deg of contact, 3.7 in. of path [C]; exit 72 deg from level | 1 bare HD Hex (REV-41-1291), direct, plus a printed inertia disc |

Totals: 4 motors, 1 servo (limit 4 and 4, brief-05, brief-06).

## Path of a ball, and clearing a jam

| Step | What moves it | If it jams |
|---|---|---|
| 1. Floor or FLOWER bottom, under the bar, to flaps | Driver drives onto it; flaps pull | Reverse intake, back away |
| 2. Over the lip onto the ramp | Flaps and belt | Reverse. NECTAR stays outside the bar |
| 3. Ramp to gate | Belt; up to 4 wait | Reverse intake. The clear plate lifts off by hand, also for power-off removal (robot-41) |
| 4. Gate to wheel | Gate opens, belt steps one ball | Run belt back with gate open; turn flywheel slowly backward |
| 5. Hood to CELL | Flywheel throws | Ball stopped in hood: slow reverse, or power off and reach in from the open rear top |

## One scoring cycle

**Driver:** drives into balls with intake on until the 4th stays at the nose; drives to the launch spot; turns to aim by sight; holds "shoot", and releases when the CELL starts to move.
**Software:** holds flywheel speed; for each ball, waits for speed, opens the gate, steps the belt one ball-length, closes the gate.

The ball exit is 2.2 in. ahead of the rear drive axle, so turning to aim moves it little [C]. There is no ball-count sensor.

## AUTO and end of match

- **AUTO:** start with the rear on the audience wall at X -12.75, facing +Y, 4 pre-loads in the ramp. Drive about 19 in. forward (LEAVE), shoot 4, then drive on encoders and the hub's heading sensor [A] by way of (x -40, y -26) and (-40, +26) to the red LOADING ZONE and stop partly inside: about 109 in. [C].
- **TELEOP:** launch from the audience side or far side, whichever CELL is up.
- **End:** at about 15 s left [A], drive to the LOADING ZONE and park.

## Geometry checks

- **Size:** 16 x 17.6 x 14 in. at start and throughout [A], inside 18 x 18 x 18 and 18 x 24 x 29 [S: robot-13 to 15, 20 to 22]. Nothing unfolds.
- **Shot** (no air drag, launch 11.9 in. high, target opening from 53.5 to 65.6 in. [S: field-39, 40], ball centre kept 1.65 in. inside the lower lip and 3 in. inside the peak [A]):
  - exit speed 192 to 209 in/s, about +/-4% [C];
  - at 201 in/s, any distance from 21 to 39 in. exit-to-lip works [C];
  - ball peaks near 59 in. and enters falling about 9 deg [C];
  - lip height and position off by 2 in. need 188 to 213 in/s across cases [C], so the preset must be adjustable.
- **Sideways:** 8.6 in. of room each side for the ball centre, about 15 deg at 32 in. [C].
- **Wheel speed:** about 2200 to 2700 rpm if the ball leaves at 0.5 to 0.4 of the wheel's surface speed [A, C]. The motor must hold this with margin: **needs datasheet**.
- **Ball clears the robot:** it passes over the wheel position at about 20 in. up [C]; nothing is above the robot.
- **Queue** (lead ball 2.9 in. back): 4th ball centre at y 14.6 to 15.3 for 2.65 to 2.95 balls [C], under the flap axis.
- **FLOWER** (ball resting on the 0.43 ring [S: field-65], robot stopped with the flap axis 2.7 in. short of the ball centre [A]): flaps overlap the ball 0.15 to 0.40 in. [C]; funnel walls clear an assumed 2.4 in. radius ring by 0.4 [C].

## How it's built

**Printed** (about 2.4 kg [A], on the Bambu P2S): side plates in halves, cross braces, funnel and ramp walls, belt bed, clear top plate, lips, hood, flywheel mounts, disc and guard, flap roller, belt and tyres, gears, pulleys, motor mounts, hub tray, sign plates. Long parts are split to fit the bed.

**Bought:** see `concept.json`. Motors, servo, one grip wheel, two omni wheels, a 135 mm hex shaft, coupler and two bearings for the flywheel, about 12 608 skateboard bearings, 8 mm rod, 3 mm rod, fasteners. The control system is also needed, outside that budget. The team's parts list is empty.

**Cost:** no prices are on file. To meet $350 of motors and servos (brief-09), the 5 items must average $70 or less [C]. To meet $100 of filament (brief-11), 2.4 kg must cost $41/kg or less [C], with no allowance for failed prints.

**Order** (parts printed before the practice; 2 hours each [A]):
1. Side plates, braces, drive motors, wheels. Drive it.
2. Hub, battery, switch, wiring, signs. Drive it from the gamepad.
3. Flywheel, hood, motor as one bolt-on module. Test-shoot and set the speed.
4. Ramp bed, plate, rollers, belt, gears, intake motor, bar, gate.
5. Join, clear jams, practice the shot; load the AUTO.

## What's unproven, worst first

1. **The shot.** One wheel with only 3.7 in. of contact on a light holed ball; speed must repeat within about 4%, and drag is ignored. *Test:* launcher module alone on a board, 50 POLLEN at a cardboard CELL at 53.5 in.; try squeeze 0.15 to 0.35 in.
2. **FLOWER pickup under the NECTAR bar.** Overlap is small and the bar passes the ring by 0.08 in. Without it, floor supply is 4 pre-loads, 4 in our GARDEN, spilled and loose balls. *Test:* printed FLOWER bottom, flap roller and bar on a hand-pushed cart, 20 tries; also push a NECTAR at the bar.
3. **Ramp feed.** A printed TPU belt may stretch or slip; the step per ball may drift. *Test:* cardboard ramp at 36 deg with real rollers, a drill, plate at 2.50, 2.65 and 2.80 gaps, 4 balls, 20 times.
4. **Flywheel recovery and double feeds.** *Test:* fire 4 in a row and log speed.
5. **Printed frame stiffness**, especially for the flywheel mount. *Test:* shake the step 3 module at speed; drive into a wall slowly.
6. **Cost and the 5-practice schedule.** *Test:* price the list; time the first build step.
