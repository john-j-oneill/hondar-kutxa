# fill-the-garden: the pen

Marks: (S) sourced, (C) computed by script, (A) assumed. Coordinates are inches from field centre; red GARDEN is X -72 to -49 on the audience wall (Y = -72) (S, field-19).

## What it does

The robot is a two-motor tank drive with a shallow, bottomless pen on its front and a one-servo gate across the pen's mouth. At setup its 4 pre-loads sit on the tiles inside the pen, inside our GARDEN, and in AUTO it backs away and leaves them there, then parks. In TELEOP it carries loose balls (up to 4) to the GARDEN, pushes them to the wall, backs away, and parks.

## Read this first: how much room there is

- The 4 staged POLLEN take X -72 to -60.8 (C, balls touching). That leaves 11.8 in of strip (C).
- In a single row, **5 more POLLEN at most** fit partly in the zone (C). After our 4 pre-loads there is one slot left.
- With the pen's cheek and a 0.1 in gap next to the staged balls, the lateral window for that 5th ball is **0.25 in** (C). Treat it as luck.
- So, unless someone removes balls, the robot's ceiling is its 4 pre-loads plus at most 1. If the strip is emptied it takes 9 POLLEN (C).
- G304 and Section 10.3.4 also let pre-loads sit on the tiles touching any robot (S). A team could get the same 4 balls into the GARDEN at setup with a much simpler robot.

## Sketch

See `sketch.svg`.

## Mechanisms

**Pen.** Job: place, carry and hold balls. Two thin cheeks and a back bar, no floor; balls roll on the tiles.

- Inside 11.6 wide x 3.9 deep; cheeks 0.25 thick; outside 12.1 wide, 4.8 high (A, chosen).
- Holds 4 POLLEN (11.2) or 3 NECTAR (10.8) in one row. A 5th POLLEN or a second row does not fit (C).
- With cheek tips on the wall, a ball on the back bar is 1.1 in (POLLEN) or 0.3 in (NECTAR) off the wall. It counts if under 2 (C). So every ball in the pen lands in the zone's depth without a pusher.
- Driven by: the drivetrain.

**Gate.** Job: keep balls in while turning and reversing. A U-shaped bail hinged above the back bar, 4.86 radius, swinging 95 degrees (C).

- Down: bar at the mouth, 1.6 high. Up: bar at 8.6 high, behind the mouth (C).
- Mid-swing it reaches 0.96 past the cheek tips (C), so it must be raised before the cheeks meet the wall.
- A ball right at the mouth is nudged 0.2 in inward as the gate closes (C).
- Driven by: 1 servo on one side, a bolt pivot on the other. Load is only the printed bail (A: well within the servo; no datasheet checked).

**Drive.** Job: move and aim. Two REV HD Hex motors with UltraPlanetary gearboxes turn two rear 90 mm traction wheels; two 90 mm omni wheels at the front. Wheel outer ends ride in 608 skateboard bearings on printed hex-to-8 mm sleeves. Body 15 wide x 13.5 long (A). Tank drive cannot strafe.

## Path of a game piece, and jams

| Step | Driver's fix if it goes wrong |
|---|---|
| Setup: 4 pre-loads against the back bar, over the free strip | Re-place by hand before the match |
| AUTO: robot reverses straight, balls stay | A dragged ball is re-penned in TELEOP |
| Pick up: gate up, drive over a loose ball | Caught on a cheek tip: back up, re-aim |
| Hold: gate down | Ball stuck on the bar: raise gate, reverse, retry |
| Deliver: gate up at least 1 in short of the wall, drive until cheeks touch | Balls roll ahead on stopping; nearer the wall still counts |
| Leave: reverse straight | Ball follows the pen: stop and push it back |

A ball under the body is cleared by driving off it. The deck underside is 3.8 high (A), only 0.2 above a NECTAR.

## One scoring cycle (TELEOP)

- **Driver by hand:** drives over a loose ball, lowers the gate, drives to the corner, lines up by eye in slow mode, raises the gate, touches the wall, reverses.
- **Software:** tank mixing, two gate positions, slow mode. No vision, no auto-align.

## AUTO and end of match

- **Setup:** robot touching the audience wall (cheek tips), pen outer edge at X -60.7 (C), set with a printed setup stick measured from the corner (allowed: G302, match-30). Gate up.
- **AUTO:** reverse, turn, drive along our side (about X -55) to the LOADING ZONE, roughly 100 in (C), passing the left FLOWER with a few inches to spare (A, its depth is not given). LEAVE, PARK, and the 4 pre-loads stay for end-of-match scoring.
- **TELEOP:** fetch balls; check the GARDEN late, since either alliance may empty it (S, score-45). Supply: POLLEN spilled from HIVES; our NECTAR from the LOADING ZONE, one per own TIP and all remaining in the last 60 s (S, G426). NECTAR counts in the GARDEN (S, score-44). Not blue NECTAR (G408).
- **End:** refill if emptied, then PARK.

## Geometry checks (from a script)

| Check | Result |
|---|---|
| Start size | 15 W x 17.7 L x 9.5 H, inside 18 x 18 x 18 |
| Largest size (gate mid-swing) | 15 x 18.7 x 9.5, inside 18 x 24 x 29; limited by the hinge itself |
| Body front when cheek tips are on the wall | 4.2 off the wall, beyond a staged ball's 2.8 reach |
| Body left side to the -X wall in the delivery pose | 9.9 in |

## How it's built

Printed (about 1.3 kg (A), Bambu P2S, parts split to fit; bed size assumed at least 250 mm): deck quarters, side rails, motor mounts, bearing blocks, sleeves, pen, gate, trays, two team signs (R401), setup stick.

Bought: 2 drive motors, 1 servo, 4 wheels, hex shaft, 8 skateboard bearings, fasteners, plus Control Hub, battery, switch, driver station and gamepad. The team's parts list is empty, so none of these is assumed owned. **All prices need a vendor page.** The control system is outside the brief's motor/servo/filament figure but is required.

Order, five 2-hour practices (A): 1 drive side rails, motors, wheels; 2 deck, hub, battery, wiring; 3 drive it, pen; 4 gate and servo, signs; 5 AUTO and delivery practice. Printing happens between practices.

## Unproven, worst first

1. **It is worth very little.** At most 5 balls above the staged 4 unless the strip is emptied. Test: tape the strip, set 4 real POLLEN, see how many more count.
2. **The robot may add nothing over hand placement** at setup. Test: ask in the Q&A or at inspection whether pre-loads left in the GARDEN at setup score.
3. **Staged balls get nudged**; the left cheek passes 0.1 in from them. Test: a cardboard pen on a pushed cart, 20 approaches.
4. **Balls rolling out of place** as the robot reverses (balls are not round). Test: same cardboard pen, set and pull back 20 times.
5. **Gate catches or misses balls** at the mouth. Test: print one bail and hinge, hand-operate over both ball sizes.
6. **AUTO path** by encoders with a partner in the way. Test: drive it 10 times on tiles.
