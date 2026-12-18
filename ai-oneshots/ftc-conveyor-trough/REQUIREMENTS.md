# FTC ball conveyor trough: requirements

What [`ConveyorTrough.fs`](ConveyorTrough.fs) has to do, and why. Each
requirement says where it came from and whether the current design meets it,
so the next change (by a person or an AI) can be checked against all of it,
not just the latest request.

Sources:

- **Coach**: the team's coach, during design (most of these).
- **Swervo**: [`swervo-module`](../../swervo-module/README.md), the same
  coach's earlier FeatureScript project. It has measured parts, fits from
  printed coupons, and a way of working this project should follow.
- **One-shots**: the conventions in [`ai-oneshots/README.md`](../README.md).
- **Derived**: follows from the others or from physics. Says what it was
  derived from.

Status:

| Status | Means |
|---|---|
| Met | Done, and checked in the model |
| Partly | Some of it is done; the note says what's missing |
| Not yet | Not done |
| Untested | Done in the model, but only a print or a run on the robot can tell |

Numbers are for the team's build unless stated: 145T belt, 36T pulleys, Core
Hex, ramp and flare on.

---

## 1. Purpose and context

| ID | Requirement | Source | Status |
|---|---|---|---|
| CTX-1 | Move the season's game pieces, light pickleballs, from the robot's intake up to a shooter. | Coach | Met |
| CTX-2 | Middle schoolers build it, run it and fix it at competition. Choose parts, fasteners and steps a 12-year-old can do safely and repeatably. | Coach | Met |
| CTX-3 | Use what the team already has: the REV GT2 3 mm kit (belts 55–270T, pulleys 12–60T with hex inserts), REV Core Hex and HD Hex motors, 5 mm hex shaft, 608 bearings (REV's hex bearings have run out), and the two printed flywheels the team already made. | Coach | Met |
| CTX-4 | Leave some problems for the kids to solve. Don't add belt tensioning (they'll find that need themselves). The flywheels are already built and on rails. | Coach | Met |
| CTX-5 | The whole robot must fit the FTC 18 in sizing cube. The intake (a "corn combine": two traction wheels joined with tape or similar) sits in front of the conveyor and takes a share of that length. | Coach | Partly: at 145T the trough and hookshot mount to 344 mm along the floor and 312 mm high at 15°, motors not counted. That leaves about 113 mm for the intake. Not yet checked with the real intake and motors |

## 2. The FeatureScript itself

| ID | Requirement | Source | Status |
|---|---|---|---|
| FS-1 | One Onshape custom feature, in a Feature Studio, that builds every printed part. | Coach | Met |
| FS-2 | The dialog only offers what a team would actually change: belt, pulleys, motor (Core Hex, HD Hex, servo or none) and which end and side it's on, ramp on or off, flare on or off, print layout, COTS display. Everything else (hole patterns, fits, wall thicknesses) is a named constant with a comment, changed in the file so git tracks it. | Coach ("Too many params"), Swervo | Met |
| FS-3 | The belt dropdown lists every belt in the kit (55, 85, 105, 120, 145, 210, 270T) and defaults to 210T. The team chose 145T. | Coach | Met |
| FS-4 | The pulley dropdown lists every kit pulley (12, 24, 30, 36, 48, 60T), the same at both ends. Centre distance comes from the belt and pulleys exactly: C = pitch × (belt − pulley) / 2. | Coach, Derived | Met |
| FS-5 | Refuse a combination that can't be built, with an error that says why (e.g. a belt too short for a tie between the pulleys past the motor). | Derived | Met for short belts. Not yet a general clash check (see FS-9) |
| FS-6 | "Add COTS components" (off by default) shows rough hex shafts, pulleys, bearings and motor bodies, for looks only. Never in the print layout. | Coach, Swervo | Met |
| FS-7 | "Lay out for printing" turns every printed part to its print orientation, puts it on Z = 0 and arranges it on outlines of the print area, with no COTS parts. Use it in a Part Studio of its own, so assemblies keep the assembled parts. | Coach, Swervo | Met |
| FS-8 | The feature's report lists the hardware to buy and an assembly order. Shown in Onshape, not in a separate document. | Coach ("20% chance they'd absorb it") | Met (feature info message) |
| FS-9 | Clearances are checked, not just reported: stop with an error if anything would hit. | Swervo | Not yet. Clashes were checked by hand with scripts during design, not by the feature |
| FS-10 | Put the numbers needed while building into the Part Studio's variable table (`#conveyor_...`): belt length, centre distance, screw lengths, flywheel axle spacing. | Swervo | Partly: only the flywheel axle spacing is set |
| FS-11 | Mark measured dimensions "(measured)" and guessed ones "(guess, measure)" in the constants. | Swervo | Partly: the flywheel is from its STEP file and motors are from REV drawings; nothing is marked as a guess yet (see 10) |
| FS-12 | Mate connectors for the parts that go in from the assembly: motor faces, flywheel axles, mounting holes. | Swervo | Not yet |
| FS-13 | Every rounded edge that can't be made is skipped, not a failure, and the report lists the skips. | Derived | Met |

## 3. The ball path

| ID | Requirement | Source | Status |
|---|---|---|---|
| BALL-1 | A semicircular trough sized for a pickleball (74 mm, with a little margin) and 3 mm of clearance each side. | Coach, Derived | Met |
| BALL-2 | The ball rides on the belt, not the floor: 3/4 of the belt's thickness stands above the trough's lowest point, so there's room for the kids to add grip to the belt. The rest runs in a groove that keeps it tracking. | Coach | Met |
| BALL-3 | Chamfer where the belt groove meets each pulley pocket, so the teeth ease on and off. | Coach | Met |
| BALL-4 | Intake end: within the existing length, not added to it, flare to 6 in (152.4 mm) inside at the mouth to match the intake. Flat floor with the groove, and filled floor-to-wall corners that funnel wide balls into the curve. | Coach | Met (last 3 in) |
| BALL-5 | The trough slopes up 15° toward the exit, as mounted. | Coach | Met |
| BALL-6 | Exit: a "hookshot". Two flywheels squeeze the ball between them and fire it back over the intake. The line between their axles is 25° to the ground. A ramp with the trough's cross-section curves up round the lower wheel and hands the ball to the upper one. | Coach | Met |
| BALL-7 | There is never a point where neither the belt nor a flywheel is driving the ball. The flywheel must grip before the belt lets go, and the floor must stay clear of the squashed ball so the belt keeps driving it. | Coach | Met in the model: about 23 mm of overlap at 3 mm squeeze. Untested on a real ball |
| BALL-8 | Every transition the ball crosses is smoothed, above all the one from belt to ramp (a lead-in past the axle, with no step or groove). | Coach | Met |
| BALL-9 | Nothing the ball rolls over sticks up: the screws in the trough's curve are flat heads, countersunk flush. | Derived | Met |
| BALL-10 | Flywheel squeeze (3 mm) and belt height are constants the team can tune after testing. | Derived | Met. Untested values |

## 4. Drive and motors

| ID | Requirement | Source | Status |
|---|---|---|---|
| DRV-1 | A Core Hex drives the conveyor, at the exit end (default). The motor can go at either end and on either side. | Coach | Met |
| DRV-2 | The flywheels each run on an HD Hex with a bare UltraPlanetary (no cartridges, 1:1). The gearbox sits in a hex pocket in plate B, its face on a 3 mm web, held by 6 × M3 from inside before the wheel goes on. | Coach, Swervo (gearbox dimensions) | Met |
| DRV-3 | Reuse the team's flywheel as-is: PETG hub, TPU face, 106.68 mm where it touches the ball (111.76 at the edges), 46.71 wide. The hub bolts to the gearbox's output disc; its 8 mm pin runs in a 608 in plate A. No shafts. | Coach (STEP file) | Met |
| DRV-4 | Every shaft end except the motor's runs in a 608 (8 × 22 × 7). The 608s sit inboard in bosses, so the outer faces stay flat for printing. A printed sleeve turns each 8 mm bore into a 5 mm hex and carries on as the spacer to the pulley, bearing on the inner race only. The motor side gets a plain hex spacer. | Coach | Met |
| DRV-5 | Loose fits: the sleeves and spacers locate everything and carry no torque, so nothing needs to be tight. Hex 5.275 mm across flats: 0.15 over was too tight to assemble in PLA and 0.4 over printed too loose, so it's halfway. 608 seats 0.25 mm over (Swervo's snug PETG fit was 0.15). | Coach, Swervo | Hex untested at 5.275 (5.15 tight, 5.4 loose); 608 seats untested |
| DRV-6 | No belt tensioner. | Coach | Met |
| DRV-7 | Motor directions for the code. The belt's top run moves toward the exit. The lower wheel's surface moves with the ball, up the ramp. The upper wheel turns the opposite way. | Derived | To do on the robot |

## 5. Structure and fastening

| ID | Requirement | Source | Status |
|---|---|---|---|
| STR-1 | The trough is two printed halves split down the middle. The belt rides on top of the joined floor. | Coach | Met |
| STR-2 | Ties under the floor, inside the belt loop, hold the halves together: an M3 through each skirt into a heat-set insert in each end of a tie. | Coach | Met |
| STR-3 | Kid-proof fasteners: M3 socket heads with **nylock nuts** wherever possible. Heat-set inserts only where there's no other way (the ties), put in by an adult: no soldering irons for the kids, and nylocks hold up better at competition. **No M3 nut traps**: they're too small and round out. | Coach | Met |
| STR-4 | Every bolt the kids tighten can be reached with their tool, a 5.5 mm nut driver (socket 15.8 mm deep, handle 20 mm across): a 10 mm hole round every head and nut that's behind something. | Coach | Met |
| STR-5 | M3 screws no longer than 50 mm. | Coach | Met (longest is 45) |
| STR-6 | The two flywheel plates are bolted together along the seam under the ramp: a rib with 4 × M3 × 25, plus a post under the upper wheel with 1 × M3 × 45. With no shafts, the risk is the plates spreading apart. | Coach | Met. Stiffness untested |
| STR-7 | The flywheel plates fasten to the trough halves: they lap over the halves' outsides, with 2 screws through the exit tab and 2 countersunk flat heads per side. | Coach | Met |
| STR-8 | Mounting for the robot: M3 holes through both skirts near each end, clear of the motor; and a row of M3 holes 16 mm apart on each flywheel plate, level with the ground as mounted. That spacing matches REV C-channel (REV-41-1752) and M3 T-nuts in 15 mm extrusion. | Coach | Met |
| STR-9 | Don't add mass for its own sake. Put holes and material where there's material already ("that added a tonne of mass"). | Coach | Met |
| STR-10 | Parts that stay separate do so for a reason (bed size, printability), and every pair that has to stay together has a way to fasten together. | Coach | Met |
| STR-11 | The plates are also tied together above the upper wheel. For the plates already printed this is a separate brace glued on with CA (slots over both plates' top edges, a bridge clear of the wheel); a reprint could build it into the plates and bolt it like the post. | Coach | Brace added, not yet printed |
| STR-12 | A sparse cage over the conveyor (intake mouth to the flywheel plates) keeps an over-eager intake from throwing balls out, while you can still see in. Light duty: glued on with CA, no bolts. | Coach | Cage added (one part, prints without supports), not yet printed |

## 6. Printing

| ID | Requirement | Source | Status |
|---|---|---|---|
| PRT-1 | Printer: Bambu Lab H2D, two 0.6 mm nozzles, 0.30 mm layers. One nozzle prints the part (PLA, or PETG), the other prints support material, so parts must fit the area **both nozzles reach: 300 × 320 mm, 320 mm high**. | Coach | Met |
| PRT-2 | Ideally every part also fits a **256 mm** cube, so the team's other printers can make spares (the coach has the only H2D). The feature warns if not. | Coach | Met: largest is 244 mm |
| PRT-3 | Overhangs no shallower than **30° from horizontal** (Bambu's support threshold). Draw them at **35°** for margin, the same as Swervo's `OVERHANG` coupon result. | Coach, Swervo | Met |
| PRT-4 | Every part has a flat face to print on. Nothing that goes on the bed is rounded or chamfered, because that would start out over thin air. | Coach | Met |
| PRT-5 | Little or no support. Holes across the print direction are teardrops pointing up at 35°. Flat tops are avoided even where they'd bridge, because Bambu supports small flats anyway: the bearing bosses are pointed top and bottom so the seats' teardrops fit whole. Ceilings over a pocket end in a V that grows in from the sides. No slivers thinner than a printed line (0.6 mm): where holes barely meet (the Core Hex's screw holes and hub hole overlap by 0.2 mm), a neck joins them, or the slicer supports the slivers as loose islands. No notches under a slope: a hanging edge has to start from the wall below it, not from a step (two holes side by side leave a notch between their points, so the Core Hex's upper screw holes share one 35° roof with the hub hole; the pocket's V starts at the pocket's own width, with its edges rounded like the pocket's). | Coach, Swervo (same approach in the baskets) | Met: the trough halves' exported mesh has nothing under 30°, and OrcaSlicer (tree supports, 30° threshold) puts no support on either half. The plates keep supports under the ramp and in the gearbox pockets |
| PRT-6 | Orientations: the trough halves stand on the intake mouth (244 mm tall; use a brim). The flywheel plates lie on their outer faces, with supports under the ramp. The ties print as built. The sleeves and spacer stand on their wide end. | Derived | Met |
| PRT-7 | Print on as few plates as possible, turning parts by 90° steps where that's enough. Currently 2 plates: a flywheel plate and a trough half on each, with the small parts down the side of the first. | Coach | Met (2). One plate looks close if the plates nest at about 45°; not yet possible with both halves |
| PRT-8 | Material: PLA or PETG for the parts. PETG for plate B at least: PLA softens around 55–60 °C, next to the motors. PLA support interface for PETG parts, so supports come off clean. | Derived | Advice only |
| PRT-9 | Smooth, flowing, organic shapes: rounded edges and blends, tapered webs, no blocky leftovers, within PRT-3 and PRT-4. Printing time goes on perimeters more than area, so cut-outs must pay for themselves. | Coach | Met. Some rounds skipped where Onshape can't make them (listed in the report) |

## 7. Assembly and maintenance

| ID | Requirement | Source | Status |
|---|---|---|---|
| ASM-1 | Order, in the report: gearboxes into plate B, then the wheels onto them. Bearings into the halves and plate A. Bolt each plate to its half (the lap screws' heads go inside the trough, so before the halves close). Ties, belt, shafts, sleeves and pulleys into half B, then close with half A (the wheel pins go into plate A's bearings). Tie screws, seam and post bolts last. | Derived | Met |
| ASM-2 | The belt can be changed by opening the halves, without taking the hookshot apart. | Derived | Not yet checked |
| ASM-3 | The bearings go in by hand pressure (no hammer), and the sleeves slide by hand. | Coach, Swervo | Untested |

## 8. The ai-oneshots folder

| ID | Requirement | Source | Status |
|---|---|---|---|
| OS-1 | The project gets a folder named after what it is, with a subfolder per attempt named after the tool (`ftc-conveyor-trough/Claude-Code/`), holding the attempt, a `README.md` (model, follow-up prompts, run stats) and a screenshot. `ai-oneshots/README.md` records the shared prompt and compares attempts. | One-shots | Not yet: the files sit directly in `ftc-conveyor-trough/`, with no README and no entry in `ai-oneshots/README.md`. This project also had far more than "a few" follow-ups, so it may belong at the top level beside `swervo-module` |
| OS-2 | No secrets in the repo or the Onshape document. An Onshape API key was pasted into the chat once: revoke it. | Derived | Revoke: to do |

## 9. Verification still to do

In rough order:

1. **Coupons first** (Swervo has a test-coupon feature for this): hex sleeve on
   a 5 mm hex, 608 seat, M3 clearance and insert holes, a teardrop-topped 608
   seat printed standing. This project has no coupon feature yet; a small one
   would save a 5-hour print.
2. **Dry fit**: the halves with ties and belt. Check the belt doesn't sag into
   the pulley pockets, and the floor V at the intake pocket doesn't catch the
   belt teeth.
3. **Ball test by hand**: the belt-to-flywheel handoff at 3 mm squeeze
   (BALL-7), then on power at low speed.
4. **Flywheels**: about 6,000 rpm at the rim (35 m/s). Check balance, start at
   50% power, and keep fingers away from the gap between the wheels.
5. **Envelope**: the real intake, trough and motors inside 18 in (CTX-5).

## 10. Dimensions that are guessed or come from drawings, not measured

| Item | Value | From |
|---|---|---|
| Pickleball | 74 mm with margin | Derived (balls are about 73–74) |
| Core Hex output hub and bolt circle | 13 mm, 6 × M3 on 16 mm | REV drawing |
| Core Hex body | 95.72 × 36.47 × 34.50, only its length is modelled | REV drawing |
| HD Hex gearbox | 38 mm hex, 6 × M3 on 32 mm, disc 22 mm standing 6 mm proud | Swervo (gearbox measured there) |
| Flywheel | 106.68 / 111.76 × 46.71 | The team's STEP file |
| Pulley width with flanges | 13.2 mm | REV drawing |
| Gearbox screw length | depends on the thread depth | Measure |
