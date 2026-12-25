# known-spots-only: joining, after the fix round

`scripts/robot.py`, full run with the hang poses mapped: 0 problems, 684 parts, 21 poses, 9.82 kg, 7 motors. `robot.json` maps `hang_up` to drive's `hang_start` and `hang_end` to `hang_end`; no `ok` added. `ballast` is unmapped. Lift's `hang_partway` is unmapped: the arm has no pose at lift 190.

## Earlier rows

**Fixed, checked on the joined CAD**
- Arm cable: plate tie at Z 300 and channel tie at Z 408, 620 free; reaches full lift with about 35 spare, hangs to about Z 45 (computed).
- J7 inner foot screw gone; J9 turned; J10 x10; J1 nuts in the drive's table.
- Rear motor plates end at Y -193 below Z 60. Hang barrier and TILES drawn.
- J8 and J9 slots agree in lift's `CUTS`, `cross_plate()` and its DXF. Six lift DXFs exist; grommets are in the assembly steps.
- Masses, motor count, part names, bulkhead sheet share (2 sheets).

**Still open**

| Problem | Owner | Change |
|---|---|---|
| No price row: M3 button and flat heads, set screws, M3 x 12/20/30, M4 nut, washers, strap, ties, vinyl, ballast bar. So 1206.74 USD is short | purchaser | Add rows |
| Extension leads, joiners, chain link and tool, threadlocker, cement are not drawn, so not in `bom.csv` | purchaser | Order by hand |
| Tips backward near 0.3 g with the lift at BASKET | code | 0.2 g limit, braking and stick release included |

**New**

| Problem | Owner | Change |
|---|---|---|
| Arm leads run about 1.65 m (estimate): one extension will not reach the Expansion Hub | purchaser, arm | Lay a string before ordering; the two servo 4-packs allow two a lead |
| Cable loop is not modelled and hangs beside the latch servo and pin carrier | build | Mock with cord, run full lift by hand |
| Battery route in `drive/cad/cad.md` does not say how it passes the bulkhead | drive | Follow `interfaces.md`: left hole, then its front face |
| The barrier-to-rung 9 is a picture read; hooks and both hang poses rest on it | coach | Measure on a field before cutting hooks |
| Front wheels lift at about 21 N on the CHAMBER; CLIP force unknown (30 assumed) | coach | Measure the CLIP first |
| G410: a SAMPLE can run under the front; no skirt fitted | coach | Decide; `drive/cad/cad.md` gives both sides |
| Stub noses meet the barrier 3.8 under its top at the CHAMBER | coach | 20-approach test, also on a worn tile |
| `../cad/test_plan.md` still asks for 1 mm rubber; the pads are now 0.8 neoprene | arm | Correct the line |

## Checked

- Screws and nuts: the changed joints (J1, J7-J10) hold, and no new screw lacks a nut, insert or thread. The sign-post screws reach 1.9 of their 2.4 nuts, which will do.
- Tool paths for lift and carriage screws: clear in the order in `interfaces.md`.
- Bulkhead holes are open on both faces; the cable route across its front is clear in the poses tried.
- Hang against real solids, lift 318 to 0, rung at Y -217.3: only wheels, motor plates, stubs and carriers meet barrier or TILES (the front motor ties would only if the robot hung free). At lift 0 it hangs at about 82 deg, noses about 50 clear (drive's own figure 56 at 83). Not checked: rest of the SUBMERSIBLE, friction, swing.

**Not checked:** cables as solids, belt runs, hole sizes marked "measure" in the three `cad.md` files. Slides have no load rating.
