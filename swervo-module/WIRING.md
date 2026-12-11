# Swervo outreach robot: wiring

How to wire the outreach robot: two Bioenno 6 Ah packs in the side baskets, the Control
Hub in the rear basket, and the face, the Servo Hub and the power panel in the front basket.
It is not FTC-legal (the batteries, the charge port and the fuses all break the rules); it is
meant for outreach.

- [`wiring/robot-wiring.svg`](wiring/robot-wiring.svg): top view, where every cable runs.
- [`wiring/power.svg`](wiring/power.svg): the power one-line (batteries, fuses, switch, hubs).
- [`wiring/cables.md`](wiring/cables.md): the cable schedule. It has an ID for every cable, its
  two ends, the wire, the connectors, an order length measured along its route, and the smallest
  bend allowed.

All three come out of [`wiring/make_wiring.py`](wiring/make_wiring.py). To move a cable, change
its route there and rerun it, so the drawing and the lengths stay in step. The cables aren't in
the CAD. The CAD has the parts they need: zip-tie slots in every basket, the charge port in the
power panel, and the wire openings and corner passes that were already there.

![Top view](wiring/robot-wiring.svg)

## What goes where

| Basket | Holds | Wiring there |
|---|---|---|
| Front | the face (eyes, eyebrows, webcam); the Servo Hub on the inner wall, rails 1–3; the power panel (switch and charge port) on rails 5–7 | battery bus B1, main fuse F4 and switched bus B2 hang under the power panel; the eye servos and the four steering servos plug into the Servo Hub |
| Left, right | a Bioenno 6 Ah each, on the outer wall, on the 5 rails nearer the rear | each pack's fuse (F1, F2) sits in the free 2-rail end nearer the front; a **trunk** runs along the inner wall above the pack |
| Rear | the Control Hub on the outer wall, its lid facing in | everything that goes to the hub arrives here; the spare webcam lead coils here |

**One hub, not two.** The Control Hub alone has what the robot needs:
- 4 motor ports and 4 encoder ports for the drive motors.
- 8 analog inputs (4 ports, 2 each) for the four AS5600s.
- 6 servo ports, one of them used for the eyebrows.
- USB for the webcam, and RS-485 for the Servo Hub.

Two hubs face to face in the rear basket would leave their lids 2.4 mm apart, with the plugs
pointing at each other: no room to plug in, let alone bend a cable. Leave the Expansion Hub out.
If it's ever needed, it wants a basket wall of its own with about 20 mm free in front of its lid
for plugs.

## Power

![Power one-line](wiring/power.svg)

- **Connectors:** Anderson Powerpole for everything you make: battery, bus, motor extensions and
  the charge port. Use the standard orientation everywhere (looking at the contacts, red on the
  right, tongue on top), so any two ends mate.
  - Powerpole contacts by wire size:
    - 30 A contacts on the 14 AWG runs.
    - 15 A contacts on the 16 AWG motor extensions.
  - XT30 only where REV's parts have it: the switch, the Servo Hub and the Control Hub. The
    pigtails between XT30 and Powerpole are 14 AWG, or 16 AWG for the Servo Hub.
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
- **Charge / shore power port:** a Powerpole pair in the power panel, flush with the front
  basket's rim beside the switch. It is wired to the battery side of the switch (B1), through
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
| Motor 0, 1, 2, 3 | drive motors FL, FR, BL, BR | M1–M4 |
| Encoder 0, 1, 2, 3 | the same motors' encoders | E1–E4 |
| Analog 0, 1, 2, 3 | AS5600 FL, FR, BL, BR (3.3 V, GND, signal) | A1–A4 |
| Servo 0 | eyebrow SG90 (5 V from the hub) | S7 |
| USB | webcam | D2 |
| RS-485 | Servo Hub | D1 |

| Servo Hub channel | Goes to | Cables |
|---|---|---|
| 0, 1, 2, 3 | steering servos (MG995) FL, FR, BL, BR | S1–S4 |
| 4, 5 | left and right eye SG90 | S5, S6 |

Set each AS5600 board to 3.3 V (on most boards that's a jumper or which pin you power it from),
so its output stays within the hub's 0–3.3 V analog range.

## Routing

- **Trunks:** one along each side basket's inner wall, between 100 and 116 mm up, above the
  battery (whose top is at about 92 mm). Each basket's inner wall now has a pair of **zip-tie
  slots** (3.5 × 1.8 mm, for ties up to 2.5 mm wide) midway between every two rails, at 8 and
  24 mm below the rim.
  - Thread a small tie through a pair and around the bundle, every 25.6 mm, or every other pair.
  - The tie heads end up on the wall's back, facing the middle of the robot. Nothing sticks out
    of the frame.
  - Spread the load between the trunks:
    - **Left:** the left battery to the bus (P3); the FL motor, encoder and AS5600 (M1, E1, A1);
      the BL steering servo (S3); the RS-485 (D1); and the webcam USB (D2).
    - **Right:** the right battery to the bus (P4); the Control Hub's power (P9); the FR motor,
      encoder and AS5600 (M2, E2, A2); the BR steering servo (S4); and the eyebrow servo (S7).
- **Between baskets:** each module's inner corner is a 20 mm square, open from the top plate to
  the floor (the corner pass). A trunk leaves one basket through the wire opening in its end wall,
  turns 90° through the corner pass, and enters the next basket the same way.
  - The 20 mm square gives a bundle about a 15 mm bend radius. That's more than the 10 mm a
    14 AWG pair needs.
  - The webcam's USB lead needs 25 mm, so it takes the long way round the outside of the bundle.
- **From each module:** its motor power, encoder and AS5600 leave together through the nearer
  basket's wire opening, tied into one bundle. Its steering servo lead goes through the other
  opening.
  - Front modules: the servo goes straight into the front basket; the motor bundle goes down the
    side trunk to the rear.
  - Rear modules: the motor bundle goes straight into the rear basket; the servo goes up the
    trunk to the front.
  - Nothing on a module turns with the wheel (only the fork turns, and the AS5600 reads a magnet
    through the air), so no cable needs a service loop for steering.
- **Front basket:** cables run between the inner-wall sleds and the backs of the face's parts
  (about 10 mm of room, at the eyebrow servo's height and below). Keep them off the eyebrow
  crank's sweep (above 92 mm, in the middle 40 mm).
  - Fit the webcam before the inner-wall sleds; it goes in past them.
  - Tie B1, B2 and the fuse holders to the power panel's ribs.
- **Rear basket:** cables come in over the hub's lid and plug straight down into it, about 38 mm
  of room between the lid and the inner wall. Coil the spare USB lead in loops 50 mm or more
  across, held with hook-and-loop.
- **Keep apart where you can:** motor power from the encoder, AS5600 and RS-485 cables, by a
  bundle's width or more. Where they must share a tie, twist each motor pair (a turn every
  50 mm or so).
- **Sleds still lift out:** every cable to something on a sled (the batteries, the Servo Hub,
  the power panel, the hub) has its 50 mm of slack at the sled's end. A sled then comes up and
  out of its basket without unplugging anything else.

## Wire, bends and ties

| Wire | Where | Current | Smallest inside bend |
|---|---|---|---|
| 14 AWG silicone pair | battery leads, buses, Control Hub feed | up to 24 A on the bus | 10 mm |
| 16 AWG silicone pair | motor extensions, Servo Hub feed | a motor stalls at about 8.5 A, briefly | 8 mm |
| 22 AWG servo extension | MG995 steering servos | stall about 2.5 A at 6 V | 5 mm |
| 26 AWG servo / JST-PH | SG90s, encoders, AS5600s, RS-485 | small | 5 mm |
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
| 20 | ... with 15 A contacts (16 AWG motor extensions) |
| 3 | inline blade fuse holders, Powerpole both ends, 14 AWG (F1, F2, F3), with 15 A blades |
| 1 | the same, with a 20 A blade (F4) |
| 1 | Powerpole splitter, 1 to 3 (B1: two batteries, charge port, out to the switch) |
| 1 | Powerpole splitter, 1 to 3 (B2: Servo Hub, Control Hub, spare) |
| 4 | XT30-to-Powerpole pigtails (switch in, switch out, Servo Hub, Control Hub) |
| 8 | JST-VH to Powerpole adapter cables (one at each motor, one at each hub motor port) |
| 4 m | 14 AWG silicone, red and black (or bonded pair) |
| 3 m | 16 AWG silicone, red and black (or bonded pair) |
| 4 | 22 AWG servo extensions (see cables.md for lengths), plus 1 at 26 AWG for the eyebrows |
| 4 | JST-PH 4-pin encoder cables, and 4 JST-PH 4-pin cables for the AS5600s (or PH crimps and 26 AWG to make them) |
| 1 | REV RS-485 cable, about 650 mm |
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
4. Fit the power panel and buses, then the batteries, with the switch off. Check B1 reads the
   pack voltage and B2 reads nothing; switch on and check B2.
5. Switch off, plug in the hubs. Check that the Control Hub and the Servo Hub light up.
6. Set the Servo Hub to 6 V (REV Hardware Client, Servo Hub alone on USB), then connect it to the
   Control Hub over RS-485.
7. Run the signal cables module by module, tying as you go, and check each motor, encoder,
   AS5600 and servo in the configuration before the next.
8. Last, the webcam: fit it (before the front basket's inner sleds), run its USB down the left
   trunk and coil the spare.
