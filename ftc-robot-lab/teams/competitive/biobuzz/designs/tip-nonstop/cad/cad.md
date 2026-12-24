# CAD: ramp, gate and launcher

From the channel entrance to the hood exit (`model.py`). It stands on the robot's two rear cross rails; on a bench, on two 225 mm extrusions and four printed stands screwed to a board. 66 printed parts including two fit coupons: 1117 g, 42.8 h (PrusaSlicer, rough; PETG 1031 g, TPU 86 g).

**Holds 4 POLLEN or 2 NECTAR** as the other mechanisms are laid out now, not the concept's 3 NECTAR.

## Needed from other mechanisms

The script still reports these, with the keep-outs left where `layout.json` has them.

| Mechanism | Must become |
|---|---|
| Camera | 8 mm or more lower, or a NECTAR pushes the hood into it |
| Intake core (1.4 in.) | 18 mm dia or less, so a NECTAR can enter. For a 3rd NECTAR: bare 5 mm hex (7 mm or less), and the intake axle preferably 3 mm or more higher; its fingers must also bend about 60 mm |
| Funnel rear walls | Butt against the slanted front edges of the side plates and channel walls. One 8 mm hole each at about 69 mm up, 89 mm forward of robot centre, 77 mm out, for the 4th-piece beam. Stay clear of the sensor arms outside them |

## Print first

`fit coupon PETG` (bearing seat 9.1, gate journal 8.3, insert 4.0, screw 3.4 and counterbore, hood slot 6.4, hex 5.2) and `fit coupon TPU bore`. Correct the constants at the top of `model.py`, then print the rest.

## Assembly order

Screws: M3x8 everywhere except M3x12 (feet, band posts, sensor arms, beam clips) and M3x20 (motor plates, stub bracket, hood pins, tensioner). Bag them by step: a long screw in a motor face can wreck the gearbox.

1. Set inserts. Press bearings into both side plates from the inner face. Join the hood halves with the strap.
2. Screw the flywheel motors to their plates (4 of the 6 face holes).
3. Right plate flat: ramp motor on its inner face, tensioner nut behind the slot, right channel half.
4. Load the three roller shafts: finger discs in slots 3-4 (roller 1), 1-2-5-6 (roller 2), 0-3-4-7 (roller 3), counted from the left, spacers in the rest, a collar each end. Load the flywheel shaft: spacer, wheels, rings, collars.
5. Left plate: left channel half, servo (ears outside, short L key), horn on the spline with its own screw, gate flag onto the horn (2 screws).
6. Stand shafts, stub shafts and hood in the right plate and close with the left plate.
7. Feet and rail nuts, sensor arms, 60T gears, outer stub collars, 30T pinions, motor plates.
8. Sprockets, spacer and outer collars, both chains (one master link each), tensioner, stub bracket.
9. Hood pins, band posts, bands, sensors (zip tie the two on the arms), leads, lid.

Leads: tie holes in both plates. The right gate sensor's lead goes through the 5 mm hole in the right plate and out of the big hexagon in the left, not past a chain. The ramp motor's lead leaves there too, and the motor backs out that way (8 mm of travel shows it free; full removal still needs the left plate off).

## Drive and fits

- Flywheel: 3:1, 60T to 30T at 33.75 mm: 4140 rpm free (2370 needed).
- Ramp: 4:1 and 5:1, 10T to 10T: 317 rpm, 1.4 m/s at the tips. Chain A 72 links (motor, rollers 1 and 2), chain B 30 links (2 to 3).
- Rollers: 12 mm finger discs, 42 mm radius, 9 mm hub. Neighbouring shafts use different slots, so fingers pass each other.
- Hood: 109.75 mm radius, slides 24.5 mm; slot ends are the stops. POLLEN squeezed 2.5 to 10 mm, NECTAR about 6 mm if the bands allow.

## For the programmer

- Stop the ramp motor when the gate beam sees a ball leave, close the gate, then restart.
- Cap ramp motor power at about half (jam strength).
- Full = the front beam blocked (4th POLLEN or 3rd NECTAR). Stop the intake; don't reverse it.
- Allow 2 NECTAR until the intake is changed. A 3rd trips the front beam, so eject it.

## To measure or choose

Assumed: bearing, collar, gear module and width, sprocket, motor socket depth, servo ears, spline and horn (size, holes), both sensors, balls, bands. Choose: M3 screws (36 x 8, 20 x 12, 15 x 20), 48 inserts, 13 washers (9 mm), 1 M3 nut, 8 extrusion nuts, 2 break-beam pairs (Adafruit 2168), colour sensor (REV-31-1557), servo horn, 2 #25 master links, zip ties, thin bands. Check the hex shaft is steel.

## Worries

- Band force: start with one thin band per pin (about 1 N); three anchor places per pin; pick by test with a scale on the hood.
- Smallest POLLEN still has about 8 mm below the gate with no finger on it.
- A big NECTAR bends the fingers about 36 mm; drag and TPU fatigue are untested.
- A sliding hood can cock or stick.
- Carry the robot by the frame, never by the lid or a motor.

## Review findings

A = assembly, M = mechanism, S = structures.

| Finding | Done | Still open |
|---|---|---|
| A1 motor screws miss | Six holes modelled in each motor at 0, 60 ... 300; screws use them; no OK entry hides a misfit | none |
| A2 ramp motor trapped | 39 mm hexagon in the left plate | plate stiffness there untested; left plate off to remove |
| A3, S2 strap inserts near ball face | 2 mm pad on the hood (S's fix: A's 1.5 mm boss left only M3x6 to fit); 2.5 mm skin | none |
| A4 fits untested, long tight rollers | Coupons; 5.2 bore; rollers are now 12 mm discs | print coupons |
| A5 chains | Chain A moved out 1 mm; tensioner shoe in a slot; master links listed | shoe wear |
| A6 covered screws | Stub bracket standoffs moved off the foot screws; upper channel screw moved from under the sensor clip | servo screws need an L key; some ramp motor screws sit behind chain A |
| A7 no cable path | Tie holes, lead hole, hexagon exit | wiring not drawn |
| A8 mix-ups | Discs all alike, no phasing; L and R cut into mirrored parts | disc slots must follow step 4 |
| M1 small POLLEN undriven | 42 mm fingers in interleaved discs (roller 3 moved back with a 30-link chain to clear the intake) | 8 mm short stretch |
| M2 roller 1 rubs wheels | Roller 1 has discs only between the wheels | none |
| M3 4th ball not counted | Second beam on arms from the side plates, clear of ball 3, sees ball 4 | needs the funnel holes |
| M4 gate cannot separate | Software stops ramp; follower poses added | test timing |
| M5 3rd NECTAR | Posed; limit 2 | intake change |
| M6 band force | One thin band per pin, three anchor places | test |
| M6 camera | Left reported | camera mount |
| S1 weak feet | Base 24 x 8, upright 32, side screw at 25, M3x12 down | pull test |
| S3 flag slips on spline | Bolted to a metal horn | horn holes assumed |
| S4 shafts bend on a jam | Power cap listed | check shaft steel |
| S5 thin lid | 5 mm, raised for the longer fingers | none |
| Own: funnel rear walls ran through the side plates, channel walls and colour sensor | Walls added as keep-outs; ours trimmed; colour sensor moved low, 36 mm up the ramp | funnel to suit |
