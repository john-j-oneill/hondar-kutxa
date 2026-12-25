# Notes (not for reviewers)

## Round after review
Choice: drop LEVEL 3. The tilt stage was near stall (checked: 57 N at about 12.5 in is about 16 Nm), its teeth overloaded, the hooks level with the rung and the whole thing sensitive to 1 in of CoM. LEVEL 2 costs 15 points against LEVEL 3 and matters for ascent tie-breaks, but the team gets a climb it can finish. The drive review quoted 141.5 vs 139.9 from a model; I did not open or check that.
Removed: tilt motor, 228:1 gears, ratchet, AprilTags, high-rung step.
Added: bucket tip/level servo (old design inverted the bucket mid-swing; no reviewer caught it), hook hinge and release servo, bumpers with switches, camera on the claw carriage, rack drop.

## Options weighed
- Keep tilt, add 3:1 stage: fixes stall only; fragility stays.
- Hooks fixed (no hinge): they would hit the HIGH BASKET while the lift rises with the robot docked.
- Latch heights 6.5 to 13 in: lower gives more floor and barrier clearance, more tilt. Chose 7.
- Rear axle moved from 2 to 3 in: less barrier contact during the pull.
- Hook load on a vertical hinge so no servo or catch carries it.
- Roller intake: still the fallback if the claw fails the box test.
- Fixed camera on a mast: parallax of about 1.8 in on stacked pieces, so it rides on the claw carriage.

## Scripts (scratch, side view only)
geom2.py (masses, body outline, hang pose), climb3.py (pull path), basket.py (bucket move), svg.py (sketch). No friction, swing, flex, belt stretch or 3D.
Masses (kg; u forward, v up): frame+drive 4.6 (7, 2.2); battery 0.6 (9, 3); hubs etc 0.9 (7, 5); lift motors 1.0 (4, 2); slides 1.6 (4, 8.8); carriage etc 0.6 (5.5, 8); extension+claw 1.4 (9.5, 7.5); latches, bumpers 0.4 (-0.5, 7).

## Worries
- Width: wheels to 16, latches at +/-7.5 behind rear wheels, slides at +/-5, rails +/-3.2, fork +/-2.5 (0.4 in inside the rails), bucket 4.2. Tight; no 3D check.
- Lift motors behind the cross shaft at about u 2.7: space under the bucket not drawn.
- Six REV servos at 2.1 A stall on a hub budget of 5 A: split between hubs, avoid stall.
- Arm servo range 252 deg for the AUTO rung rest; check the servo's 270 deg.
- Belt-kit retraction under 55 N per side assumed to work (continuous belt).
- Bumper calibration: basket position is picture-read.
- The bucket-on-rung LEVEL 1 rest is untested; dropping it loses 3 points only.
- concept.md is over two pages with the changes table.

## Web used
Part specs only (first round). Prices in this round from prices.csv.
