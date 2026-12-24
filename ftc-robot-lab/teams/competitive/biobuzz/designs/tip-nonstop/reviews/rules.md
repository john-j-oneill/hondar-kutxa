# Rules review: tip-nonstop (after fix round and 3D layout)

Manual TU12. Checked against `concept.md`, `concept.json`, `sketch.svg`, `layout.md`, `layout.json`, `clashes.json` and `field.md`. Legality only. Most layout sizes are assumed.

**Gate: pass.** 8 motors (limit 8), 1 servo (limit 8), 1 Control Hub and 1 Expansion Hub (R701). 8 motor ports for 8 motors, one each (4 per hub is hardware knowledge; R505 allows 2 per port and gives no port count). No spare motor or motor port.

| Earlier finding (rule) | Now |
|---|---|
| 8 motors, one hub (R505) | **Fixed.** REV-31-1153 added |
| Fifth ball (G407, p. 106) | **Partly fixed.** A 5th cannot enter the 3.9 in. channel, but the 4th sits in the funnel, about 9 in. wide there, so extras can sit beside or ahead of it until the reversed roller throws them out. No hard stop |
| Opponent NECTAR (G408) | **Partly fixed.** Colour sensor and reverse added. See the sensor position below |
| Size (R102) | **Fixed, tight.** Layout 17.6 x 17.5 x 15.0 in.; about 0.2 in. a side to spare |
| Moving hood (R105) | **Fixed.** Hard stop listed (not modelled) |
| HIVE (G417) | **Fixed in software** (own-CELL aim, stop feeding when it moves). Untested. Manual fire relies on the driver |
| Motors after periods (G403, G404) | **Fixed** |
| Spilled balls (G409) | **Partly fixed.** Lid covers the ramp. Front and launcher remain open; low risk |
| Intake at a FLOWER (G415, G418, pp. 109-110) | **Not fixed.** The intake reaches the POLLEN (tips about 0.45 in. past its near face), but fingers also reach about 1.8 in. inside the opening above the middle ring, from the side, between the pipes |
| Motor, servo (R501, R502) | **Settled:** REV-41-1291 inside; servo 2.1 A and 1.73 W |
| Switch, camera, removing balls (R603, R708, R203) | **Fixed:** REV-31-1387, UVC camera, lid lifts and rollers turn by hand |

**Layout clashes and faults**

| Fault | Small change? |
|---|---|
| 3rd NECTAR hits intake core by 0.25 in. | Yes: core 1.4 to 1.0 in. (core size assumed) |
| NECTAR hits ramp roller 2 core by 0.2 in. | Yes: thinner hub at roller 2 (0.75 assumed). Moving the roller would lose POLLEN grip |
| Hood with NECTAR hits camera | Yes: drop camera and switch about 0.3 in. (camera size and hood travel assumed) |
| Ramp roller fingers overlap | Already cleared by moving roller 3 0.25 in. |
| **Not flagged by the layout:** colour sensor sits at the **3rd** POLLEN, not the 4th | Yes: move it about 3 in. along the path toward the mouth. As placed it reads "full" at 3, and an opponent NECTAR arriving 4th never reaches it (G408). `concept.md` says 8 in. from the gate is clear with 3 POLLEN; by the layout's positions it is not |

None of these breaks the concept. Also for the builder: the 4th POLLEN sits inside the finger sweep, so "hold reversed when full" may throw it out. That breaks no rule.

**G418 remedy:** drop the FLOWER step, in AUTO and TELEOP, unless a printed FLOWER test shows the fingers touch nothing above the ring. The answer hangs on assumed ring and pipe sizes.

**Inspection to-do**
- Signs: two sides, red and blue plates, white numbers (R401-R403). Make plates at least 2.75 in. tall: 2.25 in. numbers need about 0.25 in. of background all round.
- Wire gauge and colour, 20 A fuse, frame isolation, hub and sensor power (R601-R613).
- Guard the switch on the rear face from robot contact (R603).
- Pick a single-sensor UVC camera (R708); set up Wi-Fi and device names (R705, R711).
- Trial in a sizing box with screw heads and wiring on.
- Check balls come out with power off (R203).

**Verdict:** old **fixable**, new **legal**.

**Most likely penalty:** controlling a fifth ball in the wide funnel during a spill sweep (G407).
