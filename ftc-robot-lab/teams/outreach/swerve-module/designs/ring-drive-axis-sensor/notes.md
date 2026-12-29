# Notes

## Reasoning
- Ring as a compound gear: small lower teeth for the pod pinion (k above 1), large upper gear above the pod where its size is free. The jackshaft gear cannot sit at pod-pinion height because the pinion orbits through it.
- A ring riding a 6003 around the neck at pinion height would need R >= 21, pushing the side shaft outside 37 mm. Hence the bearing sits in the upper gear.
- No pod cap: the second side-shaft bearing is below the crown pinion, in the right arm. This removed a part and let the ring go on from above.
- Pod pinion has no screw: it is captive under the ring.

## Rejected
- 5:1 cartridge (1.18 m/s, too slow). 3:1 works (2.14) but little torque.
- Servo 30T (1:1.0): 0.346 s, no margin; flange screw clash. 40T: 0.295 s but holds_full_push fails (needs k 1.53).
- Wheel 60 or 62: crown below 10 mm floor gap. 65 passes.
- Belt straight from motor to the ring would drop the jackshaft, its two 608s and two gears/pulleys, but it is a different layout. Worth the coach knowing.

## Worries
- Part count and assembly steps are high; four set screws; the mid-print bearing.
- Height 151.6, a little over "about 150".
- Plan is exactly 100. A real motor plate or plug bigger than modelled breaks it.
- The checker samples clashes every 15 degrees; a corner of the right arm once passed it while overlapping the motor between samples. I checked every 4 degrees with my own script. It also does not sweep rotating set screws on gears; checked by radius by hand.
- Generator script: scratch folder gen.py (not kept in the repo).
