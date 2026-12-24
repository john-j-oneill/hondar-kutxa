# Concept: one-tip-flowers (competitive team)

## What it does
It launches POLLEN from in front of the audience-side wall into the red up CELL until the first TIP. It then collects from the TILES, GARDEN and FLOWER bottoms and feeds balls into FLOWER tops, with NECTAR in the last 60 s (match-57, sourced). One channel holds up to 4 balls first-in first-out, and the same exit both launches and places.

## Sketch
`sketch.svg`: side and top view, 10 px per inch. s = inches back from the chassis front face, z = height above the TILES. "Left" is the robot's left.

## Changes after review

| Finding | What changed | Still open |
|---|---|---|
| Rules 1, drive 1: a fifth ball fits; first ball waits on the wheel | New feed gate (1 servo) holds ball 1 short of the flywheel, 9.5 along the path from the roller. A fifth POLLEN's centre is 1.7 ahead of the roller, so it cannot ride up | It can touch the fins at the mouth; test. Only 3 NECTAR fit fully |
| Rules 2: not enough motor ports | Expansion Hub (owned, brief-12) added | - |
| Rules 3: physical stops | Lift stop blocks at both ends, intake arm stops at axle z 2.8 and 4.2, flywheel arm stops | Draw in CAD |
| Rules 4: flap "up" not drawn | Flap now turns 90 deg about the exit lip, stowing below the launch path. Every position stays inside one 3.9 radius circle: top 17.4 low, 27.1 raised | - |
| Mech 1: fins miss a POLLEN in the FLOWER (correct; 0.29 short) | Fin radius 2.0, axle stop z 2.8: 0.62 overlap (computed) | Pull force; test |
| Mech 2: sprung floor hits the FLOWER | Sprung floor removed. Floor is rigid; flap wheels flex, and the flywheel is on a sprung arm | - |
| Mech 3: flywheel grip and stall | Sprung arm, preloaded to about 0.35 squeeze on both sizes (0.8 travel). 3:1 cartridge and 45:30 gears: about 3000 rpm free for 2240 needed (assumed motor data) | Spring force, stall at placing speed; test |
| Mech 4: two sizes land apart | V trough in the flap. Seat is set for NECTAR; POLLEN lands about 0.4 further, within its 0.6 (computed) | Margin 0.2; drop tests |
| Mech 5: lift may hang | Pull-down cord on the same spool | Binding; test |
| Mech 6: hand-over not drawn | Drawn with true-size balls. Roller and 3 shafts leave no undriven gap for either size (computed, 2.0 flap wheel assumed) | Entry at 65 deg; test |
| Drive 2: placing chain, backstop margin | Flap now clears the backstop by 1.15; spare sliders printed | Tail can be pushed off the ring |
| Drive 3: GARDEN missed (correct) | Channel and intake moved 3.4 left; roller reaches 0.1 from the left side. Front wheels moved back to s 5.3 | Funnel may stall a ball; test |
| Drive 4: memory of the load | Second colour sensor at the gate reads the ball about to leave; the G410 lockout needs no memory | Mouth count can still be wrong (G407) |
| Drive 5: arching, two sizes | Sprung floor gone, so no ball loses the wheels | Two balls can arch at the funnel; reverse; test |
| Rules table: G403/G404, G405, G418, signs, cables | All actuators stop on time; lower before ejecting; no bottom pickup from a FLOWER holding NECTAR; two sign plates, left and right; 18 AWG motor extensions (R609) | Servo and motor data rest on search results, not opened pages |

## Mechanisms

| Mechanism | Job and how it works | Main dimensions | Drive |
|---|---|---|---|
| Drive | Tank. Traction front, omni rear, so the rear swings to seat on a FLOWER | 16 wide, chassis 15.5 long, front U open under the ramp; wheel centres s 5.3 and 13.5 | 4 motors |
| Fin roller | TPU fins on a floating arm. Takes floor balls; 2.5 wide centre fins (r 2.0) reach into a FLOWER bottom, sides r 1.25. Funnel 9 to 3.9 | axle s 0.5, z 2.8 to 4.2 | conveyor motor, chain via arm pivot |
| Conveyor | Rigid floor below, 3 flap-wheel shafts above | 65 deg, 3.9 wide; shafts 3.45 above the floor | 1 motor, chain |
| Feed gate | Finger from above, between the flap wheels, holds the lead ball | ball centre s 5.4, z 9.1 | 1 servo |
| Flywheel | 90 mm grip wheel above the channel on a sprung arm that pivots on its drive gear | gap 2.45 at the stop, to 3.25; ball leaves at s 7.7, z 14.1 | 1 motor, 3:1, 45:30 gears |
| Exit flap | Curved trough, V floor, radius 3.8 about the lip, on one arm each side. Placing: turns a slow ball over and down. Launching: turned 90 deg down behind the lip | turns the ball 145 deg | 1 servo at the lip |
| Lift | Channel, intake, gate, flywheel and flap slide up and back on 2 rails 6.5 apart. Cords both ways, stop blocks | rails 420 mm at 50 deg; travel 12.7 = 9.7 up, 8.2 back | 1 motor, about 20:1 (assumed) |
| V arms | Two arms at 90 deg, apex left open, seat on the FLOWER top ring (match-65, match-72) | z 21.2 raised; y +/-1.2 to +/-2.8 from the channel line | on carriage |

7 motors (cap 8), 2 servos (cap 8). 5 motor ports: Control Hub 4, Expansion Hub 1. Hubs, battery and switch on the right side of the deck.

## Path of a ball, and clearing jams

| Step | Path | Driver clears a jam by |
|---|---|---|
| 1 | Floor, or FLOWER lower ring, to fin roller; mouth sensor counts | Hold reverse; back off and retry |
| 2 | Up the conveyor to the closed gate; others queue behind | Reverse: everything leaves by the front |
| 3 | Gate opens; shaft 3 hands the ball to the flywheel | Lower carriage, reverse conveyor and flywheel together |
| 4a | Carriage down, flap stowed: flies to the CELL | Missed balls land on the field |
| 4b | Carriage up, flap placing: over and down into the ring | Lower, turn away from the FLOWER, eject |

The floor has a hatch to take balls out by hand, without power (robot-41).

## One scoring cycle
**Launch.** Driver: front bumpers on the audience wall with the channel line at x = -12.75 (robot centre x = -16.15), press fire. Software: holds flywheel speed, opens the gate once per ball.

**Collect.** Driver: drives onto balls, noses into a FLOWER bottom, or runs westward along the audience wall with the left side near it through the GARDEN (ball reached up to 1.3 off the wall, computed). Software: runs the roller, stops at 4, reverses on opponent NECTAR (match-54).

**Place.** Driver: turns, presses "up", backs into the FLOWER until the V arms seat, presses feed once per ball, drives forward, presses "down". Software: sets the flap, then lifts; low wheel speed; keeps the gate shut on NECTAR before 1:00.

**Order.** First-in first-out. The first NECTAR put into a FLOWER is its bottom one and the last its top one (score-38, score-39), so load in the order wanted.

## AUTO and end of match
**AUTO.** 4 pre-loads in the channel; start front to the audience wall. Launch 4. If time allows, collect the 4 red GARDEN POLLEN, return and launch. Drive clear of the wall (LEAVE) and PARK in the red LOADING ZONE.

**TELEOP.** Finish the first TIP. Stop launching. Fill FLOWERS with POLLEN.

**End.** At 1:00, take NECTAR in the LOADING ZONE, put one on top of each filled FLOWER, park. Whether POLLEN may go in before 1:00 is unsettled (score-36 against match-57); if not, all placing moves into the last minute.

## Geometry checks
Field values are sourced from `field.md`; CELL edge distances are read off a picture. Robot values are computed from assumed dimensions.

| Check | Result |
|---|---|
| Launch: distance 47.3, 65 deg | 208 in/s; arrives falling 13 deg (no drag) |
| Speed error that clears both edges | +/-4.8 %; distance +/-3 also clears |
| Start w x l x h | 16 x 17 x 17.4 in 18 cube |
| Largest | 16 x 22.6 x 27.1 in 18 x 24 x 29 |
| Holding | 4 POLLEN centres at 9.5, 6.7, 3.9, 1.1 along the path from the roller; a fifth at -1.7 |
| Drop into FLOWER, ring centre s 19.45 | NECTAR 19.45 (0.2 a side), POLLEN 19.85 (0.6 a side) |
| FLOWER clearance, raised | ring front s 17.05, chassis ends 15.5, channel floor at ring height 16.65 (+/-0.5 assumed) |
| Flap over backstop | 23.9 against 22.75 |
| FLOWER bottom | POLLEN rests on the TILE, centre z 1.4; fins overlap it 0.62 |
| Rails | 3.5 slider span + 12.7 travel = 16.2 of 16.5 |
| Lift load | 4 lb (assumed), 0.75 spool: about 0.33 Nm |

## How it is built
**Printed** (PLA/PETG; TPU fins): channel and floor, sliders, stops, flap, gate, V arms, mounts, funnel, sign plates; about 1.3 kg (assumed).
**Owned** (`parts.csv`, brief): motors, servos, wheels, extrusion, shafts, gears, bearings, chain, Expansion Hub.
**To get** (needs price): cord, springs, 2 colour sensors, longer cables. Control Hub, power switch, fuse and wire are required and not listed; confirm the team has them.

**Order:** 1) drive base; 2) fin roller, conveyor and gate on the bench, both sizes; 3) flywheel arm, launch from a stand; 4) flap and drop into a printed FLOWER top; 5) rails, sliders, lift; 6) V arms, sensors, wiring, software.

## Unproven, worst first
1. **Slow placing over the flap into a 4.0 ring**, above all NECTAR (0.2 a side). Test: bench flywheel and flap over a printed ring, 30 drops of each size, vary speed and seat distance.
2. **Pulling POLLEN out of a FLOWER bottom.** Test: printed lower section, 4 stacked balls, fin roller on a drill at z 2.8.
3. **Floor into a 65 deg channel, two sizes, gate release.** Test: cardboard channel, one driven shaft, 30 mixed feeds; 20 single releases.
4. **Launch consistency** with a sprung wheel and holed balls. Test: 40 POLLEN at a cardboard opening.
5. **Cantilevered carriage on printed sliders** (binding, sag). Test: rails and dummy weight, 100 cycles.
6. **Holding 4:** drive up to loose balls with 4 aboard; see whether a fifth is dragged.
7. **V seating backing in**, with an opponent pushing the tail. Test: drive base with a cardboard V, 20 approaches.
8. **One TIP may need more than one load** (`gaps.md` 1). Test: count on a real HIVE.
