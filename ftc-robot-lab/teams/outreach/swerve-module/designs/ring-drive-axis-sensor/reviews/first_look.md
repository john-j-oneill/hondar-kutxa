# First look: ring-drive-axis-sensor

Solids swept in step order, gear tips against neighbours, hand formulae. Method and assumed inputs are in `../../first_look.md`. Strengths and preload are assumed, so loads in newtons are rough.

1. **Sideways at the floor: the printed neck breaks at about 135 N** (16.9 mm, 30 MPa across layers, just below the lower 6003, 106 mm up). Fix: a larger neck (needs larger bearings or ring), or lower the 6003 pair; a steel M3 up the middle adds little.
2. **Steering torque path is not drawn at the neck pulley.** The solids show the pulley resting on top of the neck, clamped by one M3x50; the D flat is left out. Friction alone holds about 0.9 Nm (assumed 500 N) against a 2.5 Nm snag, and the sensor reads the pod, so a slip moves the wheel against the servo. Also 3.0 Nm at the two horn self-tappers in a jolt. Fix: draw a keyed socket at least 4 mm deep; four horn screws.
3. **Crown pinion teeth 36 MPa at stall, 35 at slip** (14T, 4 mm face, pitch-size drawing) against 50 assumed, far above the other meshes. Fix: 6 mm face.
4. **Assembly:** step 38 puts spacer 2 between two bearings already pressed in (22 mm spacer, 17 mm bore): drop it in between steps 36 and 37. Motor screw 2 and a servo screw sit under the belts when tension is set (4.9 and 11 mm free): reachable only with a ball-end key at 8 degrees. The M3x50 can only be tightened before the wheel goes on, and needs a 6 mm hole through the pod deck (not drawn).
5. **Belts and holding:** drive belt 60 N at stall against 26 working (75 maximum). The pod pinion has no screw and can lift 2.6 mm; frame flanges have about 1.3 mm of wall and no tongue (J3). Fix: longer set-screwed pinion; wider flanges with a locating tab.
6. **660 N:** holds at static (axle 165 MPa against 205; neck shoulder 11), axle not at the 1,320 N peak (330). 2,000 N at the corner passes through thin ribs and the upper bearing housing: 6 MPa direct, ring squash not checked.

Tooth tips, drawn here at pitch size, clear their neighbours with one module added.

Counts, same rule for all four: **90 pieces** (17 printed + 73; claimed 86: a fourth cut shaft, two motor leads, four frame inserts, less three horn screws that come with the servo) and **103 steps** (claimed 95: four plugs, four frame inserts, sensor zero; "resume print" is not a step).

**Verdict: fix.** Most likely failure: the neck snaps from a kick on the wheel. Cheapest test: print the pod deck with neck in two 6003s and pull at axle height to failure.
