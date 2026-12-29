# Swervo: requirements

What the Swervo design has to do, whatever CAD it's built in. The README describes
*this* design (the Onshape FeatureScript); this file is the checklist a fresh design
would have to tick. Where a number is today's choice rather than a hard limit, it says
"currently".

[tests/](tests/README.md) checks each one, automatically where the numbers allow
(`python3 -m pytest tests` from this folder) and as a listed manual check otherwise.

Each requirement is **Must** (the project fails without it) or **Should** (a strong
preference; break it only with a reason, written down). IDs are for referring to in
issues and commits; don't renumber them, add new ones at the end of a section.

## 0. Why this exists

Swervo the Blue Crab is a personal outreach robot. It's also the first try at a bigger idea:
a robot a team can print for itself, with a school printer and a small parts order, instead
of buying a $1000 kit. The long-term idea is a generator for printable FTC chassis (diff,
mecanum, swerve), and swerve is the hardest one, so it came first.

So the design is judged on three things, in this order:
1. **A rookie team could build it**: cheap, common parts, a hobby printer, plain tools, clear
   instructions.
2. **It drives well**: no scrubbing at steering limits, little backlash, fast steering.
3. **It's fun at outreach**: it survives kids and has a face. Batteries swap quickly, and the
   DDR mat drives it.

## 1. Size and layout

| ID | Req | Requirement |
|---|---|---|
| S1 | Must | The robot fits FTC's 18 in (457.2 mm) sizing cube with margin. Currently a 400 mm square. |
| S2 | Must | Nothing sticks out past the frame perimeter: not the wheels as they steer, not the face, eyebrows, switch, connectors or screws. |
| S3 | Must | Four swerve modules, one in each corner, all identical (interchangeable, so a spare module fits any corner). |
| S4 | Should | Each module fits in a 100 mm square, with the wheel as close to the robot's corner as it will go. Currently the two outer sides are 30 mm from the steering axis, the same on both sides: symmetric, not min-maxed per side, so the frame and expansion don't depend on which way round a module is. |
| S5 | Must | The motor and servo sit on the module's two inward sides (90° apart, or closer), never toward the robot's outside. |
| S6 | Must | Everything clears the floor: currently the motor's end is at least 10 mm up and the baskets' bottoms 15 mm up. |
| S7 | Should | Keep the robot's middle clear for mechanisms (launcher, sorter, climber). Wiring stays in a narrow band along the frame's inside (currently about 25 mm). |
| S8 | Should | Keep it low; currently about 145 mm to the top of the drive pulleys. |

## 2. Drive and steering (each module)

| ID | Req | Requirement |
|---|---|---|
| D1 | Must | Coaxial swerve: the wheel steers about a vertical axis through it, a full 360° and continuously (no end stops, nothing to wind up). |
| D2 | Must | Drive motor: an FTC-legal REV motor; currently the HD Hex with one 5:1 UltraPlanetary stage, about 10.5:1 overall. Mind the real cartridge ratios (the "4:1" and "3:1" are 76:21 and 84:29). |
| D3 | Must | Steering actuator: a cheap hobby servo, currently an MG995 continuous-rotation servo (about $5). No $50+ smart servos. |
| D4 | Must | Absolute steering angle sensing: cheap and readable by a stock Control Hub. Currently an AS5600 (analog out) over a diametric magnet printed into the servo pulley, because the steering axis has the drive shaft up its middle. Sensing on the servo side only works if the ratio follows D6: then the module's angle is always the servo pulley's angle times N, wrapped to 360°, so one reading gives one wheel angle. Belt stretch is the only error between the two. Several modules can't share one I2C bus (fixed address). |
| D5 | Must | Low steering backlash: no printed spur gears in the steering. Currently a GT2 belt. |
| D6 | Must | Steering ratio, servo pulley to module, is 1:N with N a whole number (1:1, 1:2, 1:3...): the module turns as fast as the servo or faster, never slower, and never by a fraction (D4 depends on it). Currently 1:1 (36T:36T), snappy enough with continuous servos, where a 90° swing is the most ever needed at once. 1:2 suits a positional (180°) servo. |
| D7 | Must | Wheel: currently 58 mm (derived from REV-41-1350), with a TPU tread printed onto a PETG hub. Bigger wheels cost footprint, because the sweep circle grows. |
| D8 | Must | Live axle: one axle drives both halves of a split wheel, with the drive coming down between the halves (the hex shaft runs between the two treads), so most of the traction is within about 1 cm of the steering axis. |
| D9 | Should | Drive by the same belt as the steering where possible (one belt SKU, see B4). Printed bevel gears are fine for drive; backlash there matters less than in steering. |
| D10 | Must | The drive shaft is metal: 5 mm aluminium hex. A printed shaft isn't strong enough. |
| D11 | Must | The servo pulley is held on both sides of the belt: the servo's own output bearing below, and a 608 above (in a cap that also carries the AS5600), so the belt's pull can't tilt it and move the magnet off the chip's axis. Bearings only from the BOM's two sizes (608, 6003). |

## 3. Bought parts (BOM)

| ID | Req | Requirement |
|---|---|---|
| B1 | Must | Cheap, common, widely available parts, and as few different kinds as possible. Ask "is it one more line item?" before adding one. |
| B2 | Must | Bearings: only 608-2RS (8 × 22 × 7) and 6003-2RS (17 × 35 × 10). Not $4.50 hex-bore bearings when a $0.10 608 and some PETG will do. |
| B3 | Must | Fasteners: M3 only (socket head cap screws, nylocks, washers, heat-set inserts). The only exceptions are screws that come with a bought part (servo horn self-tappers, SG90 screws). |
| B4 | Must | Belts: one SKU, the 160 mm, 6 mm wide GT2 closed belt, for both steering and drive. Pulley sizes and centre distances are chosen to suit it, with slots to tension it. |
| B5 | Must | Screw lengths come from common cheap kits: M3 SHCS 6, 8, 10, 12, 16, 18, 20, 25, 30, 35, 40, 45 and 50 mm. Nothing longer than 50 mm. |
| B6 | Must | Heat-set inserts: one standard size, M3 × 5.7 mm (4.6 mm OD). A shorter insert is allowed only as an opt-in fallback for a joint that has failed. |
| B7 | Should | Use REV's own electrical parts where it matters for legality or swapping (switch, battery, hubs), and nothing else from REV's kit. |
| B8 | Should | Avoid extra parts that only make things tidy: printed washers, spacers, brackets and guides beat bought ones. |

## 4. Printing

| ID | Req | Requirement |
|---|---|---|
| P1 | Must | Almost everything structural is printed: fork, wheels, gears, pulleys, plates, frame, mounts. |
| P2 | Must | Every part fits a 256 × 256 mm bed. The design is done on an H2D but must suit a basic printer. |
| P3 | Must | One material for structure: PETG (what top FTC teams use), with a 0.4 mm nozzle. TPU for treads only. |
| P4 | Must | Overhangs no shallower than 30° from horizontal (the coupons show 30° prints, 35° and up cleaner). Prefer slopes and chamfers to supports, especially inside baskets and under hubs. |
| P5 | Must | No supports where they can't be removed or where the slicer can't see what's there: inside bearing seats, or over a bearing or magnet dropped in mid-print. |
| P6 | Should | Where supports are unavoidable, put them where they come off cleanly (PLA support interface under PETG is available). |
| P7 | Should | Bridges over holes use "floating hole" layers (a slot, then a square) where the slicer won't do it well itself. Make this switchable. |
| P8 | Should | Mid-print drop-ins (a bearing captured on the steering tube, a magnet) are fine when they remove a part or a joint, with a stated pause height and a little clearance over the dropped part. |
| P9 | Should | Print orientation is part of the design: each part has a stated orientation, chosen for strength and to need the fewest supports. |
| P10 | Must | Every fit that depends on the printer can be tuned from a test coupon print: hex bore, bearing seats, GT2 grooves, insert holes, clearance holes, dovetails, overhang, bridges, connector cutouts. Change one value and reprint, without editing geometry. |
| P11 | Should | Small parts with a small footprint get a brim (or glue stick), especially parts that are pressed into mid-print. |
| P12 | Should | Multi-material is welcome for fun (eyes, treads), not required for structure. |

## 5. Joints, fasteners and retention

| ID | Req | Requirement |
|---|---|---|
| J1 | Must | Blind joints use a heat-set insert plus threadlocker (they'll vibrate). Through joints use a bolt and nylock with a washer. No nut traps for M3 nuts. |
| J2 | Should | Where a bolt is captured, put the SHCS head in the captured side and the nut on the reachable side. Then a stripped thread never means reprinting the part. |
| J3 | Must | Printed-to-printed structural joints take their load in a printed shape (dovetail, tongue in slot, tabs). Screws only keep the joint snug and stop it twisting, with at least one on each side. |
| J4 | Must | Every bearing is held both ways along its axis, or is deliberately allowed to float with a stop that keeps it in its seat. Never only a press fit. |
| J5 | Must | Wheel halves are held together and turn together: dog tabs carry the torque, and one long bolt through the axle clamps both bearings' inner rings. |
| J6 | Must | Screws reach well into their inserts (at least about 3 mm of thread), stop short of the insert's far end, and don't poke into anything moving. Heads clear moving parts. |
| J7 | Should | Insert holes are 7 mm deep where blind (1 mm spare for displaced plastic), with solid material beyond them. |
| J8 | Should | Avoid weak spots: no sharp steps in diameter on shafts or hubs (chamfer them); fill pockets that do nothing. |

## 6. Assembly and service

| ID | Req | Requirement |
|---|---|---|
| A1 | Must | Every part can actually go together in a stated order, with plain tools (hex keys, a spanner, a soldering iron for inserts). No prying forks apart to pop parts in. |
| A2 | Must | A whole module comes off the robot as a unit (spare module in the bin). With custom wiring, it unplugs with two pulls. |
| A3 | Must | Batteries swap quickly at an outreach event, with no tools. |
| A4 | Must | The Control Hub's USB ports stay reachable with everything installed. |
| A5 | Should | Things that hold bought parts (sleds) lift out without tools, and gravity plus dovetails hold them in. |
| A6 | Must | Wiring can be done entirely with stock REV cables and extensions (what 99% of teams use, and what inspectors want to see), with zip-tie points and wire openings provided. That's what the docs recommend to teams. The custom harness (Powerpoles, RJ45, hub hat) is an option for this robot, never a requirement. |
| A7 | Should | The build documents list every screw length, belt length, shaft length and print pause, as numbers worked out from the design, not copied by hand. |
| A8 | Should | The motor's wires are guided and protected where they leave its end and turn back up to the top (still to do: a cap over REV's encoder end). |

## 7. Frame and payload

| ID | Req | Requirement |
|---|---|---|
| F1 | Must | The modules are joined by printed frame members (currently four identical "baskets", 80 mm wide, hanging between the modules on dovetails). |
| F2 | Must | The frame holds, on edge and swappable: a Control Hub, an Expansion Hub, a Servo Hub, the REV battery (REV-31-1302) and its switch. |
| F3 | Must | Payloads mount on a standard pattern: rails at a fixed pitch inside the frame, chosen so the hubs' mounting holes land on it. Sleds are only as big as they need to be to hold the part, and two can share a basket. |
| F4 | Should | The frame offers bolt-on points (M3 hole rows) and zip-tie slots along its inner walls. |
| F5 | Should | Outreach layout: two Bioenno 12 V 6 Ah LiFePO4 (wired in parallel), the Control Hub, the face, and a power panel with the switch and a charge/shore-power port. Competition layout: Expansion Hub, REV battery and switch, and an intake where the face was. Same frame for both. |
| F6 | Should | Robot-level placement is part of the design: each part can be placed at any of its spots (FL/FR/BL/BR, Front/Left/Back/Right) without manual mating. |

## 8. Electrical

| ID | Req | Requirement |
|---|---|---|
| E1 | Must | Power connectors are Anderson Powerpoles. Module power is in a block of them, so a module disconnects in one pull. |
| E2 | Should | Each module's signals (motor encoder, AS5600, servo PWM) go in one RJ45 (wall-plate keystone jacks for the female side). |
| E3 | Must | Wire gauges and bend radii are planned. The competition build follows the rules: servo wiring (PWM included) 22 AWG or heavier, sensor signals 28 AWG or heavier, each sensor powered from its own port's 3.3 V. The outreach build knowingly doesn't (E7). |
| E4 | Should | The Servo Hub sits with the Control Hub; the face's servos come over their own patch cable. |
| E5 | Should | Custom circuits (the "hub hat" board) stay passive (connectors and traces only, nothing that regulates or switches power), as R607 allows. They're optional, and the docs recommend that teams don't use them: the robot must work with stock wiring (A6). |
| E6 | Should | A path to a non-REV controller (a Teensy 3.2 with motor drivers) through the same harness. Nice to have, not a requirement. |
| E7 | Should | The outreach build's custom harness is knowingly illegal: RJ45 patch cable (24–26 AWG) carries servo PWM for each module and servo power for the face's servos, where R609 wants 22 AWG. It's judged fine for small servos on short runs. Never recommend it to teams, and never use it on a competition build. |

## 9. The face (outreach)

| ID | Req | Requirement |
|---|---|---|
| X1 | Should | The robot has expressive eyes that look at things: currently two discs turned by SG90s, so an off-centre pupil swings round. |
| X2 | Should | Eyebrows (angry, neutral, surprised), driven by one more SG90 at most. They may rise above the rim. |
| X3 | Should | A webcam (Logitech C920) looking out the same way as the eyes, with its whole field of view clear. |
| X4 | Must | The face replaces a frame member, doesn't add to it, and keeps S2 (nothing outside the perimeter). |
| X5 | Should | Multi-colour prints for the eyes; kids should find it fun. |

## 10. Rules

| ID | Req | Requirement |
|---|---|---|
| R1 | Must | A competition (FTC-legal) build is possible from the same design: legal motors and servos (at most 8 of each, servos at most 8 W and 4 A at 6 V), legal battery and switch, legal wiring. |
| R2 | Should | The outreach build may break the rules where that's the point (big LiFePO4 batteries, charge port, fuses, servo wiring over RJ45 patch cable), and the docs say plainly which parts aren't legal. |
| R3 | Should | Features that need an inspector's attention (a dashboard, custom circuits) come with a note telling the team to switch them off or check with the inspector. |

## 11. Making the design (any CAD)

| ID | Req | Requirement |
|---|---|---|
| C1 | Must | The design is generated from parameters, so a change (a printer fit, a belt, a wheel) flows through every part. Nothing is copied by hand between parts. |
| C2 | Must | Only truly tunable values are in the user interface: printer fits, the steering ratio, placement, options. Fixed facts (motor hole pattern, bearing sizes, measured parts) are constants in version-controlled source, with a comment saying where each came from ("measured", "from REV's STEP", "guess: measure"). |
| C3 | Must | The design checks itself: if anything would collide (moving parts through their whole travel, screws, belts, the floor, the frame perimeter) or a screw won't fit a common length, it stops with an error that says what to change. No silent bad geometry. Few popups: messages only when something's wrong. |
| C4 | Must | It produces a print layout (every printed part in its print orientation, ready to export) and the test coupons. |
| C5 | Should | It can show simplified bought parts (bearings, screws, inserts, shafts) for checking fit, and mate points for the parts modelled elsewhere (motor, servo, hubs, webcam). The simplified parts never appear in the print layout. |
| C6 | Should | Symmetric where it can be. Identical parts wherever possible (all modules, all baskets, both basket ends). |
| C7 | Must | Docs live next to the source: assembly order, BOM, print notes, wiring, known issues. |
| C8 | Should | Changes are minimal: fix what's broken, and only ratchet up to a bigger redesign if the small fix fails. |
