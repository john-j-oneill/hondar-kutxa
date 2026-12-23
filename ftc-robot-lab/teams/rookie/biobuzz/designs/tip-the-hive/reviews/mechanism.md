# Mechanism review: tip-the-hive

[S] sourced, [C] computed by my script (positions scaled from `sketch.svg`, about +/-0.1 in.), [A] assumed. Overall size, sideways aim and the no-drag shot (193-209 in/s) check out [C].

1. **The ramp may not lift balls.** A belt climbing 36 deg only moves a ball that is pressed from above. Belt-to-plate gap is 2.65 in. [C], so squeeze is 0.30 / 0.15 / **0** in. for balls of 2.95 / 2.8 / 2.65 in. (+/-0.15 [A]); a small ball stalls or rolls back. The 12 in. TPU belt has nothing under it, so sag widens the gap further. The roller lets go just where the plate begins (0.01 in. overlap at 2.8) [C]. **Fix:** a printed bed under the belt, a plate on slots or springs set to 0.15 in. squeeze on the smallest ball, and a flexible lip from the plate to the roller.
2. **The intake as drawn does not reach a FLOWER ball.** Flap tips (3.2 in., axis 4.1 high) touch a 2.8 ball only if the axis gets within 1.31 in. of its centre horizontally [C]. The axis is above the middle ring's underside (3.55 [S: field-55]), and that ring presumably extends well past 1.31 in. from centre (top opening radius is 2.0 [S]), so the shaft hits it first. **Fix:** TPU flaps of about 4.6 in. diameter (reaches if the axis can come within 2.4 in. [C, A]), roller moved back 0.5 in. to stay under 18 in. Pull-out force is taken as fine (`gaps.md` 6).
3. **Shot spread is unproven.** At the 72 deg exit, speed must hold about +/-4% [C]. Ball size alone moves squeeze from 0.10 to 0.40 in. around the 0.25 setting [C, A], over only 3.7 in. of contact. With drag and spin (15-35 g [A]) the speed rises to about 197-250 in/s over 21-39 in. [C]; wheel rpm stays modest, so an adjustable preset covers the average, not the scatter. At 25 g a fixed 209 in/s works from 19 to 36 in. [C]. **Fix if the test scatters:** more contact (longer hood), sorted balls.
4. **The flywheel shaft is too short.** The bought hex shaft is 90 mm = 3.54 in. [S: kit list]; the channel inside is already 3.4 in. [A], leaving 1.8 mm per side for two walls, two bearings, the disc and the motor joint. No coupler is listed. **Fix:** buy a longer 5 mm hex shaft (about 130 mm [A]) and a coupler.
5. **The lower belt roller has no room.** Belt top is 0.65 in. high [C]. A sleeve around a 608 bearing (radius 0.43-0.55) would reach 0.13-0.34 in. below the floor [C]. **Fix:** bare 8 mm rod as the lower roller with bearings outside the channel (about 0.2 in. clearance), checked over TILE seams.
6. **It can tip back when pulling away.** Weight sits near the rear axle: front lifts at about 0.3 g (0.29-0.35) [C from masses, A], within what the drive can likely do, and that upsets the shot and AUTO. **Fix:** battery under the ramp near mid-length (about 0.47 g) and an acceleration ramp in software.

Still needs datasheets: HD Hex plus UltraPlanetary length, grip wheel width (must fit the 3.4 in. channel), Control Hub and battery placement (drawn in a 2.7 x 9 x 3 in. space).

**Verdict:** fix

**Most likely failure:** Balls stall or creep on the ramp, or reach the flywheel unevenly, because a rigid fixed-gap belt and plate cannot take up ball size, belt sag and printed-part error.

**Cheapest test that would settle it:** A cardboard or scrap ramp at 36 deg with a real belt, two rollers, a drill and a plate shimmed to gaps of 2.5, 2.65 and 2.8 in., feeding 4 real POLLEN 20 times; then the launcher module alone, 50 shots, for scatter.
