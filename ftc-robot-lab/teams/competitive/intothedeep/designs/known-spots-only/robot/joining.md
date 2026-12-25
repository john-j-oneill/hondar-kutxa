# known-spots-only: joining

`scripts/robot.py`: 0 problems, 619 parts, 21 poses. No `ok` added. mm; frame as `interfaces.md`.

| Problem | Owner | Change |
|---|---|---|
| Arm cable loop (750, tie at Z 200, tray): 800 is needed at full lift; at low lift 600 is slack and drags on the TILES | arm, lift | Fixed tie on the left channel near Z 410, moving tie on the plate at Z 300 (lift 0), 620 free, routed at X -175 and behind the plate. Lowest point about Z 45. Replaces the tray tie. Mock up with cord first |
| J7 inner foot screw cannot be tightened: motor A is over it, and the motors must go on their plate first | lift | Delete screw and nut; 3 spacer screws hold that plate. Assembly: screw both motors to the inner plate before it meets the gears |
| J9: screw head faces the left slide, 10 away; no key fits | lift | Turn it: head on +X, nut on -X |
| J10: M3 x 8 reaches only 1.7 into the 4 slot nuts | lift | M3 x 10 |
| J1 nuts are not in drive's assembly step 2; they cannot go in once the frame is closed | drive, lift | Drive: load 6 in the mid cross member's front slot. Lift: load all top-beam nuts before the side plates |
| Hang: rear plates reach Y -197.5, level with the wheels (-198), and meet the barrier with them; a PETG corner can catch where a wheel rolls | drive | Rear plates: nothing below Z 60 behind Y -193 |
| Hang has no barrier or TILES behind or under the robot | drive | Add poses `hang_start` (flat; barrier Y -226.5..-201.1, Z 0..50.8) and `hang_end` (barrier and TILES turned 82.8 deg about the rung centre Y -210, Z 177.8, which stands 495.3 high). Integrator then maps them in `robot.json` |
| Slots J8, J9 are cut here but not in `cross-plate.dxf` | arm | Add the 3 slots to `cross_plate()` |
| Lift's 6 aluminium parts have no drawing to cut from | lift | Export 1:1 DXFs. Deburr or grommet the bulkhead's three 34 holes: cables from the rear (battery, arm, latch, sensor) pass through them |
| Mass 11.02 kg is wrong: steel assumed. Real about 9.7 | arm | `mass_g`: cross plate 425, 40T 69, extrusion 84, 10T 2, touch sensor 10, wrist horn 12, claw horn 5, pads 1.5 |
| 9 motors counted, 7 fitted | lift | "plug space" parts must not start with `REV-41-1600` |
| One item, two names; many unpriced | all three | Start `part` with the price row: `2800-0003-0006/8/10`, `M07000.030.0014`, `M51050.030.0016`, `2800-0004-0005/12`, `REV-41-1126`, `RX-M3Sx4.0`, `NO-PART-NUMBER-M4x6-INSERT` and `-M4x8.1-INSERT`, `BULK-RS-NHS40-218` (pads) |
| No price row: M3 button and flat heads, set screws, M3 x 12/20/30, M4 nut, washers, strap, zip ties. Not drawn, so not in `bom.csv`: extension leads and joiners, chain link and tool, threadlocker, cement | purchaser | Add rows; order leads by hand (see `../cad/cad.md`). Parts total 1132.71 USD leaves all these out |
| Bulkhead's sheet `uses` is computed from its thickness | lift | Use X by Z. Two sheets is still right |
| Tips backward at 0.30 g with the lift at BASKET | code | Cap acceleration while raised (under 0.2 g) |

**Departures, all accepted.** Lift: stages 1/4, 1/2, 3/4, 1; blocks screwed through the cube's rear wall; short plate bearings, 31 stubs, shaft X -188..148; upright servo to X -176; washers, longer screws; motor-plate window. Drive: switch to Y -159; tapped stubs; plate shelf and notch; 436 wide at the widest stubs; battery out rightward; right sign off for Hub side ports; full stub travel only at half spacing 163..185 and to 137; thin outer hub threads; SAMPLE lengthwise only.

**Checked, found right**
- J1-J6, J8, J11: holes line up on both sides and each screw ends in its nut, slot or thread. J11 has only 1.8 of thread (arm's known item: measure).
- Lift and carriage screws: tool paths clear except as above. Bulkhead holes and motor-lead paths open. No part drawn twice.
- Hang against real solids, lift 317.5 to 0: only wheels, motor plates and stubs meet barrier or TILES. At lift 0: 82.8 deg, 56 clear of the barrier, 58 off the TILES; stubs carry about 10 N each on the way (computed). Not checked: rest of the SUBMERSIBLE, friction, swing.
- Start 16.8 x 17.5 x 17.6 in. Centre of mass at the corrected masses (-5, -66, 148): tips at 0.98 g forward, 0.64 back, 1.26 sideways. 7 motors, 3 servos. 2 slide kits and 2 aluminium sheets are right.

**Not checked:** cables as solids, belt runs, hole patterns marked "measure" in both `cad.md` files.
