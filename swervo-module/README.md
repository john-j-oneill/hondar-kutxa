# Swervo swerve module (Onshape FeatureScript)

A mostly 3D-printed swerve module for Swervo the Blue Crab, generated in Onshape
by one custom feature:

- [`featurescript/SwervoModule.fs`](featurescript/SwervoModule.fs) ("Swervo
  module"). It builds the part that steers (fork top with the steering pulley
  printed onto it, two bolt-on arms, two wheel halves with printed journals
  and the bevel gear, TPU treads, bevel pinion and the shaft parts inside the
  fork), then the parts that don't steer around it (lower and top plates, the
  sliding servo bracket, the servo pulley, the two drive pulleys).
- [`featurescript/BallRace.fs`](featurescript/BallRace.fs) ("Ball race"): an
  earlier printed thrust race for 3/16" balls. It isn't used in this design
  (the 6003s carry the thrust) and is kept in case it's useful later.

What any Swervo design has to meet, whatever CAD it's in, is in
[REQUIREMENTS.md](REQUIREMENTS.md); this README describes this design.

## Layout

Z is up from the floor and the steering axis is Z. Heights with the default
settings (58 mm wheel):

| Height (mm) | What |
|---|---|
| 29 | Wheel axle; the bevel cone apex is here, under the steering axis |
| 38.6–46 | Bevel pinion (12T) on the 5 mm hex, meshing with the 24T gear on the axle |
| 46–60 | Pinion spacer: wide on the pinion, thin (7.8 mm) between the treads, a chamfered lip under the 608 |
| 15.5–61.5 | Fork arms (bolt-on), each with a 608 for its wheel half; their tongues run in slots under the fork top plate |
| 60–70 | Fork top plate, with a 608 for the hex shaft |
| 71–81 | Lower 6003 (locating): captured on the fork's tube during the print, held in the lower plate |
| 87.3–96.3 | GT2 steering pulleys and belt; the module pulley is part of the fork (its hub sits on the lower 6003's inner ring; a collar on its top reaches to 0.3 mm under the upper 6003's inner ring, so that bearing can't slide down out of its boss), the servo pulley's base hangs down to 84 |
| 105.25–124.25 | Top plate (112.25–124.25): the drive shaft's 608 in its top (117.25–124.25), a 2 mm lip, and the upper 6003 (105.25–115.25, where the swivel tube ends) in a boss hanging under the plate; motor (gearbox up in a pocket, 3 mm web), servo bracket slots |
| 10–13 | Room kept under the end of REV's encoder cap for a future cap / wire guide (shown as a placeholder disc) |
| 127.25–144.85 | Drive pulleys, 28T : 28T GT2 on a 160 mm belt, motor axis 52 mm from the steering axis (teeth 128.75–135.75), each with an M3 clamp hub on top (137.85–144.85), as wide as the flange, with the insert's full 7 mm hole and the screw head sunk to 3 mm from the slot; the shaft pulley's sleeve reaches down into the 608 |

The drive motor (REV HD Hex with one 5:1 UltraPlanetary stage) hangs upside
down from the top plate beside the module, its gearbox up in a pocket. The
servo hangs output-up in a bracket at 90° to the motor, its body running
back toward the motor's side, so the module can sit in a corner of the robot
with the motor and servo on the two inward sides; the bracket slides ±1.5 mm in
slots in the top plate to tension the steering belt, guided by two keys on top of its back wall
(3 × 1.5 mm, inboard of its screws) in grooves in the plate's underside (0.2 mm clearance a side,
`BRACKET_KEY`), so it only moves along the belt and can't twist. The lower plate is a disc
round the 6003 with a spoke (as wide as the posts) out to each of four posts,
at 35°, 138°, 225° and 315° on a 30 mm radius, clear of the steering belt,
the motor and the servo bracket. The posts stand above the fork, where only
the tube and the module pulley turn, so they can sit inside the wheels'
sweep (31.6 mm). The top plate's two outer sides (away from the motor and
the servo) are both exactly 30 mm from the steering axis (`outerEdge`), so
every module has the same outline to build a frame on; the inner sides are
at 70 mm (`innerEdge`), so the top plate is a 100 mm square. The motor's
outermost bolt slot opens through the inner edge, the gearbox pocket's outer
flat is cut back by 1–2 mm. The servo bracket stays inside the square: it
slides ±1.5 mm round 44.5 mm, which takes a 158–164 mm belt.

The top plate is an L: the 20 mm square at its inner corner, past the
80 mm strips the baskets cover, is cut away, and in its place stands the
module's **connector block** (`MODULE_PORT`), if **Custom wiring** is ticked
(the default). Unticked, the corner stays open as the way out for REV's own
cables, with a zip-tie slot through the plate beside each of its two faces (a tie
down the slot and round the plate's edge holds the bundle against it). It reaches 20 mm out past the
motor-side face into the robot's open middle, beside the end of that face's
basket, and holds a 2 × 2 Powerpole block (motor, servo power) and an RJ45
keystone (encoder, AS5600, servo PWM), so a module unplugs with two pulls (see
[WIRING.md](WIRING.md)). Under each of its two inner
faces stand two frame pillars, one at each end of that strip, from the top
plate down to the bottom of the lower plate (about 53 mm), for the baskets
(below) to hang on. All four are the same, 10 mm deep and 7 mm across,
which is what the motor's gearbox and the servo bracket leave
(`cornerPillar` caps them at 14). Straight ahead the
wheel reaches 29 mm. As it turns, its tread corners reach out to a peak of
31.6 mm (counting them as square) at about 23.5°, and come back in to
29.4 mm at 45°. Set `outerEdge` to 32 if the plate edge has to cover that peak. The drive is a 160 mm GT2 belt
on two 28T pulleys (1:1), the same belt as the steering, so one belt does all
eight jobs on the robot; 28T is what puts the motor just clear of the wheels'
sweep (31.6 mm) on that belt. The motor slides ±0.8 mm in slots to tension it.
Overall drive ratio is 5.23 × 1 × 2 ≈ 10.46:1. A belt turns both pulleys the
same way where the old gears reversed it, so the drive motors' direction in
the robot code flips.

## Using the feature in Onshape

1. Make a Feature Studio and paste in `SwervoModule.fs`. Replace its first two
   lines (`FeatureScript …;` and `import(…)`) with the two lines Onshape put at
   the top of the new Feature Studio, so the versions match.
2. In a Part Studio, add **Swervo module**.

Almost every number is a constant in a map at the top of the file
(`FORK_FIXED` for the steering part, `HOUSING_FIXED` for the rest), each with a
comment saying what it is. Change those in the file, so the change is tracked
in git. The housing takes the lower 6003's height, the steering sweep and the
hex size from the fork, so nothing is copied by hand. The feature dialog only
holds what you are expected to change per Part Studio:

| Setting | Why |
|---|---|
| Hex bore clearance, bearing seat oversize | printer fits |
| Bevel backlash, pinion profile shift | printer fits for the bevel teeth |
| GT2 groove oversize | printer fit for all four GT2 pulleys |
| Include COTS parts | display only: simplified bearings (steel), screws and nylocks (steel), heat-set inserts (brass) and the hex shaft and stub (aluminium); never in the print layout |
| TPU treads | on: each tread is its own TPU part, printed onto its wheel half with a multi-material printer. Off: the tread is part of the wheel half, in its plastic (PETG), with 24 lugs (grooves 2.5 mm wide and 1.5 mm deep straight across it, `HARD_TREAD_LUGS`) for grip; one part per half for the slicer |
| Axle cap with a short insert | off: a standard M3 × 5.7 insert right through the −Y axle cap. If that insert ever pulls through, tick it and reprint the cap: a 3 to 5 mm insert then bottoms on a shoulder, so the bolt's pull bears on plastic (5 mm of thread either way) |

The hex bores use the fit tuned on the flap wheels (PETG, 0.6 mm nozzle): the
clearance is added to the across-flats (default 0.08 mm: on the coupons 0.05 needed coaxing and 0.10 was a little loose), and each corner gets a
round relief (`hexRelief` in `FORK_FIXED`, 0.8 mm for a 0.4 mm nozzle; it was 1 mm
at 0.6). Check it with the hex coupons (below) before printing the pinion.

Measured parts are marked "(measured)" in `HOUSING_FIXED`: the servo and its
horn (horn 20.7 mm across and 2.4 mm thick, hole ring 14.5 mm centre to
centre, horn top 19.1 mm above the underside of the tabs; horn screws 11.5 mm
long, 2.03 mm thread, 5 mm heads), the gearbox (32.25 mm from the top of the
output, so 26.25 mm from its mounting face)
and the AS5600 board (holes on a 16 mm square). The motor diameter is still
from the spec sheet, and the depth of the output's 5 mm hex socket
(`outputSocketDepth`, 6 mm) is a guess: measure it before cutting the stub.

The numbers you need while building go into the Part Studio's variable table
(the "Variables" panel), as `#swervo_...`: screw lengths rounded down to a
size in two common M3 kits (6–25 and 30–50 mm, `M3_LENGTHS`) (`axleBolt`, the longest that ends inside its insert, `armScrew`, `motorScrew`, `pulleyClampScrew` for
the two drive pulleys' clamps), the steering belt length and the
range the slots take (`beltLength`, `beltShortest`, `beltLongest`),
`hexShaftLength`, `motorStubLength` (the 5 mm hex under the motor pulley),
`driveCentre` (motor axis to steering axis), the two
print pauses (`pauseForkTop6003`, `pauseServoPulleyMagnet`) and
`motorEndOffFloor`. The feature shows no popup unless something's wrong.
Clearances are checked, not reported: it stops with an error if anything
would hit.

### Frame: Swervo baskets

The robot is four modules in the corners of a 400 mm square
(`FRAME.robotSize`) and four **Swervo basket**s between them, each a tub
188 mm long and 80 mm wide in from the robot's side (`basketWidth`), its top
flush with the top plates and its bottom 15 mm off the floor
(`basketBottom`), so about 110 mm deep: a hub standing on edge fits under
the rim, and the baskets' bottoms stay about 5 mm above the motors' encoder
ends. The modules have nothing in the bays below their top plates (the
motors and wheels stay inside their own squares), so the baskets can hang
that low. All four baskets are the same part, and each prints as built,
floor down, without supports.

**The joint is a dovetail; the screws only keep it snug.** On both inner
faces of a module's top plate, a block juts 6 mm into the bay from each
pillar, each carrying a vertical dovetail tail (6 mm at the neck, 9 at the
tip, 4 deep, 42 tall) whose top slopes down 45° to the tip. The two on a
face are mirror images about the middle of the basket's strip (tails 9 mm
in from each side of it). A basket's end walls have matching slots, open at
the bottom. Lowered from above between two modules, the slots drop over
the tails until the basket hangs on their sloped tops, which also pull it
in against the blocks. Then one M3 per tail, through the basket's end wall
into a heat-set insert in the tail, keeps it snug and stops it twisting.
Both ends of a basket are the same, so it goes in either way round.

The feature dialog has the dovetail clearance (each side, default 0.2 mm,
which the test coupons settled: 0.1 fits but barely); the bottom 5 mm of
each slot is 1 mm wider a side as a lead-in, so a basket finds all four
tails as it's lowered. Inside, both long walls carry small vertical
dovetail rails (4 mm at the neck, 6 at the tip, 2.5 deep), 7 a wall, every
25.6 mm, for the sleds below. That spacing is chosen so a hub's 128 mm
mounting holes are exactly 5 rails apart, and its bolts land midway
between two slots. The outer wall has two rows of M3 holes, between the
rails, for bolting things on (the bolt carries on through a sled's outer
flange, which has the same holes, to a nylock inside), and each end wall an
opening between the dovetails, in its top 50 mm, for wiring into the
modules. Mate connectors at the screw holes pair with the modules' "M3
insert in a frame dovetail" connectors.

### Building the whole robot in one Part Studio

Each feature has checkboxes for where on the robot it goes, so the robot
can be built up in one Part Studio without an assembly, and all the copies
share one set of settings: one **Swervo module** feature ticked FL, FR, BL
and BR, one **Swervo basket** ticked Front, Left, Back and Right, and a
**Swervo sled** feature per kind of sled, ticked for the baskets it goes in
(with "On which wall" for all of them). The part is built once and copied to
each spot. Robot coordinates: the origin in the middle of the robot on the
floor, +Y to the front, +X to the right. With nothing ticked a part is built
at the origin, as before, for printing or on its own; the module's print
layout ignores the boxes. Mate connectors: only the ones worth having, always
made: the motor's gearbox face (on the top plate), the servo's output spline
(on its bracket) and each hub's back (on its sled), to mate REV's models to.
Each copy gets its own, on its own parts, so K shows and hides them all.
"Include COTS parts" (module, basket and sled) adds simplified bearings,
screws, nylocks and inserts in place, coloured steel and brass, and the hex
shaft and motor stub; they're copied with the parts.

### Sleds: what goes in a basket

**Swervo sled** builds a sled in a basket's place (add it in the same Part
Studio as a basket). A sled is a plate (or, for a hub, two brackets) against one of the basket's long
walls ("On which wall": outer or inner), slotted over that
wall's rails at any rail ("First rail", 1 = the A end) and resting on the
basket floor, with just enough on it to hold its part, so two sleds can
share a basket, one on each wall. Gravity and the dovetails hold it; lift it
out by the plate. Sizes come from REV's STEP models.

| Sled | Rails | Reaches across the basket | Holds |
|---|---|---|---|
| Battery | 5 (rails 1–5 with the switch on 6–7) | 31.5 mm | a sleeve round the battery (floor, far side and ends, 45 mm high, one end lower for the lead) so it lifts out with the sled; the battery on edge, lead at the top of one end |
| Bioenno 12 V 6 Ah (BLF-1206A LiFePO4, 108 × 64 × 69 mm) | 5 | the whole basket (it fills it) | the battery on its side against the plate, 64 mm across, on a 5 mm floor with 20 mm stops at its ends; the far wall's rail tips (1.5 mm away) keep it against the plate, so nothing wraps round it. A 20 mm hook-and-loop strap holds it down: under the floor in a channel, up through a slot at each end (between battery and stop) and over the top. Not FTC-legal: outreach only |
| Power switch (and charge port) | 2, or 3 with the charge port (on by default) | 23 mm (at the rim only) | with the charge port: the switch at the A end and a Powerpole pair (charge / shore power) at the B end, one housing behind the other across the basket, standing in a pocket under the panel, its mating face flush with the panel's top; it drops in from above onto a ledge (wires on through) and a drop of CA keeps it from pulling out with the charger's plug (see WIRING.md). Otherwise: a 3 mm panel at the rim with a rib under each end; the sled runs 6 mm further toward the A end (the battery side) than its rails need, so the switch fits between the ribs; the REV switch (without its bracket) snaps down into a 26.0 × 10.5 mm hole lying along the basket, rocker up, bezel on the panel, body hanging below. Prints on its back |
| Control or Expansion Hub | all 7, as two brackets on rails 1–2 and 6–7, bolts midway between each pair | 35.8 mm, to its lid (the plugs are on the ledge round the lid, below it) | two brackets, each on the pair of rails at one end, with the hub bridging between them, on edge, USB edge up, its back flat on the brackets (6 mm thick); 4 × M3 × 18 socket head screws (`#swervo_hubScrew`), heads sunk in counterbores in the brackets' backs (tighten them with a hex key before the brackets go in; the basket wall then stops them backing out), through the brackets, between each pair's slots, and the hub's own mounting holes (88 × 128 mm) to nylocks on the hub's flange; the brackets run up past the rim to the hub's top holes |
| Servo Hub | 3 | 20.8 mm, plus its servo plugs | the Servo Hub on end (85.7 mm up, 47.6 along the basket) on a 3-rail plate that backs all of it, held by one column of its holes (2 bolts, 76.2 mm apart, midway between the first two slots; its other column would land on the third slot). M3 × 16 (`#swervo_servoHubScrew`) through the 6.35 mm case to nylocks; the holes are #10 clearance, so use washers |

A basket is 74 mm inside. Two hubs face to face take about 72 mm (their
lids 2.4 mm apart, with the plugs on the ledges round them); the battery and
the Servo Hub share one easily. Lengthwise only one 143 mm hub fits. The
feature warns if a sled reaches past the far wall. "Show the part it holds" (off by default) adds a
placeholder (not printed) to check fit. Still to do: a catch to hold sleds
down if the robot tips over.

The outreach layout:
- **Left and right baskets:** a Bioenno 6 Ah sled in each (wired in parallel), on the outer wall,
  on the 5 rails nearer the rear.
- **Rear basket:** the Control Hub alone, on the outer wall. Two hubs face to face leave no room
  for their plugs, and one hub has all the ports this robot needs.
- **Front basket:** the face, and the power panel (switch and charge port sled, rails 5–7) on its
  inner wall.
- **Hub hat:** the Control Hub wears a **hub hat** (the **Swervo hub hat** feature and
  [INTERFACE_BOARD.md](INTERFACE_BOARD.md)). A printed carrier holds its motor, encoder and servo
  0–2 plugs, and the hat's PCB carries the five RJ45s every harness plugs into.
- **Servo Hub:** lies flat against the robot's middle side of the rear basket's inner wall, bolted
  through its M3 holes.

A competition (FTC-legal) layout uses the same parts:
- **Rear basket:** the Control Hub and its hat, as above.
- **One side basket:** the Expansion Hub on one wall (Hub sled), and the REV battery (Battery
  sled, rails 1–5) with the power switch (Power switch sled, charge port unticked, rails 6–7) on the
  other.
  - The Expansion Hub's plugs then face the battery's sleeve with about 7 mm between the hub's lid
    and the sleeve. The plugs sit below the lid, so stock cables bend over in that space, but it's
    tight, and there's no room there for a hat.
- **Front basket:** an intake rather than the face.
- **The middle:** stays clear for mechanisms. The wiring keeps to a band about 25 mm wide along the
  baskets' inner walls.

The Expansion Hub's ports sit exactly where the Control Hub's do (checked against REV's STEP models
of both), so the hub hat fits either.

The face's servos come to the hat on their own patch cable, through a keystone jack in the front
basket's inner wall. The jack's body reaches into the webcam's way in, so fit the webcam first.
How it's all wired: [WIRING.md](WIRING.md).

Every basket's inner wall has pairs of zip-tie slots (3.5 × 1.8 mm) midway
between its rails, 8 and 24 mm below the rim, for the cable ring round the
robot's middle (`FRAME.tieSlotZs`), and two rows of M3 holes (38.1 mm apart,
`FRAME.innerHoleZs`) for bolting things to its middle side, such as the Servo Hub.

### The Maurice (a big tray and the face, H2D-size)

Named for Maurice Donatello Grassley ("Mo D Grass"), the mothballed lawn-mowing robot it borrows
from. **Swervo Maurice** is one printed tray in place of the back and side baskets, and the face in the
front bay, as its own part. One basket to rule them all (and the face to look cute). The tray is
281 × 240 mm on the bed: the sides reach no further than the back (140.5 mm from the
middle, just past the modules' inner dovetails; `MAURICE.size`, `MAURICE.backReach`), and from the
back to the face, which sits 20 mm in from the robot's front edge (`MAURICE.faceInset`; it's a
crab, the eyes needn't be at the very front). The side walls bow in 20 mm at their middles
(`MAURICE.bow`) and the back 15 mm (`MAURICE.bowBack`), so it's less of a box. They run straight
where the dovetails are, through each dovetail screw's head and the 25 mm key room in front of it,
so the screw goes in and the hex key turns it along its own axis; the bow fits in between. It fits an H2D in single-nozzle mode (325 × 320 mm;
nothing here needs support material), not a 256 mm bed (REQUIREMENTS.md P2).

- **The front is the face basket**, built by the same code as ever (moved in 20 mm), a part of
  its own: it touched the tray only along the tray's front wall, so it prints separately
  (188 × 80 mm) and hangs on the front bay's two inner dovetails with their M3 × 10s like any
  basket, 0.5 mm in front of the tray (`MAURICE.faceGap`). The eyes, eyebrows and their separate printed parts are as in the next section, but
  **without the webcam**, so the face part starts at the same height as the rest of the tray
  (it only needs to reach down to the bottoms of the eyes). **Face raised** (default 30 mm) stands the face part taller than the modules: its rim,
  the eyes and the brows go up together, so the eyes look out over the
  top plates. Up to 80 mm; the print is well under the H2D's 325 mm height either way.
- **The rest** is a plus: the middle square (inside the modules' corners) with arms into the
  left, right and back bays. The tray hangs on the **inner** dovetail of every module face but
  the front ones (6 tails; the outer ones are past its edges), an M3 × 10 into each tail's insert as the
  baskets. The modules need **Custom wiring unticked**: their connector
  blocks would sit inside it.
- **Floor:** a truss of big triangles, since it only has to carry the parts. Its nodes are the hub
  screws (each lands where bars meet), the battery pocket's corners and middle (bars cross under
  the battery), and points round the outline at least 45 mm apart (`MAURICE.floorNodeGap`),
  triangulated (Delaunay) in the feature, so it follows the parts if they move; 3 mm bars
  (`MAURICE.floorBar`). Zip-tie cables round any bar. It stays solid
  under everything standing on it (walls, the pocket, the lip, the switch's ribs, the bosses), round
  each hub screw (for its nylock) and round the strap's slots.
- **Shape:** a shallow tray: 65 mm from the rim to the underside of its floor
  (`MAURICE.depth`), just reaching below the dovetails; only the face part keeps its full depth.
- **Dovetail screws:** each of the 8 tails has its M3 × 10, head on the inside of the arm's end
  wall's boss, and 25 mm clear in front of the head (`MAURICE.keyRoom`) with the top open, so the
  short arm of a hex key turns it from above. All but the front ones are under the lid: fit them
  with the lid off.
- **Front left: the REV battery** (REV-31-1302), lying flat in a pocket under the lid, long side
  across the robot, its far end at the bowed left wall, where a **door** lets it out (no hole in the
  roof for rain). The door is a gable-topped piece of the wall, **printed in place**: a five-knuckle
  hinge at its back edge on a pin (0.4 mm clear all round, `MAURICE.doorGap`), standing on the bed
  with the rest. A snap latch at its front edge: an arrow-headed keeper on the door's inside clicks
  past a barbed post rising from the floor; pull the grip on the outside to open it. Inside the door
  a 6 mm lip on the floor (`MAURICE.lip`, in two pieces with a finger gap over the scoop) keeps
  the battery in even if the door opens; the opening is tall enough to lift the battery over it.
  At the far end three tabs reach 10 mm over the battery's top (`MAURICE.holdReach`), from the
  pocket's back, front and end walls, so it can't bounce up: 1 mm clear at the wall, their
  undersides rising at 30° (no supports). They're only at the far end, so the door end still tips
  up over the lip. And a hook-and-loop cinch if you want one (22 mm, `MAURICE.strapWidth`): across
  the battery's door half, where the Control Hub isn't behind the pocket, over the top and the
  pocket's walls, down through a 4 mm floor slot outside each long wall and round under the floor.
  Undo it before a swap.
  A swap: open the door, lift the battery's end over the lip by the scoop, slide it out, swap the
  plug, slide the next one in, close the door. Charge them on REV's charger (no charge port: you've
  got spares). After printing, work the door and the latch a few times to free them.
- **Back (under the lid): the Control Hub** lying flat, plugs up, USB edge toward the front (unscrew
  the lid to reach it), 4 M3s (`#swervo_mauriceHubScrew`) down through its mounting holes and the floor
  to nylocks underneath. It stops just short of the back dovetails' bosses.
- **Front right (under the lid): the Servo Hub** lying flat, plugs up, 4 M3s
  (`#swervo_mauriceServoHubScrew`, with washers: its holes are #10) down through the floor.
- **Right arm: the REV switch** in a small panel at the rim, rocker up; it snaps in. The panel's
  no wider than its two ribs, which stand right under the hole's long edges (the switch's body
  drops between them), so it prints without supports: only the hole's ends are bridged, 11 mm. Its bezel stands up through a hole in the lid (1 mm clear round it).
- **Module wiring (basic):** a 20 × 20 mm notch from the rim in each side arm's end wall, beside
  the middle square's corner, one for each module (`MAURICE.wireNotch`). It narrows at 45° to a
  5 mm throat at the rim (`MAURICE.wireThroat`), like a comb: press each cable in by its middle (the
  plugs needn't go through; a flat motor lead goes edgewise), and they stay put when the lid's off.
  The lid closes it over. Clear of the dovetail bosses. The stock cables' ways to the hubs: from the back notches
  straight in to the Control Hub's ends; from the front notches along the front, between the
  battery pocket and the front wall (the front right's servo lead peeling off to the Servo Hub),
  then back through the 25 mm gap between the battery's far end and the Servo Hub to the Control
  Hub's front edge. Zip-tie them to the floor's truss bars wherever suits.
- **Left and back arms:** just the dovetails. The battery and the switch panel stay out of the
  dovetail screws' key room.
- **Fitting order:** dovetail screws (Maurice on the robot, lid off), the hubs, then the battery.
- **Geared eyes** (on by default): one MG90 turns both eyes a full turn instead of an SG90
  behind each eye turning it half a turn. A 40T gear on the MG90's spline, between the eyes and
  behind the eyebrow servo (42 mm in from the face), drives a 20T gear on each eye, so both eyes
  always turn the same way, twice as far as the servo. Each eye disc has a shaft straight back:
  round through its old servo plate (the front bearing), a 6 mm hex for its gear's long hub, and a
  5.5 mm end in a carrier plate behind the gears (the rear bearing). The carrier also holds the
  MG90 (tabs on its back, M2 self-tappers) and hangs from the face part's inner wall on six ribs,
  their undersides at 35°. The module (about 1.43) comes from the eyes' spacing. To fit: drop
  each eye gear in from above between the plates, push the eye and its shaft in from the front
  through the plate, the gear and into the carrier (a drop of CA on the hex), mount the MG90, then
  press the 40T gear onto its spline with both eyes looking the same way, and its M2 screw. A hole in the inner wall behind the
  MG90 leaves room for the end of its body and its wire. The face is then two servos (eyes, brows) wired straight to the
  Servo Hub inside the Maurice, so there's no keystone. Needs the face raised (the carrier's ribs
  must clear its floor). Prints: eye discs face down with the shafts standing up, gears
  teeth down.
- **Lid** (on by default): a 3 mm plate over the middle and all three arms, sitting
  on the rim and kept in place by short lips inside the walls (3.5 mm deep, clear of the
  batteries' tabs), and **7 M3 × 8 countersunk screws** (`#swervo_mauriceLidScrew`) hold it down
  into heat-set inserts in blocks inside the rim (2 back, 2 front, 2 right, 1 left: the door's the
  rest of that wall), so lid and tray make a closed box, much stiffer against twisting. The heads
  sit flush in 45° countersinks (which print without supports: the lid prints top face down).
  The blocks' undersides slope at 45° into the walls. Loctite on the screws, as for any insert. Only the face stays open; the switch pokes up through a hole
  and the battery comes out by its door. It prints top face down, so the lips stand up and the **branding** (the
  two lines in "Branding on the lid", default "Onervine" over "Ventures", Open Sans Bold, 22 mm
  tall, and above it the Onervine logo, an I standing through a gear O 60 mm across; all inlaid
  0.6 mm as one part)
  goes down first in your second filament. Not in the rim-band test.
- **Inside, between the middle and the face:** the face basket's inner wall stays as a divider.
  Without geared eyes it keeps its keystone jack, and the face's patch cable plugs in from the
  middle through a hole.

It's outreach-only (the face), and it breaks P2 on purpose.
Settings: the dovetail clearance (as the baskets), COTS parts, "Show what it
holds" (placeholders), **Shrink compensation** (scales everything; PETG shrinks a few tenths of a
percent, about the dovetails' clearance across 260 mm; keep the part under 325 mm if you scale it up) and **Rim band only**: just the top 15 mm
of the tray and of the face (no eyes or the rest), a quick cheap print to check all eight slots drop onto the tails before
the big one. Prints floor down as built.

### The face: eyes and webcam

Tick **Face** on the Swervo basket feature and the front basket's outer wall
becomes the robot's face (the other ticked spots still get plain baskets, so
one feature still does all four); nothing sticks out of the frame: the face wall is set 5 mm back from the robot's side between the
basket's ends (`FACE.recess`), leaving room in front of it for the eyebrows
(and, later, eyes that bulge a little).

- **Eyes**: two 74 mm white discs (as big as the face's width allows, 10 mm
  of wall between them) in holes through the wall, flush with it,
  each turned by an SG90 behind it. An iris and pupil sit off-centre on each
  disc, so as the servo turns the disc the pupil swings round and the robot
  looks that way (as built, looking down; the servo swings it left and right
  from there). Each disc is three parts, inlaid 0.6 mm: white disc, blue iris,
  black pupil; print face down and give each its filament. The disc presses
  onto the servo's spline (and its M2 screw from the front).
- **Servos**: printed cradles behind the eyes; each SG90 goes in from inside,
  its body through the cradle (body up, out of the webcam's way), its tabs
  screwed to the cradle's back.
- **Webcam**: low in the middle, 1 mm behind the eyes' lower halves, looking
  out through a 20 mm window below and between them (sized for the lens's
  12 mm glass, `FACE.camLens`, and the C920's 78° diagonal view,
  `FACE.camFov`). It goes
  in from behind: lower it into the basket behind the eyebrow servo, slide
  it forward onto two posts up from the floor, between side walls, against
  lips on the wall below the eyes. A strap across its back (printed) takes
  an M3 × 8 into an insert at each side wall's back.
- **Eyebrows**: a brow over each eye, 9 mm tall and 3 mm thick (print face
  down in a dark colour), 1.5 mm inside the robot's side. Each turns on an
  M3 × 12 countersunk screw through the wall at its outer end (washer and
  nylock behind: snug but free). Its inner end has an M3 × 18 countersunk
  screw through a slot in the wall and a short slot in a **lift bar** behind
  the wall (washer and nylock behind the bar). The bar slides up and down on
  a key up the wall's back, so it can't tilt and both brows move together:
  inner ends down for angry, up for surprised (they may go a little above the
  rim). A pin on the bar's back rides in a slotted **crank** on a third SG90's
  spline; its plate sits between the eye cradles, tied to them underneath
  (the cradles are cut down in the middle, out of the crank's way). Turning
  the servo about 27° each way moves the inner ends 6 mm up or down; past
  about 40° the pin leaves the crank's slot (it's open at the end), so keep
  the servo to ±27°.

  Fitting it: mount the brow servo (from inside, like the eye servos) and
  press the crank onto its spline, pointing up and to the right (about 45°). Lower the
  bar in behind the wall onto its key; its pin drops into the crank's open
  slot (turn the crank by hand as the bar goes down). Then put the brows on
  from the front and do up the four nylocks (an open-ended 5.5 mm spanner
  reaches the inner two from above). The bar keeps the crank on its spline.
- The face's outer wall has no rails or accessory holes; the inner wall's
  rails still take a sled (the Servo Hub, say); the eyebrow servo reaches
  about 39 mm in from the face, and the webcam goes in behind that.

Printing: baskets print upright, floor down. Nothing inside needs
support: the wire openings in the end walls have gable tops, the eye holes
and webcam window are pointed at the top (the eye holes flat 2 mm under the
rim, a 10 mm bridge), and everything behind the face wall starts from the
floor or slopes up from the wall at 35° (`BASKET_SLOPE`): each eye's servo
plate stands on a rib at its outer end and a column under the servo, its
underside peaked between them and rising past the column to the plate's
inner end, 3 mm past the servo; the eyebrow servo's plate stands on
a fin up the middle of the wall above the webcam; the webcam's strap bosses
go down to the floor. The dovetail slots' roofs (9 mm across) are left as
short bridges.

Hardware for the face: 3 × SG90 or MG90S (the metal-gear version, about the same size, about $3 each in an 8-pack; "SG90" below means either), a Logitech C920 (about $60) (M2 self-tappers for their tabs, and the
eyes' spline screws), 2 × M3 × 12 and 2 × M3 × 18 countersunk screws, 4 ×
M3 washers, 4 × M3 nylocks (eyebrows), 2 × M3 × 8 socket head screws and 2 ×
inserts (webcam strap). Printed: 2 eyes (3 colours each), 2 eyebrows, the
lift bar, the crank, the webcam strap.

Guessed and marked (measure) in `FACE` (measure the ones you actually have): the SG90's tab hole spacing, spline
height above its tabs and spline position, and the webcam (a Logitech C920
without its clip assumed: 95 × 30 × 30 mm, lens in the middle).

The SG90s and the webcam aren't modelled (like the drive motor and steering
servo, they go in in the assembly). The face basket has a mate connector for
each: on each SG90's spline top (Z out of the spline toward the face, X along
the body) and on the webcam's lens, on its front face (Z out through the
window, X along the basket).

### Test coupons

The file has a second feature, **Swervo test coupons**, for setting the
printer fits before printing a module. Add it in its own Part Studio; it lays
everything out in rows on one plate, ready to export. Print it in the
filament and nozzle the module will use (and re-print it if either changes).
Fits are engraved in hundredths of a mm (`15` = 0.15 mm).

| Coupon | Try it with | Then set |
|---|---|---|
| Hex bore discs, one per clearance (default 0 to 0.20) | the 5 mm hex shaft: snug, slides by hand, no rocking | "Hex bore clearance" |
| 608 and 6003 seat rings, one per oversize (default 0 to 0.30) | press the bearing in: firm push, no hammer, no wobble | "Bearing seat oversize" |
| 36T GT2 pulleys, one per groove oversize (default 0 to 0.15) | wrap a scrap of belt round: teeth sit fully down without forcing | "GT2 groove oversize" |
| Insert hole bar (insert hole ±0.2 mm) | melt in an insert per hole: flush, square, plastic bulging out the bottom only a little | `insertHole` in `FORK_FIXED` and `HOUSING_FIXED` |
| M3 clearance hole bar (±0.2 mm) | an M3 drops through without threading | `clearanceHole` in `HOUSING_FIXED` |
| Overhang cones at 30, 35, 40 and 45° | look at the undersides | `OVERHANG` (the shallowest clean one) |
| Floating-hole bridge over a 608 seat | 608 presses in from below; look at the bridges | layer height, or untick the floating-hole layers |
| Frame dovetail: one tail (with an insert hole in it) and slots at 0.1, 0.2 and 0.3 mm a side | press an insert into the tail (does the neck hold?), then slide each slot down over the tail: it should go by hand with no wobble, and the M3 should pull it up snug | "Dovetail clearance" in the basket feature |
| Connector block: three RJ45 keystone cut-outs in a 2 mm upright wall (as set, 14.8 × 16.2, and 0.2 mm smaller and bigger; engraved with the width), and the 2 × 2 Powerpole pocket | snap a keystone jack into each: it should click in and hold without rattling; push four bonded Powerpoles into the pocket: snug, no forcing | `keystoneW`, `keystoneH` and `ppFit` in `MODULE_PORT` |

The bevel backlash isn't on the plate: it needs a meshing pair, so check it
on the first module.

### Exporting for printing

Make a second Part Studio, add another **Swervo module** there and tick **Lay
out for printing**. Every printed part is turned to its print orientation,
set down on Z = 0 and spread out in rows. The mate connectors and the hex
shaft are left out. Export from there; your assembly keeps using the
assembled instance, so nothing it references moves. The two print pauses on
the variable table (the 6003 in the fork top, the magnet in the servo pulley) are
measured from the bed in these orientations.

Where a hole goes up through the ceiling of a bigger pocket in these
orientations (the fork top's 608 seat and arm slots, the lower plate's 6003
lip, the servo pulley's horn pocket),
the feature cuts "floating hole" layers into the parts: a slot as wide as the
hole right across the pocket, then a square, each one layer thick, so every
layer bridges wall to wall. Set the dialog's **Layer height** to what you
slice at (0.2 mm by default). The servo pulley's four horn screw holes start
two layers above its pocket's ceiling: the pointed screws pierce that skin.
Bambu Studio's own **Bridge counterbore holes** tries the same thing less
reliably; untick **Model floating-hole bridge layers** to leave it to the
slicer instead. Either way, paint those spots as no-supports.

The hex shaft is the one bought part the feature draws, because it's cut to
a length only this design knows. Use real models for the bearings, motor,
servo and screws, mated to the feature's connectors.

### Assembly in Onshape

Mate connectors created by a custom feature go missing when a Part Studio is
inserted as **rigid** (an Onshape bug, see
[this forum thread](https://forum.onshape.com/discussion/32093/mate-connectors-created-with-opmateconnector-are-missing-from-rigid-part-studio-inserts)).
Insert the Part Studio non-rigid, then use **Group** to hold parts together:

| Group | Parts |
|---|---|
| Housing (fix this) | lower plate, top plate, servo bracket, motor, servo, AS5600, outer rings of the 6003s and the drive shaft's 608 |
| Fork (steers) | fork top (with the module pulley), both arms, lower 6003 inner ring, fork-top and axle 608s |
| Wheel | both wheel halves (the −Y one includes the bevel gear), both axle caps, treads, screws and inserts |
| Drive shaft | pinion part, hex shaft, drive pulley on the hex |
| Motor pulley | motor pulley, its hex stub |
| Servo pulley | servo pulley, horn, magnet |

Revolute mates between pairs of connectors at the same point:

| Joint | Connectors |
|---|---|
| Steering | housing "Steering axis" on the lower plate ↔ fork's lower 6003 connector |
| Wheel | axle axis on an arm ↔ axle axis on its wheel half |
| Drive shaft | drive shaft axis on the fork ↔ shaft connector on the pinion |
| Motor pulley | motor axis on the top plate ↔ motor axis on the motor pulley |
| Servo pulley | servo spline on the bracket ↔ horn on the servo pulley |

FeatureScript can't name mate connectors: they show as "Mate connector of
&lt;part&gt;". Each heat-set insert and screw pair shares one connector at the
insert's mouth; through-bolts get one at each end (bolt and nut).

## Bill of materials (one module)

Bought parts:

| Qty | Part | Notes | ≈ US$ |
|---|---|---|--:|
| 5 | 608-2RS bearing (8×22×7) | 2 axle, 1 fork top, 1 top plate (drive shaft), 1 bearing cap (the servo pulley's top) | 0.70 |
| 2 | 6003-2RS bearing (17×35×10) | steering: lower (locating) and upper (floating) | 2.40 |
| 1 | REV HD Hex motor + UltraPlanetary kit (REV-41-1600), built with only its 5:1 cartridge | 6 × M3 on a 32 mm circle; output disc 22 mm, 6 mm proud, with a 5 mm hex socket. The kit also has 3:1 and 4:1 cartridges (spares), a 75 mm hex shaft (cut the stub below from it) and a motor cable and sensor cable | 50 |
| 1 | MG995 servo with its round disc horn and centre screw | | 4.50 |
| 1 | AS5600 board, the 3.3 V variant (see WIRING.md), + 4 × 2 mm diametric magnet (`magnetDia`, `magnetThick`) | magnet is printed into the servo pulley; it must be diametrically magnetized (most loose disc magnets are axial and won't work; AS5600 boards usually come with a suitable one) | 2.50 |
| 1 | 5 mm aluminium hex shaft, about 106 mm | from the pinion toe to the top of the drive pulley's clamp: `#swervo_hexShaftLength`. The motor kit's 75 mm shaft is too short: a REV 5 × 135 mm hex shaft (REV-41-1349, 4-pack), cut down | 4.40 |
| 1 | 5 mm hex stub, about 24 mm | motor pulley into the gearbox output's socket: `#swervo_motorStubLength`. Cut from the motor kit's 75 mm shaft | 0 |
| 2 | GT2 closed belt, 6 mm wide, 160 mm (80T) | one steering (36T:36T; the bracket's slots take 158–164 mm), one drive (28T:28T; the motor's slots take about 158.4–161.6 mm) | 2.60 |
| 19 | M3 heat-set inserts, M3 × 5.7 mm, 4.6 mm across (4.2 mm hole, from the hole coupon; 7 mm deep where blind) | 4 fork arms, 4 posts, 2 bracket back wall, 2 bracket shelves (bearing cap), 2 drive pulley clamps, 4 frame dovetails, 1 flush in the −Y axle cap (axle bolt; a short one with "Axle cap with a short insert" ticked) | 0.80 |
| 1 | M3 × 50 (`#swervo_axleBolt`), threadlocker, snug only (fingertip force on the short arm of the key) | head flush in a pocket in the +Y axle cap, right through the axle into the heat-set insert in the −Y axle cap: clamps both 608 inner rings and pulls the two halves together | 0.05 |
| 4 | M3 × 8 (`#swervo_armScrew`) | fork arms to fork top (heads sunk into the plate) | · |
| 4 | M3 × ~16 | top plate to posts | · |
| 4 | M3 × ~12 and nylocks | servo tabs down through the bracket's mount, nuts underneath (length: the tab plus the 4 mm mount plus about 5 mm) | · |
| 2 | M3 | servo bracket to top plate, through the slots | · |
| 6 | M3 × 6 (`#swervo_motorScrew`) | top plate (3 mm web) into the gearbox | · |
| 2 | M3 × ~10 (`#swervo_pulleyClampScrew`) | drive pulley clamps (about 3.4 mm into the insert) | · |
| 4 | the small self-tapping screws that come with the servo | servo pulley into the round horn; their heads are sunk into the pulley so they reach through it (set their length, thread and head size in the housing feature) | 0 |
| 2 | M3 × 20 countersunk (`#swervo_capScrew`) | down through the AS5600 clamp plate and the bearing cap into the bracket's shelves | · |
| 4 | M3 × 10 (threadlocker) | baskets into the inserts in the module's dovetails (one per tail: basket wall 3 mm, then about 6 into the insert) | · |
| | **Approximate total** | the M3 screws and nylocks marked · come to about $1.50 together (from kits); about 300 g of PETG (about $12/kg) and 20 g of TPU (about $22/kg) add about $4 | **≈ $75** |

Prices are US$ per part, from real orders in 2025–26 and bought in the usual packs (608s in
100s, 6003s in 10s, belts in 10s, inserts in 200s, servos and AS5600s in 4s, M3 screws in kits;
the magnet comes with the AS5600). The motor kit and the hex shaft are REV's prices in late
2026 (Amazon is sometimes cheaper for the shaft). The REV motor
kit is about two thirds of a module; everything else comes to about $25. The kit's own 75 mm shaft
would do for both the main shaft and the stub only if together they came to about 75 mm
(main shaft about 50 mm, now 106); that would save the $4.40.

Printed parts (PETG unless noted):

| Part | Print notes |
|---|---|
| Fork top (with the 36T module pulley) | upright, as it sits on the robot. Pause at `#swervo_pauseForkTop6003`, check the 6003 sits flat on the raised ring just below the printed tube's top, and resume: the pulley's hub prints 0.3 mm over the bearing's inner ring. Block supports under the hub (the slicer can't see the bearing). The pulley's slopes and the axle seats' teardrop tops are at 30° (`OVERHANG`). Supports under the fork's top plate, between the arms, are fine (PLA interface) |
| 2 × fork arm | on the inner face, bearing seat opening upward (no supports) |
| Wheel half −Y (with the 24T bevel gear and the dog tabs) | on its side, axle vertical, gear teeth up |
| Wheel half +Y | on its side, axle vertical |
| Axle cap −Y | flange down. Melt the insert in from the flange side, flush (with the short-insert option, until it bottoms on the shoulder, which prints as a small bridge) |
| Axle cap +Y | flange down (the head's pocket opens on the bed, and its floor bridges over it). Both caps: 100% infill |
| 2 × tread | with "TPU treads" ticked: TPU, printed onto the wheel with a multi-material printer. Unticked: part of the wheel half, lugs and all; the lug grooves print as vertical slots |
| Bevel pinion + spacer + 608 sleeve (one part) | pinion toe down on the bed (use a brim): the teeth widen upward and the lip under the 608 is chamfered, so no supports |
| Lower plate (with posts) | |
| Top plate | upside down, so the gearbox pocket and 6003 seat open upward and the frame pillars and dovetails stand straight up (no supports: the dovetails' sloped tops print as 45° overhangs; their insert holes print sideways) |
| Servo bracket | on its back wall: the guide keys print as fins standing up from the bed |
| Servo bearing cap | on its back (the face against the bracket's wall): the 608's seat is a teardrop pointing up, the board's pins stand sideways |
| AS5600 clamp plate | flat, countersinks up |
| Servo pulley (36T GT2) | top face up, with a brim (or glue stick): it stands on a ring, and pressing the magnet in can knock it off the plate; pause at `#swervo_pauseServoPulleyMagnet` and press the magnet in (a light press: it holds while the nozzle passes over it). The top of the teeth slopes out at 30° instead of a flat flange, so it needs no supports. The magnet sits in the tip of an 8 mm boss on top, which turns in the bearing cap's 608 (so the belt can't tilt the pulley) and reaches up to just under the AS5600's chip |
| Drive pulley on the hex (28T) | upside down, clamp hub on the bed and sleeve up: the cone under its flange and the sloped top flange both print without supports |
| Drive pulley on the motor (28T) | flat flange down, clamp hub up; the top flange slopes at 30° |

## Assembly

1. **Heat-set inserts** first: fork arm tongues, post tops, servo bracket
   (back wall top and the two shelves for the bearing cap), both drive pulley clamps.
2. **Fork top 608**: press it into the fork top's plate from below. (The lower
   6003 is already on the fork top, printed in.)
3. **Pinion**: push the pinion part's sleeve up into the fork-top 608.
4. **Wheel halves into their arms**: put each half's journal through its arm's
   lip hole from the inside and press a 608 into the arm from the outside over
   the journal.
5. **−Y arm**: slide it and its half in along the axle from the −Y side, the
   arm's tongue running in its slot under the plate, until the tongue meets the
   end of the slot. The bevel gear meshes with the pinion as it comes in. Two
   M3s from the top of the plate.
6. **+Y arm**: the same from the +Y side; turn the wheel so the dog tabs line up
   with the notches as the halves meet. Then the axle bolt (threadlocker on its
   end): push each axle cap's barrel into its 608's bore from outside, so its
   flange sits on the inner ring, then the bolt into the +Y cap (its head
   sits flush with the cap's face), right through the
   axle and into the −Y cap's insert. Snug it gently: the threadlocker holds
   it, and the cap is plastic. The journals stop 0.3 mm short of the caps' barrels, so the
   caps' flanges clamp both inner rings against the journals' collars and the
   bolt pulls the halves together. Each bearing's
   lip stops the pair moving towards the other side (including the bevel
   gear's push).
7. **Lower plate**: lower it over the fork's pulley onto the lower 6003, so the
   bearing's outer ring presses up into the plate's seat. The lip's hole clears
   the pulley and bears on the outer ring.
8. **Belt**: loop it over the module pulley.
9. **Motor**: put the gearbox up into the top plate's pocket (6 × M3 from
   the top, finger tight: the pocket and holes are slots so the motor can
   slide to tension the drive belt).
10. **Top plate bearings**: press the upper 6003 into the boss from below
    and the drive shaft's 608 into the top.
11. **Servo**: fit the round horn and its centre screw, then the servo pulley
    over the horn (the kit's 4 self-tappers, down the sunk holes). Bolt the
    servo into the bracket by its tabs (4 × M3 down through tab and mount,
    nylocks underneath). Press a 608 up into the bearing cap from below and
    lower the cap over the pulley, its boss sliding up into the 608, until the
    cap sits on the bracket's two shelves. Lay the AS5600 chip-down on the
    cap's four pins (its wires lead out sideways under the plate), the clamp
    plate on its back, and drive the two countersunk M3s (`#swervo_capScrew`)
    down through plate, cap and shelves into the inserts. Hang the bracket
    under the top plate with 2 × M3 through the slots, finger tight.
12. **Top plate**: lower it onto the posts with the tube going into the upper
    6003 and the belt onto the servo pulley; 4 × M3 into the posts.
13. **Drive shaft**: loop the drive belt over both drive pulleys, then set
    them down together: the shaft pulley's sleeve into the top plate's 608
    (its ring on the inner ring), the motor pulley on the gearbox output
    with the hex stub down through it into the output's socket. Slide the
    hex shaft down through the shaft pulley and the tube into the pinion,
    flush with the top of the clamp, and tighten both clamps.
14. **Belt tension**: slide the servo bracket outward until the steering belt
    is snug and tighten its two screws; slide the motor outward until the
    drive belt is snug and tighten its six.
15. Run the steering calibration in the robot code (the AS5600 zero is
    whatever angle the magnet landed at).

## Outstanding issues

- **Not printed yet**: the feature regenerates in Onshape, but nothing has
  been printed or fitted.
- **Motor wires**: the HD Hex's power and encoder plugs point straight out of
  the end of its encoder cap, which hangs 13 mm off the floor. A replacement
  cap or a cap-over-the-cap that guides both cables back up the motor (and
  reuses REV's mounting screws) still needs designing; the feature only
  keeps `capAllowance` (3 mm) of room under REV's cap, 10 mm off the floor.
- **Fit test**: print the test coupons (above) before a full module. The
  6003 dropping over the fork's tube and the bevel backlash still only get
  checked on the first module.
- **Gear teeth behind the heel**: the −Y half's bevel teeth carry straight
  back to the wheel side (so nothing overhangs). The pinion's tips stand
  about 1.8 mm proud of the gear's heel plane, right where those extended
  teeth start. It looks fine, but run an interference check between the
  pinion and the −Y half (or turn them by hand). If they touch, chamfer the
  extended teeth's tips back at 30°.
- **Thin pinion tips**: with the default 0.25 profile shift the pinion's tips
  are about 0.5 mm wide at the heel. If they print badly, try 0.2 (below that
  the teeth get undercut).
- **Pinion overhang**: the pinion sits about 17 mm below the nearest bearing.
  Fine with an aluminium shaft (about 0.05 mm deflection at stall), but it is
  the softest point of the drive.
- **Tread gap**: 9.2 mm, set by the thin part of the pinion spacer (two 0.4 mm
  nozzle lines outside the hex corner reliefs). Without the reliefs it could
  drop to about 8.4 mm.
- **Thin walls round the hex**: with the corner reliefs, the pinion's toe has
  about 0.6 mm of plastic between a relief and the tooth roots (the feature's
  limit), and the 608 sleeve about 0.65 mm. A bigger relief or more clearance
  trips the toe check.
- **6003 retention**: the lower 6003's inner ring is captured on the fork,
  but its outer ring is held in the lower plate only by the press fit when
  the robot is lifted (its weight pushes the plate's lip down onto the ring);
  the upper one floats in a press fit. Watch for them walking out.
- **Lower plate lip**: its hole is 28 mm across so the plate can go on over
  the module pulley (26 mm across its flanges). The 6003's outer ring face
  starts about 29.4 mm across, so the lip covers the whole ring face and
  overhangs the seal by about 0.7 mm. Seals are normally recessed, but check
  the lip doesn't rub yours.
- **Steering ratio**: 1:1 (36T servo pulley, 160 mm belt). The bracket and
  posts leave room for a servo pulley up to 38T (`maxServoPulleyTeeth`), so a
  future 37T:37T on a 164 mm belt (the servo at 45 mm) fits the same bracket.
  `servoPulleyTeeth` in `HOUSING_FIXED` sets the pulley. Any other ratio must
  be 1:N with N whole (so one AS5600 reading gives one wheel angle: REQUIREMENTS.md D4).
- **Drive shaft axial hold**: the hex shaft hangs from the drive pulley's
  clamp, and the pulley rests on the top plate's 608 inner ring; nothing
  holds it down from above. The bevel's push on the pinion goes into the
  fork-top 608 through the pinion spacer, not into the shaft, so this should
  be fine; if the shaft walks up, a printed cap over the clamp would stop it.
- **Drive belt**: a 6 mm GT2 on 28T pulleys carries about 60 N at the motor's
  stall. That's within the belt, but a slack belt can skip; keep it snug.
  With the motor's 0.8 mm slide each way the belt has little range, so if the
  printed pulleys come out a bit big or small, change `motorSlide`. If the
  output's hex socket turns out not to hold the stub well, a 36T motor pulley
  could bolt to the output's tapped holes instead (no stub to cut), but only
  with a longer belt (36T:24T on a 164 mm belt). The steering belt would then
  change to the same new length, to keep one belt for both (B4 in
  REQUIREMENTS.md), so the servo's distance and the module's outline would
  need checking too. On paper 37T:37T steering on 164 mm puts the servo at
  45 mm (today 44.5), and 36T:24T drive takes the overall ratio from about
  10.5:1 to about 7:1. To test some day.
- **Several AS5600s**: the AS5600's I2C address is fixed (0x36), so four
  modules can't share one I2C bus. Use the analog output into the hub's
  analog ports, or an I2C multiplexer.
- **Not modelled**: wiring routes, the AS5600 board itself, belt and screw
  bodies, and any lightening of the fork and plates.
