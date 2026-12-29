# Swervo: requirements

What a printable FTC swerve module (and the robot around it) has to **do**, and which **parts and
materials** it may be made from, whatever CAD it's built in. They don't say how to lay it out: where
the motor goes, which way the belt runs, how the wheel is split or the frame joined is the
designer's call. Swervo's own answers to those questions are in the [README](README.md); a fresh
design only has to meet this list.

Where a number is a target rather than a hard limit, it says so; "currently" marks what today's
Swervo achieves, for comparison.

[tests/](tests/README.md) checks each one against today's Swervo, automatically where the numbers
allow (`python3 -m pytest tests` from this folder) and as a listed manual check otherwise.

Each requirement is **Must** (the project fails without it) or **Should** (a strong preference;
break it only with a reason, written down). IDs are for referring to in issues and commits; don't
renumber them, add new ones at the end of a section. Retired IDs are listed at the end.

## 0. Why this exists

Swervo the Blue Crab is a personal outreach robot. It's also the first try at a bigger idea: a robot
a team can print for itself, with a school printer and a small parts order, instead of buying a
$1000 kit. The long-term idea is a generator for printable FTC chassis (diff, mecanum, swerve), and
swerve is the hardest one, so it came first.

So a design is judged on three things, in this order:
1. **A rookie team could build it**: cheap, common parts, a hobby printer, plain tools, clear
   instructions.
2. **It drives well**: no scrubbing, little steering slop, fast steering.
3. **It's fun at outreach**: it survives kids and has a face. Batteries swap quickly, and a DDR mat
   can drive it.

## 1. Size and envelope

| ID | Req | Requirement |
|---|---|---|
| S1 | Must | The robot fits FTC's 18 in (457.2 mm) sizing cube with at least 25 mm to spare each way. (Currently a 400 mm square.) |
| S2 | Must | Nothing sticks out past the frame perimeter: not the wheels as they steer, nor any connector, screw or decoration. |
| S3 | Must | Four swerve modules, all identical and interchangeable: a spare fits any corner. |
| S4 | Must | Each module is compact: its plan footprint fits a 100 mm square at the robot's corner, wheel sweep included. |
| S6 | Must | Everything but the wheels clears the floor by at least 10 mm (frame and payload holders by at least 15 mm). |
| S7 | Should | The robot's middle stays clear for mechanisms (launcher, sorter, climber); wiring keeps to a narrow band along the frame (currently about 25 mm). |
| S8 | Should | The module is low: about 150 mm or less from the floor to its top. |

## 2. Drive and steering (each module)

| ID | Req | Requirement |
|---|---|---|
| D1 | Must | Swerve: the wheel steers about a vertical axis through its contact patch, all the way round and continuously (no end stops, nothing to wind up), so it can change direction without scrubbing or moving the robot. |
| D2 | Must | One FTC-legal drive motor per module, from the parts list (B9). Target: a top speed of about 1.5 to 2 m/s with enough torque to push and turn on field tiles. (Currently about 1.7 m/s free.) |
| D3 | Must | One cheap hobby servo per module steers it (about $10 or less, within FTC's servo limits). No smart servos. |
| D4 | Must | The steering angle is known absolutely, all the way round, from a single reading at power-up (no homing move), within about ±2°, by a sensor a stock Control Hub can read, from the parts list (B9). If the sensor reads a part geared to the wheel, the gearing must still give exactly one wheel angle for each reading. Several of the same I2C sensor can't share one bus (fixed address). |
| D5 | Must | Little steering slop: about 2° or less of play at the wheel. (Printed spur gears were too sloppy; currently a GT2 belt.) |
| D7 | Must | The wheels grip FTC field tiles; the tread can be printed in TPU (or in the structural material while prototyping). |
| D10 | Must | Shafts that carry drive torque are metal (from the parts list, B9): printed shafts aren't strong enough. |
| D11 | Must | The steering angle reading stays true under load: belt pull, drive torque and knocks must not shift the sensor relative to what it reads (for a magnetic sensor, the magnet stays centred on the chip within about 1 mm, and nothing rubs it). |
| D12 | Must | Steering is fast: a 90° change in about 0.3 s or less. (Currently about 600°/s free.) |
| D13 | Must | Steering holds its angle within about ±2° while driving, under closed-loop control on the reading in D4. |

## 3. Allowed bought parts (BOM)

| ID | Req | Requirement |
|---|---|---|
| B1 | Must | Cheap, common, widely available parts, and as few different kinds as possible. Ask "is it one more line item?" before adding one. Anything not on this list is a new line item and needs a reason. |
| B2 | Must | Bearings: only 608-2RS (8 × 22 × 7) and 6003-2RS (17 × 35 × 10). Not $4.50 hex-bore bearings when a $0.10 608 and some PETG will do. |
| B3 | Must | Fasteners: M3 only: socket head and countersunk screws, nylock nuts, washers and heat-set inserts. The only exceptions are screws that come with a bought part (servo horn self-tappers, small servos' screws). |
| B4 | Must | Belts: 6 mm wide GT2 closed belts in two lengths only, 160 mm and 200 mm. A design may use either or both; pulley sizes and centre distances suit them, with a way to tension each. (Currently only the 160 mm, for both steering and drive.) |
| B5 | Must | Screw lengths come from common cheap kits: socket head 6, 8, 10, 12, 16, 18, 20, 25, 30, 35, 40, 45 and 50 mm; countersunk 6, 8, 10, 12, 16, 20, 25 and 30 mm. Nothing longer than 50 mm. |
| B6 | Must | Heat-set inserts: one standard size, M3 × 5.7 mm (4.6 mm OD). A shorter insert is allowed only as an opt-in fallback for a joint that has failed. |
| B7 | Should | REV's own electrical parts where it matters for legality or swapping (hubs, battery, switch, cables), and nothing else from REV's kit beyond B9. |
| B8 | Should | No extra bought parts that only make things tidy: printed washers, spacers, brackets and guides beat bought ones. |
| B9 | Must | Drive, steering and sensing parts: the REV HD Hex motor with its UltraPlanetary gearbox and cartridges (mind the real ratios: "5:1" is 5.23, "4:1" is 76:21, "3:1" is 84:29); 5 mm aluminium hex shaft, cut to length; an MG995-class continuous-rotation hobby servo; an AS5600 magnetic angle sensor board (the 3.3 V variant) with a diametrically magnetized disc magnet (4 × 2 or 6 × 2.5 mm; check by compass, sellers mix up axial ones). |

## 4. Materials and printing

| ID | Req | Requirement |
|---|---|---|
| P1 | Must | Almost everything structural is printed: wheels, gears, pulleys, plates, frame, mounts, housings. Bought parts are only those in section 3 and the electronics. |
| P2 | Must | Every part fits a 256 × 256 mm bed. The design is done on an H2D but must suit a basic printer. |
| P3 | Must | One material for structure: PETG, with a 0.4 mm nozzle. TPU for treads only. |
| P4 | Must | Overhangs no shallower than 30° from horizontal (35° and up print cleaner). Prefer slopes and chamfers to supports. |
| P5 | Must | No supports where they can't be removed or where the slicer can't see what's there: inside bearing seats, or over a bearing or magnet dropped in mid-print. |
| P6 | Should | Where supports are unavoidable, put them where they come off cleanly (PLA support interface under PETG is available). |
| P7 | Should | Bridges over holes print cleanly (for example "floating hole" layers where the slicer won't do it well itself), switchable. |
| P8 | Should | Mid-print drop-ins (a captured bearing, a magnet) are fine when they remove a part or a joint, with a stated pause height and a little clearance over the dropped part. |
| P9 | Should | Every part has a stated print orientation, chosen for strength and the fewest supports. |
| P10 | Must | Every fit that depends on the printer can be tuned from a test coupon print: hex bores, bearing seats, belt teeth, insert holes, clearance holes, sliding joints, overhangs, bridges, connector cut-outs. Change one value and reprint, without editing geometry. (Currently insert holes are 4.2 mm from the coupon.) |
| P11 | Should | Small parts with a small footprint get a brim (or glue stick), especially parts pressed into mid-print. |
| P12 | Should | Multi-material is welcome for fun (eyes, treads, branding), not required for structure. |

## 5. Joints, fasteners and retention

| ID | Req | Requirement |
|---|---|---|
| J1 | Must | Blind joints use a heat-set insert plus threadlocker (they'll vibrate). Through joints use a bolt and nylock with a washer. No nut traps for M3 nuts. |
| J2 | Should | Where a bolt is captured, its head is on the captured side and the nut on the reachable side, so a stripped thread never means reprinting a part. |
| J3 | Must | Printed-to-printed structural joints take their load in a printed shape (a dovetail, tongue, tab or the like); screws only keep the joint snug and stop it twisting, with at least one on each side. |
| J4 | Must | Every bearing is held both ways along its axis, or deliberately floats with a stop that keeps it in its seat. Never only a press fit. |
| J6 | Must | Screws reach well into their inserts (at least about 3 mm of thread), stop short of the insert's far end, and don't poke into anything moving. Heads clear moving parts. |
| J7 | Should | Insert holes are 7 mm deep where blind (1 mm spare for displaced plastic), with solid material beyond them. |
| J8 | Should | No weak spots: no sharp steps in diameter on shafts or hubs (chamfer them); fill pockets that do nothing. |

## 6. Assembly and service

| ID | Req | Requirement |
|---|---|---|
| A1 | Must | Every part can actually go together in a stated order, with plain tools (hex keys, a spanner, a soldering iron for inserts). No prying parts apart to pop others in. |
| A2 | Must | A whole module comes off the robot as a unit (a spare module in the bin). |
| A3 | Must | Batteries swap quickly at an outreach event, with no tools. |
| A4 | Must | The Control Hub's USB ports are reachable without taking the robot apart (opening a cover is fine). |
| A5 | Should | Holders for bought parts lift out without tools where that's practical. |
| A6 | Must | Wiring can be done entirely with stock REV cables and extensions (what most teams use, and what inspectors want to see), with zip-tie points and wire openings provided where cables leave each module and reach the hubs. That's what the docs recommend to teams; any custom harness is an option, never a requirement. |
| A7 | Should | The build documents list every screw length, belt length, shaft length and print pause, as numbers worked out from the design, not copied by hand. |
| A8 | Should | Wires are guided and protected where they leave a motor or pass anything moving. |

## 7. Frame and payload

| ID | Req | Requirement |
|---|---|---|
| F1 | Must | The modules are joined by a printed frame that also carries the payload, stiff enough to keep the modules square to each other under driving loads. |
| F2 | Must | The frame carries, swappably: a Control Hub, a Servo Hub (and, for competition, an Expansion Hub), the REV battery (REV-31-1302) and its switch. |
| F3 | Should | Payloads mount on a standard, repeatable pattern, so holders can move or be shared. |
| F4 | Should | The frame offers bolt-on points (M3) and zip-tie points along its inside. |
| F5 | Should | Two layouts from the same modules: outreach (the face, a REV battery behind a tool-free door or slot, Control Hub, Servo Hub, switch) and competition (Expansion Hub, battery and switch, and room for an intake where the face was). Outreach parts may need a bigger printer than P2 allows, as a documented exception. |
| F6 | Should | Each part can be placed at any of its spots (each corner, each side) without manual re-modelling. |

## 8. Electrical

| ID | Req | Requirement |
|---|---|---|
| E3 | Must | Wire gauges and bend radii are planned. The competition build follows the rules: servo wiring (PWM included) 22 AWG or heavier, sensor signals 28 AWG or heavier, each sensor powered from its own port. The outreach build may knowingly not (E7). |
| E5 | Should | Custom circuits stay passive (connectors and traces only, nothing that regulates or switches power), as R607 allows. They're optional, and the docs recommend that teams don't use them (A6). |
| E6 | Should | A path to a non-REV controller is nice to have, not a requirement. |
| E7 | Should | Any outreach-only wiring that breaks the rules is labelled as such, never recommended to teams and never used on a competition build. |

## 9. The face (outreach)

| ID | Req | Requirement |
|---|---|---|
| X1 | Should | Expressive eyes that look at things (look around, follow the action), from cheap hobby servos. |
| X2 | Should | Eyebrows that change the expression (angry, neutral, surprised), with one more servo at most. They may rise above the rim. |
| X3 | Should | Room for a camera looking the way the eyes do, with its field of view clear, if the layout includes one. |
| X4 | Must | The face takes the place of part of the frame or payload, doesn't add to the robot's size, and keeps S2. |
| X5 | Should | Multi-colour prints for the eyes; kids should find it fun. |

## 10. Rules

| ID | Req | Requirement |
|---|---|---|
| R1 | Must | A competition (FTC-legal) build is possible from the same design: legal motors and servos (at most 8 of each, servos at most 8 W and 4 A at 6 V), legal battery and switch, legal wiring. |
| R2 | Should | The outreach build may break the rules where that's the point, and the docs say plainly which parts aren't legal. |
| R3 | Should | Features that need an inspector's attention (a dashboard, custom circuits) come with a note telling the team to switch them off or check with the inspector. |

## 11. Making the design (any CAD)

| ID | Req | Requirement |
|---|---|---|
| C1 | Must | The design is generated from parameters, so a change (a printer fit, a belt, a wheel) flows through every part. Nothing is copied by hand between parts. |
| C2 | Must | Only truly tunable values are in the user interface: printer fits, ratios, placement, options. Fixed facts (bought parts' dimensions, measured parts) are constants in version-controlled source, with a comment saying where each came from ("measured", "from REV's STEP", "guess: measure"). |
| C3 | Must | The design checks itself: if anything would collide (moving parts through their whole travel, screws, belts, the floor, the frame perimeter) or a screw won't fit a common length, it stops with an error that says what to change. No silent bad geometry. Few popups: messages only when something's wrong. |
| C4 | Must | It produces a print layout (every printed part in its print orientation, ready to export) and the test coupons. |
| C5 | Should | It can show simplified bought parts (bearings, screws, inserts, shafts) for checking fit, and mate points for parts modelled elsewhere (motor, servo, hubs). The simplified parts never appear in the print layout. |
| C6 | Should | Symmetric where it can be; identical parts wherever possible. |
| C7 | Must | Docs live next to the source: assembly order, BOM, print notes, wiring, known issues. |
| C8 | Should | Changes are minimal: fix what's broken, and only ratchet up to a bigger redesign if the small fix fails. |

## Retired

These described how Swervo is laid out rather than what any design must do. Their choices are in the
README, and tests/ still checks Swervo against them as design checks:

- **S5**: motor and servo on the module's two inward sides.
- **D6**: steering ratio 1:N with N a whole number (now part of D4: one reading, one angle).
- **D8**: a live axle through a split wheel.
- **D9**: drive by the same belt as the steering.
- **J5**: wheel halves held by dog tabs and one long axle bolt.
- **E1**: Anderson Powerpoles for module power (the custom harness).
- **E2**: one RJ45 per module for its signals (the custom harness).
- **E4**: the Servo Hub next to the Control Hub.
