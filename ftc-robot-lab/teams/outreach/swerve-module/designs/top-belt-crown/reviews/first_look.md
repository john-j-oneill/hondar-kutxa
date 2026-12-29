# First look: top-belt-crown

Solids swept in step order, gear tips against neighbours, hand formulae. Method and assumed inputs are in `../../first_look.md`. Strengths and preload are assumed, so loads in newtons are rough.

1. **Sideways at the floor: the lid-to-fork joint opens at about 110 N** (inserts pull out near 260 N). Screws 3 and 4 are both on y = 35.75, in line with the moment from a sideways force, so only the 16 mm deep posts resist it (joint 71 mm up). Fix: offset the two screws along y, or add a third.
2. **Two servo ear screws cannot be driven (steps 73 to 74 region, heads 16 and 17).** The servo gear is already on the spline and leaves 7.5 mm below them; no tilt up to 25 degrees clears. Fix: hang the servo first, fit the gear after (move steps 64 to 65 after 74).
3. **Servo gear tips run into the motor:** 0.5 mm overlap at nominal, so the motor cannot move the 2 mm inboard that the design allows for the belt (52 mm3 overlap there). Only the 0.6 mm outward travel is left. Fix: move the servo 1 mm from the motor, or trim the gear.
4. **Not held:** the central shaft and its pulley can lift (nothing stops them upward; the top 608 is only pressed, against J4), and no step tightens the motor's set screw on the stub. Fix: a lip or collar over the top 608 and pulley; add the step.
5. **660 N:** axle 188 MPa against 205 assumed low yield (377 at the 1,320 N peak). The 6003 sees 1,320 N of about 1,600 axial at the peak, on a 1 mm lip (12 MPa). Fix: shorten the unsupported axle by bringing the cheek seats to the bearings.
6. **2.5 Nm snag:** the powered servo gives first (0.80 Nm at the axis). A jolt that it cannot follow puts 44 MPa on the 22T pod gear teeth against 50. Fix: wider steering gears (7 to 10 mm) or a give.

Counts, same rule for all four: **94 pieces** (16 printed + 78; claimed 90, missing two cut shafts counted as stock and two motor leads) and **103 steps** (claimed 99: motor set screw, sensor zero, second motor lead, second horn screw).

**Verdict: fix.** Most likely failure: the fork works loose from the lid after sideways hits. Cheapest test: print lid and fork, screw them together, pull sideways at axle height with a spring scale.
