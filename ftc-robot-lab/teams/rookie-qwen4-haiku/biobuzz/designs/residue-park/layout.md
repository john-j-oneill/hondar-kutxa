# residue-park: layout (rev 5)

`scripts/layout.py` passes: **0 problems**. 84 parts (26 with assumed sizes), 13 poses: the eight robot poses (start, full, score_low, score_high, two halfway score poses, park, park_half) and five ball-path poses (`path_1_top` to `path_5_exit`). `clashes.json` is empty: no overlap is left in any pose. Every contact that remains is a declared joint (`ok_with`), listed below. Pictures are in `layout/`. The model is blocky; a clean result is not proof that the launcher works.

## What fits (closest clearances)

- Start: 15.00 long × 12.99 wide × 15.60 high in, against the 18 in starting cube. The concept's sized envelope is 17.5 high; the modelled height is the cap box top (the convex crown at Z 17.0 in the concept is not modelled).
- Sizing volume 18 × 24 × 29 in: every pose is inside it.
- Park: the robot stands 0.5 in off the red-side perimeter wall, inside the zone's Y range.
- Carriage sweep 64.5 to 75.5 deg: no overlap with the chassis, the launcher motors, the pinion or the pivot gear.
- Wheel rims clear the carriage side plates by **0.38 in** (rim lateral 3.77, plate inner face 4.15), up from 0.13 in in rev 4.
- Ball path: the ball is shown at the magazine top, in the channel, at the gate, in the nip and in the exit throat, each without overlap in its pose.

## Changes this round

1. **Side clearance.** Carriage side plates at lateral ±4.25 in (inner face 4.15 in); pivot brackets, stubs, bearings and collars moved outboard with them.
2. **Left pivot stub restored.** The rev 4 layout had lost it (a removal went wrong when the stub was renamed). Both stubs now exist.
3. **Guard in the layout.** A rear plate (0.2 × 7.9 × 2.2 in, removable with two thumb screws) and a side cover per wheel (0.2 × 3.6 × 2.2 in). The nip and the front stay open by design.
4. **Rim rings.** One printed ring (3.54 in diameter, 0.6 in long, 40 g) on the front face of each wheel. The ring is declared as bolted to its wheel.
5. **Switch.** Moved to the front deck at the front-left corner (x 6.6, y 3.9, z 3.62): 2 in clear of the wheels (was 0.5 in).
6. **Sign plates.** 6.5 × 3.0 in on the rear and on the left (was 2.5 in). The rear one stands on a bracket; the left one on two posts.
7. **Ball path.** One ball (`path ball`, group `ball`) shown at each step, in five poses: `path_1_top` (magazine top, replacing ball 4), `path_2_channel` (down the channel), `path_3_gate` (held by the pawl, 2 in up from the nip), `path_4_nip` (in the nip, the pawl opened to −35° about the gate servo), and `path_5_exit` (4 in out along the exit). In those poses the other balls are hidden, because they are not on the path. The ball is hidden in every robot pose.
8. **Magazine ends.** The floor and ceiling start 2.5 in above the nip; the mouth ceiling corner is cut back for the throat, as the concept says. The walls still start at s = 1.0 in.

## Declared joints (ok_with)

- Deck cut-outs around the caster wheels (the wheels pass up through the deck).
- Caster axles in their wheels and blocks; caster blocks around their axles.
- Pivot stubs through the brackets, the carriage plate bearings and the collars.
- Pivot bearings pressed into the carriage plates.
- Pivot gear bolted to the carriage web.
- Flywheel hubs pressed into the wheel bores; rim rings bolted to the wheel faces.
- Gate pawl tip on the nip ball and on the path ball (the designed hold contact; the pawl holds the bottom ball at the gate).

Nothing else is declared. In particular no overlap between the magazine, the guard, the switch, the signs and any other part is allowed.

## Still open (not in the layout)

- **Tilt hard stop:** not placed. No place was found in the layout that does not move the magazine, the pinion or the pivot. CAD item; checked on the bench (concept, Unproven 10).
- **Bumpers and skids (4):** not placed; they would enlarge the 13 × 15 in envelope, so they go at CAD stage inside it.
- **Wiring loom:** CAD stage.
- **Spare pawl set:** a spare, not on the robot.
- **Nip and front of the flywheels:** open by design (the exit and the pinch point); the R202.I risk is stated in the concept.

## Results that depend on placeholders

- The perimeter wall: 12 in high, 1 in thick (height not given, gaps #12). It does not change any pose.
- The rim ring mass (40 g each), the guard thickness and the mounts: assumed.
- The 84/29 cartridge ratio: from inventory/placeholders.md, to check on the box.
- Gear module 0.75 for the 15T and 45T gears: assumed; it sets the pinion centre distance (0.886 in).
