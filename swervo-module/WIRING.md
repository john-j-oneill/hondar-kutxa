# Swervo outreach robot: wiring

How to wire the outreach robot: two Bioenno 6 Ah packs in the side baskets, the Control
Hub in the rear basket wearing the **hub hat** ([INTERFACE_BOARD.md](INTERFACE_BOARD.md)), which
takes its plugs all at once, and the rest on the **e-deck**, a shelf just outside the rear basket's
inner wall: the Servo Hub, the power switch and the charge port. The face is in
the front basket.
It is not FTC-legal (the batteries, the charge port and the fuses all break the rules); it is
meant for outreach.

- [`wiring/robot-wiring.svg`](wiring/robot-wiring.svg): top view, where every cable runs.
- [`wiring/power.svg`](wiring/power.svg): the power one-line (batteries, fuses, switch, hubs).
- [`wiring/cables.md`](wiring/cables.md): the cable schedule. It has an ID for every cable, its
  two ends, the wire, the connectors, an order length measured along its route, and the smallest
  bend allowed.

All three come out of [`wiring/make_wiring.py`](wiring/make_wiring.py). To move a cable, change
its route there and rerun it, so the drawing and the lengths stay in step. The cables aren't in
the CAD. The CAD has the parts they need: a connector block on every module, zip-tie slots in
every basket, the hub hat's carrier, the e-deck and its holes, and the face's keystone.

![Top view](wiring/robot-wiring.svg)

## What goes where

| Basket | Holds | Wiring there |
|---|---|---|
| Front | the face (eyes, eyebrows, webcam) | the face's servos are wired to a keystone jack in the inner wall (between rails 2 and 3); the face's patch cable plugs into it from the middle |
| Left, right | a Bioenno 6 Ah each, on the outer wall, on the 5 rails nearer the rear | each pack's fuse (F1, F2) sits in the free 2-rail end nearer the front |
| Rear | the Control Hub on the outer wall, its lid facing in, wearing the hub hat | every harness ends at the hat (patch cables into its jacks under the rim, motor and servo pairs onto its pigtails); the spare webcam lead coils here |
| E-deck (the robot's middle, on the rear basket's inner wall) | the Servo Hub, the power switch and the charge port | battery bus B1, fuses F3 and F4 and switched bus B2 hang under the shelf; the hat's four steering-servo cables come over the wall to the Servo Hub |

**One hub, not two.** The Control Hub alone has what the robot needs:
- 4 motor ports and 4 encoder ports for the drive motors.
- 4 analog inputs (2 ports, 2 channels each) for the four AS5600s, two to a port.
- USB for the webcam, and RS-485 for the Servo Hub.

The Servo Hub takes all the servos: the four steering servos, the two eyes (on one channel), and
the eyebrows.

Two hubs face to face in the rear basket would leave their lids 2.4 mm apart, with the plugs
pointing at each other: no room to plug in, let alone bend a cable. Leave the Expansion Hub out.
If it's ever needed, it wants a basket wall of its own with about 20 mm free in front of its lid
for plugs.

## Module connector blocks

Each module's electrics all end at one block, printed with its top plate in the L's cut-away inner
corner. It sticks out 20 mm into the robot's open middle, along the end of one basket's inner wall.
Swapping a module takes two pulls and four screws:
1. Pull the patch cable.
2. Pull the Powerpole block.
3. Undo the four frame screws and lift the module off its dovetails.

- **2 × 2 Powerpole block** (15 A contacts), standing 2 mm proud of the block's face, the housings
  bonded on their dovetails:
  - top row: motor + (red) and motor − (black), 16 AWG;
  - bottom row: servo 6 V (white) and servo GND (blue), 20 AWG.
  - The housings drop into a square pocket from the front, onto a ledge with a hole for their
    wires. A drop of CA in the pocket stops them pulling out with the harness.
- **RJ45 keystone jack** above it, clipped into the 2 mm face wall. The cut-out is the usual
  14.8 × 16.2 mm (`MODULE_PORT`): try one jack in a test print first. It carries 8 wires, wired
  T568B at the punch-down:

  | Pair | Wire | Signal |
  |---|---|---|
  | 1 (orange) | white-orange, orange | encoder 3.3 V, encoder GND |
  | 2 (green) | white-green, green | encoder A, encoder B |
  | 3 (blue) | white-blue, blue | AS5600 OUT, AS5600 GND |
  | 4 (brown) | white-brown, brown | AS5600 3.3 V, servo PWM |

- **Inside the module:** the module's own leads come up through the open bottom of the block,
  into the backs of the connectors.
  - The motor's JST-VH lead goes to the top two Powerpoles.
  - The MG995's lead is cut: its red and brown go to the bottom two Powerpoles, its orange (signal)
    to the keystone.
  - The encoder's JST-PH and the AS5600's header go to the keystone.
- **On the robot side**, each module's harness runs round the ring to the rear:
  - **M:** the motor pair, to the Control Hub (REV's Powerpole-to-JST-VH adapter at the hub end).
  - **N:** a whole stranded patch cable, booted RJ45s at both ends, from the block to its jack on
    the hub hat. Nothing is cut or crimped.
  - **V:** the servo pair, to its Powerpole pigtail on the hub hat.
  - **M:** plugs straight into the Powerpole end of the REV motor cable held in the hat's carrier.

  The hat does the splitting. It sends each encoder to its own encoder port, and each AS5600 to
  an analog port (two to a port), powered from that port. It also brings the Servo Hub channel's
  6 V, ground and PWM together for the module. See [INTERFACE_BOARD.md](INTERFACE_BOARD.md).

**Mixing and matching.** The servo's PWM on a 24–26 AWG patch-cable wire breaks FTC's wire-size
rule (R609: servo wires, PWM included, 22 AWG or thicker). The encoder and AS5600 wires are legal
(signal circuits, 28 AWG or thicker). Keeping each sensor on its own port's 3.3 V follows R613 B.
None of that matters on this robot, which breaks the battery rules anyway; it's for if these
modules ever go on a competition robot. Then the PWM moves to a fifth Powerpole, or a 22 AWG lead
beside the patch cable.

## The face's patch cable

The face gets a module-style plug too, so the whole front basket unplugs with one patch cable (and
the webcam's USB). One patch cable (F1) runs from the hub hat's J5 round the ring to a
keystone jack in the front basket's inner wall. The jack sits between rails 2 and 3, plugged from the
robot's middle, and the wall is thinned to 2 mm round it for its latch. Inside, short leads (F2)
go to the three SG90s.

| Pair | Wire | Signal |
|---|---|---|
| 1 (orange) | white-orange, orange | left eye 5 V, left eye GND |
| 2 (green) | white-green, green | right eye 5 V, right eye GND |
| 3 (blue) | white-blue, blue | eyebrows 5 V, eyebrows GND |
| 4 (brown) | white-brown, brown | eye PWM (both eyes), eyebrow PWM |

- **One PWM for both eyes:** no boss-eyed allowed. They follow one signal, split in a Y at the
  jack, and so port 1 only powers the right eye.
- **Power:** each servo gets its own twisted power and ground pair, from its own Control Hub servo
  port (0, 1, 2: 5 V, through the hat's carrier). The eyes both follow port 0's PWM. No power goes
  from one port to another. An SG90
  stalls at well under 1 A, and each has its own wire.
- Snap the jack in after the webcam is fitted: its body reaches into the webcam's way in.

## Power

![Power one-line](wiring/power.svg)

- **Connectors:** Anderson Powerpole for everything you make: battery, bus, motor extensions and
  the charge port. Use the standard orientation everywhere (looking at the contacts, red on the
  right, tongue on top), so any two ends mate.
  - Powerpole contacts by wire size:
    - 30 A contacts on the 14 AWG runs.
    - 15 A contacts on the 16 AWG motor extensions.
  - XT30 only where REV's parts have it: the switch and the Control Hub. The pigtails between
    XT30 and Powerpole are 14 AWG.
  - The Servo Hub takes its power from the Control Hub's second XT30 (P8, 16 AWG), a few
    centimetres away through the rear wall.
- **Batteries in parallel:** each Bioenno runs through its own fuse into bus B1. Each pack is
  good for 12 A continuous and 24 A for 2 seconds, so together they give 24 A continuous.
  - The fuse (15 A blade) protects that pack's 14 AWG lead and the other pack if one shorts.
  - The pack's own BMS protects the cells.
  - Before the two packs first meet on the bus, charge each one full on its own (through its DC
    jack, the port Bioenno meant for charging). They then start level, and nothing big flows
    between them when you connect them.
- **Switch:** the REV switch is the only thing between B1 and the robot. Its 20 A fuse (F4)
  protects the switch, whose current rating isn't published (a similar AndyMark switch is rated
  20 A).
  - Four drive motors stalled at once can pull more than that, and more than the packs' BMSs
    like.
  - So ramp the drive and cap its current in the code. That's normal practice on one hub anyway.
- **Charge / shore power port:** a Powerpole pair standing in a tower on the e-deck, beside the
  switch, mating face up. It is wired to the battery side of the switch (B1), through
  its own 15 A fuse (F3).
  - **Charging:** switch OFF. Plug in a 12 V LiFePO4 charger (14.6 V, 6 A or less, with a
    Powerpole lead). It charges both packs at once through F1–F3. Bioenno says either of the
    pack's connectors can be used for charging. Now and then, charge each pack on its own through
    its DC jack, so its BMS balances the cells.
  - **Shore power:** switch ON, with a bench supply set to 13.6 V (10 A or more, Powerpole lead)
    in the port. It runs the robot on a table at events and keeps the packs topped up.
  - **Never drive with the charger plugged in.** The hubs' absolute maximum is 15 V, and a
    charger at 14.6 V plus the motors braking can go over it. A 13.6 V supply is fine.
- **Servo Hub voltage:** REV recommends a 6–12 V supply for the Servo Hub. A charged LiFePO4 pack
  rests at about 13.4 V, about what a charged FTC NiMH pack gives, so the Servo Hub should be
  fine on it. Check REV's current spec before wiring it in.
  - Set its servo output to **6 V** in the REV Hardware Client. That suits the MG995s (4.8–7.2 V)
    and the SG90s (up to 6 V). The FTC SDK can't set it.

## Signals: port map

| Control Hub port | Goes to | Cables |
|---|---|---|
| Motor 0, 1, 2, 3 (the hat's carrier) | drive motors FL, FR, BL, BR | M1–M4 |
| Encoder 0, 1, 2, 3 (the hat's carrier) | the same motors' encoders | N1–N4 |
| Analog 0–1, 2–3 (channels 0, 1, 2, 3; the hat's two pigtails) | AS5600 FL, FR on port 0–1; BL, BR on port 2–3, each pair powered by its port | N1–N4 |
| Servo 0, 1, 2 (the hat's carrier) | left eye (and both eyes' PWM), right eye's power, eyebrows (5 V) | F1, F2 |
| USB | webcam | D2 |
| RS-485 | Servo Hub | D1 |

| Servo Hub channel | Goes to | Cables |
|---|---|---|
| 0, 1, 2, 3 | steering servos (MG995) FL, FR, BL, BR | K1–K4 to the hat's S1–S4, then V1–V4 (power) and N1–N4 (PWM) |
| 4, 5 | spare | |

**The e-deck** (Swervo e-deck feature) is a printed shelf on the middle side of the rear basket's
inner wall, 99 mm deep and 170 mm long, 52–58 mm up. It's bolted with three M3 × 16 through the
wall's upper row of holes, nylocks on the deck side.
- **Servo Hub:** at the deck's left end, its long side out from the wall, screwed into four
  heat-set inserts.
- **Free space:** at the right end (for Teensy mode's motor drivers, say).
- **Switch:** snaps into the shelf (thinned to 3 mm round it) in front of the board, its body
  hanging below.
- **Charge port:** a Powerpole pair stands in a tower beside the switch, mating face up.
- **Underneath:** the bus and fuses hang under the shelf.
- **Clearance:** everything stays under the cable ring.

Set each AS5600 board to 3.3 V (on most boards that's a jumper or which pin you power it from),
so its output stays within the hub's 0–3.3 V analog range.

## Routing

- **The ring:** every cable that goes from one basket to another runs round the robot's open middle.
  It lies against the middle-side faces of the baskets' inner walls, between 100 and 116 mm up.
  - Every basket's inner wall has a pair of **zip-tie slots** (3.5 × 1.8 mm, for ties up to 2.5 mm
    wide) midway between every two rails, at 8 and 24 mm below the rim.
  - Thread a small tie through a pair and round the bundle, every 25.6 mm or every other pair.
  - The tie heads end up inside the baskets, against the inner wall, above whatever stands there.
    Nothing sticks out of the frame.
  - The legend on the top view lists which cables share each side of the ring.
- **Into a basket:** a cable leaves the ring only to go over a basket's inner wall to its device:
  - the e-deck, which sits right under the ring's rear side;
  - the Control Hub and the webcam's spare loop in the rear basket, over its inner wall from the
    e-deck;
  - the battery fuses in the side baskets.

  Tie it at the rim so it doesn't rub there.
- **Modules:** each harness starts at its module's block, which sits right beside the ring, and
  joins the ring there. A module's own leads stay inside it, from the motor, the servo and the
  AS5600 to the back of the block. Nothing on a module turns with the wheel (only the fork turns,
  and the AS5600 reads a magnet through the air), so no cable needs slack for steering.
- **Front basket:** only the face's own leads (F2, from its keystone to the three SG90s) and the
  webcam's USB. Keep them off the eyebrow crank's sweep (above 92 mm, in the middle 40 mm). Fit the
  webcam before the keystone jack; the jack's body reaches into its way in.
- **E-deck:** the patch cables come down off the ring onto the deck's front edge, into the board's
  jacks. The servo pairs land on the board's right edge, and the Servo Hub's six short cables (K)
  on its left. Tie B1, B2 and the fuse holders to the deck's gussets, under the shelf.
- **Rear basket:** cables come over the inner wall from the e-deck and plug straight down into the
  hub, with about 38 mm of room between its lid and the wall. These are the eight JST-PH cables
  (H), the motor pairs (M), the hub's power (P9), the Servo Hub's power (P8) and the RS-485 (D1).
  Coil the spare USB lead there in loops 50 mm or more across, held with hook-and-loop.
- **Keep apart where you can:** motor power from the patch cables and the RS-485, by a bundle's
  width or more. Where they must share a tie, twist each motor pair (a turn every 50 mm or so).
- **Sleds still lift out:** every cable to something on a sled (the batteries, the hub) has its 50 mm of slack at the sled's end. A sled then comes up and
  out of its basket without unplugging anything else.

## Wire, bends and ties

| Wire | Where | Current | Smallest inside bend |
|---|---|---|---|
| 14 AWG silicone pair | battery leads, buses, Control Hub feed | up to 24 A on the bus | 10 mm |
| 16 AWG silicone pair | motor harnesses, Servo Hub feed | a motor stalls at about 8.5 A, briefly | 8 mm |
| 20 AWG silicone pair | steering servo power (6 V, GND) | stall about 2.5 A at 6 V | 5 mm |
| stranded patch cable (24–26 AWG) | encoders, AS5600s, servo PWM; the face's servos | the face: under 1 A a wire | 4 × its OD (about 25 mm) |
| 22 AWG servo extension | the hat to the Servo Hub (K1–K4) | stall about 2.5 A | 5 mm |
| 26 AWG / JST-PH | SG90 leads, the hat's plug leads and analog pigtails, RS-485 | small | 5 mm |
| webcam USB (jacketed, about 4 mm) | webcam to hub | – | 25 mm |

- Don't bend a cable within 10 mm of a crimp or a connector's back. Tie it to something just
  past that instead, so it doesn't pull on the connector.
- Small ties (2.5 mm wide), snug but not crushing; trim them flush. Use hook-and-loop where a
  bundle must open again (the USB coil, the battery straps).

## Shopping list (wiring only)

| Qty | Part |
|---|---|
| 1 | Powerpole crimper (for 15/30/45 A contacts) |
| 40 | Powerpole housings, red and black pairs, with 30 A contacts (14 AWG) |
| 20 | ... with 15 A contacts (the modules' 2 × 2 blocks, both sides: 16 per robot, plus spares) |
| 3 | inline blade fuse holders, Powerpole both ends, 14 AWG (F1, F2, F3), with 15 A blades |
| 1 | the same, with a 20 A blade (F4) |
| 1 | Powerpole splitter, 1 to 3 (B1: two batteries, charge port, out to the switch) |
| 1 | Powerpole splitter, 1 to 3 (B2: Control Hub, two spares; in Teensy mode the motor drivers) |
| 3 | XT30-to-Powerpole pigtails (switch in, switch out, Control Hub) |
| 1 | XT30 pigtail, 16 AWG, about 150 mm (Control Hub's second XT30 to the Servo Hub's power terminals) |
| 3 | M3 × 16 and nylocks (the e-deck through the rear wall) |
| 4 | M3 × 6 (Servo Hub into the deck's inserts) |
| 8 | M3 heat-set inserts (the deck) |
| 1 | hub hat ([INTERFACE_BOARD.md](INTERFACE_BOARD.md)): PCB, 5 RJ45 jacks, the printed carrier, its plugs (4 REV motor cables, 6 JST-PH 4, 3 servo plugs), a 7 mm M3 standoff |
| 4 | 20 AWG Powerpole pigtails, soldered to the board's P1–P4 |
| 6 | servo-to-servo cables, about 150 mm (Servo Hub to the board) |
| 6 | JST-PH 4 cables, about 250 mm (the board to the Control Hub; REV's encoder and analog cables) |
| 8 | JST-VH to Powerpole adapter cables (one at each motor, inside the module; one at each hub motor port) |
| 5 | RJ45 keystone jacks (Cat5e or Cat6, punch-down): one per module, one for the face |
| 5 | stranded patch cables, booted (lengths in cables.md) |
| 1 | servo Y lead (the eyes' PWM) |
| 4 m | 14 AWG silicone, red and black (or bonded pair) |
| 3 m | 16 AWG silicone, red and black (or bonded pair) |
| 3 m | 20 AWG silicone, white and blue (servo power) |
| 1 | REV RS-485 cable, about 250 mm |
| 1 pack | 2.5 mm zip ties, 100 mm long |
| 3 | 20 mm hook-and-loop straps (the two batteries, the USB coil) |
| 1 | 12 V LiFePO4 charger, 14.6 V, 6 A or less, Powerpole lead |
| 1 | bench supply set to 13.6 V, 10 A or more, Powerpole lead (shore power; optional) |

## Build order and checks

1. **Before any wiring:** the motor's back end. Its power and encoder plugs point straight down
   out of REV's encoder cap, 13 mm off the floor (see the README's outstanding issues), so they
   can't be plugged in as the module stands. That cable guide has to be designed first.
2. Charge each pack full on its own.
3. Make the power cables (P1–P9) and check each with a meter: polarity end to end, no short
   between red and black, each fuse in.
4. Bolt the e-deck to the rear wall, fit the switch, the charge port and the buses, then the
   batteries, with the switch off. Check B1 reads the pack voltage and B2 reads nothing; switch on
   and check B2.
5. Switch off, plug in the hubs. Check that the Control Hub and the Servo Hub light up.
6. Set the Servo Hub to 6 V (REV Hardware Client, Servo Hub alone on USB), screw it to the deck,
   then connect it to the Control Hub over RS-485. Build the hub hat on the hub (see
   INTERFACE_BOARD.md: plugs on, carrier over them, glue, PCB on), screw it down, plug in its two
   analog pigtails, and run its four servo cables to the Servo Hub (K1–K4).
7. Make each module's harness (M, V; N is a bought patch cable) and its inside leads; then, module by module, plug in,
   tie the harness into the ring, and check that module's motor, encoder, AS5600 and servo in the
   configuration before the next.
8. The face: fit the webcam (before the face's keystone jack),
   snap the jack in, wire the three SG90s to it (F2), and run the face's patch cable (F1) and the
   webcam's USB round the ring to the rear basket. Coil the spare USB lead.
