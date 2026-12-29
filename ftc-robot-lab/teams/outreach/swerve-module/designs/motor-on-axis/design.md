# motor-on-axis: one swerve module

Numbers are **S** sourced (repo files), **C** computed (gen/check scripts) or **A** assumed. mm and degrees.

## How it works

The drive motor hangs shaft down on the steering axis and turns a hex shaft through the pod's hollow neck; inside the pod a 24:24 spur pair and a 12:30 pinion and crown turn the wheel. A servo, also shaft down, turns a 24-tooth gear clamped to the top of the neck through a 32-tooth pinion. A second 24-tooth gear on the same neck gear carries the magnet under the AS5600.

## Drive path

| Part | Held by | Loads taken by |
|---|---|---|
| Motor, one 76:21 cartridge | Three M3 into its face (32 circle, S), top plate | Motor reaction: top plate, 3 standoffs, deck |
| 5 hex drive shaft, 53.5 long | Motor socket, locked by the cartridge's radial M3 set screw (S); 608 in the pod cap | Radial: motor bearing and 608 |
| Spur 24T on the shaft, m1, with sleeve in that 608 | Rests on the pod body floor | |
| Spur 24T on the side shaft, 24 off the axis | Side shaft: 608 above the spur (cap), 608 below it (body) | Spur and pinion forces: these two 608s |
| 12T pinion, m1.25, overhung 8 below the lower 608 | Sleeve up through the lower 608 | |
| 30T crown printed on the wheel face | Wheel on two 608s on a 5 hex dead axle, 45 long, pocketed in both legs | Ground load: two wheel 608s, axle, legs, pod body |

Overall 76/21 x 1 x 2.5 = **9.05:1**, after-crossing k = **2.5**, **1.67 m/s** on tiles (C). The axle carries no drive torque.

## Steering path

Servo (MG995, on its ears on the top plate) → spline → 32T m1.5 pinion (printed spline socket, M3 centre screw from below) → 24T neck gear (split clamp with M3 nylock, flat on the neck) → neck, one print with the pod cap → pod. Wheel turns **1.33** times per servo turn.

- The pod hangs in **two 6003** in the deck, 1.5 apart. Upward wheel load: cap boss, lower inner ring, deck lip. Pod weight: neck gear, upper inner ring, deck lip. An inner spacer sits between the rings.
- Sensor: a 24T gear on a printed 8 mm stub in its own 608 in the deck (washer and M3 from below), 6 x 2.5 magnet on top, board 1.5 above it in a pocket under the top plate. Turns once per wheel steering turn.
- Servo, sensor and motor centres are all set by one print, the top plate, located on the deck by three spigoted standoffs.

## Main sizes

| | |
|---|---|
| Plan | **100 x 100** (S4, C); axis **37.5** from both outer edges; wheel sweep 32.5, gap 5 |
| Height | **227** to the motor plug (C): motor face 112 + motor 100 (S) + plug 15 (A). S8 (about 150) is broken by 77 |
| Wheel | 60 x 25 |
| Floor clearance | 10.0 (crown rim) |
| Deck | 77.5 to 99; top plate 106 to 112 |
| Steering | 90 deg in 0.30 s idle, 0.40 s with drive opposing; design play 0.64 deg; reading 1.36 deg; pointing 2.67 deg (C, check figures) |
| Parts | 18 printed, 58 bought pieces in 15 lines (21 screws, 1 nylock and 20 inserts among them), about 275 g filament (A), 84 steps |

The height is set by stacking: wheel 60, gear floor 2.5, spur and 608s 14, two 6003 21.5, neck gear 6.5, then the motor. Trimming lips would save about 2 (A). A 50 wheel would save 10 but needs a new crown ratio, not checked.

## Assembly order

1. Set the 20 inserts. Cut one 135 hex shaft (S) into 53.5, 45 and 28. Solder the cut REV cable to the sensor.
2. Wheel: tread, two 608s. Axle into leg -y, bushing, wheel, bushing, leg +y.
3. Lower 608 into the body, pinion and collar through it, side shaft in. Body between the legs; two M3x8 per leg.
4. Spur collar and spurs on. Two 608s into the cap, cap down over the sleeves, two M3x10.
5. Deck: lower 6003, spacer, upper 6003. Slide onto the neck. Neck gear on, tighten clamp (M3x12, nylock).
6. Sensor 608, stub gear, washer, M3x6; magnet in.
7. Top plate on the bench: motor (3 M3x8, heads counterbored), servo (4 M3x8), pinion from below (M3x8 countersunk), sensor board from below (2 M3x6).
8. Drive shaft down the neck into the spur. Lower the top plate; three M3x10. Tighten the motor set screw through a 3 mm side hole in the plate (to be drawn in CAD). Plug in; zero in software.

## Frame

The two inner faces (x = 100, y = 100) each have a 3 deep x 3 high groove for a frame tongue and two M3 inserts at 25 and 75 (J3). Four screws remove the module. Modules are identical and rotate 90 deg per corner.

## Knocks (C from A inputs)

- **660 N up through the wheel** (peak 1320): axle bending 143 MPa (286) with bearings 6.5 from the supports, against 205 to 415 assumed yield. Deck lip shear 4 (8) MPa.
- **2000 N at the corner:** the deck is the corner; about 1414 N down each 18 x 7 edge strip to the flanges, 11 MPa plus bending not worked out. The wheel is 5 inside.
- **Side hit on the wheel:** 250 N gives 1.4 kN on the lower 6003 (static rating 3.25 kN, S) and about **26 MPa across the neck's layers**: at the limit. 500 N breaks it (52 MPa).
- **Hit on the motor, 200 N at mid height:** about 12 Nm; 500 N on a motor screw, about 33 MPa in the 6 plate. Nothing guards the motor.
- **Steering snag:** 2.5 Nm puts 139 N on an m1.5 tooth good for about 126 N (rough Lewis); 8 Nm breaks it or the servo. There is no slip clutch or stop.

## Unproven, worst first

| Risk | Cheap test |
|---|---|
| Height 227 against about 150 | Ask the coach before any CAD |
| Printed neck in bending, and the snag load on the steering teeth | Print cap and neck gear; hang weights to failure |
| Printed crown and 12T pinion (about 51 N on a tooth good for about 62) | Run the pair under 1 Nm at the wheel, set 0.3 wrong each way |
| Servo creep: at 1.33 it must hold 8 rpm or less (limit 8.3) | One MG995 and the AS5600 on a jig |
| Current: at 9.05:1 four motors at grip pass the 20 A fuse; stall push about 22 N a wheel | Current limit in code; push test |
| Clamp gear slipping on the neck, shifting the sensor zero | Torque test with a marked line |
| A 0.9 strap and other thin walls round the lower 608; 0.5 gap leg to spur | Print the body and one leg |
| Mass, hole spacing and lead exit of the servo and AS5600 board | Buy and measure |
