# layout.json

One blocky 3D layout per concept, in `designs/<concept>/layout.json`. Inches and degrees. x is forward, y is left, z is up; the origin is on the floor under the middle of the start box.

```json
{"concept": "example",
 "parts": [
  {"name": "left rail", "group": "frame", "shape": "box", "size": [16, 1, 2], "at": [0, 7, 3], "basis": "computed"},
  {"name": "front left wheel", "group": "drive", "shape": "cyl", "d": 3.54, "len": 1, "axis": "y", "at": [5, 8.1, 1.77], "basis": "sourced", "ok_with": {"left rail": "axle passes through"}},
  {"name": "tray floor", "group": "lift", "shape": "box", "size": [8, 5, 0.2], "at": [2, 0, 4], "rot": [0, -10, 0], "moves": ["lift"], "basis": "assumed", "color": "#0066cc"}],
 "poses": {
  "start": {},
  "raised": {"moves": {"lift": {"move": [2, 0, 12], "rot": [0, 0, 0], "about": [0, 0, 0]}}, "hide": ["ball 5"]}}}
```

- **shape:** `box` (`size` x, y, z), `cyl` (`d`, `len`, `axis`), `tube` (as `cyl`, plus `hole`), `sphere` (`d`). `at` is the centre. `rot` turns the part about its centre: x first, then y, then z, about fixed axes. A positive y turn tips the front end down.
- **group:** `frame`, `drive`, `motor`, `servo`, `electronics`, `printed`, `lift`, `intake`, `launcher`, `sign`, or `ball` and `field`. `ball` and `field` parts don't count toward the robot's size.
- **moves:** the moving groups a part belongs to, innermost first. In a pose each group turns by `rot` about `about`, then shifts by `move`.
- **basis:** where the size came from: `sourced`, `computed` or `assumed`.
- **ok_with:** names or groups this part may overlap, each with the reason. Use it for real joints (a shaft in its bearing, a ball squeezed by flaps), never to hide a clash.
- **poses:** `start` is the start position. Add `full` for the largest size, the scoring position, and at least one halfway point of every large movement.
