# launcher: stage 5, R3

**What it is.** The base plate on the front bar, the REV-41-1600 motor (0 cartridges) on it, and the 90 mm grip wheel (REV-41-1267) on the motor's 5 mm output. A POLLEN waits on top of the wheel and is thrown forward and up. The wheel is a direct drive: no gears, no belt, ratio 1:1.

**Check:** `python3 scripts/cad.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips/robot/launcher` gives 482 parts, 7 poses, 0 problems, 48 s. One printed part (base plate, 22 g, about 0.7 h). No OK entry is unused.

**Not drawn, and why:** the hood halves and the hood colour sensor (see Open). The backplate from the draft is also out (see Changes).

## How it goes together

1. The drive's front bar (Y 94 to 103, Z 64.5 to 78.6) holds the base plate. The drive module draws the three M3 inserts in the base and the three M3 x 16 screws from under the bar (J2). This module keeps the base holes at 4.0 mm, the insert's size, so the inserts sit in them with no overlap.
2. The motor stands on the base top (Z 82.6, X 14.5 to 104.5, Y 133.4 to 171.4 as a 38 mm square). Two M3 x 8 screws come up from under the base into its bottom, at (X 40, Y 148) and (X 90, Y 148). The bottom holes are **assumed**.
3. The output boss (22 dia, 6 long, X 8.5 to 14.5) and the 5 mm shaft (X -10.5 to 8.5) run into the wheel.
4. The wheel: tyre ring 90 dia, 25 wide, at X -10.5 to 14.5; web to X 3.5; hub boss 8.5 dia at X 3.5 to 8.5. The bore is 5.0 on the 5.0 shaft (touching). An M3 x 6 set screw in the hub boss at X 6, from above, grips the shaft.
5. The ball rests on the wheel top at Z 146.6. Balls drawn: nominal 2.8 in (71.1 mm), smallest 2.65 in (67.3 mm), largest 2.95 in (74.9 mm). Each ball sits at Z = 146.6 + r, so it touches the wheel and does not sink in.

## Fits and numbers

- Axis: X 2 (middle of the wheel), Y 152.4, Z 101.6 (interfaces.md section 2). Wheel top 146.6.
- Clearances: wheel face to the lift bottom shaft end (X -12.7) 2.2 mm; to the collar (X -12.9) 2.4 mm; wheel rear (Y 107.4) to the lift block and bush, clear. Gate closed (blade X -40 to 56, Z from 153): 6.5 mm above the wheel top.
- Holes: 3.6 mm for M3 clearance (3.0 + 0.3 each side), 4.0 mm for the inserts (4.0 mm insert drawn at the hole size, press fit).
- Heads: every screw head (5.5 mm) is wider than its 3.6 mm hole.
- Ratio: 1:1, direct. No gears or belt in this module.

## Changes from the interface, and why

1. **J2 screws are M3 x 16, not M3 x 20.** A 20 mm screw from under the bar would stand 1.9 mm proud of the base top into the launcher's space. The drive module already draws M3 x 16 at those spots. Engagement is 1.9 mm in the 4.0 mm insert, 0.1 mm short of the 2 mm rule. An M3 x 18 would give 3.9 mm; not priced, so left for the coach.
2. **The fourth J2 screw (backplate, at X 0, Y 100) is gone.** The drive module has no hole there, and the draft's backplate had only the bar to stand on, so it was not fastened. The backplate is out.
3. **The bar's inserts and screws are not drawn here.** The drive module already draws them at the same spots. Drawing them twice made overlaps, so I kept one copy, in the drive module.
4. **The intake's pocket ball sits at X 0; this module's ball at X 2** (the wheel's middle). The 2 mm does not matter for the stand-in check, but the intake owner may want to match it.

## Open

- **Hood halves and the hood colour sensor are not drawn.** The gate blade, closed, covers X -40 to 56 at Z 153 to 220 and Y 72 to 165. The left side (X below 15) has nothing to stand on in front of the bar (Y above 103) inside the interface's space. The colour sensor's only clear spot I found is over the motor, and it runs into the blade. To finish: the drive owner extends the front bar or adds a cross member at Y 165 to 200 under X -40 to 15, or the intake moves the gate. The colour sensor needs its own spot after that.
- **The ball has no rear stop and no side guard.** It is held only by the wheel. It can roll back off the wheel's rear, or slide sideways off the 25 mm wheel. The fix needs a bar hole at (0, 100) from the drive, or a guard that the lift and the motor leave room for.
- **Wheel axial hold** is one M3 set screw on a 5 mm shaft, with the boss face. It is weak. A hex shaft or a second set screw would be better.
- **Ball path** is open in my model, but there is no hood to guide the ball. Flight poses (nominal, Y 20 to 75 ahead) show no contact with this module.

## Measure before printing or buying

- Motor 0 cartridges: the real outline (38 AF hex, 43.6 across corners, drawn as a 38 square) and whether its bottom has M3 tapped holes at (X 40, Y 148) and (X 90, Y 148). The motor is in the kit as REV-41-1600.
- Wheel hub: where the 5 mm hex and the 12 holes sit, against the drawing REV-41-1267-DR.pdf (not yet checked).
- Ball diameter: 2.8 in (intake and field.md) or 2.9 in (dimensions.csv, a search result).
- Set screw M3 x 6: no part number priced.

## Model and print notes

- Stand-ins: the intake's real parts at rest, and its gate-open parts for the launch poses (gate moves across, the closed copies are kept out of them). Drive and electronics come from their files.
- Print: base plate only, PETG, 4 walls, 30%.
- No CAD outside `robot/launcher/cad/` was changed, and `interfaces.md` and `robot.json` were not touched.
