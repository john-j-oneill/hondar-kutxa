# Mechanism review (CAD): tip-nonstop, ramp, gate and launcher

Measured from `cad/model.py` with my own script (computed). Ball sizes, band modulus, speeds and the servo slew are assumed. No funnel is modelled, so the hand-over into the channel is not checked.

**1. Smaller POLLEN has stretches with nothing driving it.** On the 46 degree floor, a 67.3 mm ball is untouched for 39 mm (s = 84 to 123) and 44.5 mm (154 to 199); at 71.1 mm, 14.5 and 21.5 mm; at 74.9 mm, 5.5 mm. A small ball held at the gate (s = 188) touches no roller, and elsewhere the tips reach it by only 1.3 to 1.8 mm. With no ball behind it, it must coast up, needing about 0.9 m/s from a barely touching tip, or it rolls back. **Smallest change:** 42 mm blades (now 35.5) on all three rollers, sliced into alternating discs so rollers 2 and 3 can overlap. Gaps fall to 1.5 and 8.5 mm. Check the 6 mm new overlap of roller 3 with the intake fingers, and NECTAR (blades bend about 36 mm).

**2. Roller 1 touches the flywheel.** Axle spacing is 80.4 mm, and 45 + 35.5 = 80.5 (clearance -0.1 mm). The blades span x = -49.5 to 49.5, across both wheels (|x| = 14 to 39). TPU tips would rub a wheel spinning at about 2370 rpm, and any longer blade (finding 1) hits it. **Change:** cut roller 1's blades away for |x| = 12 to 41, or keep them short there.

**3. The 4th ball cannot be counted, so a 5th is not detected.** With the queue at the gate, ball 3 sits over the colour sensor (s = 30) for every size. Ball 4 arrives touching it, so the sensor sees no change; the beam (s = 160) sees only ball 1. "Count arrivals in software" (`cad.md`) does not work. This is the G407 limit. **Change:** a second break beam at about s = -20 in the funnel walls. It clears ball 3 and sees ball 4 (POLLEN) or a 3rd NECTAR.

**4. The gate cannot separate balls while the ramp runs.** When ball 1 reaches the wheel, a touching follower's front is at s = 182, 40 mm short of the paddle face: about 33 ms at 1.2 m/s. A 90 degree servo swing takes about 0.2 s. The next ball goes through before the flywheel recovers. **Change:** software stops the ramp motor when the beam sees ball 1 leave, then closes the gate. No pose has a follower; add one.

**5. A queue of 3 NECTAR does not fit, and was not posed.** A big third NECTAR (s = -13) is 14 mm into the 35.6 mm intake core, and still 2.8 mm into the 12.7 mm core that `cad.md` asks for. It also bends the intake fingers 60 mm, more than their length outside the present core. **Change:** bare hex shaft as the core and the intake axle 3 mm or more higher, or limit NECTAR to 2.

**6. The hood's band force is a guess and may be far too high.** Four doubled #64 bands stretched from 89 to 139 mm give roughly 45 to 70 N before the hood moves (E = 1 to 1.5 MPa). The hood weighs about 1 N. A NECTAR must push that hard while squeezed about 6 mm; if it is softer, it stays squeezed up to 31 mm and stalls the wheel. **Change:** single thinner bands and two or three anchor holes; pick by test. Separately, the known camera clash goes to zero with the camera 8 mm lower.

Checked and fine: chain and gear directions (one motor turns all three rollers the same way), 4140 rpm free flywheel speed against 2370 needed, big POLLEN and NECTAR driven the whole way, and the exit path past the camera (3 mm for NECTAR).

- **Verdict:** fix
- **Most likely failure:** a small POLLEN, especially the last one, stops or rolls back below the gate and never reaches the flywheel.
- **Cheapest test that would settle it:** print the three rollers and channel on the bench stands, turn them at 317 rpm, and feed the smallest real POLLEN singly from the gate and from rest, 20 times each; hang a scale on the hood while there.
