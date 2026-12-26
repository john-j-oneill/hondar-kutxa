# hive-tips robot: interfaces (stage 5, R2, revision 2)

**Units:** mm. X right, Y forward, Z up, Z = 0 on the tiles. **measured** = from `cad/model.py` by script (scratchpad `qh/integrate`); **simulated** = a 2-D or 3-D rigid-ball model, not a test; **assumed** = not checked.

## 0. Status: the ball transfer is NOT settled

The lift-to-magazine transfer is the blocking item. I could not find a design that I can check. What I measured:

- **Lane:** the ball rides the chain at X -102 (Y 4.0 in), 35.6 mm radius. The paddle band is X -113 to -90 (**measured**). A ramp cannot sit under the lane, because it would meet the band.
- **Where the ball leaves:** the ball is held on the top wrap by gravity until about 178 deg of the wrap (**simulated**, chain 4.5 in/s). It leaves at X -102, Y -111, Z 348, t 266 (column frame: t up the column from its outlet, n across its depth, rear wall at n -40). That is at the column's rear, not its centre.
- **The ramp is fixed by the column.** Its top face (**measured**) runs X -86 (high edge) to X -38 (low edge), t 242 to 303, n -40 to -17. Only the Z band 13 to 15 under the top wrap can hold it.

Options checked, all rejected:

1. **Guide plate on the top block, X -123 to -116 (the draft).** Fails. The ball's centre would be 21.6 mm off the 8.6 mm chain strip (half-width 4.3), so it tips off the chain. The plate's top corner also touches the ball on the wrap at about 160 deg (**measured**, 1.29 in against 1.40 needed).
2. **Plate below the wrap (top at Z 12.4).** Clears the wrap, but the ramp sits in the same Z band, so the ball lands before it reaches the plate. Conflicts with the column geometry.
3. **Move the lane or the column.** The lane is set by the FLOWER centre (opening 3.55 in nominal, 2.55 worst). The column is set by the launcher axis. No room.
4. **Stop lip and rear-wall extension (the draft roll fix).** The 3-D roll (**simulated**) pushes the landing ball onto the ramp's high edge, not into the port. Not reliable.

**Recommended next step (intake-lift owner, a layout round):** choose between a **powered flap** (a spare REV-41-3334, which keeps servos at 2 of 4) that sweeps the ball off the top wrap at the 178 deg departure with no chain support, and a **redesigned lift top** that releases the ball over a supported surface. Each needs a 3-D drop test (20 drops, count port entries). Until then, treat the transfer as open.

## 1. Modules (three new, as `pipeline/stage5.md` allows)

| Module | Job | Owns | Space it may use |
|---|---|---|---|
| **intake** (`../cad`, built) | pull, lift, transfer, hold 4, release one | grip wheel, Core Hex, shaft, bushes, collars; chain, paddles, links, lift blocks, rails, side door; ramp and block; magazine walls, cap, bracket; S1 servo, horn, crank, blade; nose sensor and bracket | its solids only (below) |
| **launcher** | throw into the CELL | flywheel REV-41-1600, 90 mm wheel, backplate, hood halves, hood colour sensor | the keep-out-free volume below the magazine outlet: X -80 to 105, Y 94 to 216, Z 78.6 to 185, less what section 2 gives to others (assumed) |
| **drive** | move; carry the rest | 2 drive motors, drive mounts, grip and omni wheels, side rails, chassis floor, electronics deck | as section 2 says: wheels at X ±211, floor top Z 16.15, deck Z 80.0 to 85.1 |
| **electronics** | power and control | Control Hub, battery, switch and rear panel, sign post, top and side panels, all wiring | hub and battery on the deck; switch at X 0, Y -216, Z 292; post at X -89, Y -191 (assumed) |

**What the intake really fills (measured):** 238 solids, 2,366 cm³ in a bounding box of about 372 × 380 × 420 mm (59 L). That is about 4% of its box. Its bounding box is not a space to give away. The **keep-outs** the other modules must respect are: the paddle sweep (the lift top and bottom wraps to radius 66 mm, Y 90 to 113 mm); the ball lane (X -102 ± 40 along the lift and the top wrap); the column (X -40 to 40 at its t and n, t 0 to 307); the S1 crank arc (radius 65 mm about its horn); the door swing (to Y 7.6 in). Everything else is free.

## 2. Joints and the drive outlines (final numbers)

Every shape below is a plain solid in CAD mm. The check puts each one against the intake in all 37 poses including the 20 flight sweeps. Result: **no overlap above 1 mm³**; the only contacts are the ones listed as meant.

**Drive outlines**
- **Floor:** Z 4.15 to 16.15 (top = foot level). Outline (X, Y): (-180, 94), (160, 94), (160, 196), (-165, 196), (-165, 215), (-180, 215). Cut out: X -120 to -84, Y 90 to 160 (the lift's bottom wrap runs through there, Z 10 to 137). Touches (meant): intake feet, motor flanges and bearing blocks on Z 16.15 (0.00 mm).
- **Deck (electronics tray):** Z 80.0 to 85.1. Outline (X, Y): (-86, -209), (150, -209), (150, 86), (-86, 86), plus a tab X -104 to -86, Y -203 to -178 for the sign post (J4). Sits on the rails' top. Clears the intake's right side plate (X 152) by 2 mm.
- **Side rails:** Z 64.5 to 80.0, X -128 to -118 (left) and 108 to 123 (right), Y -203 to 102. Moved from X ±116 because the intake's lift lane (X -113 to -90) and the intake's own rail R (X -147 to -114) overlap there.
- **Cross-members:** X -118 to -81.3 (left) and 81.3 to 108 (right), Y -22.9 to 22.9, Z 64.5 to 80.0. They tie the drive mounts to the rails. Touch the rails and the drive mounts (meant).
- **Front bar:** X -20 to 90, Y 94 to 103, Z 64.5 to 78.6.
- **Posts:** 9 x 9, Z 16.15 to 64.5, at (X -122.5, Y 99) and (X 115.5, Y 99) under the rails, and (X -10, Y 98.5) and (X 75, Y 98.5) under the bar.

**Joints**
- **J1 intake to floor.** M3 x 8 from above through each foot's 3.6 mm hole into a 4.0 mm heat-set insert, 4 mm deep, in the floor top. Insert side: floor. Feet (X, Y): (-28, 99), (-28, 142), (-46, 99), (-46, 142) [lift tall block]; (-170, 168), (-170, 213) [outboard block]; (20, 190), (154, 190) [motor flanges, on the floor extension to Y 196]. The outboard foot at Y 213 is 3 mm from the FLOWER tube's assumed wall (field size is assumed): intake owner moves it to Y 196.
- **J1b intake side plates.** The intake's side plates (X -208 to -193 and 152 to 172, Y -76 to 117, base flanges on Z 16.15) have no floor under them. **Open:** the drive owner decides (floor outside the wheels, or a side rail at Z 4 to 16). Wheel clearance to the plate relief is 0.38 mm (measured).
- **J2 launcher to drive.** Launcher base plate: X 15.5 to 105, Y 94 to 174, Z 78.6 to 82.6 (launcher module). Lap onto the front bar, Y 94 to 103, X 15.5 to 90. **Screws:** 3 x M3 x 20 from under the bar (head Z 64.5), up through the bar (14.1) into 4.0 mm inserts in the base underside, 4 mm deep, at (X 25, Y 98.5), (X 60, Y 98.5), (X 85, Y 98.5). Insert side: launcher base. Motor (REV-41-1600, 0 cartridges): axis along X at Y 152.4, Z 101.6, body X 14.5 to 104.5, 38 mm square (Y 133.4 to 171.4, Z 82.6 to 120.6), sits on the base top. Its clamp is assumed. Flywheel (REV-41-1267, 90 mm, **25 mm wide**, `dimensions.csv`): X -10.5 to 14.5, centred Y 152.4, Z 101.6. Checked: 2.2 mm clear of the lift bottom shaft end (X -12.7) and 2.4 mm of the collar (X -12.9). The ball rests on the wheel (meant contact).
- **J2b load path.** Launcher to base, base to bar (3 screws), bar to posts, posts to floor (below), floor to rails through the posts (below), rails to cross-members and drive mounts, mounts to motors to wheels.
- **J2c floor posts:** 2 x M3 x 16 per post from the floor underside (head Z 4.15), up through the floor (12.0) into 4.0 mm inserts in the post bottom, 4 mm deep.
- **J2d rail posts:** 2 x M3 x 20 per post from the rail top (head Z 80.0), down through the rail (15.5) into inserts in the post top, 4 mm deep.
- **J3 hub to deck.** The hub (layout 143 mm along Y, 103 mm across X) lies on the deck top at Z 85.1. Four M3 x 35 from the hub's top through its 3.4 holes at **(X ±44, Y -163.1 and -35.1)**, into 4.0 mm inserts in the deck top, 4 mm deep. Insert side: deck. Checked (corrected from the earlier X ±64, Y -143/-55, which had the hub's axes swapped). Battery: X 53.7 to 144.7, Y -158.4 to -44.8, Z 85.1 to 108.1, on the deck; strapped, no screws (assumed). Checked clear of the hub by 2 mm.
- **J4 sign post to deck.** Two M3 x 10 from under the deck (head Z 80.0), up through the deck (5.1) into 4.0 mm inserts in the post base (post base at Z 85.1), 4 mm deep, at (X -93.9, Y -190.5) and (X -83.9, Y -190.5).
- **Drive motors (REV-41-1600, 2 cartridges, assumed body 38 mm square, axis along X at Y 0, Z 45):** left X -195 to -81.3, right 81.3 to 195. Mount to the drive mount face (X ±81.3, contact). Wheels: drive wheel L X -223.5 to -198.5, R 198.5 to 223.5, 90 mm dia, Y 0, Z 45. Omnis: X ±(211 to 226), Y ±132, 90 mm dia. Checked: wheels clear the intake's side plate relief by 0.38 mm.

## 3. Changes to finished CAD (intake)

- **Cuts the overlap check needs from the intake: none.** The drive, launcher and electronics outlines above were moved to fit the intake instead.
- **Asked of the intake owner (not a clash):** move the outboard foot from Y 213 to Y 196 (3 mm from the FLOWER's assumed wall).

- The four additions from revision 1 are withdrawn. Remaining changes: the bush bores and the top inboard block split (`cad.md` items 2 and 3), the tapped-hole pilot holes (4), the link tab thickness (5), and the ball poses (already listed in the transfer section).
- Review items for the intake owner (not decided here): **cut the lift to 4 flights and add a magazine-top stop** (mechanism review, finding 1: six flights and a ramp can hold a fifth ball); **match the grip feed to the lift** (mechanism finding 2: grip 3.8 in/s against lift 3.0); a **blind-stall sensor** or a lift check (driving review, objection 2).

## 4. Cables

- Wire: main battery and switch 18 AWG (robot-137); Core Hex and servo 22 AWG (robot-138); I2C and signal 28 AWG (robot-139). No parallel wires (robot-141).
- Ports: one motor per hub motor port (4 ports): drive L, drive R, launcher, Core Hex (the hub then drives each separately). Servo ports, two per port max (robot-99): S1 (and a flap if chosen). Colour sensors: the two I2C ports.
- Route: the Core Hex cable runs from the intake (X 7.6 in, the front) back along the -Y side under the floor rail, outside the paddle band and the lane (assumed).

## 5. Assembly

Order: (1) drive floor, deck, motors, wheels; (2) J1 intake feet and intake motor; (3) lift blocks, shafts, chain, paddles (turn by hand before the ramp); (4) side door on its pins; (5) magazine, S1 gate, cap; (6) nose sensor; (7) ramp and block (after the transfer is settled); (8) launcher; (9) electronics. Hub screws (J3) are reachable from above, since the magazine bottom is at Z 157 and the hub top at Z 111. Assumed.

## 6. Budget (mass, filament, print hours)

| Module | Printed mass | Print hours | Basis |
|---|---|---|---|
| intake | 2,021 g; about 1,780 g without the bench (12%) | 68 (rough) | **measured** from report.json, bench part assumed |
| launcher | ~120 g | ~4 | assumed (hood, backplate, bracket) |
| drive | ~760 g | ~22 | assumed (mounts, four quadrants, rails, deck) |
| electronics | ~350 g | ~10 | assumed (tray halves, switch plate, post, panels) |
| **Total** | **~3.0 kg** | **~104 h** | the concept's 2.2 kg (assumed) was low |

Motors: 4 of 4 (drive 2, launcher 1, Core Hex 1). Servos: 1 of 4 (S1), or 2 with a flap. Robot weight: no limit (robot-19). Filament: $50 to 100 (brief-11); price not in the workspace, so needs price. Bought parts: 141 intake rows (report.json); others not counted.

## 7. Left over

- Transfer: section 0, owner intake; blocking.
- Intake items: `cad.md` 2 to 6; reviews above.
- Electronics: fifth ball, current caps, 1 N m software cap (`cad.md` 6); the hub and battery leads.
- Drive: floor, deck, J1 and J2 holes, the wheels' mass balance.

## Still assumed

Floor and deck levels, launcher and electronics volumes, J2 and J4 positions, the Core Hex route, the non-intake masses and hours, and the flap option.
