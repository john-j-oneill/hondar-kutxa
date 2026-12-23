# Drive coach review: one-tip-flowers

These are opinions from judgment. Nothing here was built or tested.

The launch position is good. Bumpers on the wall set distance and heading, and the CELL is 20 wide for a 2.8 ball, so a driver a few inches off sideways should still hit. My worries are inside the robot and at the FLOWER.

## Objections, worst first

**1. The first ball waits against the wheel that launches it. (hunch)**
- What happens: it rests on the stopped flywheel. On "fire" the wheel spins up with the ball already touching it. One motor drives both roller and conveyor, and nothing gates or senses the ball at the exit.
- When: the first shot of every load, and every "one ball per press" at a FLOWER.
- What the drivers see: a dribbled first shot, then a press that feeds nothing or two balls.
- Test (under 1 h): drill-driven wheel against a board, ball resting on it, start the drill, 20 tries. Then step balls in with a hand crank and count singles.

**2. Placing is a long chain on a lifted, cantilevered carriage. (test it)**
- What happens: lift, flap, V seat, slow flywheel and feed must all be right. The flap clears the backstop by about 0.5, but the field tolerance is +/-1, so droop or a tall FLOWER stops the robot short. A NECTAR has 0.2 a side in the ring. The omni rear lets an opponent swing the tail off the ring. A hit while raised lands on printed sliders.
- When: every FLOWER trip.
- What the drivers see: V touching but not seated, balls dropping behind the ring, lift stuck part-way. This is my guess for the three weeks of fixing, and the sliders are not a few-minute repair without spares.
- Test: cardboard flap on a stick at 22.75 to 23.75 over a mock ring and backstop; drop 30 balls of each size.

**3. The GARDEN pickup does not work as written. (confident, from the concept's dimensions)**
- What happens: a 9 roller centred on a 16 robot starts 3.5 in from the robot's side. A POLLEN against the wall reaches only 2.8 from it. Driving along the wall, the intake misses every one.
- When: AUTO's second volley, and in driver control.
- What you see: the robot slides past the line of balls, or has to turn in nose-first and back out. That costs time the AUTO plan says it has only "if time allows". 4 pre-loads plus these 4 is also only the middle estimate for the first TIP.

**4. The robot's memory of what it holds will be wrong. (hunch)**
- What happens: one colour sensor at the mouth counts holed balls. Two arrive together, or the driver reverses to clear a jam, and the count and colour order are lost.
- When: scrambles, and the last minute.
- What you see: a fifth ball aboard, or NECTAR going out when the driver expected POLLEN, which before 1:00 is a MAJOR FOUL (G410). Nobody can see into the channel from the drive station.
- Test: sensor on a ramp; 50 balls, including pairs and back-and-forth passes.

**5. Two sizes, one sprung floor, one channel. (test it)**
- What happens: two POLLEN arch across the 3.9 funnel mouth. A NECTAR (0.15 a side) pushes the floor down, so a POLLEN next to it may lose the flap wheels and stall or roll back.
- What you see: motor running, nothing coming out. Reverse should usually clear it.
- Test: cardboard channel at 65 degrees, one driven shaft, 30 mixed feeds with a dented ball.

## Counts

### C5: reliability

| Item | Powered function |
|---|---|
| 1 | Intake roller and conveyor (one motor, counted once) |
| 2 | Flywheel |
| 3 | Carriage lift |
| 4 | Exit flap servo |

4 functions: starting score 2. The main action counted is FLOWER placing plus launching. Launching alone would not need the lift.

| Place a ball could stick | Clearable from the station? |
|---|---|
| Funnel and channel | Yes, reverse |
| Flywheel nip | Yes, lower and reverse |
| Flap trough or FLOWER top | Yes, raise flap, run forward, drive off |
| Dropped ball under the raised carriage | Probably, by moving the robot (my judgment; check in CAD) |

Places not clearable: 0. **C5 before share: 2**

### C6: driving difficulty

| Line-up | Guide |
|---|---|
| 1. Launch spot on the audience wall | Wall; sideways by eye |
| 2. Collect loose balls (TILES, GARDEN, NECTAR from the LOADING ZONE) | Funnel |
| 3. Collect from a FLOWER bottom | Nose into FLOWER; sideways by eye |
| 4. Place into a FLOWER top | V seat |

4 kinds: starting score 2. I did not take off 1: the V guides placing. FLOWER-bottom pickup has no sideways guide, but I can't show it needs better than 1 in. **C6 before share: 2**

### C7: can this team build it

| Group | Items | Count |
|---|---|---|
| Moving assemblies | fin roller arm; conveyor with sprung floor; flywheel; exit flap; lift | 5 |
| Sensor software | flywheel velocity hold; lift presets by encoder; colour count and reject; AUTO by encoders and IMU | 4 |
| Bought, not in `parts.csv` | cord; elastic bands; colour sensor (cables excluded as wiring) | 3 |

12 new things: **C7 before share: 0.** If the two built-in-encoder features did not count, it would be 10 and score 1. I counted them because they rely on a sensor.

## Scorecard scores (before the scoring share)

**C5: 2. C6: 2. C7: 0.**

- **Verdict:** fix
- **What dies first:** the hand-off into the flywheel, where a ball sits on a stopped wheel with nothing to gate it, so shots and single feeds come out uneven.
- **What I'd steal from this:** launching with the bumpers squared on the audience wall, which needs no aiming.
