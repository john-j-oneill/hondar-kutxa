# notes (second round)

- Finding 1a: 44T pulley has a 22 bore, so bearing B drops in from its face; no pause. Its wall is 1.9 mm under the teeth; it also carries the bearing, so print-test it.
- Finding 1b/1c: 6003 goes into the mid plate first; idler is a pin above the tyre with the screw from outside. Both confirmed by assemble.py.
- Finding 2: only 10% off the pull. 160 belt limits the pulley: 24:48 puts the crown into the tyre. 200 belt raises the pod about 17 mm. Left as is, with the number.
- Finding 3: plates 4 -> 8, both plates and bridge one print, two tie screws, disc on top. The neck cannot carry F x 118 in PETG at any sensible size through a 17 bore, hence the disc.
- Rejected: a second lip under the disc (only a 4.5 mm strip at the outer edges); plates separate with flanges (8 screws); one 6003 alone.
- Without the tie screws the plates would reach 50 MPa at about 320 N with no corner factor, so the ties stay.
- Pieces went up (102 by the reviewer's count, 113 now): bushes, cover, ties, pulley screws, steering pulley, top ring, horn parts, washers, four frame screws. Saved: two sensor board screws and inserts, one bearing retainer merged into the sensor holder.
- loads.py is hand formulae, not a stress analysis. The portal sum treats the tie as rigid and the axle as not there.
- D10: the spool still carries torque through print between crown and pulley.
- J6: the grub screws' tips still pass their inserts by 0.3.
- Disc gap tolerance: a printed 0.25 gap between two large faces may need a shim coupon (P10). Flatness of the mid plate underside matters.
- check_design.py: no fault found. It does not check loads or build order.
