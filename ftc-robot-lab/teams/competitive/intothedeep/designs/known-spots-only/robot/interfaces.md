# known-spots-only: the robot as built

mm; X right, Y forward, Z up from the TILES; rear face of the frame Y -197.5. Numbers are from the CAD (computed or assumed) unless marked. Part detail: `../cad/cad.md`, `lift/cad/cad.md`, `drive/cad/cad.md`.

Start 16.8 x 17.8 x 17.6 in (limit 18), stubs at 0. 9.8 kg. 7 motors, 3 servos, 2 hubs.

## Where things are

- **Drive:** wheels at X +/-192.5, Y -160 and 80, 75 mm; 1656 front right and rear left, 1657 the others. 4 HD Hex 18.9:1, direct, facing outward, each tied to the frame at its far end. Rails |X| 148..163, cross members at Y -190, -92.6, 27.5, all Z 61..76. Control Hub right, Expansion Hub left, flat, centres (+/-106.5, 9.5), motor ports forward, Control Hub USB side right. Battery behind, Y -196..-101, slides out right. Switch rear left, rocker at the back.
- **Stubs:** front, axis Z 47, tips Y 214, adjust **0 to -25**; half spacing 137..210, **default 180** (swap carriers below 163).
- **Lift:** two 240 mm Viper slides at X +/-152.4; cross shaft at Y -108.6, Z 152.4; two HD Hex 18.9:1, both geared 45:45 to it. Bulkhead Y -85.1..-81.9, Z 61..128. Carriage face Y -132.6. Stages move 1/4, 1/2, 3/4, carriage 1.
- **Hooks:** X +/-76.2, back to Y -238.3; seated rung at Y -217.3, Z 177.8 + lift. **Latch:** pin at X -125, Z 208, 11.3 travel; closes only at lift 0.
- **Arm:** pivot Y -70.5, Z 266.7 + lift; pivot to wrist 276; wrist to claw centre 72; Core Hex, 10T:40T chain. Jaws open 18.6 deg a side.

## Poses

Arm angle: 0 is level forward, + up. Wrist against stop A or B (-46.6 or +46.6 deg to the arm). Lift = carriage travel.

| Pose | Lift mm (in) | Arm deg | Wrist | Jaws |
|---|---|---|---|---|
| start | 30.5 (1.2) | -41 | A | closed |
| floor_open, floor_grab, zone_set_down | 8.4 (0.33) | -41 | A | open, closed, closed |
| floor_lifted | 84.6 | -41 | A | closed |
| home | 152.4 (6) | -46.6 | A | open |
| wall_approach, wall_grab | 169.8 | -46.6 | B | open, closed |
| wall_lifted | 271.4 | -46.6 | B | closed |
| chamber_drive_in, _before | 595.3 | -46.6 | B | closed |
| chamber_snapping | 544.5 | -46.6 | B | closed |
| chamber_snapped, _open | 506.4 | -46.6 | B | closed, open |
| chamber_released | 595.3 | -46.6 | B | open |
| basket_drive_in, basket, basket_release | 688.3 (27.1) | +55 | A | closed, closed, open |
| hang_up | 381 (15) | +90 | A | closed |
| hang_end | 0 | +90 | A | closed |

## Software

- **Scales:** lift 528.6 counts a shaft turn = 120 mm, 4.41 a mm. Drive 528.6 a wheel turn, 2.24 a mm. Arm 1152 a turn, 3.2 a degree. From REV's figures: [28 counts a motor turn](https://docs.revrobotics.com/duo-build/motion/motors/hd-hex-motor), [cartridges 3.61 and 5.23](https://docs.revrobotics.com/rev-crossover-products/ultraplanetary/cartridge-details), [Core Hex 288](https://www.revrobotics.com/first-global-kit-faq/).
- **Ports.** Control Hub motors: 0 front left, 1 front right, 2 rear left, 3 rear right. Expansion Hub motors: 0 lift A (the front, lower motor), 1 lift B (rear, upper), 2 arm (encoder with it). Expansion Hub servos: 0 claw, 2 wrist, 4 latch. Expansion Hub digital: channel 1 arm touch, channel 3 lift touch. Lift motors share a shaft: same direction, read A's encoder. Set every direction and servo position on the bench. IMU: logo up, USB right.
- **Homing:** assume `start` at init; nothing moves before PLAY. The unpowered arm can sag. Lift sensor = 0; arm sensor = -46.6. At lift 0 the arm at -46.6 puts the claw into the TILES: home the arm with the lift raised.
- **Lift:** soft top 690 (no sensor there); slow at both ends; cut power within 0.25 s of a stall; no power cap. About 635 mm/s free.
- **Arm:** 60% power at most, except holding at CHAMBER. Jaws closed while the lift passes 50..90.
- **Drive:** limit acceleration and braking to 0.2 g with the lift above 150 (it tips backward near 0.3 g at BASKET). Float the motors on the climb.
- **Climb:** hang_up; back until the rear wheels meet the barrier; HANG on its own button: lift to 0, then latch. Hooks meet the rung at lift 318.

## Wiring

| From - to | Route |
|---|---|
| Battery - switch - Control Hub | out of the tray's left notch to the switch; through the bulkhead's left hole (X -104, Z 94); along its front face at Z 100, tied at X -44, -36, 36, 44 |
| Control Hub - Expansion Hub | the same ties |
| Front motors | up at \|X\| 41..52, tied at the deck's inner front holes, to the hub |
| Rear motors | forward under the mid cross member, then as the front ones |
| Lift motors | down ahead of the bulkhead to the Expansion Hub |
| Latch servo; lift sensor | along the beam, through the left hole |
| Arm: motor, encoder, sensor, claw, wrist | claw base, round the wrist with slack, arm slot, hub, outside the left cheek, plate holes; behind the plate to its tie (X -143, Z 300 + lift); **620 free** to the channel tie (X -172, Z 408), kept within X -176..-168.4; down the left channel in front of the side plate's screws (Y above -72) to the Expansion Hub |

Arm leads run about 1.65 m (estimate): lay a string, expect two extensions a lead.

## Joints between modules

M3 into slot nuts unless said.

| Joint | Screws |
|---|---|
| J1 bulkhead - mid cross member | 6 M3x8, X +/-26, 78, 130, Z 68.5 |
| J2 bulkhead - top beam | 6 M3x8, same X, Z 120.9 |
| J3 side plate - motor plate - rail | 3 a side, Y -81, -60, -40; left M3x12; right M3x30, spacer and washers |
| J4 side plate - channel | 3 M4x12 and nuts a side |
| J5 side plate - beam end | 1 M3x12 a side into the end hole |
| J6 slide cube - beam | 2 M3x8 a side |
| J7 outer motor plate - channel, beam | 2 M4x12 and nuts; 1 M3x8 |
| J8 hooks - cross plate | tab through slot, M3x8 and nut, Y -129.6, Z 183.5 |
| J9 latch tab - cross plate | as J8, Y -128.6, Z 206, head toward +X |
| J10 latch bracket, sensor post - beam | 2 M3x10 each |
| J11 cross plate - carriages | 8 M4x5 (1.8 of thread: measure) |

## Assembly order

1. **Drive** (`drive/cad/cad.md`, steps 1-5). Load every slot nut first, including J1 and J3. Frame, motors, motor ties, wheels, decks, hubs, battery, switch. Bench: drive it.
2. **Lift** on the bench (`lift/cad/cad.md`, steps 1-6). Load the beam's 15 nuts first; both lift motors go on their plate before it meets the gears.
3. Lift onto drive: J1 from underneath, J3. Sensor post, latch.
4. **Arm** on the bench (`../cad/cad.md`, steps 1-6). Centre servos before fitting horns.
5. Cheeks, hooks and latch tab to the cross plate; then the plate to the carriages (J11).
6. Cables and both cable ties; swing the arm and run the lift by hand. Then stubs, bumpers, sign posts, signs.

## Set on a field or on the robot

- **Barrier's outer face to the LOW RUNG's centre line** (9 assumed). Measure before cutting hooks: `BARRIER_OUT` in the lift, `BARRIER_Y` in the drive. Above 9.3 the start length passes 17.8 in.
- CHAMBER: the pipe must be 0.5 in beyond the barrier face; else set the arm angle once, -35..-61 (snap lift 17.5..22.7 in).
- BASKET: half spacing in = 1.414 W - 2.1 (W: basket centre from each wall); covers W 5.3..7.5 in.
- CLIP force (30 N assumed): front wheels lift at about 21 N on the pipe, the Core Hex stalls about 46 N.
- Slides have no load rating: hang 20 kg on the hooks first. Lift the robot by the frame only.
