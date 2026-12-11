# Swervo interface board

A small board on the e-deck, behind the rear basket's inner wall. It takes the robot's five patch
cables (one from each module, one from the face) and breaks them out. It can be built two ways:

- **Hub mode:** the REV Control Hub (encoders, AS5600s) and the REV Servo Hub (all servos) plug
  into it with short cables. This is how the robot is wired in [WIRING.md](WIRING.md).
- **Teensy mode:** a Teensy 3.2 sits in a socket on the board and reads the same sensors. A
  PCA9685 servo board and four motor drivers take the place of the hubs. This is a cheaper, open
  option, for when hubs aren't to hand or for teaching with.

The modules and the face don't know which mode the board is in: their cables and pinouts are the
same either way.

It's a two-layer board, 100 × 70 mm, with M3 holes 3.5 mm in from each corner. It stands on 6 mm
M3 spacers on the deck, screwed into heat-set inserts (the deck has them). The layout is meant
for KiCad, which is free and opens EAGLE files; the whole design is the tables below. Build a
first one on proto board with RJ45 breakout modules if you like, since the pinouts don't change.

## Edges

| Edge | Faces | Connectors |
|---|---|---|
| Front (toward the robot's middle) | where the patch cables come in | J1–J4 (modules FL, FR, BL, BR), J5 (face): RJ45, through-hole, latch up |
| Back (toward the wall) | over the wall to the Control Hub | E1–E4 (encoders), A1–A2 (AS5600s, two to a port): JST-PH 4, through-hole, vertical |
| Left (toward the Servo Hub) | the Servo Hub's six channels | S1–S6: 3-pin 0.1" servo headers |
| Right | the modules' servo power | P1–P4: two pads each for a Powerpole pigtail (or a 5.08 mm 2-way screw terminal) |
| Middle | Teensy mode only | U1 Teensy 3.2 socket (2 × 14, 0.1"), I2C header to the PCA9685, motor-driver header, 5 V buck module, 6 V servo-power input |

## The patch cables (T568B, straight through)

Modules, J1–J4 (as wired at the module's keystone; see WIRING.md):

| RJ45 pin | Wire | Signal |
|---|---|---|
| 1 | white-orange | encoder 3.3 V |
| 2 | orange | encoder GND |
| 3 | white-green | encoder A |
| 6 | green | encoder B |
| 5 | white-blue | AS5600 OUT |
| 4 | blue | AS5600 GND |
| 7 | white-brown | AS5600 3.3 V |
| 8 | brown | servo PWM |

Face, J5:

| RJ45 pin | Wire | Signal |
|---|---|---|
| 1 | white-orange | left eye 6 V |
| 2 | orange | left eye GND |
| 3 | white-green | right eye 6 V |
| 6 | green | right eye GND |
| 5 | white-blue | eyebrows 6 V |
| 4 | blue | eyebrows GND |
| 7 | white-brown | eye PWM (both eyes) |
| 8 | brown | eyebrow PWM |

## Nets

For module *n* (1–4: FL, FR, BL, BR), with *k* = *n* − 1 as the Control Hub's port and the Servo Hub's channel:

| Net | Joins | Notes |
|---|---|---|
| `ENC_3V3_n` | Jn.1, En 3.3 V pin, JP*n*E (to `+3V3_T`) | from the hub's encoder port k in hub mode; from the Teensy (jumper closed) in Teensy mode |
| `ENC_A_n` | Jn.3, En A pin, U1 pin (Teensy map) | |
| `ENC_B_n` | Jn.6, En B pin, U1 pin | |
| `AS_3V3_A1`, `AS_3V3_A2` | A1 3.3 V pin, J1.7, J2.7, JP1A (to `+3V3_T`); A2 3.3 V pin, J3.7, J4.7, JP2A | the analog port's own 3.3 V, shared by the two AS5600s plugged into that port (allowed, R613 B); never joined to an encoder's |
| `AS_OUT_n` | Jn.5, the signal pin for channel *k* on A1 (FL, FR: channels 0, 1) or A2 (BL, BR: 2, 3), U1 analog pin | |
| `GND` | Jn.2, Jn.4, En GND, An GND, U1 GND | logic ground: a pour |
| `SRV_PWM_n` | Jn.8, Sn signal pin | |
| `SRV_6V_n` | Sn 6 V pin, Pn +, JP*n*V (to `VSERVO`) | from Servo Hub channel k in hub mode; from the servo supply in Teensy mode |
| `SGND` | every Sn GND pin, every Pn −, J5.2, J5.6, J5.4, `VSERVO` return, JPG (to `GND`) | servo ground: its own pour, joined to `GND` only through JPG |

The face, on Servo Hub channels 4 and 5:

| Net | Joins |
|---|---|
| `SRV_6V_5` | S5 6 V pin, J5.1, J5.3, JP5V | both eyes' power, from one channel |
| `SRV_PWM_5` | S5 signal pin, J5.7 | both eyes' PWM |
| `SRV_6V_6` | S6 6 V pin, J5.5, JP6V | eyebrows' power |
| `SRV_PWM_6` | S6 signal pin, J5.8 | eyebrows' PWM |

### Solder jumpers (open for hub mode, closed for Teensy mode)

| Jumper | Joins | Why |
|---|---|---|
| JP1E–JP4E | `ENC_3V3_n` to `+3V3_T` | the Teensy powers the encoders |
| JP1A–JP2A | `AS_3V3_A1`, `AS_3V3_A2` to `+3V3_T` | the Teensy powers the AS5600s |
| JP1V–JP6V | `SRV_6V_n` to `VSERVO` | the servo supply powers all six channels |
| JPG | `SGND` to `GND` | the servo signals need a common ground with the Teensy |

In hub mode the hubs supply each port's own 3.3 V and each channel's own 6 V, and nothing on the
board joins them. The hubs' grounds already meet at the battery, so JPG stays open.

## Hub-side connectors

- **E1–E4 → Control Hub encoder ports 0–3:** JST-PH 4. REV's pin order is Ch B, Ch A, 3.3 V,
  GND. Wire them so a straight JST-PH cable lands them that way.
- **A1–A2 → Control Hub analog ports 0–1 and 2–3:** the Control Hub has only two analog ports, two
  channels each. REV's pin order is GND, 3.3 V, the odd channel, the even channel. A1 carries FL on
  channel 0 and FR on channel 1; A2 carries BL on 2 and BR on 3.
- **S1–S6 → Servo Hub channels 0–5:** 3-pin servo headers (GND, 6 V, signal), with servo-to-servo
  cables. Channels 0–3 are the steering servos, 4 the eyes and 5 the eyebrows.
- **P1–P4 → each module's servo pair:** 6 V and GND, about 2.5 A at a stall. Use traces 2 mm wide
  or more (1 oz copper) for `SRV_6V_n` and `SGND` between Sn and Pn.

## Teensy mode

Fit U1 (Teensy 3.2, in a socket) and close the jumpers. The Teensy is 3.3 V, matching the sensors,
and its ADC reads the AS5600s' 0–3.3 V directly. Its pins are 5 V tolerant.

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

- **Servos:** a PCA9685 16-channel board on the I2C header. Its channels 0–5 plug into S1–S6 with
  servo cables, exactly where the Servo Hub's would. Don't power the servos through the PCA9685.
  Instead, feed a 6 V supply (a UBEC, 10 A or more for four MG995s) into the board's `VSERVO`
  terminal, and close JP1V–JP6V and JPG.
- **Motors:** four PWM-and-direction drivers rated for the HD Hex's stall (about 8.5 A), with
  3.3 V logic inputs. Something like a Cytron MD13S; check its logic level before buying. A 2 × 5
  header carries PWM and DIR for each, plus GND. The motor pairs from the modules go to the
  drivers instead of the Control Hub, and the drivers take battery power from B2's spare legs.
- **5 V:** a small buck module (battery in, 5 V out, 1 A) on footprint pads, fed from a 2-way
  terminal off B2.
- **Code:** the Teensy Encoder library (every pin on a 3.2 can interrupt), `analogRead` for the
  AS5600s, the Adafruit PWM Servo Driver library for the PCA9685, and `analogWrite` with
  `analogWriteFrequency` for the motors. Talk to a Pi (vision) over USB serial.

## Parts

| Ref | Part | Mode |
|---|---|---|
| J1–J5 | RJ45 jack, through-hole, unshielded, latch up | both |
| E1–E4, A1–A2 | JST-PH 4-pin vertical header (B4B-PH-K-S) | hub |
| S1–S6 | 1 × 3 0.1" header | both |
| P1–P4 | pads for Powerpole pigtails (20 AWG), or 5.08 mm 2-way terminals | both |
| U1 | Teensy 3.2 on 2 × 14 0.1" sockets | Teensy |
| – | 2 × 5 0.1" header (motor drivers), 1 × 4 0.1" header (I2C), 2-way 5.08 terminals (battery in, `VSERVO` in) | Teensy |
| – | 5 V buck module, PCA9685 board, 6 V UBEC, four motor drivers | Teensy |
| JP… | solder jumpers (two pads each) | Teensy (closed) |

## Layout notes

- **Pours:** a `GND` pour on the bottom layer under the signal side. `SGND` is its own copper,
  joined to `GND` only at JPG.
- **Separation:** keep `SRV_6V_n` and `SGND` (the current-carrying traces) away from the encoder
  and AS5600 traces where you can. They only run from the S headers to the P pads and J5.
- **Placement:** RJ45s at the front edge with their openings flush with it, the JST-PH headers
  along the back edge (cables go straight over the wall), and the S headers along the left edge
  next to the Servo Hub.
- **Labels:** silkscreen every connector with its module (FL, FR, BL, BR, FACE) and each jumper's
  mode.
- **Fabrication:** a two-layer board this size is a few dollars for five from the usual fabs.
