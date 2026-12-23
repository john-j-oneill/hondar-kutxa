# Concept: one-tip-flowers (competitive team)

## What it does
It launches POLLEN from in front of the audience-side wall into the red up CELL until the first TIP. It then collects from the TILES, GARDEN and FLOWER bottoms and feeds balls into FLOWER tops, with NECTAR in the last 60 s (match-57, sourced). One channel holds up to 4 balls first-in first-out, and the same exit both launches and places.

## Sketch
`sketch.svg`: side and top view, 10 px per inch. Coordinates below: s = inches back from the chassis front face, z = height above the TILES.

## Mechanisms

| Mechanism | Job and how it works | Main dimensions | Drive |
|---|---|---|---|
| Drive | Tank drive. Traction front, omni rear, so the rear (scoring end) swings freely when seating on a FLOWER | 16 wide, chassis 15.5 long, 90 mm wheels (assumed layout) | 4 motors |
| Fin roller | TPU fins on a 9 wide roller on a floating arm. Takes floor balls; centre fins reach into a FLOWER bottom. Printed funnel narrows to 3.9 | axle z 3.5 to 4.6, fin radius 1.5, reaches s -1.5 (assumed) | conveyor motor |
| Channel | Balls ride a sprung floor, pushed up by 3 flap-wheel shafts above. Floor gap floats 2.6 to 3.6 for both ball sizes | 65 deg, 14.2 long, 3.9 wide (computed/assumed) | 1 motor, chain |
| Flywheel | 90 mm grip wheel above the channel exit, against the sprung floor, stopped at 2.6 gap for POLLEN | exit at s 7.7, z 14.1 (ball centre, computed) | 1 motor, no reduction (assumed) |
| Exit flap | Curved printed trough, hinged above the exit. Up: balls fly straight. Down: turns a slow ball over and downward (2.0 radius to ball centre) | exit 3.8 behind the barrel (computed) | 1 servo |
| Lift | The whole channel, intake, flywheel and flap slide up and back on 2 inclined rails. Cord up, gravity down, hard stops | rails 420 mm at 50 deg; travel 12.7 = 9.7 up, 8.2 back (computed) | 1 motor, about 20:1 (assumed) |
| V seat | Two arms at 90 deg to each other, open to the rear, seat on the FLOWER top ring (allowed: match-65, match-72). Centre left open so the sprung floor can give | z 21.2 raised; arms from y +/-1.2 to +/-3, ring contact at +/-1.7 (computed) | on carriage |

Total: 7 motors (cap 8, robot-93), 1 servo (cap 8, robot-94).

## Path of a ball, and clearing jams

| Step | Path | Driver clears a jam by |
|---|---|---|
| 1 | Floor, or FLOWER lower ring, to fin roller. Colour sensor counts it | Hold reverse; back off and retry |
| 2 | Up the sprung floor. First ball waits at the stopped flywheel, others queue | Reverse: everything leaves by the front |
| 3 | Through the flywheel | Lower carriage, reverse conveyor and flywheel together |
| 4a | Carriage down, flap up: flies to the CELL | Missed balls land on the field |
| 4b | Carriage up, flap down: over the flap, drops into the ring | Raise flap and run forward to eject; drive off; lower |

The sprung floor pulls open by hand, without power (robot-41).

## One scoring cycle
**Launch.** Driver: front bumpers on the audience wall at x = -12.75, press fire. Software: holds flywheel speed, feeds one ball per step.

**Collect.** Driver: drives onto balls or noses into a FLOWER bottom. Software: runs the roller, stops at 4, reverses on opponent NECTAR (match-54).

**Place.** Driver: turns, presses "up" (lift and flap), backs into the FLOWER until the V seats, presses feed once per ball, drives forward, presses "down". Software: lift preset, flap, low flywheel speed, one-ball feed, and blocks NECTAR feed before 1:00.

**Order.** The channel cannot reorder. The first NECTAR put into a FLOWER is its bottom one and the last its top one (score-38, score-39), so load in the order wanted.

## AUTO and end of match
**AUTO.** 4 pre-loads in the channel; start front to the audience wall at x = -12.75. Launch 4 from where it stands. If time allows, collect the 4 red GARDEN POLLEN along the same wall, return and launch. Drive clear of the wall (LEAVE) and PARK in the red LOADING ZONE.

**TELEOP.** Finish the first TIP (the audience FLOWER and floor balls supply more). Stop launching. Fill FLOWERS with POLLEN.

**End.** At 1:00, take NECTAR in the LOADING ZONE, put one on top of each filled FLOWER, park. Whether POLLEN may go in before 1:00 is unsettled (score-36 against match-57); if not, all placing moves into the last minute.

## Geometry checks
Field values are sourced from `field.md`; CELL edge distances are read off a picture.

| Check | Result |
|---|---|
| Launch distance, ball exit to CELL opening centre | 47.3 (computed) |
| Speed for 65 deg to the opening centre (z 59.5) | 208 in/s = 5.3 m/s; arrives falling 13 deg; apex 60.0 (computed, no drag) |
| Speed error that still clears both edges by a POLLEN radius | +/-4.8 % (computed) |
| Distance error +/-3 | crosses the 14 opening at 6.1 to 7.4 up from the lower edge (computed) |
| Start size w x l x h | 16 x 17 x 17.2 in 18 x 18 x 18 (computed; limit sourced) |
| Raised size | 16 x 23.2 x 27 in 18 x 24 x 29 (computed; limit sourced) |
| Raised exit ball centre | s 19.7, z 23.3; flap underside clears backstop top 22.75 by about 0.5 (computed) |
| FLOWER ring centre under the drop | s 19.9; ring front edge s 17.5; chassis ends 15.5, channel floor at ring height 17.0 (computed, +/-0.5 assumed) |
| NECTAR in top ring | 4.0 - 3.6 = 0.2 a side (computed from sourced) |
| FLOWER bottom | fins must reach about 1.0 past the ring front; a 1.5 radius at axle z 3.5 reaches 1.47 at z 3.2 (computed, ball position assumed) |
| Rail length | 16.5 rail - 3.5 slider span = 13.0 travel for 12.7 needed (computed/assumed) |
| Lift load | 4 lb carriage (assumed), 0.75 spool radius: about 0.33 Nm at the spool (computed) |
| Holding limit | channel could fit 5 POLLEN; the 4 limit (match-51) relies on the sensor count (computed) |

## How it is built
**Printed** (PLA/PETG; TPU fins): channel, sprung floor, sliders, flap, V arms, mounts, funnel; about 1.2 kg (assumed).
**Owned** (`parts.csv`): motors, servo, wheels, extrusion, shafts, bearings, chain.
**To get** (needs price): cord, elastic, colour sensor, longer cables. Control Hub, power switch, fuse, wire and signs are required and not listed in `parts.csv`; confirm the team has them.

**Order:** 1) drive base; 2) fin roller and fixed channel on the bench, both ball sizes; 3) flywheel, launch from a stand-in mount; 4) flap and drop into a printed FLOWER top; 5) rails, sliders, lift; 6) V seat, sensor, wiring, software.

## Unproven, worst first
1. **Slow placing over the flap into a 4.0 ring**, above all NECTAR squeezed 1.0 at the flywheel. Test: bench flywheel and flap over a printed ring, 30 drops of each ball, vary speed.
2. **Pulling POLLEN out of a FLOWER bottom** with fins from the front; reach margin is under the field tolerance. Test: printed lower section, 4 stacked balls, hand-held roller on a drill.
3. **One channel for 2.8 and 3.6 balls at 65 deg**, including the lift from floor into the channel. Test: cardboard and one printed wheel shaft, both sizes, mixed order.
4. **Launch consistency** through a sprung floor, and drag on holed balls. Test: 40 POLLEN at a cardboard opening; record speed setting and hits.
5. **Cantilevered carriage with two motors on printed sliders** (binding, sag at the exit, cables). Test: rails and dummy weight, 100 cycles; measure exit droop.
6. **V seating by a driver backing in.** Test: drive base with a cardboard V, 20 approaches.
7. **One TIP may need more than one load** (`gaps.md` 1). Test: count on a real HIVE.
