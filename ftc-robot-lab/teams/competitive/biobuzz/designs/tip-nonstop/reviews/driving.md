# Driving review: tip-nonstop (competitive team)

Opinions, apart from the counts at the end. Based on `concept.md`, `concept.json` and `sketch.svg`; nothing built or tested. No number here is measured: robot sizes and ranges are the concept's own (assumed, or computed from assumed values), and test sizes (40 balls, 30 pours) are my suggestions (assumed). Rule limits are sourced where cited.

## Objections, worst first

1. **The driver has to know which size is next** (confident). The robot holds mixed POLLEN and NECTAR in single file and fires them one at a time, but nothing on it senses size. The speed trim is a driver button, and a student across the field, watching balls inside a ramp, will lose the order. From the station: one ball in a volley flies short or long for no obvious reason. Whether the trim is needed at all depends on the sprung hood (test it: on the bench launcher, one wheel speed, alternate the sizes, 40 of each, count hits on a cardboard opening; under an hour once the rig exists).

2. **Two balls arch where the funnel narrows** (test it). It narrows from 13.4 to 4.4 in. in about 6 in. (sketch), and spilled balls arrive in bunches. The intake fingers hardly reach the narrow end, so "spit" may spin over the arch. From the station: the intake runs, the count stops rising, and the driver spends seconds jerking backwards and forwards. Test: cardboard funnel on a 45 degree board with one roller on a drill, 30 pours of 6 mixed balls, then try reversing on each jam.

3. **A fifth ball** (hunch). The path fits 5 POLLEN, and the funnel and mouth can hold more in front of those. Two balls touching as they cross a beam break read as one. Reversing after the fourth only helps if the count is right. From the station: nothing, until the referee calls more than 4 (G407, sourced). Test: feed touching pairs past the two beam breaks by hand, 30 times.

4. **One camera is the only way it aims** (hunch). The camera sits low at the back, looking steeply up at tags on a CELL that moves as balls land. The concept gives no manual fire if the tags are lost, and a bumped mount shifts every shot the same way. From the station: the robot hunts, or aims confidently and misses four times. Add a fixed-speed fire button that the driver aims by eye, and a camera mount that bolts to one place only.

5. **Every full load may mean a trip round the HIVE** (hunch). The spill falls at one end and the new up CELL is at the other. The route goes outside the frame, and a defender can sit on it or lean on the robot while it lines up. At long range the front is also within about 1 in. of the wall, where the intake roller is exposed. From the station: long drives, few volleys. Students would spend their three weeks on the shot and the funnel, not on this.

## Scorecard counts (before the scoring share)

**C5, powered functions for the main scoring action**

| Function | Count |
|---|---|
| Intake roller (1 motor) | 1 |
| Ramp rollers (1 motor) | 1 |
| Gate servo | 1 |
| Flywheel (2 motors, one job) | 1 |
| **Total** | **4, starting score 2** |

Places an element can stick that drivers cannot clear: **0**. Under the roller, funnel, ramp, fifth ball and hood all have a reverse or a move. The arch (objection 2) is untested; if reversing fails to clear it, this is 1 and the score is 1. The concept's "hood lifted by hand after the MATCH" is a backup to reversing, so it is not counted.

**C5 = 2**

**C6, kinds of hand line-up**

| Line-up | Count |
|---|---|
| Collecting loose elements (spill, and NECTAR from the LOADING ZONE) | 1 |
| Aiming: software turn and speed from the USB camera, which is in the parts | 0 |
| FLOWER bottom and GARDEN: in AUTO only, done by software | 0 |

Total 1, starting score 5. No line-up closer than 1 in. I read driving into the 28 to 40 in. range band as ordinary driving; counted as its own line-up, the score would be 4.

**C6 = 5**

**C7, new things**

| Item | Count |
|---|---|
| Moving assemblies: intake, ramp, gate, launcher (hood included) | 4 |
| Sensor software: field-relative drive (IMU), ball count, tag aim, flywheel speed control, fire sequence (waits for speed), AUTO path | 6 |
| Bought kinds not in `parts.csv`: mecanum wheels, hubs, USB camera, beam breaks, bands or springs | 5 |
| **Total** | **15, so 11 or more** |

The most lenient reading (merge two software items, drop field-relative drive, count wheels with hubs, drop bands) still gives 11.

**C7 = 0**

## Result

- **Scores before the share:** C5 = 2, C6 = 5, C7 = 0
- **Verdict:** fix
- **What dies first:** the volley of mixed sizes, because the robot cannot tell which ball it is about to launch.
- **What I'd steal from this:** intake in front and launcher facing back, so driving out to the launch spot leaves it already pointed at the HIVE.
