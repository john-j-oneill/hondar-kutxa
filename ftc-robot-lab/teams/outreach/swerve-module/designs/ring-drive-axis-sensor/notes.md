# Notes

## Scripts (run in this order, from this folder)
gen.py (writes design.json, bodies.json), check_design.py, build.py (insertion paths, key access, full-tip gear size, set screws as they turn, each print in one piece), loads.py, sketch.py.

## Reasoning
- Ring as a compound gear: the jackshaft gear cannot sit at pod-pinion height because the pinion orbits through it.
- The ring's 6003 sits below the two frame bearings. That lets them come down to z 87, which shortens the neck's lever from 106 to 87; with a solid neck printed lying this takes it from 135 N to about 270 N.
- Belt straight from motor to ring (review's suggestion) cannot work here: the ring is at z 70 to 86, below the neck bearings. An upright 100 long motor with 10 floor gap has its output at z 116 or higher; shaft down, its body would end at z 186 or higher. The jackshaft carries the drive down.
- Right wheel bearing set out into the crown's bore: axle at 660 N drops to 160 MPa.
- The jack gear, jack pulley and motor pulley use set screws; the pod and crown pinions are captive.

## Open
- Neck margin over 250 N is small. A 6003's 17 bore fixes the neck size; more margin needs a shorter lever (no room found) or a stronger print material.
- Axle at a 1320 N springy peak: 321 MPa, above the low yield figure.
- No give for a 2.5 Nm snag.
- Frame ledge with 4 inserts is not designed; it must leave room under each flange and pass the dk_col columns.
- Plan 99.98 and floor gap 10.0: any bigger real plug or motor plate breaks them.
- Not modelled: gear teeth (build.py grows gear discs by a module), tension slots, horn screws, zip-tie points, wires past the plugs.
- check_design.py: no fault found. Its one warning is the pulley's clamp face on the upper neck bearing.
- build.py moves parts on straight legs and tries a straight 60 long key; hands and belt looping are not checked.
