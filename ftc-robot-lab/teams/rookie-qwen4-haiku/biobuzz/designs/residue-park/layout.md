# residue-park: layout (rev 4)

`scripts/layout.py` passes: **0 problems**, 78 parts (22 with assumed sizes), 8 poses (start, full, score_low, score_high, two halfway score poses, park, park_half). `clashes.json` is empty: no overlap is left in any pose. Every overlap that remains in the model is a declared joint (`ok_with`, listed below). Pictures are in `layout/`. The model is blocky; a clean result is not proof that the launcher works.

## What fits (closest clearances)

- Start: 15.00 long × 12.99 wide × 15.60 high in, against the 18 in starting cube (2.4 in height margin). The concept's envelope is 17.5 high; the model is lower because the cap sits at s = 11.15.
- Sizing volume 18 × 24 × 29 in: every pose is inside it.
- Park: the robot stands 0.5 in off the red-side perimeter wall, inside the zone's Y range (checked in every pose).
- Carriage sweep 64.5 to 75.5 deg: no overlap with the chassis, the launcher motors, or the pivot gear.
- Wheel rims clear the side panels by about 0.3 in (rim Y 3.77; panels from Y 4.1).

## The five faults, and what changed

1. **Flywheel height.** The text put the wheel centres on the nip height, which cannot be: the 2.8 in ball rests on top, tangent to both wheels. So the nip is 2.46 in in front of each wheel centre along the exit direction. The wheel centres are at x 3.16, z 2.89 (nip at x 4.0, z 5.2). The wheels pass down through an opening in the deck (the deck is open between the side panels and the front and rear decks); the side panels move outboard to y ±4.7. Concept, geometry script and sketch are updated.
2. **The two 60T gears could not mesh** (1.77 in pitch circles at 4.0 in centres). The gears are removed. Each flywheel has its own motor (4 motors in all, the brief's limit), driven in opposite directions, so nothing needs to mesh. The model places both launcher motors on the axle line behind their wheels.
3. **Drive width.** The 75 mm hex stub is removed: each drive wheel mounts directly on its motor's output boss. The model is 12.99 in wide with the stubs absent (17.0 in with them).
4. **Park spot.** The park centre moves 0.5 in toward the chassis (layout y 52.25 in place of 52.75), so the robot no longer touches the wall. The park route is 112.8 in (9.4 ft).
5. **Two magazine lengths.** One length: 12.4 in internal, from the nip ball's bottom to the top of the walled channel. The walls and floor cover the top 10.0 in; the bottom 2.4 in is the relief for the nip ball. The layout had 10.9 in and the text 12.4 and 12.8; the text now says 12.4 only.

## Parts the layout placed for the concept, and parts it could not place

Every placed part has a position in `concept.md` ("Where each part sits"). Changes this round:

- **Placed:** caster blocks and axles; the electronics standoffs under the control hub; the battery, the main switch and the 20 A fuse holder on the decks; the sign plates on a rear bracket and two left posts; the pivot stubs in brackets, with bearings and collars; the flywheel hubs (printed) on the motor bosses; the carriage web that carries the 45T gear; the servo mount block and the elevation servo, behind the pivot and between the launcher motors.
- **Not placed, said plainly:** the bumpers and skids (4). They would add to the 13 × 15 in envelope, so they go at CAD stage inside it. The wiring loom is CAD-stage work. The spare pawl set is a spare and is not on the robot.
- **Still assumed sizes:** the pawl, the cap box, the caster blocks, the standoffs, the sign brackets, the flywheel hub, the carriage web and the mounts, all marked "assumed".

## Declared joints (ok_with), each a real joint

- Deck cut-outs around the caster wheels (the wheels pass up through the deck).
- Caster axles in their wheels and blocks.
- Pivot stubs through the brackets, the carriage plate bearings and the collars.
- Pivot bearings pressed into the carriage plates.
- Pivot gear bolted to the carriage web.
- Flywheel hubs pressed into the wheel bores.
- Gate pawl tip on the nip ball: the designed contact that holds the bottom ball.

## Text and sketch disagreements found and fixed

- Magazine: one length, 12.4 in (see fault 5).
- Start: the start pose is the launch spot (centre Y −64, rear 0.5 in off the wall). The sketch's older "on the wall" picture is corrected.
- Park: moved 0.5 in toward the chassis (see fault 4).
- Pivot: moved from (−2.25, 5.25) to (−0.75, 4.5) in robot-local Y and Z. The old point gave 0.16 in clearance at the top, below the 0.2 in target. The servo and pinion moved behind it.

## Results that depend on placeholders

- The perimeter wall: 12 in high, 1 in thick (height not given, gaps #12). It does not change any pose.
- The wheel and motor masses and the carriage weight behind the holding torque (needs.py): assumed.
- The 84/29 cartridge ratio: from inventory/placeholders.md, to check on the box.
- Gear module 0.75 (for the 15T and 45T gears) is assumed; it fixes the pinion and gear centre distance (0.886 in).
