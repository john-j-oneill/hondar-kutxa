# tip-then-flowers: drive coach review

These are opinions from judgment, not measurements. Worst first.

**1. The shot (test it).** One wheel, one fixed hood, one speed for 28 to 40 in, and the concept's own window is about +/-1.9% on assumed drag. Holed, dented balls and a sagging battery vary more than a speed loop can see. From the station: the light says ready, one ball drops in, the next hits the lip, and the HIVE does not TIP. *Test:* the step 1 rig, 40 worn balls at 28, 34 and 40 in, fresh and low battery.

**2. Feeding from the pile after a TIP (test it).** The first TIP dumps the 3 staged NECTAR in among the POLLEN you are about to collect. NECTAR meets a 3.2 in mouth under a spinning roller. Two POLLEN arriving together can arch where 11.5 in narrows to 3.3. The 4th ball only fits under the roller, so a nervous driver in a pile is likely to grab a 5th (G407). The open-topped funnel and claw lane can also catch spill (G409). Reverse should clear it, but it spits the load out. *Test:* cardboard funnel and roller, 50 pickups from a mixed pile.

**3. The last-60-s NECTAR run (hunch).** The driver backs jaws with about 1 in of room per side onto a ball he can barely see behind the robot, crosses the field, backs onto a FLOWER with the arm up, does it again, then parks. Five degrees off at pickup means a missed or nudged NECTAR and a second approach. In traffic, expect one FLOWER or none, or a missed PARK. *Test:* jaws on a driven base, 20 full trips against a 60 s clock from the real station spot.

**4. The claw hangs out the back (confident it gets hit, hunch that it breaks).** It sits 3.8 in behind the frame at floor height, on a long cranked arm driven by plastic gears on a Core Hex. An opponent or wall hits it first. Spare printed jaws are a quick swap; stripped gears or a bent arm are a bad queue. Ask for a bumper or a stow inside the frame.

**5. Three weeks and a dead fire button (hunch).** To score once: roller, funnel, ramp, gate, wheel at speed, tag seen, heading turned, distance in band. If any check fails, the driver holds fire and nothing happens. The distance is by hand, and the up CELL changes sides each TIP. The students will spend their time on wheel speed, tags and packaging two lanes into 17 in. The claw is a second robot bolted on for one minute of play. *Fix:* show which check is failing (light or rumble), and give a no-camera fire override.

## Counts and scores (before the scoring share)

**C5: powered functions** for the main scoring action (POLLEN into the CELL)

| # | Function |
|---|---|
| 1 | Intake roller and ramp rollers (one motor) |
| 2 | Gate servo |
| 3 | Launch wheel |

3 functions gives 3. Stuck places the drivers can't clear from the station: mouth, funnel and ramp (reverse roller), gate (reverse), hood (reverse wheel), jaws (open, drive). None certain, so take off 0. A loose ball lodged in the claw lane is a risk, not counted. **C5 = 3.** (If the claw arm and jaws counted as main action: 5 functions, C5 = 1.)

**C6: kinds of hand line-up**

| # | Line-up |
|---|---|
| 1 | Stopping in the 28 to 40 in band to shoot (heading is by webcam, distance by hand) |
| 2 | Collecting loose POLLEN (TILES, GARDEN) |
| 3 | Collecting from a fixed spot (NECTAR with the claw in the LOADING ZONE; FLOWER bottom is the same kind) |
| 4 | Placing into the FLOWER top |

4 kinds gives 2. The 1 in test: claw pickup is about +/-1.0 in, not closer than 1. The FLOWER drop is 0.2 in per side to fall clean, but the concept assumes it rolls in while the ball centre is inside the ring, and the backstop guides depth. So take off 0. **C6 = 2.** (This rests on that roll-in assumption and on the jaws really giving 1 in.)

**C7: new things**

| Group | Items | Count |
|---|---|---|
| Moving assemblies | intake and ramp; gate; launcher; claw arm; claw jaws | 5 |
| Sensor software | wheel speed control (encoder); AprilTag aim; ball count; field-centric drive (IMU); arm presets (encoder); AUTO drive (encoders, assumed) | 6 |
| Bought kinds not in parts.csv | mecanum wheels; webcam; count sensors (hubs, switch, wire excluded) | 3 |

14 gives **C7 = 0.** (If only camera and count sensors counted as sensor software: 10, C7 = 1. Use the same rule for every concept.)

**Scores:** C5 = 3, C6 = 2, C7 = 0 (before the scoring share)

- **Verdict:** fix
- **What dies first:** the shot's repeatability, seen as balls clipping the lip while the HIVE stays put.
- **What I'd steal from this:** the wide 28 to 42 in shooting band at one speed, with software handling heading, so the driver only has to get roughly there.
