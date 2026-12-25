# known-spots-only: blocky layout

113 solids, 82 of assumed size; 7 motors and 3 servos as in `concept.json`. Frame: u = 0 at the chassis rear face. Field parts stand where the concept puts them. Climb poses are rigid statics (hook turning on the rung).

## Doesn't fit
| Fault | By how much |
|---|---|
| **Start: claw and preload below floor** (arm -44, lift 0.25, claw down) | sample 0.42, jaws 0.37, wrist servo 0.23. Raising the lift 0.42 gives 18.01 high (18 max). Raising the arm instead (to about -42) adds about 0.4 to the 17.89 length |
| **Lift motors, coaxial between the slides** | with slides spread 0.5 each beyond the sketch (11 apart), the end caps are 0.34 apart; 0.5 plug space at each needs 0.66 more. At the sketch's 10 the caps overlap 0.66. Depends on the coupler length (0.88, assumed) |
| **Claw lips on a floor-picked SAMPLE** | lips reach 0.25 inward along the jaw and cut into a centred SAMPLE (pickup and carry). Gripping at its end avoids it |
| **WALL: SPECIMEN held as the concept's numbers imply** (1.5 tall, long axis forward) | 0.81 past the stub tips, into the wall if the wall reaches that height (12.25 assumed) |
| **Climb: wall stubs swing back into the barrier**, lift about 3.8 to 2.2 | up to 0.84. `geometry.py` doesn't check the stubs |
| **Claw servo** | no free spot found. Below the claw it clips the arm end near arm +23 (HANG UP swing; 0.25 cu in). On top, start length is 18.69 |

Expected, but not proven: at lift 12 the rear wheels are about 0.8 into the barrier (concept: they ride up, up to 1). In the rigid model the rear drive motors and side plates touch it too, so the ride-up has to work.

## Fits, closest clearances
- Start (apart from the floor): 17.89 long, 16.5 wide; tower 17.6 high. Largest: 48.44 high; 28.5 long mid-climb (42 max).
- Hang hook arm over lift motor 0.14; front wheel to stub bracket 0.05; rear face to barrier at HANG UP 0.15.
- BASKET: arm to near rim 0.72; SAMPLE bottom 0.75 over the far lip.
- CHAMBER: CLIP 1.75 over the pipe; snapped, SAMPLE 0.25 over it.
- WALL: jaw 0.24, wrist servo 0.38 from the wall. Floor: arm to hubs 1.74.

## Placed by me (concept gives no place or size)
- Hubs on side decks, flat (the sketch's rear spot holds only the battery). Switch on the left deck ahead of the hub. Battery in the rear tray.
- Cross plate behind the slides, arm pivot on two cheeks; Core Hex on the plate's top edge, 3.3 chain centres.
- Latch pin and servo at the left slide, on a plate from the slide base bracket. Touch sensors at the lift home and arm pivot.
- Drive motors direct on the wheels; stubs at |y| = 8.0, outboard brackets ahead of the front wheels.
- Shifted: slides 0.5 outward each.
- **Wrist:** modelled as a yoke turning about the claw centre, because every preset number assumes that. A normal wrist about 2 behind the grip would move the claw about 2 between FLOOR and level and spoil the 0.94 stub offset. No jaw linkage is modelled.

## Text and sketch disagreements
- A SAMPLE picked flat with the claw down stands **upright** once the claw is level. The concept's BASKET figure (1.75 over the lip) takes it as 1.5 tall; upright it is 0.75.
- A SPECIMEN held upright would fit at WALL, but then the SNAPPED preset puts the SAMPLE 0.75 into the pipe (lift about 6.35, not 5.6).
- Preload: centred lengthwise in a down claw it would make start about 18.7 long, so I gripped it at its front end.
- Hooks "reach to u = -0.5" (seat); the lip reaches -1.15 here (-1.0 in `geometry.py`).
- Sketch slides are about 1.6 x 2; the shared placeholder is 1 x 1.5.

## Depends on placeholders
Lift-motor fit (coupler, slide section), lip and wrist results (claw shape, all mine), WALL (wall height), climb contacts (barrier 2 high, face 0.35 outside the rung, both assumed). A clean pose doesn't show the mechanism works: no slide rating, swing, snap force or cable runs.
