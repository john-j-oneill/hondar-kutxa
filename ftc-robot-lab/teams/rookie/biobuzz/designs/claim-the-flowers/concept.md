# claim-the-flowers: tray on a four-bar

Marks: (s) sourced, (c) computed, (a) assumed.

## What it does
In the last 60 s it takes up to 4 (s, match-51) of our NECTAR in the LOADING ZONE into a flat tray, lifts the tray to flower height, and drops one into the top of each of up to 4 FLOWERS. In AUTO it leaves the wall and parks in the LOADING ZONE. At the end it parks again.

## Sketch
[sketch.svg](sketch.svg)

## Mechanisms
| Mechanism | Job and how it works | Main size | Driven by |
|---|---|---|---|
| Drive | Two side pods, open in the middle. Rear traction wheels driven, front omnis | 15 wide x 13.5 long (a); 90 mm wheels (s, kit list) | 2 motors |
| Tray | Open U channel. Its thin floor sits on the tiles when down, so there is no transfer from intake to storage. Holds 4 NECTAR in a line, nose 4 deg down | 4.0 inside, 4.3 outside, 15.5 long (a) | - |
| Roller | Soft TPU roller over the tray mouth. In: feeds. Stopped: holds. Out: ejects | 1.5 dia, axis 4.0 above tray floor (a), 3.25 gap under it (c) | servo, continuous (mode needs check) |
| Escapement | Finger drops between ball 1 and ball 2 so only one leaves | 4.4 behind the lip (c) | servo |
| Four-bar lift | Parallel arms each side, pointing back from two front towers, so the tray swings **backward** mid-lift, away from the FLOWER. Hard stops at both ends | 14 arms, pivots 2.8 apart at 13.9 and 16.7 high, +/-56.7 deg (c) | 1 motor, cross shaft in the front bridge, #25 chain 10T:40T to both sides |
| Counterbalance | Surgical tubing from towers to arms | tuned by hand | - |
| Funnel and V stop | Floor wings widen the mouth to 10. A V at 9-11 high seats on the FLOWER tube and sets the distance | V mouth 8.0 (a), tip at 17.5 from the rear | - |

All sizes in inches.

## Path of one NECTAR, and clearing a jam
1. Human sets it on the LOADING ZONE tile in front of the funnel (s, match-90). Jam: back off and come again; a ball against a wing rolls free.
2. Robot drives onto it; roller pulls it onto the tray floor and it pushes earlier balls back. Jam: reverse roller, re-feed.
3. Tray lifts. Balls roll forward against the stopped roller. Jam: none expected; a POLLEN that got in is under the roller gap (2.8 in 3.25) and rolls out on lifting (c).
4. Finger drops behind ball 1. Jam: finger on top of a ball - lift finger, pulse roller, retry.
5. Roller runs out; ball 1 goes off the lip. Jam: pulse in, then out.
6. Ball falls about 2 into the 4.0 ring (s). Jam: ball on the rim or backstop - back off a little and bump forward, or leave it (not counted if outside the volume).
7. It settles on the staged POLLEN (s, match-10: 4 per FLOWER). A full FLOWER leaves it perched and unscored: check before dropping.

## One cycle
Driver: drives to the FLOWER, presses "up" on the way, noses in until the V stops the robot, presses "place", backs out. Software: lift preset, finger-roller-finger sequence, slow drive while raised. Loading: driver holds "intake" and nudges forward as balls are set down.

## AUTO and end of match
- Setup: against the red wall outside the LOADING ZONE, 4 POLLEN on the tiles touching the robot's sides (s, match-09), not in the tray.
- AUTO: drive off the wall and into the LOADING ZONE, ending clear of the wall (LEAVE and PARK).
- TELEOP before 1:00: practise lines, stay clear. NECTAR from partner TIPS may be loaded early (s, match-87), but not placed (s, match-57).
- At 1:00: load 4; visit far, right, audience, left FLOWERS; park. Route about 362 in (c, from approximate positions). The driver drops the last FLOWER if time is short, to keep PARK.

## Geometry checks (script)
| Check | Result |
|---|---|
| Start box | 15 x 17.5 x 17.2, inside 18 cube (c) |
| Longest, mid-lift | 21.8 of 24 (c); width 15 of 18 |
| Highest point | 28.7 of 29 (c). 0.3 margin |
| Lip when raised | 23.5 high; underside 1.9 above the ring, 0.6 above backstop top (c; field +/-1, s) |
| Lip position | 1.0 short of ring centre (c); backstop is 2.9 beyond the lip |
| Ball capture | A ball released low with its centre over the 2.0 radius touches the inner rim on a side that pushes it inward (c, geometry only; bounce not included). The 0.2 per side is the pass-through gap, not the aim tolerance |
| V stop | Flower edge of 2.4 radius (s) seats with its centre 1.0 past the V tips (c); flower tube shape assumed |
| Tray sweep | No tray or roller point enters the bridge or V over the whole lift (c, 601 steps) |
| Arm to arm gap | 0.64 at the steepest angle (c, 0.9 wide arms a) |
| Lift torque | about 3.5 N m at level for 1.0 kg lifted (c from a); 0.9 at the cross shaft before counterbalance |
| Tipping | Raised, tips forward above about 0.4 g braking (c from assumed masses) |

Motor torque and speed, and servo 8 W / 4 A limits (robot-86, 87), are in no file here: check datasheets.

## How it's built
- Printed (about 2.6 kg, a): pod frames in halves, towers, bridge, arms in halves (356 mm long; printer bed assumed 256 mm), tray in halves, roller, finger, funnel, V, mounts, signs.
- Bought: 3 motors, 2 servos, 4 wheels, sprockets, chain, hex shaft (REV kit part numbers, prices needed), 608 bearings, bolts, tubing, filament. Control hub, battery and switch are not in parts.csv.
- Cost: needs price. Nothing here is checked against the $450 wish.
- Assembly, five 2 h practices (a), parts pre-printed: (1) pods, motors, wheels; (2) towers, bridge, electronics, drive it; (3) arms, tray, chain, hard stops, height and width check; (4) roller, finger, funnel, V, wiring; (5) tubing, lift presets, place on a mock FLOWER.

## What's unproven, worst first
1. **Four FLOWERS in 60 s with a rookie driver**, three of them across the field with the HIVE in the sight line. Test: hand-driven drive base, 4 taped flower spots, time 10 runs.
2. **Printed four-bar holding the tray steady at 23.5.** Twist, sway, chain slack, and pods joined by only one bridge (the tray sweep blocks any other). Test: build towers, one bridge, arms and a weighted tray; measure lip wobble.
3. **Lining up in a tank drive.** The V is shallow and may stop the robot without centring it; aim needs about +/-1.5 (a). Test: printed ring at 21.5, V on a box, 20 approaches.
4. **Ball leaving the lip and staying in.** Test: tray end at 23.5 over a printed ring and backstop, 30 drops with real NECTAR.
5. **One-at-a-time release** with soft, uneven balls. Test: tray, roller and finger on a bench, 30 releases.
6. **Scoring rules on the stack** (staged POLLEN counting, capping by the opponent; gaps 3 and 7). Ask in the Q&A.
