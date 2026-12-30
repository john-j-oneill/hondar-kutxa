# ring-drive-axis-sensor

Number marks: M measured (measured.md), S sourced, C computed, A assumed. Sizes in mm. Strengths (A): PETG 50 MPa along the layers, 30 across; 5 hex yield 205; M3 preload 500 N; friction 0.3.

## How it works

An upright HD Hex (one 4:1 cartridge) turns a metal jackshaft by a 200 belt, and the jackshaft's gear turns a ring gear that spins about the steering axis around the pod's neck. The ring drives a pod pinion, a side shaft and a crown gear on the wheel. The neck rises through the ring into two 6003s in the fixed deck and carries the magnet, so the AS5600 reads the wheel's own angle on the axis. An MG995 turns a pulley clamped round the top of the neck by a 160 belt; the clamp slips in a snag.

## Drive and steering

| Stage | Ratio | Held by |
|---|---|---|
| Motor, 76:21 cartridge | 3.62 (S) | Motor plate, 2 x M3x8 in slots |
| Belt 200, 40T:40T | 1 | 5 hex stub in the motor socket; 30 N at stall |
| Jack 19T to ring 34T, m1.25 | 1.79 | Jackshaft in two 608s; gear and pulley set-screwed |
| Ring 23T to pod pinion 16T | 0.70 | Ring on one 6003, under a printed lip |
| Side shaft (metal, 27.5) | - | Two 608s in the fork deck; both pinions captive, no screws |
| Crown pinion 13T to crown 27T | 2.08 | Turns on a post of the right arm |
| Wheel axle (5 hex, 41) | - | Both wheel 608s set out past the wheel's faces; 3 to 3.6 deep in each arm |

Overall 9.4:1, 1.61 m/s at 80 % of free speed; reduction after the crossing 1.45 against 1.38 needed to hold a full push (C). Code adds 6.5 motor revs per pod rev (C).

Steering: MG995, horn (M: 20.7 dia, four screws on 14.5), 36T pulley, 160 belt, 30T clamp pulley. Ratio 1:1.2. Belt play is the only free play counted: the neck clamp and the glued magnet have none, the horn screws clamp.

## Main sizes (C)

Wheel 60 x 25, sweep r 32.5, axis 38 from both outer edges. Plan 99.9 x 99.9, height 145.4, floor gap 10.05 (wheel aside).

## The neck

Force at the floor that breaks it (loads.py). "1.3" divides by the asked stress factor.

| Way | Breaks at | With 1.3 |
|---|---|---|
| As reviewed: 16.9 solid, lever 86.6 | 274 | 210 |
| Ring bearing and deck lowered, lever 84.5 | 281 | 216 |
| M3 bolt up the middle, 500 N | 293 | 225 |
| **5 hex steel core (built), yield 205** | **336** | **259** |
| Same with yield 415 | 396 | 305 |
| Ring bearing's 45 degree seat (shoulder), with core | 388 | 298 |
| 20 bore bearings (6004, not allowed) | 514 | 395 |

**350 N with 1.3 is not reached.** It needs a 19.9 solid PETG neck at z 84.5. The 6003's 17 bore caps the neck, and the lever can't drop: the frame bearing sits on the ring's bearing, which sits on the pod pinion, which sits on the deck above a 60 wheel. Moving the upper bearing changes no neck moment. A flare can only sit below the bearings, where the neck is already the stronger part. At the lower bearing's middle instead of its face the figures are 317 and 244.

- The step under the ring bearing is now a blended foot (21) and a 45 degree seat: no sharp corner.
- The core (45 long, from the side shaft's offcut) is pressed in from below (bore 5.05) and rests in by friction. It yields in a 250 N hit while the PETG is at 34 MPa; the neck keeps a very small set.

## What holds the pod and the ring

- **Pod up:** neck shoulder, ring bearing's inner race, spacer, lower 6003, deck lip.
- **Pod down:** the clamp pulley sits on the upper inner race, and its pinch screw runs in a groove round the neck (1.1 deep). It holds even while the clamp slips.
- **Ring:** seat below its 6003, a printed 0.6 lip above. Pause the ring print at 16.0, drop the bearing in (0.2 clear over it), carry on. No support over it.

## Snag

The pinch screw sets the clamp to slip at 1.7 N m: above what the servo gives (1.41 at the axis), so it holds in use. In a snag, 8 N m included, the pulley turns on the neck and nothing downstream sees more than the slip torque: servo 1.42 N m, belt 178 N (it may skip first, which also gives), horn screws 49 N each. The magnet is in the neck, so the reading stays true and the loop just steers back. **Set it:** pull sideways on the tyre's front tip, 30 from the axis, with a luggage scale: it should slip at 5.8 kg. Cost: no extra part. Unknown: PETG creep and the friction figure (range about 1.2 to 2.2 N m). What the MG995's gears stand is not known.

## Axle and frame

| Case (C) | Result |
|---|---|
| 660 N up | axle 152 MPa |
| 1320 N up | **304 MPa**: under mid yield 310, over the low 205 (first yield 2.7 N m, full plastic 4.9, load 3.95): it can take a small set, not fold. 608s 0.7 kN (C0 1.37) |
| 250 N sideways | axle 99 MPa; arms break at 440 to 570 N; neck 6003s 1.4 and 1.1 kN (C0 3.25) |
| 250 N / 660 N at the frame | worst screw 431 / 452 N of 500 preload; flange columns up to 30 MPa |
| 2000 N at the corner | walls 11 MPa. Sensor movement not analysed |

The module drops into the frame from above: four flanges (top z 126) on a ledge (top z 118) at (68, 6), (94.5, 58.3), (5, 94.9), (49, 94.9), four M3x12 into ledge inserts in 7 deep holes, a 3 x 3 lug under each. The ledge is not designed.

## Wires, belts, holes

- **Wires** (drawn): motor power and encoder leave the motor's lower end, run at z 10 to 16 to a leg at x 96 to 100, y 43 to 45, with two pairs of clips, and climb to z 90. The servo lead comes up from the servo's end and back to the same leg. All three leave at x = 100. The sensor lead runs at z 136 over both belts to a clip post and leaves at x = 100. Nothing passes a turning part.
- **Belt slides:** motor on two screws in slots, centres 58.8 to 60.8 (nominal 60). Servo on two screws in ledge slots, 45.5 to 48 (nominal 47.0). build.py checks both ends, with the pod turned every 3 degrees at the motor's. Fit the drive belt at the short end and walk it over the pulley's cap.
- **Blind inserts** have 4.2 x 7.0 holes (M); build.py checks the plastic round them and 3 or more of screw in each.

## Printing (no support on any bearing seat)

| Part | Down | Supports |
|---|---|---|
| Pod fork | left side | Under a flat 8.5 wide, 1.1 deep on the neck, which no race touches (the rest of the neck is 30 degrees or steeper); under the left arm. Its sideways 608 seats get flat teardrop roofs |
| Deck | top face | Under ledges, ribs and columns |
| Ring | teeth | Under the big gear's floor, outside the teeth |
| Sensor bridge / wheel hub | top / left face | none / under the hub step |
| Sleeves, spacers, servo pulley, tyre | flat | none |
| Crown pinion, jack gear / pod pinion, jack and motor pulleys | teeth / cap | none |
| Neck clutch pulley | hub | none |

The flat is not in the solids; it takes 0.6 % off the neck for a sideways hit.

## Assembly (89 steps in design.json; paths checked)

1. Cut 5 shafts from three 75, solder, set 12 inserts, print the ring with its pause.
2. Fork: core up into the neck; 608 A from above, 608 B from the right; wheel up between the arms, axle, set screw; crown pinion, side shaft, pod pinion; ring and thin spacer down the neck.
3. Deck on the bench: 6003 below, spacer, 6003 above; jack 608s, gear, shaft, set screw. Deck down onto the neck.
4. Jack pulley; clamp pulley and screw; magnet; motor; servo; belts; tension; set the clutch (wheel turned to where the key reaches); sensor bridge; plugs.

## Print first

Files and steps: [cad/test-pieces](../../cad/test-pieces/README.md).

1. **Neck lever.** One print, printed like the fork (lying, same flat and support): the neck from the foot to its top (groove and clamp seat included) with core hole, and below the foot a 20 x 17 bar reaching 84.5 under the lower bearing seat, with a hook hole at its end. Put both real 6003s and the spacer on, and grip their outer races in a vise between wood. Push the core in. Pull the hole with the luggage scale, square to the neck and level with the bed face. **Pass:** holds 33 kg (325 N = 250 x 1.3) for 10 s with no crack or whitening and comes back within 2 mm. Then pull to break: 46 kg (455 N) would meet the 350 target; about 34 kg is expected.
2. **Clutch pulley** (the real part), clamped on print 1 before breaking it, lever in the vise. Turn it with the toothed arm, 100 mm from the axis. Tighten until it slips at 1.73 kg (1.7 N m). **Pass:** 20 slips stay within 1.43 to 2.01 kg, and after a week it still holds 1.43 kg. (Pulling both ends of a belt loop, as first written, puts no torque on the pulley.)
3. **Frame flange.** Flange 2 with its column, printed like the deck (top down), screwed to a ledge block with the insert. Hang weights from the column. **Pass:** no visible gap at 46 kg (452 N), no crack at 60 kg.

## Unproven, worst first

1. Neck (print 1). 2. Clutch hold over time (print 2). 3. Frame joint, 10 % under an assumed preload (print 3). 4. Ring tilting on one 6003 between two meshes. 5. Sensor centring within 0.25. 6. MG995 speed and slowest speed: 90 degrees in 0.31 s idle, 0.53 s against drive (C).

## Figures (check_design.py and build.py: 0 problems)

17 printed, 23 other parts, 32 fasteners (16 screws, 12 inserts, 2 nuts, 2 washers), 89 steps, about 193 g. Design play 1.5 deg, reading error 1.2, pointing error 2.85 (C from A inputs).
