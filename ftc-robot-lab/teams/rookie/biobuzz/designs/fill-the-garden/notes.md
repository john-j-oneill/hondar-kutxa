# Notes (designer only)

## Hardest job: put balls in a 2 in strip without moving the staged ones

A. Open pen head-on into the wall (picked). Depth handled by geometry: any ball in a pen shallower than 4.8 lands in the zone. No motor for scoring.
B. Side planter: drive along the wall, drop balls one at a time from a side chute. Wall sets depth well, but needs intake, hopper, feeder (2-3 more actuators), and the robot's side would pass over or into the staged balls when approaching the corner.
C. Intake + rear dump gate: same lateral problem as A, more parts.

## Rejected

- Mecanum (4 motors): strafing would help lining up, but the only tight case is the 5th slot (0.25 in), which strafing by eye can't hit either. After the strip is emptied there are ~11 in of slop. So 2 motors is what the job needs, not a saving for its own sake. Reviewers may disagree; 4-motor tank or mecanum fits the servo/motor caps.
- Distance sensor or fold-out wall feeler for lateral alignment: same reason.
- Zigzag pre-load placement (balls at 1.4 and 3.4 from the wall) to fit 1-2 extra: near edge exactly on the 2 in line, no margin. Second layer of balls: not controllable.
- FLOWER retrieval of POLLEN: needs a lift-out mechanism; spills and NECTAR give supply.
- No servo at all (open pen): balls fall out when turning.
- A pen with no front-back pusher is partly habit (dozer). Two-motor tank is also habit.

## Worries

- The strategy itself is the weak part: ~5 balls of room. Coach should hear this before picking it.
- Setup-placement: rules text allows pre-loads on tiles touching the robot, inside our GARDEN. Figure 11-1 draws a start beside a GARDEN with staged POLLEN (gaps.md). Some referees might question it.
- Early match: no loose balls on the floor except spills.
- Height of motors vs deck (3.8 underside) and motor lengths in a 15 in body are unchecked (no dimensions). NECTAR under the deck could snag.
- Omni front / traction rear pivots about the rear axle, so the pen swings sideways a lot when turning near the staged balls.
- Gate at the mouth can't close on a 5th ball outside; G407 herding risk in a crowd.
- Body clearance numbers are assumed, not from CAD.

## Fix round

- Gate: overhead bail with a flap replaces the side-hinged crossbar, because side arms had no width. Never-passes-tips versions needed cheeks about 4.6 deep, which leaves only 0.05-0.2 in of depth margin; kept the 2 in "raise early" rule instead.
- Offset rear axles rather than a gear pair: no new parts or unknown gear spacing.
- Reviewer's "raise 3 short": the reach is 0.56 with the new hinge, so 2 is enough.
- Fallback AUTO delivery is untested and adds a different start; only if the Q&A goes against setup placement.
