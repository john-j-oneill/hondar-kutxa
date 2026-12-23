# Mechanism recheck: tip-nonstop (after fix round and 3D layout)

S sourced, C computed, A assumed. Layout coordinates: x forward from robot centre (faces +/-8.8), z from the TILE.

## Earlier findings

| Finding | Now |
|---|---|
| 1. No room for front drive motors | **Fixed.** Under the ramp with chain; fits even at 5.5 in. long (C). |
| 2. Hood wrapped 20 degrees | **Fixed**: 60 degrees, 3.2 in. of arc, about 4 N (POLLEN) to 7 N (NECTAR) of friction (C, masses A). Slip untested. |
| 3. Two sizes, unknown order | **Mostly fixed**: colour sensor records each ball. Telling two touching POLLEN apart is untested. |
| 4. POLLEN zigzag | **Fixed** enough: 3.9 channel; spacing 2.57 against 2.8 (C). |
| 5. FLOWER pickup | **Partly fixed**: fingers physically reach the opening; they bend 1.2 to 1.8 on pipes and ring (A shapes). AUTO extra only. |
| 6. Build gaps | **Fixed** except wiring. |

Speeds with the 12 in. exit (C): about +/-5% holds. One setting of 220 in./s scores both sizes at d = 33 to 41, not from 31 as the concept says.

## Open faults, worst first

1. **NECTAR is pinched at the end of the crest (new).** The rigid floor runs to (x -3.6, z 8.87), almost under the wheel. Only the hood beyond it moves. A NECTAR resting there is squeezed 1.08 in. (30%), against 0.25 planned; a POLLEN 0.28 (C). The layout did not pose this point. Likely jam or stalled wheel. *Fix:* end the rigid floor at about x -2.4 and make the rest one sprung plate with the hood, slotted for the gate flag.
2. **NECTAR hits the intake core on the way up (worse than the layout shows).** Where the floor starts, the NECTAR's path passes 1.89 in. from the roller axle; it needs 2.5. Overlap 0.61 (C; the layout's 0.25 is the parked third ball). It hangs on the 1.4 core diameter (sketch). The ramp roller cores (0.75, A) also overlap by about 0.2. *Fix:* cores of 0.5 or less (hex shaft with a thin sleeve), and curve the floor foot back about 0.4. That gives 0.12 clearance at the intake, and the ramp rollers clear.
3. **Weak hand-over to the wheel.** Roller 1's fingers leave a POLLEN about 0.3 in. before the wheel takes it, on a 30 degree climb (C; finger size A). The next ball pushes it, but the last of a queue may sit there. *Fix:* 1.5 radius fingers (leaves 0.1 to the wheel).
4. **Hood meets camera** at full NECTAR travel (0.16 cu in; camera size A). *Fix:* lower the camera 0.5. Clears.
5. **No wiring room:** Control Hub 0.06 from the ramp motor (A sizes). *Fix:* move the ramp motor 0.5 forward. Clears.

The other layout faults (third NECTAR on the core, NECTAR under roller 2) are cleared by fix 2. Roller 3's 0.25 shift is harmless. No clash breaks the concept.

**Old verdict:** fix. **New verdict:** fix (small geometry changes, to be made before the side plates are printed).

**Most likely failure:** a NECTAR jams or slows badly at the rigid crest lip in front of the hood.

**Cheapest test that would settle it:** the bench launcher with the last 2 in. of ramp floor attached; feed both sizes by hand, once with a rigid lip and once with the lip sprung, and film exit speed.
