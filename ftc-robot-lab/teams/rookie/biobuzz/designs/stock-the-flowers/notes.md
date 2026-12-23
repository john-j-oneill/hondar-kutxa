# Notes

## Two ways to do the hardest job (get balls from floor into a 4.0 hole at 21.5)
A. Vertical slide lift (cascade) with a gravity hopper. Straight motion, simplest aiming, but needs bought slides (no price or part number on hand) and cord rigging that rookies find fiddly.
B. Four-bar with the same hopper. Only 608 bearings and bolts, stays level, matches brief-10. Picked. Cost: swings 4.3 forward mid-lift, long printed links, side play.
Also considered and dropped: single pivot arm with intake at its end (mouth points the wrong way when raised, balls run back); launching into the ring (only placement into the top is allowed, and accuracy would be worse).

## Choices partly from habit
- Tank drive with rear omnis: needs no extra motors. Mecanum would take all 4 motors.
- HD Hex everywhere: one spare type, and it is the part number in the kit list. A Core Hex might do the intake; its specs are not in our files.
- Printed structure follows brief-07; REV extrusion would be stiffer and faster to build for rookies. If test 2 fails, that is the first change.

## Worries
- Longest size 23.7 of 24 leaves little margin; the intake arm or lift angle may need trimming in CAD. Sizing is in stable gameplay configurations, and mid-lift counts.
- Hard stops must hold the sizing physically (robot-23).
- 5 mm hex shaft in printed link bores may strip at a couple of N·m. Use metal hubs if so.
- 608 bore is 8 mm; wheel and intake shafts need printed sleeves.
- Raising the lift next to a FLOWER would hit its pipes; only procedure prevents it.
- Rake: not thought through as well as the rest. Its POLLEN end up on the floor, two actions per ball.
- The opponent covering our FLOWER with NECTAR late is the strategy's risk, not fixable here.
- Skid steer alignment on a ring with +/- small tolerance is hard for a rookie driver; the fork helps only if it meets the ring within about 1.5 in.
- A ball placed gently with its centre inside the ring edge should roll in (reasoning, assumed); bounce off backstop or stacked balls is the unknown.
- Servo 8 W / 4 A compliance needs the datasheet (robot-86).
- Printed mass 2.5 kg is a rough guess; filament cost not priced.

## Fix round after three reviews
Dimensions above this line are the first draft's. Current ones are in concept.md.
- Rejected: lengthening the hopper (the 12 bump is what sheds a fifth ball). Accepted the rest after recomputing.
- Kept the rake (match plan names it as a source); it is last in the build.
- No sensor added: the bump plus auto-reverse is the simpler fix. A touch sensor at the bump is the fallback if test 3 fails.
- New worries: gear train for the drive is added printed work; the folded roller clears the lift motor by only 0.2.
