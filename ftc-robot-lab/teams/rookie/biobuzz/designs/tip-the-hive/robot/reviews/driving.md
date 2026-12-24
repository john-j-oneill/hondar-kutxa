# tip-the-hive: driving review of the finished robot

Opinions, from one pass over the joined CAD (ball swept into the nose and tail in the `start` pose, soft flaps left out) and the module notes. Nothing was physically tested. Strategy and stage 4 success rates taken as given.

## Objections, worst first

**1. Pickup needs the driver to be within about half an inch. (confident on the width; module: intake)**
The channel is 85 mm, a POLLEN about 71 to 75. `cad.md`: catches +/-13 to 17 mm. The sweep agrees: off centre, the ball hits the front of a channel wall. Two inches (51 mm) off is a clean miss, and the FLOWER approach is as tight. From the drive station: nose taps the ball, ball squirts away, driver backs up and re-lines, again and again. A tank drive cannot sidestep.
Smallest change: a flare on the mouth, half-width about 62 at the tip back to 42.5 over 30 mm (X 53..64 looks free; the round belt starts at 64). The nose is already at 17.56 in. of 18, so flare outward and back, not forward. Catches about +/-30. Test a NECTAR against it first (G408 is why the funnel went).

**2. Clearing anything means emptying the robot, and the driver cannot count. (confident on the shared motor, test it for the effect; module: none, software)**
One motor runs flaps and belt. The listed cure for a jam, a 5th ball or a NECTAR at the mouth is "reverse", which also carries the held balls back out. There is no ball sensor, so "stop at four" depends on a 12-year-old seeing under a ramp plate from across the field.
Smallest change: make reverse a short pulse (about 0.2 s per press), not a hold. Test (30 min): load 4, offer a 5th, find the pulse that spits it and keeps the four.

**3. A loose POLLEN can get under the tail while reversing. (test it; module: drive)**
The drive motors end at X +/-40, leaving an 80 mm gap. A 71 mm ball goes in and meets the rear beam (underside 60) and battery strap (59), 11 mm lower than its top (15 mm for a 75), 20 to 35 mm ahead of the driven axle. NECTAR does not fit. If it wedges, the rear wheels unload and the robot sits there spinning.
Test (10 min): reverse onto a ball at the centre of the tail, 20 times, slow and fast.
Smallest change: one printed bar across the gap at the rear face of the motors, underside about 30, so the ball is pushed away.

**4. The main switch is the back left corner of the robot. (hunch; module: drive)**
It spans X -194..-169, Y -212..-161, Z 140..165: level with the wheel's side (-195) and 2 mm behind its rear (-210), lever outward. An opponent leaning there, or a reverse into the wall at an angle, has only a printed lip and one cable tie between it and a dead robot.
Smallest change: move switch and bracket about 40 mm forward on the same plate, ahead of the corner and behind the sign (which starts at Y -76), and thicken the lip past the lever tip. Recheck the battery-to-switch cable.

**5. A flat belt failure is not a between-match repair. (confident; module: intake)**
`cad.md`: guard off, right plates' screws, 3 bed screws, 2 M3x30, the gear, then the right wall. `interfaces.md` adds 3 launcher screws, the right rail and the sign carrier. Students will not do that in a queue.
Smallest change: no redesign. Time it once at practice, set the belt tension well before the event, and carry a printed spare. If it takes over 10 minutes, treat the belt as an overnight repair. Carry spare round belt cut to length and weld it on the robot.

## What is fine
Aiming is forgiving (about 15 degrees each side, 21 to 39 in. range, per the concept), so 5 degrees or 2 inches off at the launch spot should not matter. The flywheel motor has plenty of speed in hand for a low battery if the code holds speed. The nose braces stop floor balls entering the side pockets deeply.

## Verdict

- **Verdict:** fix
- **What dies first:** the driver's cycle time, lost to lining up an 85 mm mouth on a 71 mm ball.
- **What I'd steal from this:** the wide, forgiving shot from one wheel and a fixed hood.
