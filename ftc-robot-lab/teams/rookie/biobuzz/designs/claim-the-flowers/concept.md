# claim-the-flowers: tray on a four-bar

Marks: (s) sourced, (c) computed, (a) assumed. All sizes in inches.

## Changes after review
| Finding | What was done | Still open |
|---|---|---|
| Drive motors do not fit beside the tray (mechanism 1); the lift motor had the same fault | All 3 motors lie crosswise, stacked above the V, clear of the tray sweep (c); chains to the front wheels | Motor + gearbox length is in no file. Room is about 9.3 (c) |
| Tips forward on braking (mechanism 2, driving 4) | Front axle moved to x 15.5 and driven; rear omnis. Forward tip 0.55 g raised, 1.0 kg lifted; 0.47 at 1.8 kg (c from a masses). Spare arms printed | Lift durability |
| Height margin 0.15 (rules 1, driving 3) | Lip 23.5 to 23.2, upper tray pivot 4.0 to 3.7: top 28.2, margin 0.8 (c). Screw stops | Print play, wires |
| Lip catches the backstop (driving 3) | Rejected: the lip stops 2.9 short of the backstop (c). The ball bottom clears the ring by 1.0 (c; field +/-1, so a high FLOWER can touch) | Raise preset toward 23.5 on site (top 28.5) |
| POLLEN can fill the tray (rules, G407) | Tray floor replaced by two rails with a 3.05 slot: a POLLEN (2.65-2.95, a) cannot be lifted. 4 NECTAR fill the length | A POLLEN can still be herded in the lowered tray; the rear crossbar holds it until the driver backs out |
| Roller may not grip (mechanism 3) | Soft TPU flaps, 2.5 dia | Test |
| Ball hits rim; V may not seat; driver can't see (mechanism 4, driving 1) | V slides +/-0.5; 2 switches rumble the gamepad when both faces touch. The "0.2 a side" is the clean-pass gap: a slow ball further off touches the rim on a side that pushes it in (c, no bounce) | Drop test. Driver still can't see whether a FLOWER is full |
| Racking (mechanism 5) | Rear crossbar at 0.25-1.0, under the sweep; bridge split in two | Wobble test |
| Finger rides up (mechanism 6) | Narrow rounded finger, slotted servo mount | Test |
| Balls 2-4 may not roll (driving 5) | Not fixed. Rails make them roll slower | Test; more tilt costs height |
| Hand loading (rules 3) | Routine rewritten below | - |
| Switch, signs, servo specs (rules 4) | Switch REV-31-1387 (s); signs on both pod outer faces; REV-41-3334 2.1 A stall, 1.73 W at 6 V (search result, page not opened), limits 4 A and 8 W; motor REV-41-1291 (same) | Continuous mode |
| HIVE contact (rules, G417) | Route legs stay outside the frame footprint (c). Never drive under a HIVE | - |
| Early NECTAR (rules, G410) | "Place" locked until 60 s remain | - |
| 60 s is tight (driving 2) | Same plan, order reversed so the nearer FLOWERS come first and the last is near the zone | Timed test |
| 7 practices, not 5 (driving count) | Not fixed | Real risk against the 4-5 wish |

## What it does
In the last 60 s it takes up to 4 (s, match-51) of our NECTAR in the LOADING ZONE into a tray, lifts it to flower height, and drops one into the top of each of up to 4 FLOWERS. In AUTO it leaves the wall and parks in the LOADING ZONE. At the end it parks again.

## Sketch
[sketch.svg](sketch.svg)

## Mechanisms
| Mechanism | Job and how it works | Main size | Driven by |
|---|---|---|---|
| Drive | Two side pods, open in the middle, joined by the front bridge and rear crossbar. Front traction wheels chain driven 15T:15T, rear omnis | 17 wide, axles 13.5 apart (a); 90 mm wheels (s, kit list) | 2 motors |
| Tray | U channel: two walls, each with a floor rail, open 3.05 slot between. On the floor the balls rest on the tiles; lifting, the rails catch NECTAR under its sides. Short rear tabs stop NECTAR; POLLEN passes between. Nose 4 deg down | 4.0 inside, 4.3 outside, 15.5 long (a) | - |
| Roller | Soft TPU flaps over the mouth. In: feeds. Stopped: holds. Out: ejects. Squeezes a ball 1.2 on the floor, 0.5 lifted (c) | 2.5 dia, axis 3.65 above rail underside (a) | servo, continuous (mode needs check) |
| Escapement | Finger drops between ball 1 and ball 2 | about 4.6 behind the lip (c) | servo |
| Four-bar lift | Parallel arms each side, pointing back from two front towers, so the tray swings backward mid-lift. Hard stops at both ends | 14 arms, pivots 2.5 apart at 13.7 and 16.2 high, +/-55.6 deg (c) | 1 motor, chain to a cross shaft in the bridge, then 10T:40T to both sides |
| Counterbalance | Surgical tubing, towers to arms. Tuned so the unpowered tray still rests down (R102) | by hand | - |
| Funnel and V stop | Floor wings widen the mouth to 10. A V at 9-11 high seats on the FLOWER tube; 2 switches in its faces | tip at 17.5 from the rear (a) | - |

## Path of one NECTAR, and clearing a jam
1. The robot stops with its funnel short of the balls. The human releases one NECTAR on the LOADING ZONE tile (s, match-90, G427), at least 6 ahead of the funnel (a), and pulls the hand back over the wall. The human never touches the robot, the wall, or a ball already on the tiles (G425). Then the driver advances. Repeat.
2. Roller pulls it between the rails; earlier balls are pushed back. Jam: reverse, re-feed.
3. Tray lifts; rails take the balls off the tiles and they roll to the stopped roller. A POLLEN stays on the floor (c); back out to release it.
4. Finger drops behind ball 1. Jam: lift finger, pulse roller, retry.
5. Roller runs out; ball 1 rolls off the rails. Jam: pulse in, then out.
6. Ball falls about 1 into the 4.0 ring (c). On the rim or backstop: back off and bump forward, or leave it.
7. It settles on the staged POLLEN (s, match-10). A full FLOWER leaves it perched and unscored.

## One cycle
Driver: drives to the FLOWER, presses "up" on the way, noses in until the gamepad rumbles, presses "place", backs out. Software: lift preset, finger-roller-finger sequence, slow drive while raised, lock before 1:00.

## AUTO and end of match
- Setup: against the red wall outside the LOADING ZONE, 4 POLLEN on the tiles touching the outside of the pods (s, match-09), tray resting down and empty.
- AUTO: drive off the wall and into the LOADING ZONE, ending clear of the wall (LEAVE and PARK).
- TELEOP before 1:00: practise lines, stay clear. NECTAR from partner TIPS may be loaded early (s, match-87), not placed (s, match-57).
- At 1:00: load 4; visit left, audience, right, far FLOWERS; park. Route about 368 (c, approximate positions). Drop the last FLOWER if time is short, to keep PARK.

## Geometry checks (script)
| Check | Result |
|---|---|
| Start | 17 x 17.5 x 17.2, inside the 18 cube (c) |
| Longest, mid-lift | 21.7 of 24; width 17 of 18 (c) |
| Highest point | 28.2 of 29 (c) |
| Lip raised | 23.2; 1.0 short of ring centre (c) |
| Sweep | No tray, roller, servo box or ball point enters the crossbar, bridge, V or motors over the lift (c, 601 steps, motors 1.8 dia a) |
| Motor length room | about 9.3 between chain planes (c) |
| Side clearances | roller servo to 3.1 from centre (a), towers from 3.2 |
| Arm to arm gap | 0.5 at the steepest angle (c, 0.9 arms a) |
| Ball capture | Centre within 2.0 of ring centre is pushed inward (c, geometry only) |
| V stop | Flower edge of 2.4 radius (s) seats with its centre 1.0 past the V tips (c); tube shape assumed |
| Lift torque | about 3.5 N m at level for 1.0 kg, 6.3 for 1.8 kg (c from a); a quarter at the cross shaft, before tubing |

Motor torque, speed and length are in no file here: check the datasheet before anything is printed.

## How it's built
- Printed (about 3.2 kg with spares, a): pods in halves, towers, motor plates, split bridge, crossbar, arms in halves (356 mm; printer bed assumed 256 mm), tray walls in halves, roller, finger, funnel, V, mounts, signs.
- Bought: 3 motors (REV-41-1600), 2 servos (REV-41-3334), 4 wheels, sprockets, chain, hex shaft, 608 bearings, bolts, tubing, filament, 2 switches. Not in parts.csv: Control Hub (4 motor ports, 3 used), battery, main switch, Driver Station, gamepad.
- Cost: needs price. Nothing is checked against the $450 wish.
- Assembly, five 2 h practices (a; a reviewer counts 7), parts pre-printed: (1) pods, wheels, motors, chains; (2) towers, bridge, crossbar, electronics, drive it; (3) arms, tray, lift chain, hard stops, height and width check; (4) roller, finger, funnel, V, wiring; (5) tubing, presets, signs, place on a mock FLOWER.

## What's unproven, worst first
1. **Motor length and four FLOWERS in 60 s.** Hold a real HD Hex with UltraPlanetary to a 9.3 gap. Then: hand-driven base, 4 taped spots, HIVE-sized box, 10 timed runs.
2. **The drop.** V seating, rim contact, bounce, sight from 8 ft. Test: printed ring and backstop at 21.5 and +/-1, 30 drops.
3. **Slotted tray and roller.** Balls feeding, being picked up by the rails, rolling forward and releasing singly; holed balls may snag. Test: bench tray, level and tilted, 30 releases.
4. **Printed lift steadiness.** Twist, sway, two chain stages of slack. Test: towers, arms, weighted tray; brake hard, measure the lip.
5. **Scoring rules on the stack** (gaps 3 and 7). Ask in the Q&A.
