# Swervo hub hat (interface board)

A board that sits on the Control Hub and takes its plugs. The hub stands on its sled in the rear
basket, lid facing in, and the hat pushes onto it as one piece. It gathers the robot's five patch
cables (one from each module, one from the face) and turns them into the hub's motor, encoder,
analog and servo connections. It also takes the four steering servos' power and PWM over to the
Servo Hub, which is bolted flat to the robot's middle side of the rear basket's inner wall.

The hat has two parts:

- **Carrier:** a printed L, the "Swervo hub hat" feature. It holds ordinary crimped plugs exactly
  over the hub's ports:
  - motor 0–3 (JST-VH plugs, VHR-2N, on short 18 AWG leads to the PCB);
  - encoder 0–3 (JST-PH 4);
  - servo 0–2 (0.1" 3-pin).
- **PCB:** a plain rectangle, 96 × 85 mm, two layers, glued to the carrier's top, just over the
  hub's lid. Only the carrier is L-shaped, so the PCB qualifies for the usual cheap 2-layer deals.
  Its five RJ45 jacks are along its top edge, just under the basket's rim, so the patch cables drop
  straight in over the inner wall.

Positions come from REV's STEP model of the Control Hub (REV-31-1595) and REV's pinout. In the
hub's own coordinates:
- the motor and encoder ports run along the end at z ≈ 58–68 mm, 14 mm apart;
- the servo strip runs along the edge at x ≈ 43 mm;
- the ledge round the lid is 13.7 mm up, and the lid is 29.6 mm.

The carrier sits over the ledge beside the lid. A tab on it reaches the hub's corner bolt nearest
the motor ports: that bolt gets a 7 mm M3 standoff instead of its nylock, and an M3 × 16 through
the tab holds the hat down.

**Is it FTC-legal?** The hat only passes signals and power through; it regulates nothing. So it
isn't a custom circuit that breaks R607. To keep it that way, every sensor takes its power from
the port it's plugged into (R613 B): the AS5600s are powered from the analog ports (two to a
port), not from the encoder ports. What's still not legal on this robot:
- the Bioenno batteries;
- the servo wires in the patch cables. R609 wants servo wiring (PWM included) at 22 AWG or
  thicker, and patch cable is 24–26 AWG.

## Making it fit (the plugs are set on the hub)

The carrier's pockets are 0.6 mm bigger all round than the hub's headers. The plugs line
themselves up on the hub, not on the print:

1. Plug every plug onto the hub by itself: the four REV motor cables, the four encoder plugs and
   the three servo plugs, each on its short lead.
2. Lower the carrier over them, the leads coming up through the pockets, and screw its tab to the
   standoff.
3. Fill each pocket round its plug with hot glue or epoxy. Once it's set, the carrier and all its
   plugs come off and go on together.
4. Glue the PCB to the carrier and solder all the plugs' leads to their pads.

JST-VH plugs latch. Trim the latch tabs off the four in the carrier, so the hat pulls straight off;
the screw holds it on instead.

## The patch cables (T568B, straight through)

Modules, J1–J4 (as wired at each module's keystone; see WIRING.md):

| RJ45 pin | Wire | Signal |
|---|---|---|
| 1 | white-orange | encoder 3.3 V |
| 2 | orange | encoder GND |
| 3 | white-green | encoder A |
| 6 | green | encoder B |
| 5 | white-blue | AS5600 OUT |
| 4 | blue | AS5600 GND |
| 7 | white-brown | AS5600 3.3 V |
| 8 | brown | steering servo PWM |

Face, J5:

| RJ45 pin | Wire | Signal |
|---|---|---|
| 1 | white-orange | left eye 5 V |
| 2 | orange | left eye GND |
| 3 | white-green | right eye 5 V |
| 6 | green | right eye GND |
| 5 | white-blue | eyebrows 5 V |
| 4 | blue | eyebrows GND |
| 7 | white-brown | eye PWM (both eyes) |
| 8 | brown | eyebrow PWM |

## Nets

Module *n* (1–4: FL, FR, BL, BR); its Control Hub motor and encoder port and Servo Hub channel are
*n* − 1.

| Net | Joins | Notes |
|---|---|---|
| `ENC_3V3_n` | Jn.1, encoder plug *n* 3.3 V lead, JP*n*E (to `+3V3_T`) | the encoder port's own 3.3 V |
| `ENC_A_n`, `ENC_B_n` | Jn.3, Jn.6 → encoder plug *n* Ch A, Ch B | REV's order on the plug: Ch B, Ch A, 3.3 V, GND |
| `AS_3V3_01` | J1.7, J2.7, analog pigtail 0–1's 3.3 V, JP1A (to `+3V3_T`) | the analog port's own 3.3 V, for the two AS5600s on it |
| `AS_3V3_23` | J3.7, J4.7, analog pigtail 2–3's 3.3 V, JP2A | |
| `AS_OUT` | J1.5 → pigtail 0–1, channel 0; J2.5 → channel 1; J3.5 → pigtail 2–3, channel 2; J4.5 → channel 3 | REV's order on the plug: GND, 3.3 V, odd channel, even channel |
| `GND` | Jn.2, Jn.4, the encoder plugs' and pigtails' GND leads, servo plugs 0–2's GND leads, J5.2, J5.4, J5.6, U1 GND | logic ground (the hub's): a pour |
| `SRV_PWM_n` | Jn.8 → Sn signal pin | to Servo Hub channel *n* − 1 |
| `SRV_6V_n` | Sn 6 V pin ↔ Pn +, JP*n*V (to `VSERVO`) | from the Servo Hub, through the board, to module *n*'s servo pair |
| `SGND` | every Sn GND pin, every Pn −, `VSERVO` −, JPG (to `GND`) | servo ground: its own copper |
| `MOT_n+`, `MOT_n−` | Mn Powerpole pigtail (module *n*'s motor pair) ↔ motor plug *n*'s two leads ↔ driver pads Dn+, Dn− | motor current, up to about 8.5 A at a stall: on the hub, the Control Hub drives it through the carrier's plug; in Teensy mode, a motor driver's outputs on Dn (and leave motor plug *n* off the hub) |

The face, on the Control Hub's own servo ports 0–2 (5 V; each SG90 has its own port's power):

| Net | Joins |
|---|---|
| `FACE_5V_L` | servo plug 0's 5 V lead, J5.1, JP5L (to `VSERVO`) |
| `FACE_5V_R` | servo plug 1's 5 V lead, J5.3, JP5R |
| `FACE_5V_B` | servo plug 2's 5 V lead, J5.5, JP5B |
| `EYE_PWM` | servo plug 0's signal lead, J5.7, S5 signal pin |
| `BROW_PWM` | servo plug 2's signal lead, J5.8, S6 signal pin |

Servo plug 1's signal lead isn't connected: both eyes follow servo 0. Drive port 1 the same in
code anyway, or leave it unconfigured.

### Solder jumpers (open on the hub, closed in Teensy mode)

| Jumper | Joins | Why |
|---|---|---|
| JP1E–JP4E | `ENC_3V3_n` to `+3V3_T` | the Teensy powers the encoders |
| JP1A, JP2A | `AS_3V3_01`, `AS_3V3_23` to `+3V3_T` | ... and the AS5600s |
| JP1V–JP4V, JP5L, JP5R, JP5B | the servo supplies to `VSERVO` | one 6 V supply powers every servo |
| JPG | `SGND` to `GND` | the servo signals need a common ground with the Teensy |

## Connectors on the PCB

| Where | What |
|---|---|
| Top edge (under the rim, facing up) | J1–J4 (FL, FR, BL, BR), J5 (face): RJ45, through-hole, 16 mm apart |
| Over the carrier | pads for the four encoder plugs' leads (4 each) and servo plugs 0–2's leads (3 each) |
| Toward the hub's far end | pads for the two analog pigtails (4 leads each, about 60 mm, JST-PH 4 into analog ports 0–1 and 2–3) |
| Bottom edge (toward the inner wall) | S1–S4: 3-pin 0.1" headers, servo cables over the wall to Servo Hub channels 0–3; P1–P4: pads for the modules' servo-power Powerpole pigtails (20 AWG); M1–M4: pads for the modules' motor Powerpole pigtails (16 AWG) |
| Over the motor plugs' end | pads for motor plugs 0–3's leads (18 AWG), and D1–D4: 5.08 mm 2-way screw terminals for motor drivers (Teensy mode) |
| Middle (Teensy mode) | U1 Teensy 3.2 socket, S5–S6 (face PWM from the PCA9685), I2C header, motor-driver header, `VSERVO` and battery terminals, 5 V buck footprint |

Two kinds of net carry real current:
- `SRV_6V_n` and `SGND`: up to about 2.5 A per steering servo at a stall. Use traces 2 mm wide or
  more (1 oz) from Sn to Pn.
- `MOT_n±`: a drive motor stalls at about 8.5 A, for seconds at a time. Run each as a short, wide
  path from Mn to motor plug *n*'s pads: 4 mm or more on both layers with plenty of vias, or order
  2 oz copper.

Everything else is signal.

### Solder or screw terminals

Solder, mostly. Every wire that's part of the hat itself goes through plated holes and is soldered:
- the carrier plugs' leads;
- the analog pigtails;
- the Powerpole pigtails for the modules' motor and servo pairs (M1–M4, P1–P4).

The Powerpoles at their ends are already the place things come apart, and on a robot that's driven
into things, screw terminals work loose. Next to each group of soldered leads, put a pair of 3 mm
slots through the board. A zip tie through them holds the wires to the board, so a tug on a
harness pulls on the tie, not the solder joint.

Screw terminals (5.08 mm) are only where you'd swap things in the field, all of them Teensy mode:
- the motor drivers' outputs (D1–D4);
- `VSERVO` in;
- battery in.

Use ferrules on the wires there.

## Teensy mode

The same PCB without the hub: leave the carrier off, fit U1 (Teensy 3.2, socketed) and close the
jumpers. It's a cheap, open option for teaching, or for when hubs aren't to hand. The modules and
the face don't change.

| Teensy pin | Job |
|---|---|
| 0, 1 | encoder FL A, B |
| 2, 3 | encoder FR A, B |
| 4, 7 | encoder BL A, B |
| 8, 11 | encoder BR A, B |
| 5, 6, 9, 10 | motor PWM FL, FR, BL, BR (FlexTimer 0: all four at one frequency, e.g. 20 kHz) |
| 12, 14, 15, 16 | motor direction FL, FR, BL, BR |
| 20, 21, 22, 23 (A6–A9) | AS5600 FL, FR, BL, BR |
| 18, 19 | I2C SDA, SCL, to the PCA9685 (servos) |
| 13, 17 | spare (13 has the LED) |
| VIN | 5 V from the buck module (cut the Teensy's VIN–VUSB pads if it's also on USB to a Pi) |
| 3.3 V | `+3V3_T`: four encoders and four AS5600s, well inside what the Teensy's regulator gives |

- **Servos:** a PCA9685 board on the I2C header.
  - Its channels 0–3 plug into S1–S4 (steering), and 4 and 5 into S5 and S6 (eyes, eyebrows).
  - Feed a 6 V UBEC (10 A or more for four MG995s) into `VSERVO`, not through the PCA9685.
- **Motors:** four PWM-and-direction drivers rated for the HD Hex's stall (about 8.5 A), with
  3.3 V logic inputs, such as a Cytron MD13S (check its logic level). Their outputs go on D1–D4, so
  the modules' motor pairs reach them through the board just as they reach the hub. They take
  battery power from B2's spare legs, and fit in the rear basket's free end or anywhere in the
  open middle.
- **5 V:** a small buck module (battery in, 5 V out, 1 A) on footprint pads, fed from B2.
- **Code:**
  - the Teensy Encoder library (every pin on a 3.2 can interrupt);
  - `analogRead` for the AS5600s;
  - the Adafruit PWM Servo Driver library for the PCA9685;
  - `analogWrite` with `analogWriteFrequency` for the motors;
  - USB serial to a Pi for vision.

## Parts

| Ref | Part | Mode |
|---|---|---|
| J1–J5 | RJ45 jack, through-hole, unshielded | both |
| – | 4 × JST-VH 2-pin plugs (VHR-2N) with 18 AWG leads, latches trimmed | hub |
| M1–M4 | 16 AWG Powerpole pigtails (motor pairs) | both |
| – | 4 × JST-PH 4 plugs (PHR-4) and 2 more for the analog pigtails, with 26 AWG leads | hub |
| – | 3 × 0.1" 3-pin servo plugs, with 22 AWG leads | hub |
| – | M3 standoff, 7 mm, female-female; M3 × 16 | hub |
| S1–S6 | 1 × 3 0.1" headers (S5, S6 for Teensy mode) | both |
| P1–P4 | pads for 20 AWG Powerpole pigtails | both |
| U1 | Teensy 3.2 on 2 × 14 0.1" sockets | Teensy |
| – | 2 × 5 header (motor drivers), 1 × 4 header (I2C), 2-way 5.08 terminals (battery in, `VSERVO`), 5 V buck module, PCA9685 board, 6 V UBEC, four motor drivers | Teensy |
| JP… | solder jumpers (two pads each) | Teensy (closed) |

## Layout notes

- **Tools:** the KiCad 10 project is in [pcb/](pcb/) (`hubhat.kicad_pro`): the schematic has
  every net above, and the board has the outline, the connectors placed roughly where this page
  says, the zip-tie slots, the bottom `GND` pour and the current-carrying net classes. It isn't
  routed yet.
  - `pcb/make_kicad.py` generated it. Don't run it again once the project's been edited in KiCad:
    it overwrites the schematic and the board.
  - Refs this page doesn't name: E1–E4, K1–K4 and F1–F3 are the leads of encoder plugs 0–3, motor
    plugs 0–3 and servo plugs 0–2. A1 and A2 are the analog pigtails. H1 is the motor-driver
    header, H2 the I2C header, B1 `VSERVO` in, B2 battery in, U2 the buck module.
  - The carrier's hold-down bolt is 11 mm past the board's motor-end edge, so the PCB has no
    mounting hole; the bolt is marked on the board's User.Drawings layer.
- **Fabrication:** a two-layer rectangle this size is a few dollars for five from the usual fabs.
- **Pours:** a `GND` pour on the bottom layer. `SGND` is its own copper, joined to `GND` only at
  JPG.
- **Separation:** keep the motor and servo-power traces away from the encoder and AS5600 traces
  where you can.
- **Labels:** silkscreen each jack with its module (FL, FR, BL, BR, FACE), and each jumper with its
  mode.
- **First try:** a proto-board version, with RJ45 breakout modules wired to the carrier's leads,
  proves the carrier before you order boards.
