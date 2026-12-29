# First look: motor-on-axis

Solids swept in step order, gear tips against neighbours, hand formulae. Method and assumed inputs are in `../../first_look.md`. Strengths and preload are assumed, so loads in newtons are rough. Height 227 mm against S8's about 150 (a Should, already flagged by the check).

1. **660 N up: the +y leg's struts break.** Two 4.5 x 4 mm struts sit 7.5 mm outboard of the axle reaction: about 103 MPa (62 if the reaction is mid-socket) against 50. The axle is 228 MPa against 205 assumed low yield (457 at the 1,320 N peak). Fix: struts 8 mm thick (about 26 MPa; there is room to y = 75), and arms closer to the wheel bearings.
2. **Step 27: the +y wheel 608 cannot go in.** It is 22 mm and the printed crown's bore is 16 mm. Fix: open the crown bore to 22 mm.
3. **The crown pinion is not held downward.** No screw or lip stops it, or the side shaft in it, sliding down. Fix: an M3 set screw as a flat-seat clamp, or a floor under the shaft end.
4. **Sideways at the floor: the -y leg joint opens at about 150 N** (two screws in line with the moment); the legs reach 50 MPa at 155 to 165 N and the neck 30 MPa at 180 N. Fix: second screw per leg at another height, with the strut change.
5. **2.5 Nm snag:** the servo gives first (0.74 Nm at the axis). In a jolt the neck gear teeth see 46 MPa against 50 and the printed spline socket 3.3 Nm. The clamp bolt and nylock sit inside the neck gear: the bolt and key need a channel through the tooth ring, not drawn, in a 6 mm gear that turns past both mating gears. Fix: clamp on a hub below the teeth.
6. **Crown pinion teeth 33 MPa at stall,** 31 at slip, against 50 assumed. Fix: wider teeth.

Counts, same rule for all four: **82 pieces** (18 printed + 64; claimed 76: two more cut shafts, four frame screws) and **88 steps** (claimed 84: four frame screws).

**Verdict: fix.** Most likely failure: the +y leg cracks on a drop. Cheapest test: print the two legs, put the axle through and load it to 660 N.
