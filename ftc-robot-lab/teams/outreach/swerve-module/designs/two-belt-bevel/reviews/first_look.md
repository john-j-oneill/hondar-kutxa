# First look: two-belt-bevel

Solids swept in step order, gear tips against neighbours, hand formulae. Method and assumed inputs are in `../../first_look.md`. Strengths and preload are assumed, so loads in newtons are rough.

1. **It cannot be assembled as ordered, three places.** (a) Step 29: the outer wheel 608 (22 mm) has to pass the printed pulley's 16 mm bore; the wheel web (18 mm) closes the other side. Fix: drop the bearing in at a print pause (a 22 mm bore would leave about 0.7 mm under the pulley teeth). (b) Step 65: the follower gear, hung under the mid plate, cannot pass the 6003 already on the neck (105 mm3 overlap). Fix: seat the 6003 in the mid plate from below first, then lower both. (c) Step 45: the pod idler's M3x16 head ends 1 mm from the wheel face; it cannot go in past the wheel, and no key reaches it to hold it. Fix: move the idler about 8 mm up, above the tyre.
2. **Pod belt pull 80 N at motor stall, 71 N at wheel slip,** against about 26 N working and 75 N quoted maximum, and its tensioner is the screw in 1c. No small change reaches 26 N; bigger spool pulley and less reduction before it would lower it.
3. **Sideways at the floor: the plate-to-head joint opens at about 120 N** (two screws per plate, both at z 105, about 4.5 mm of lever), the 17 mm neck reaches 30 MPa at 125 N, the 4 mm plates 50 MPa at about 135 N. Fix: a second screw lower or higher in each plate, thicker plates at the top.
4. **Sensor gear rubs the 6003:** its top face (r 16) covers the outer ring, and ground load pushes it up there. Fix: a 0.5 mm boss so only the inner ring is touched.
5. **2.5 Nm snag:** the servo gives first (0.85 Nm at the axis). In a jolt the steering belt sees 300 N on the 26T pulley and the printed spline pulley 2.9 Nm: expect a skipped belt or stripped spline. Fix: bolt the pulley to the horn; bigger pulleys.
6. **660 N:** holds at the static load (axle 165 MPa against 205; plate B 34 of 50), not at the 1,320 N peak (330; 68).

Counts, same rule for all four: **102 pieces** (18 printed + 84; claimed 95: a seventh 608, three frame screws, three cables) and **110 steps** (claimed 106: three frame screws, second motor lead), plus one pause for fix 1a.

**Verdict: fix.** Most likely failure: the pod belt skips teeth. Cheapest test: print wheel pulley, spool and plates, hang the belt's 70 to 80 N on the wheel and watch for jumping.
