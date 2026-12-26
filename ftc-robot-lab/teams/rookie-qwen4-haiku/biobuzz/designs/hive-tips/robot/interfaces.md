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
| **launcher** | throw into the CELL | flywheel REV-41-1600, 90 mm wheel, backplate, hood halves, hood colour sensor | the keep-out-free volume below the magazine outlet: X -80 to 80, Y 76 to 216, Z 64 to 185 (assumed) |
| **drive** | move; carry the rest | 2 drive motors, drive mounts, grip and omni wheels, side rails, chassis floor, electronics deck | wheels at X ±213; floor top Z 16; deck Z 76 to 81 (assumed) |
| **electronics** | power and control | Control Hub, battery, switch and rear panel, sign post, top and side panels, all wiring | hub and battery on the deck; switch at X 0, Y -216, Z 292; post at X -89, Y -191 (assumed) |

**What the intake really fills (measured):** 238 solids, 2,366 cm³ in a bounding box of about 372 × 380 × 420 mm (59 L). That is about 4% of its box. Its bounding box is not a space to give away. The **keep-outs** the other modules must respect are: the paddle sweep (the lift top and bottom wraps to radius 66 mm, Y 90 to 113 mm); the ball lane (X -102 ± 40 along the lift and the top wrap); the column (X -40 to 40 at its t and n, t 0 to 307); the S1 crank arc (radius 65 mm about its horn); the door swing (to Y 7.6 in). Everything else is free.

## 2. Joints (screws, sizes, centres, insert side)

- **J1 intake to drive floor (floor top Z 16.2, outline 2a).** M3 x 8 from above through each foot's 3.6 mm hole into a 4.0 mm heat-set insert, 4 mm deep, in the floor top. Insert side: floor. Feet (X, Y): (-28, 99), (-28, 142), (-46, 99), (-46, 142) [lift tall block, inside the outline]; (-170, 168), (-170, 213) [outboard block]; (20, 190), (154, 190) [motor flanges, on the floor's extension to Y 196, see 2a]. Checked (**measured**): the outboard foot at Y 213 is 3 mm from the FLOWER tube's assumed wall, and the foot slab runs Y 165 to 216. Intake owner: move that foot to Y 196.
- **J2 launcher to drive (replaces the old one).** Drive supplies a front bar and two posts; the launcher sits on the bar. Parts: bar X -20 to 90, Y 94 to 103, Z 60.7 to 76.2 (printed, drive). Posts 9 x 9 at (X -10, Y 98.5) and (X 75, Y 98.5), Z 16.2 to 60.7. Post to floor: 2 x M3 x 16 from the floor underside (head Z 4.0) through the floor (12.2 thick) into 4.0 mm inserts in the post bottom, 4 mm deep. Post to rail: 2 x M3 x 20 from the rail top (head Z 76.2) through the rail (15.5) into inserts in the post top, 4 mm deep. Launcher base plate: X 14 to 105, Y 94 to 174, Z 76.2 to 82.6 (printed, launcher). Its X 14 to 90, Y 94 to 103 lap sits on the bar top. **Screws:** 3 x M3 x 20 from under the bar (head at Z 60.7) up through the bar into 4.0 mm inserts in the base plate's underside, 4 mm deep, at (X 25, Y 98.5), (X 60, Y 98.5), (X 85, Y 98.5). Insert side: launcher base. The motor (REV-41-1600, 0 cartridges, axis along X at Y 152.4, Z 101.6, body X 12.5 to 102.5) sits on the base plate top (Z 82.6) and is clamped to it by its own mounting (assumed). **Load path:** launcher to base, base to bar (3 screws), bar to posts (press-fit), posts to floor, floor to side rails through posts at (X ±116, Y 96 to 102) (drive), rails to drive mounts to wheels. Checked (**measured** in model.py positions): the bar clears the inboard tall block (X -51 to -23), the lift bottom sprocket (X -109 to -94) and the lift shaft (Y 118 to 124), and the base clears the intake motor (Y 175+, Z 21 to 55), the intake shaft (Y 190+), the wheel (X ±12.5 at Z 57+, base starts at X 14).
- **J3 hub to deck (measured pattern).** Four M3 x 35 from the hub's top through its 3.4 holes at (X ±64, Y -143.1 and -55.1), into 4.0 mm inserts in the deck top at Z 81.3, 4 mm deep. Hub back face on the deck top. Insert side: deck. Checked: all four are inside the deck outline 2b. Battery: move its centre from X 109 to X 99 (X 54 to 144, Y -158 to -45 over the deck), so it sits fully on the deck and clears the hub's X edge (52) by 2 mm. Strap to the deck, no screws (assumed).
- **J4 sign post to deck.** Two M3 x 10 from under the deck (head at Z 76.2) up through the deck (5.1 thick) into 4.0 mm inserts in the post base, 4 mm deep, at (X -88.9, Y -190.5 ± 5), i.e. X -93.9 and -83.9. Insert side: post base. Checked: post and screws inside the deck outline (Y -210 to 86, X -107 to 158), 19 mm from its front edge.
- **J5 intake internal.** As built in `cad/model.py`.

## 2a. Drive floor and deck outlines (mm; the drive modeler draws these)

- **Floor 2a:** Z 4.0 to 16.2 (top Z 16.2, off the tiles by 4 mm). Outline in (X, Y): (-180, 94), (160, 94), (160, 196), (-165, 196), (-165, 215), (-180, 215). The Y 168 to 196 part under the intake motor (Z 21 to 55, 4.8 mm clear above the floor) carries the motor flange feet. Wheels: drive wheels at X ±211 (Y ±45), omnis at X ±213, Y ±132: floor clears both by 12 mm or more. FLOWER tube (assumed outer wall, X -159 to -44 at Y 213): the tab at X -165 is 5 mm clear at Y 215. Tiles: floor bottom 4 mm above.
- **Deck 2b (electronics tray):** Z 76.2 to 81.3. Outline (X, Y): (-107, -210), (158, -210), (158, 86), (-107, 86). It rests on the side rails' top (Z 76.2). Clear of the inboard tall block (its face Y 89 is 3 mm past the deck edge at Y 86).
- **Side rails:** Z 60.7 to 76.2 (moved down 6 mm from the layout's 67 to 82 so the deck rests on them), X ±108 to ±123, Y -203 to 102 (layout). Posts from floor to rails at (X ±116, Y 96 to 102), 9 x 9 mm, Z 16.2 to 60.7.

## 3. Changes to finished CAD (intake)

- The four additions from revision 1 are withdrawn. Remaining changes: the bush bores and the top inboard block split (`cad.md` items 2 and 3), the tapped-hole pilot holes (4), the link tab thickness (5), and the ball poses (already listed in the transfer section).
- Review items for the intake owner (not decided here): **cut the lift to 4 flights and add a magazine-top stop** (mechanism review, finding 1: six flights and a ramp can hold a fifth ball); **match the grip feed to the lift** (mechanism finding 2: grip 3.8 in/s against lift 3.0); a **blind-stall sensor** or a lift check (driving review, objection 2).

## 4. Cables

- Wire: main battery and switch 18 AWG (robot-137); Core Hex and servo 22 AWG (robot-138); I2C and signal 28 AWG (robot-139). No parallel wires (robot-141).
- Ports: hub motor ports, two motors per port max (robot-98): drive L and R on one port, launcher and Core Hex on another. Servo ports, two per port max (robot-99): S1 (and a flap if chosen). Colour sensors: the two I2C ports.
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
