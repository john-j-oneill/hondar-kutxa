# two-belt-bevel

A motor standing beside the wheel turns a metal shaft down the steering axis through a 200 mm belt. In the pod a printed 12:20 bevel pair turns a cross spool, and a 160 mm belt takes the drive down the side of the wheel. An MG995 turns the pod with a second 160 mm belt, and an AS5600 reads a 30T follower geared 1:1 to the pod head.

Marks: sizes are **computed** by the generator script unless marked **sourced** (files) or **assumed**.

## Drive, motor to wheel

| Step | Parts | Held by | Loads taken by |
|---|---|---|---|
| Motor | HD Hex + one 3:1 cartridge (2.90, sourced) | Four M3x8 into its face through the deck | Deck |
| Top belt 200, 40:40, centres 60 | 40T motor pulley on a 21 mm hex stub in the motor socket; 40T centre pulley on the centre shaft | Motor output; centre pulley spigot in a 608 in the deck. M3x6 clamps each pulley. Idler roller on an M3x20 in a slot | Belt pull: motor bearing, deck 608 and pod 608 |
| Centre shaft, 60 mm of 5 hex | Deck 608 at top, pod 608 (pinion spigot) below the neck | M3x6 in pinion and pulley | Pinion thrust goes up into the pod 608 |
| Bevel 12T:20T, module 1.5 | Pinion on the shaft; crown printed with the 20T pulley (cross spool) | Spool journals in two 608s, one in each side plate; 49.5 mm hex through it | Gear forces: the two cross 608s |
| Pod belt 160, 20:40, centres 49.6 | 40T pulley printed as part of the wheel; idler on M3x16 in a slot in plate B | | Belt pull: cross 608s and wheel 608s |
| Wheel, 60 x 25 with TPU tread | Two 608s on a printed sleeve on a fixed 42 mm hex axle | Blind pockets in both plates; plate B's boss reaches through the pulley | 660 N: 608s, axle, plates |

Overall 9.66:1, 1.56 m/s on tiles. After the crossing k = 3.33. No shaft carries drive torque except the centre shaft and the motor stub, both metal. The spool passes torque from crown to pulley through 1 to 2 mm of print around the hex (a reading of D10 to confirm).

## Steering, servo to wheel

MG995 (fixed to the mid plate, four M3x20 with nylocks, slid to tension) -> 30T pulley on its spline -> 160 belt, centres 52 -> 26T pulley printed on the pod neck -> pod head -> side plates -> wheel. Ratio 1:1.15. The pod turns in one 6003: inner ring on the neck above the 30T sensor gear, outer ring under a lip in the mid plate. The 6003 has no retainer of its own: ground load pushes it into the lip, and the pod's weight hangs from the centre shaft (pinion screw, pulley screw, deck 608), so it floats with a stop (J4).

Sensor: pod gear 30T (module 1) -> follower, centres 30 -> M3x10 joins follower and magnet cap through a 608 in the mid plate -> 6 x 2.5 magnet -> AS5600 on a printed holder whose ring registers in the same 608 seat.

## Main sizes (mm)

Axis 36, 36 from the outer edges; wheel sweep radius 32.5; motor axis 78.4, 78.4; servo shaft 88, 36; cross shaft 79.6 up; top 151; floor gap 16 (lowest non-wheel part). Square needed: 100.0, with no margin (motor corner 99.6, mid plate and servo cut at 100).

## Check figures

18 printed pieces, 77 bought (18 lines), 106 steps, about 179 g filament (estimate from simplified solids). Design play 1.39 deg, reading 1.42 deg, pointing 2.98 deg. 90 deg: 0.32 s idle, 0.38 s driving. Holds a full push by the k rule. Servo play (assumed 1.5 deg) times 1.15 is reported beside the 1.39 and not gated.

## Assembly, in order (full list in design.json)

1. Set 20 inserts; cut four shafts; solder the sensor lead.
2. Wheel: tread, 608, sleeve, 608, loop the pod belt.
3. Plate B: axle, wheel, cross 608, spool on its shaft, belt over the 20T.
4. Put on plate A with its 608. Push the pod 608 and pinion up into the pod head, lower the head between the plates, four M3x8. Fit and set the idler.
5. Slide the 6003 onto the neck, drop the centre shaft into the pinion, tighten the pinion screw from the open side.
6. Mid plate: sensor 608, follower, magnet cap, holder, board. Lower it over the pod.
7. Servo from below, pulley, steering belt, tension.
8. Motor onto deck, stub, deck 608; lower onto the mid plate and shaft; three M3x18.
9. Centre pulley, top belt, motor pulley, idler. Plugs. Enter the sensor zero in code.

## Frame

Two inserts in the mid plate's y = 100 face (x 10 and 35) and one in its x = 100 face (y 52), at 116 to 121 high, with a printed tongue on the frame in a groove along both faces (J3; tongue and groove not modelled). Three screws free the module (A2). The x face has room for only one screw, because the servo and motor take the rest.

## Knocks (assumed loads and material; 660 N and 2,000 N from gaps.md)

- **660 N up, wheel 608s:** 330 N each; C0 1.37 kN (sourced), factor 4.
- **Axle:** supports about 28.5 apart, loads at 18 apart: M = 1.8 Nm; Z of 5 hex 13 mm3: 137 MPa (274 at a 1,320 N peak), stainless yield 205 to 415 MPa (assumed). Peak has little margin.
- **Plate B boss:** about 2.9 Nm on 12 mm PETG: 17 MPa without counting the steel.
- **Plates:** 660 N over two 36 x 4 sections: 2.3 MPa. Four M3 in shear, 165 N each, plus tongues.
- **6003 lip:** 660 N on about 200 mm2: 3 MPa. 6003 axial load against about 1.6 kN static (assumed half of C0).
- **2,000 N at the corner:** enters the 12 mm mid plate and goes to the frame tongue: 2,000 N over 12 x 20 of plate is 8 MPa. The pod, motor and servo are not in that path. The three screws' share is not worked out.
- **Snag, 2.5 Nm on the steering:** about 300 N in the steering belt at the 26T pulley. It may skip teeth. The sensor is geared to the pod, so the angle is still read correctly afterwards.

## Unproven, worst first, with a cheap test

1. **Printed 12T:20T bevel.** Mesh is set only by print accuracy, with no shim; about 16 MPa root stress at motor stall (rough Lewis sum). Test: print head, plates and spool; run 30 min against a braked wheel; check wear and jumping.
2. **Pod belt.** 64 N at motor stall against about 26 N listed working tension. Test: clamp the wheel, stall the motor at the code's current limit, look for skipped teeth.
3. **Two M3 screws on shaft flats** hold the pulleys, pinion and so the pod's height. Their tips pass the inserts' far end by 0.3 (J6). Test: 200 reversals, then mark-and-check.
4. **Steering belt and MG995:** 1.39 deg design play is the largest part of the pointing error. Test: hold the servo, apply 0.1 Nm each way, measure.
5. **Fit.** Zero margin in the square; servo ear holes, body position on the shaft and pulley height are assumed. Test: measure an MG995 before printing the mid plate.
6. **One 6003** takes the pod's tipping moment (30 N side load is about 3.5 Nm). Test: push the wheel sideways and measure tilt.
7. **Printing.** Both side plates have features on both faces and need outside supports.

Current: grip-limited pushing can exceed the 20 A fuse with four modules, so limit current in code. Stall torque at the wheel is about 0.8 Nm, less than the 0.96 Nm assumed for slip at high grip.
