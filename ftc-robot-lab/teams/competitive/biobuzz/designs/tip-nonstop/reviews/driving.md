# Driving review: tip-nonstop (competitive team), after the fix round

Opinions, apart from the counts. From `concept.md`, `concept.json`, `sketch.svg`, `layout.md`, `layout.json` and `clashes.json`. Nothing is measured: sizes are the concept's or the layout's (assumed, or computed from assumed values).

## Earlier findings

| Finding | Now |
|---|---|
| Driver must know which size is next | **Partly fixed.** A colour sensor records each ball and software sets the speed. Touching balls, or a ramp reversed to clear a jam, can upset the record (test it). |
| Arch at the funnel | **Partly fixed.** The fingers now reach the funnel, but it is steeper (56 degrees, was 38; concept's figures), so arches are likelier (test it). |
| Fifth ball (G407) | **Partly fixed.** A longer queue and a "full" sensor help, but see objections 1 and 2. |
| Only one way to aim | **Fixed.** Manual fire and a keyed camera mount. |
| Long trips, defence | **Not fixed.** The 33 to 38 in. range does keep the front 3 in. or more off the wall. |

## What would go wrong now, worst first

1. **A full robot spits out its last ball** (test it; strong on the drawing). In `layout.json` the 4th POLLEN sits 1.6 in. inside the intake fingers, and no ramp roller reaches it; a 3rd NECTAR sits 2.1 in. inside. "Full" holds the intake reversed, which is the direction that throws balls out. From the station: the 4th ball pops out, the intake restarts, takes it back, spits it again. **Small change:** stop the intake when full instead of reversing it. Test: ramp module, load 4, reverse the roller.
2. **"Full" can show at 3 POLLEN** (test it). The sensor is 8 in. down the path; 3 POLLEN in a straight line reach 8.4. They clear it only by about 0.06 in. if they zigzag fully, and the layout's sensor sits inside the 3rd ball. From the station: the robot stops at three. **Small change:** move the sensor about 1.5 in. toward the mouth, where the funnel makes colour reading less certain.
3. **NECTAR in a 3.9 in. channel** (hunch). That is 0.15 in. a side, the same as the size variation `gaps.md` allows. A dented or oval ball drags or stops, and the driver reverses the ramp. Widen to 4.0 and recheck the zigzag.
4. **Arches in the steeper funnel** (test it). Same 30-pour cardboard test as before.
5. **The trip round the HIVE** (hunch), unchanged, now with a lid and more to go wrong on a robot someone is leaning on.

## Layout clashes (all cleared by small changes; all rest on placeholder sizes)

| Clash | Change |
|---|---|
| 3rd NECTAR into the intake core | thinner core (1.4 dia is from the sketch) |
| NECTAR into ramp roller 2 core | thinner core, or raise the roller 0.2 |
| Pushed-out hood hits the camera | move the camera down or aside and offset the aim in software |
| Ramp rollers 2 and 3 overlap; hub 0.06 from ramp motor | move roller 3 (done in layout); move the hub for wiring |

## Scorecard counts (before the scoring share)

**C5.** Powered functions: intake, ramp rollers, gate servo, flywheel = **4**, starting score 2. The gate is separately driven, so it counts as a job. Places drivers cannot clear: **0** (funnel, channel, ramp and hood all reverse; arch untested). **C5 = 2** (was 2).

**C6.** Collecting loose elements 1; aim by software with the listed camera 0; manual fire is only a fallback. No line-up under 1 in. **C6 = 5** (was 5).

**C7**

| Item | Count |
|---|---|
| Moving assemblies: intake, ramp, gate, launcher | 4 |
| Sensor software: field-relative drive, colour record and reject, full detection, tag aim, stop feeding when HIVE moves, flywheel speed hold, AUTO path | 7 |
| Bought kinds not in `parts.csv`: mecanum wheels, hubs, camera, colour sensor, beam break, bands or springs | 6 |
| **Total (was 15)** | **17** |

11 or more: **C7 = 0** (was 0).

## Result

- **Scores before the share:** C5 = 2, C6 = 5, C7 = 0 (unchanged)
- **Old verdict:** fix. **New verdict:** fix (two small changes, objections 1 and 2, then bench tests)
- **What dies first:** the 4th ball, pushed back out by the roller that is supposed to keep a 5th away.
- **What I'd steal from this:** intake in front and launcher facing back, so driving out to shoot leaves it already pointed at the HIVE.
