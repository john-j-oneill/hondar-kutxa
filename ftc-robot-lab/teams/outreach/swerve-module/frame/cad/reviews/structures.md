# Frame: strength and stiffness

Nothing is measured. Driving loads and 660 N are fine except ledge 0's post. A wall lift, the 2,000 N knock and the corner key are not.

**Method.** Linear FEM (ccx, tet10) on the side part from `frame.py`: its two ends as module 0 sees them, each cut and clamped at mid-wall. The module is rigid, on the four ledges. Its contact with lugs and near faces (frame's CAD gaps 0.15; end plates 0.3) is solved from unit load cases. Walls as printed: 1.6 skin, core E 150 MPa (assumed for 15 %), E 2,000 skin; mesh mass 220 g = slicer's. Notch gap tried at 0, 0.15 and 0.15 ± 0.15 per ledge. No friction, so the lugs do all the screws' clamp would.
Stress = the value exceeded in 5 mm3 of skin (sharp corners' peaks rise with mesh). Mesh 1.0 mm at ledges (about 200k nodes a half), checked against 1.8: under 5 % apart except the 2,000 N notch stresses. Strength: 50 along layers (level), 30 across, 18 between layers in shear (0.6 x 30), all assumed. Margin = strength / stress.

## Findings, worst first

### 1. 2,000 N on a corner: margin about 0.6; 0.3 at a 4,000 N springy peak
| Hit | Worst place | MPa, direction | Margin |
|---|---|---|---|
| straight y | ledge 2 and 3 notch walls, z 115 | shear between layers 30 (20 on the coarse mesh) | 0.6 to 0.9 |
| diagonal | ledge 1 notch (99, 57, 115) | shear 26; across 32 | 0.7; 0.95 |
| straight x | ledge 1 notch; end plate A at the wall | shear 22; 18 | 0.8; 1.0 |
- Module side: lug 2 gets 1,340 N (y) and 1,380 N (diagonal) against about 700 N it can hold (`strength.py` of the module), so it shears first. Screws reach 800 N, over the 500 N preload.
- A straight x hit goes in through contacts nobody designed: the module's servo ledge beam on end plate A (0.3 gap, 1,900 N) and its flange 0 column on the hook post (0.15). Keep both. Without the first, the corner reaches 57 along (0.9).
- **Fix:** none found in the frame alone. Opening lug notches 2 and 3 to move y hits onto the flange faces made it worse (shear 60). The bumper in `gaps.md` is the way; or accept this knock bends lugs. Break test before trusting it.

### 2. Child lifts the robot by one wall (10 kg, no jerk): margin 0.6
- 98 N, 9.2 Nm into each corner. Ledge 2 root and gusset: shear between layers 29; end plate B at the wall 32 along (1.6). The front wall sags 6.5 deg at the corner. A jerk doubles it (0.3).
- Cause: end plate y (6 mm) carries the moment in twist to the next wall.
- **Fix (checked, coarse mesh):** make end plate y 12 thick from x 12 to 106 (added on the bay side, y 106.2 to 112.2), with the key screw's hole kept open. Ledge 2 shear 31 to 9 (**2.0**), plate at wall 34 to 7, sag 6.6 to 4.3 deg, about +12 g a side. Clears the module and every bought part but that screw and insert.

### 3. Ledge 0 post: 250 N sideways, margin 1.0
- Across layers 29 at the inside corner where the hook web's top meets the post (71, 6, 87). Cause: flange 0's screw (400 N) plus the module's servo beam bearing on the post's +x face (150 N) at z 92 to 101.
- 660 N up alone: 15 (1.9). Both together (not a required case): 42 (**0.7**).
- **Fix (checked, coarse mesh):** 45 deg gusset 5 x 5 in that corner: x 70.75 to 75.75, z 87 to 92, y 0 to 6.8. Across 30 to 22 (**1.4**); combined 42 to 37 (0.8). Clears the module, lifting included. An 8 mm one hits the deck; so does a thicker post.

### 4. Corner key: the bow tie does nothing until 0.75 mm of opening a side (breaks J3)
- The groove is 0.2 wider in x, but the flanks are only 16 deg from the pull, so they close after 0.2 / 0.28 = 0.75 mm. The two M3 x 8 (0.2 play) take all tension and shear first.
- If the screws strip or are left out, the lift case goes to 41 shear (0.4) at ledge 2.
- **Fix:** H key instead: waist 5, end blocks 9 wide x 3 deep, square shoulders, 0.1 gap, same depth and z. Groove walls stay 1.4 in the 12 mm edge. At 370 N: waist 6 MPa. Same footprint, clear of the module; not run in FEM.

### 5. Flange 0 screw is near its preload
- 435 N at 660 up, 420 N at 250 side (assumed preload 500: **1.15**; pull-out 1,170: 2.7). Both at once: 855 N, joint opens, pull-out 1.4.
- The module's review had 310 N on stiff ledges. Real ledges give: flange 0 gets 435, flange 1 nothing, flange 2 320, flange 3 nothing.
- **Fix:** threadlocker and re-tighten, as planned. Measure real preload and pull-out.

## Where the old hand sums are wrong
- "4 x 460 N a way": the lugs do not share like that. Worst under 250 N side: 55 to 200 N each, the rest through faces and screws. Notch gap barely changes screws or post stress (under 3 %), lug loads by about 2 times.
- Ledge 1's notch has no -y wall and only 0.5 of wall on +y (62.15 to 62.65); ledge 0's -x tab is 0.7 (64.15 to 64.85). Count neither.
- Ledge 0 never gets a 460 N lug load (96 N at most), so the 0.27 / 0.64 rows do not apply.
- One wheel off the floor: the corners give too. About **18 mm**, not 9.6 (hand sum: 8 mm of joint turn added). Corner stress stays low (about 3 margin).

## Fine
- 30 N at a wheel: steering axis tilts **0.34 deg** at most (limit 1), either notch gap.
- 250 N side, all other places: margin 1.6 or more. 660 up: 1.9 or more everywhere.
- 300 N lean on mid-wall (hand): 10 to 13 along, about 4; bends 1 to 3 mm.
- Battery, 20 g (113 N), cradle FEM, screws only: front wall 18 across with the pack tipping on its edge (**1.7**), 2.6 mm; ends 13 along (4); catch loaded up 15 across (2). The pack stands 52 above the front wall. Snap finger: hand, under 4 MPa to open.

## Far more material than needed
- Inner ends of both end plates under driving loads: under 4.5 MPa. They only work in knocks.
- Side walls: 12 along and 7 in shear at most in driving and 660 N cases (margin 2.6 or more). Fewer perimeters would likely do; not checked, and twist and lift would go up.

## Assumed
Strengths, E, core stiffness, preload, pull-out, knock height (z 70 and 117 tried), battery 20 g, the lift and lean loads, mid-wall clamp (no load path through the far corners), rigid module (stiffer than real: face contacts may carry less), no friction, hubs adding no stiffness. FEM says nothing about creep, fatigue, loose screws or a poor print.

**Weakest:** ledge 2 root at the corner, wall lift, 0.6 (2,000 N knock about the same). **How sure:** fair for driving loads; low for knocks (gaps and contacts decide them). The print's strength between layers matters most.

## One break test
Print the left and front sides' corner ends (150 long is enough), keys, and a 6 mm plywood dummy of the four flanges with lugs. Clamp the left wall, hang weight 200 mm out on the front wall. Predicted: it sags about 20 mm at 4.7 kg and cracks level at ledge 2's root between 3 and 6 kg. With the 12 mm end plate it should hold 9 kg.
