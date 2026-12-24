# CAD: intake (roller, cheeks, chain drive, funnel)

`model.py`. 34 printed parts, 522 g (PETG 306, TPU 216), 24 h (PrusaSlicer, rough). Full check: 0 problems, against the launcher and the drive.

## Changed from interfaces.md

| What | Now |
|---|---|
| Core | An 8 x 8 x 1 aluminium square tube (to buy) over the 5 hex shaft, 301 long. Still 13 dia |
| Finger discs | 3 fingers each, snap on the tube through a slit; turn each 90 degrees from the last |
| Lip | A flat TPU strip screwed under the floor; its nose is at Y 131, Z 3 (not 137) |
| Funnel tab screws | M3x6, heads sunk 1 (M3x8 heads touched the end fingers). The drive's inserts and holes fit as they are |
| Assembly | Cheeks go on **before the front wheels**: a wheel covers two of each cheek's three screws |

## How it goes together

1. Inserts: cheeks (from outside), floor halves (from below). Lip on the two floor halves, 6 x M3x8. Funnel to the drive's inner plates, 4 x M3x6.
2. Cheeks on the plates, 6 x M3x10. Brace between them, 4 x M3x12 into the extrusion's end holes.
3. Motor: stub (25 mm) into it, **tighten its set screw**, then 4 x M3x10 into the left cheek, slots low. (A key hole in the cheek's top edge reaches the screw later if it faces up; its angle is assumed.)
4. Roller: slide the right hub on the shaft, tube into it, left hub. Snap on 20 discs and 4 spacers (spacers in the four slots the ramp's first roller uses). Press bearings into the blocks from the inner side, blocks on the shaft, short left, long right. Collar at 170, hub tight against the right bearing (M3x6 set screw), collar tight against its end.
5. Slide the blocks into the slots from the front, 4 x M3x8. Sprockets (motor, then roller end), 44 link chain, push the motor up, tighten. Guard, 2 x M3x8; its end face keeps both sprockets on.

**Roller out (about 3 min, assumed):** guard, master link, 4 block screws, pull forward. The fingers bend past the brace. **One disc:** pry it off and snap the next on, roller in place.

## Screws (31; plan 50) and inserts (13, plus 10 the drive has)

M3x6 4, M3x8 12, M3x10 10, M3x12 4, set screw M3x6 1. Collar screw comes with the collar.

## Shaft bending (computed; yield strengths assumed)

Span 326, load in the middle. Bare hex (SUS303 at 205 MPa): stays bent from **33 N**, 3.3 mm (64 N if cold drawn to 400). With the tube (6061-T6, 240 MPa): from **175 to 250 N**, 5.4 to 7.7 mm. The hex inside passes 205 MPa near there, so straighten or swap after a big hit. A bumper can't go ahead: the fingers already reach the size limit's Y 234. The core sits 48 behind the cheek fronts, so flat things hit the cheeks first. Several hundred N from something narrow still bends it: **carry a built spare roller**.

## Fingers (all estimates: TPU modulus 26 MPa assumed, could be 10 to 50; POLLEN 25 g assumed)

67.5 long, 11.4 wide, 3.0 thick at the root to 2.4 at the tip. POLLEN on the tiles: 14 overlap, about 0.2 N a finger, 2 or 3 touching: 0.4 to 0.8 N against about 0.2 N needed to push it up the 46 degrees. At 10 MPa there is no margin: then thicken to 3.6. NECTAR: 0.9 between ball and core where a 3.0 finger must lie, so the ball gives up to 2; about 10 to 20 N on it, about 0.3 Nm at the motor (4:1 x 5:1 stalls near 2 Nm). Root strain near 19%: discs will wear.

## Funnel and balls

- **Arch:** two POLLEN (135) can't both enter the 100 channel. Side by side they touch the walls at Y 102, and fingers overlap them by about 37. Walls 55 degrees from the way in keep them sliding if friction is under 0.7, and one ball ahead of the other breaks the arch. Test; spit clears it.
- **No finger:** nowhere inside the mouth (checked for both sizes over the floor and tiles).
- **Open:** behind the funnel walls, |X| 62 to 149 between launcher and drive plates, open from above. A POLLEN that falls there (spill from the HIVE) stays: G407. Not in any module's job; needs a cover.

## Spares to print

20 finger discs, 4 spacers, 2 end hubs, 2 bearing blocks, 1 lip, 1 guard.

## To measure or buy

Square tube (buy, check 8.0 outside and 6.0 inside), chain width (7.8 x 5.8 assumed), motor set screw's angle, ball mass and give, TPU stiffness (bend one finger with a kitchen scale). Print one disc first: bore 8.1, slit 6.0.

## Worries

- The cheeks are held only along Z 80, with 21 of overlap on the plate. A side hit high on a cheek or the guard pries at the three inserts (100 N at Z 200 gives roughly 1 kN between them, shared with the other cheek through the brace). The wheels stick out 55 further, so only narrow things get there. Pull test.
- Fingers brush the funnel walls (up to about 11 at the mouth ends), as planned.
- Floor lip over TILE seams: 2 clearance, TPU bends. Not tested.
