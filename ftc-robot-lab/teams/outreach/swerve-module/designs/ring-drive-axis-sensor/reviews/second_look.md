# Second look: ring-drive-axis-sensor

Method and inputs: `../../second_look.md`.

**Earlier findings**
1. Neck 135 N: **fixed, barely**: 260 N (moment at the lower 6003's centre) to 275 N (its lower face), printed lying down. A 16.7 neck gives 250 to 265.
2. Neck pulley key: **fixed** (square socket, set screw). Horn screws at 3.0 Nm: **partly** (now four).
3. Crown pinion 36 MPa: **fixed** (30).
4. Spacer order, screws under belts, long screw: **fixed**.
5. Belt 60 N: **fixed** (30, just over 26). Pod pinion lift: **fixed** (0.5). Frame flanges: **fixed** as walls and lugs.
6. Axle: **worse**, 165 to 190 MPa (380 at the peak). Bearing housing: seat pressure at 250 N is low; hoop stress not analysed.
- Counts: **fixed** within one. The M3x6 count includes the motor's own set screw (75); steps 90 and 91 only lay cables (90).

**New**
- The neck has no margin for a stress raiser. The step from 19.5 to 16.9 sits below the bearings at about 40 MPa nominal; a factor of 1.3 there takes it over 50. Add a radius and test.
- The square socket holds both the steering and the magnet. Its play is not in the figures: a 0.2 fit left loose adds about 2.3 deg, over the D4 and D5 limits.
- The pod's weight still hangs on one set screw, and the ring still rides one 6003.
- The fork prints on its side with support under a neck bearing seat (check against P5 at CAD).

**Verdict: pass to the pull test.** Most likely failure: the neck. Cheapest test: the design's own, pull to 300 N.
