# cad/model.py

One mechanism in detailed CAD, in `designs/<concept>/cad/model.py`. Python with build123d 0.15. **Millimetres. X right, Y forward, Z up, Z = 0 on the TILES**, everything where it sits on the robot. (The blocky layouts use inches with x forward and y left, so convert.)

The file starts with its dimensions as named constants, each with a comment: `sourced` (where), `computed` or `assumed`. Then:

```python
PARTS = [
  {"name": "left side plate", "kind": "printed", "solid": plate, "material": "PETG",
   "up": (0, 90, 0), "walls": 4, "infill": 30, "qty": 1},
  {"name": "608 bearing left", "kind": "bought", "solid": brg, "part": "608", "basis": "sourced"},
  {"name": "intake axle", "kind": "bought", "solid": axle, "part": "8 mm rod", "basis": "sourced", "moves": "roller"},
  {"name": "ball at gate", "kind": "ball", "solid": ball}]
POSES = {"closed": {}, "open": {"gate": Location((0, 0, 0), (0, 35, 0))}}
OK = [("608 bearing *", "left side plate", "press fit, 0.05 each side")]
```

- **solid:** one build123d solid in its place on the robot. Two printed copies are two entries.
- **kind:** `printed`, `bought`, `ball` or `field`. Include every motor, bearing, shaft, screw, nut and insert the mechanism needs. Screws can be plain cylinders with heads. Put the size in the name (`screw M3 x 12 lid`): the script checks the drawn length, and that every bearing has a shaft through it.
- **color:** add `"color": "#c8102e"` to show a part in its real colour in the viewer. Leave it out for the usual colours.
- **soft:** add `"soft": True` to parts meant to bend, such as TPU flaps. Overlap with a ball is then reported as squeeze, not as a fault.
- **up:** rotation in degrees that turns the part from its place on the robot to how it prints. The script drops it onto the bed.
- **print settings:** `material` PLA, PETG or TPU, `walls`, `infill` in percent. `qty` is how many extra-identical parts to print, normally 1; use more only for spares.
- **moves** and **POSES:** each pose gives a moving group's `Location`, applied after the part's own place. Include both ends and the middle of every movement, and balls at each important step: name a ball group per ball and move it, or use `"poses": ["open"]` on a part to show it only there.
- **OK:** pairs that may overlap or touch, with the real reason. `*` matches any text. Use it for press fits, threads and squeezed balls, never to hide a clash. Name both parts as narrowly as you can. The full run lists what each entry excuses between parts that move apart: read those.

Then run:

```
python3 scripts/cad.py teams/<TEAM>/<GAME>/designs/<concept>
```

`--steps` writes a STEP file for every pose instead of just the first. It checks every solid, every overlap in every pose, that every part touches something that holds it, that there are screws, the size on the printer, overhangs under 30 degrees and slicing. It writes `cad/step/`, `cad/print/` (STL files, already turned for printing), `cad/report.json` and `cad/view.json`. Use `--fast` to skip slicing while you work, and `--only <text>` to look at the overlaps of matching parts.

Print times come from PrusaSlicer with ordinary settings, not from Bambu's slicer, so treat them as rough.

To see it: `python3 scripts/cad_view.py OUT.html <concept folder> --shots DIR`, then open the pictures. The page also works offline in a browser.
