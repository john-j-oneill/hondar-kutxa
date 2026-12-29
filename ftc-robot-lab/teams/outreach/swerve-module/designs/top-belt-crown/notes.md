# Notes (designer only)

## Sketched two ways for the hardest job (fitting steering beside the belt and motor)
1. Servo shaft up in the x strip, gears: needs pod gear radius near 38 or a tiny servo gear (ratio 0.35). Fails: servo body at pod height must stand 37 from the axis, and the gear must stay in the square.
2. Servo shaft up with a 160 belt, 30:30: fits, but is not this layout.
3. Chosen: servo shaft down, above the gear plane, turned 45 degrees to run alongside the drive belt. Cost: servo sets the height (151.5).

## Rejected
- Spur 20:20 (k = 2, identical gears): side gear reaches 36.25, past the edge at axis 35.75. Axis 36.25 leaves no belt tension travel.
- Spur 22:16: faster (2.05 m/s) but k = 1.45 and worse steering under load.
- Steering 1:1 (22T servo gear): three identical gears and less play (pointing 2.48 against 2.65), but 0.346 s is within 4 % of the check's limit and a 50 rpm servo would fail by far.
- 65 wheel: 1.5 more crown clearance, but pod and sweep margins shrink; not tried as a full solid check.
- Radial screw for axle in a boss inside the crown ring: blocked wheel insertion.
- Pinion with its own journal: could not get between shelf and fork deck. Journal moved to the side spur.
- Bearings at +/-9 symmetric: axle 176 MPa at 660 N. Crown-side bearing moved into the crown recess.

## Worries
- Sensor mesh has backlash that only the play figure sees; a sprung or slotted sensor bearing would help, not drawn.
- 16 printed parts, 99 steps: a lot for a rookie. Pulleys, gears and journals carry 1 mm features.
- The neck screw and journal walls are the thinnest things here.
- Choice of motor at exactly the diagonal and 40:40 came from the layout text.
- check_design.py: does not look at assembly order (two blockers were found by hand and a script of mine). It draws the 6003 as one static ring, so the closest-gap warning is an insert in the rotating lid under the inner ring. Neither is a wrong verdict; nothing changed there.
