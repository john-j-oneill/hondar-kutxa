# known-spots-only: lift

## Slots in the cross plate

For `cross_plate()` and its DXF. All go through the plate (along Y); file the ends square. Robot coordinates at lift 0.

| Slot | X centre | X from, to | Z from, to | For |
|---|---|---|---|---|
| Left hook | -76.2 | -77.9, -74.5 | 178.0, 189.0 | J8 (moved down) |
| Right hook | 76.2 | 74.5, 77.9 | 178.0, 189.0 | J8 (moved down) |
| Latch tab | -125.0 | -126.7, -123.3 | 197.5, 214.5 | J9 (unchanged) |

## What it is

Two goBILDA 240 mm Viper slides on a 15 mm extrusion beam, both pulleys on one 5 hex cross shaft, two HD Hex (5:1 and 4:1 cartridges, 18.9:1) geared 45:45 to the shaft, an aluminium bulkhead and side plates to the drive, two hang hooks and a latch tab on the arm's cross plate, a servo latch, the lift home sensor and the arm cable's fixed tie. 7 printed parts, 202 g PETG, 7.4 h (PrusaSlicer). About 3.6 kg (computed from mostly assumed masses). 1:1 drawings of the 6 aluminium parts are in `dxf/`, written from the model by `python model.py`.

**Module check:** 0 problems (563 parts, 22 poses). `robot.py --fast --only "lift:"` against the arm and drive as they stood: no overlaps.

## Assembly

**Load the top beam's 15 nuts first;** the side plates close its ends. In order from the left end:

| Beam slot | Nuts at X |
|---|---|
| Top | -136.4, -128.4 (J6), -108 (outer plate), 168.4, 176.4 (J6) |
| Front | -130, -78, -26, 26, 78, 130 (bulkhead) |
| Rear | -154, -122 (latch), 37, 74 (sensor post) |

1. Slide cubes to the beam (J6, M3 x 8 from inside the cube).
2. Bearing blocks into the cubes' outer sides; 4 M4 x 12 each from behind.
3. Outer motor plate to the left channel (2 M4 and nuts) and the beam (1 foot screw).
4. Hubs to pulleys. Gears into place; cross shaft in from the left. Tighten the pinch screws.
5. **Both motors to the inner plate** (4 M3 x 8 each). Stubs through their gears into the outer plate's blind seats. Inner plate on, 3 M3 x 8 into the bosses. Label the parts L, R.
6. Side plates (J4, J5), bulkhead (J2). Deburr or grommet its three 34 holes. Bench test: square, full travel by hand.
7. Onto the drive (J1, short L key from underneath; J3). Sensor post. Latch bracket (M3 x 10) and servo. **Crank screw into the horn while it is off the servo**; centre the servo; horn and its centre screw; then pin, carrier, grub screw.
8. File the hooks' and plates' edges. **Hooks and latch tab to the cross plate while it is on the bench** (J8, J9 head toward +X), then the plate to the carriages. Zip tie at the top of the left channel.

A lift motor comes out by 3 spacer screws, inner plate off to the right, 4 motor screws.

## Fits, ratios, software

Gears 1:1, centres 33.82. Pulley 120 mm a turn (sourced), 18.9:1: about 635 mm/s free (computed). Stall on the two motors is 208 N with no losses, **about 166 N at 80% gearbox efficiency** (assumed), against about 90 N to hang. Software: cut power within 0.25 s of a stall, slow for both ends, never drive into the top (only the bottom has a sensor); no power cap. Limit acceleration to 0.2 g with the lift above 150. Latch pin travel 11.3 (servo +/-45 deg); pin in only in `hang_end`, slot 7 x 9 with 6 of it below the pin.

## The hooks' reach

`BARRIER_OUT` in `model.py` (9, assumed) is how far the barrier's outer face stands outside the LOW RUNG's centre line. **Measure it on a field, set it, run `model.py`, recut the hooks.** The seated rung is at Y = -217.3 (`WHEEL_BACK_Y - BARRIER_OUT - SEAT_LEAD`), the mouth catches a barrier 1 to 17 outside the rung (computed, counting only contacts steep enough to roll the robot; stopping short also works further in). Hooks end at Y -238.3, start length 451.6 (17.78 in) with stubs at 0. **Above 9.3 the length passes 17.8 in:** then run the front stubs shorter by the difference.

## Changed from interfaces.md

- Stages move 1/4, 1/2, 3/4 and the carriage 1 (the vendor model has four moving members).
- Bearing blocks screwed through the cube's rear wall; short plate bearings, 31 stubs, shaft X -188..148.
- Latch servo upright, ears to X -176. Pin axis Z 208.
- Hook tabs low (Z 178.5..188.5), M3 at Y -129.6, Z 183.5, tab ending at Y -126.8 for motor B. Seat 7.3 further back.
- Side plates are cut back to Y -63 above Z 76, clear of the hubs' side ports. No J7 foot screw on the inner plate.

## For others

- **Drive:** rung at Y -217.3, so the barrier face in `hang_start` and `hang_end` should be -208.3 (`BARRIER_Y` = -233.7, -208.3).
- **Arm:** the cable's fixed tie is at Z 408 on the left channel; the loop holds 7 dia at X -172. Keep the cable inside X -176..-168.4 there, or the top idler catches it.
- **Purchaser:** motor, encoder, sensor and servo extension leads are not drawn. Check each motor kit has a 4:1 and a 5:1 cartridge to hand.

## Measure before printing or cutting

Cube inside and rear holes; carriage and channel holes; HD Hex face holes; 45T width and diameter (assumed 15, 35.3); idler shape; REV horn; servo ears; M4 insert. **Barrier to rung on a field.** Lift motor B to the left hook (0.4).

## Worries

- Slides have no load rating: hang 20 kg on the hooks first. Lift the robot by the frame, never by the hooks: the motors back-drive.
- One side jammed at stall puts all the torque through one end of the cross shaft: safety factor about 0.8 to 1.4 (from the structures review, scaled). The stall cut-off matters.
- The hook's screw hole has only 1.1 of metal ahead of it (about 7 mm2 in shear for at most about 350 N, computed). Drill it accurately.
- Hooks stick out 40 behind the frame: do not reverse into walls.
- 45T gears are open and take about 120 N at stall (computed).
- Latch ears are PETG: not a metal load path. To free it unpowered, push the carrier back by hand (the servo must give way; untested).

## Fix round: findings that name the lift

| Finding | Done |
|---|---|
| Ruling 1: 18.9:1, no cap, stall cut-off | Done. Force corrected for gearbox losses (166 N, not 208) |
| Ruling 2, structures 1: hooks swivel | Tabs and screws moved down, shoulder bears over Z 189..212. Slot 178..189, not 177.5..188.5, to leave 3 of plate below it. Latch tab given shoulders too. Hang not load tested |
| Ruling 3, mechanism 2: catch window | Centred on 9; reach is one constant; rear tip flared. The flare helps only a robot not yet against the barrier |
| Ruling 4, mechanism 4: latch | Slot 7 x 9, pin chamfered 1.2 |
| Ruling 11: channel tie | At Z 408 through the top flange hole and over the end |
| Assembly 2, joining: slot nuts | Nut table above, 15 (the review's 16 included the deleted foot) |
| Assembly 3, joining: DXFs, grommets | `dxf/`; step 6 |
| Assembly 4, joining: J7 inner foot | Screw, nut and foot deleted |
| Assembly 5, joining J9 | Screw turned; order of steps 7 and 8 |
| Assembly 6: look-alikes | All six big motors are now 18.9:1; label the plates |
| Assembly: right plate over Hub ports | Both plates notched; check with a real plug |
| Joining: J10 M3 x 10; plug spaces; price-row names; bulkhead `uses` | Done. M3 x 12 and x 30, washers, M4 nut and ties have no price row yet |
| Rules R202 sharp edges; R203 open gears | Filing in step 8; no chain guard drawn |
| Rules R204: no latch pull knob | Not added; see worries |
| Structures 4: shaft at stall | 18.9:1 and cut-off; see worries. No cap, per ruling 1 |
| Structures 5: hooks rearmost | They reach 7 further back; the drive's bumpers already reach the same depth |
| Driving 2: basket time | 18.9:1; still to be timed |
| Driving 5: top limit, gear swap | Software above; time a gear swap on the build |
| Mechanism 5: tipping | Acceleration limit above |
