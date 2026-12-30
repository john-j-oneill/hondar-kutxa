# Notes

## Scripts (in this order, from this folder)
gen.py (writes design.json, bodies.json), check_design.py, build.py (insertion paths, key access, full-tip gear size, set screws as they turn, each print one piece, screw engagement, blind holes, both belt slides), loads.py, sketch.py.

## Reasoning
- Ring as a compound gear: the jackshaft gear cannot sit at pod-pinion height because the pinion orbits through it. A belt straight to the ring can't work: the motor's output is at z 125 or higher.
- The neck: a core shares by bending with the PETG whether or not they are bonded. A second or off-centre rod needs a shear bond to add more, so one central rod.
- The clamp pulley does four jobs: no free play, snag slip, holds the pod down, steering pulley. Magnet moved into the neck for that.
- Motor turned so a flat faces the pod: the pod and the motor's slide both fit.
- Flange 1 has a column each side of its screw because the motor left no room for one thick one.

## Open
- 350 N with a 1.3 factor: not reached (259; 305 if the steel is hard).
- Axle at 1320 N: 304 MPa, over the low yield figure. No way under 205 with a 5 hex and 608s in a 25 wheel: the lever is half a bearing plus half the socket.
- Clutch torque depends on friction and creep.
- 4 cables make 4 plugs. The encoder is not needed to steer or drive: leaving it off drops a piece, 2 steps and a plug, at the cost of wheel speed feedback.
- Frame ledge (4 inserts, 7 deep) not designed; it must clear the columns.
- Flange 1's walls round its screw are only 1.3 and 1.5 (the servo tabs on one side, the motor on the other); the other three have more.
- Margins: plan 0.1, floor 0.05, turning pod to motor about 1 (nominal), drive slide 0.8 past nominal.
- Hex socket depth in the motor output (6) is still assumed; the shaft length follows it.
- Not modelled: gear teeth (build.py grows gear discs by a module), slots as cut holes, horn screws, the neck's print flat, overhang angles, cable bend radius.
- Flat motor cables about 2.5 x 4.5 assumed (drawn so); the other two 4 square.
- check_design.py: no fault found. Its one warning is the ring bearing resting on the neck seat.
