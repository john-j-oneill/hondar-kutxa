# Notes (not for reviewers)

## Hardest job: LEVEL 3 (score-47: no HIGH RUNG contact while on the tiles; so two pulls)
Ways sketched:
1. Rigid hooks on a vertical lift. A hook at the rear face (needed because wheels stop at the barrier and the rung is about at the frame face) makes the robot hang tilted 30-50 degrees; the front corner drags and L3 fails. A hook at the CG cannot reach the LOW RUNG from the floor. Rejected.
2. Leaned lift columns (hook moves from rear-high to CG-low). Good for the first pull, but the hook misses the HIGH RUNG by 5-8 in at the top. Rejected.
3. Separate powered arms for the first pull. A rigid arm from a mid pivot ends with the rung behind the CG (tilt about 60 degrees). Costs a motor. Rejected.
4. Chosen: hook link pivoted 2.5 in ahead of the hang point, rearward at rest, up against a stop under load. Hang point = CG. One-way tongues replace a ratchet. Rear ramp gets the LOW RUNG out of the way.

Specimen handling ways: (a) front claw on lift, intake under it, no transfer (chosen); (b) pivot arm that picks behind and scores over the top: would need a motor and collides with the climb volume; (c) rear claw, front intake: claw bracket is in the low rung's path.
Intake: top-down claw with wrist vs roller. Roller chosen for tolerance; a claw would be more selective in the pile. This is partly habit.
Lift as two side slides with a motor each is also partly habit; a single centre slide is in the intake's way.

## Worries
- The climb is intricate for a first build. A reviewer could reasonably ask for LEVEL 2 only. L2 falls out after step 2.
- Double pendulum during pull 2: the link stop is one-sided, so the ramp push may move the link off its stop and pitch the robot. Not analysed. The servo string could hold it, but not against much load.
- During pull 1 the link pivot is only about CG height (z 6.2): pitch is very sensitive to CG error until the tongues take over at 14.2. Not captured by the 12 degree figure, which is for the final hang.
- Link at x=6.9 where it passes rung height near the end of the arc: hook C shape must be drawn around this; 0.1 in in the simple line model.
- Mass list gives CG x = 7.1 against target 7.5; within tolerance.
- Side plates as ramp: printed PETG 180 g each may be weak; could be cut sheet instead.
- Rung uprights and any submersible structure below the RUNGS are not dimensioned.
- Chamber squaring with the intake as feeler depends on a picture-read 1 in pipe-to-barrier offset.
- Control Hub port counts and the belt 120 mm/turn figure for the 2-stage kit are assumptions (the latter was quoted for the 4-stage kit).
- Slide kit length 384 mm = 15.1 in; base at z 1.2 gives 16.3.
- Viper price currency taken as USD.

---
# After review (supersedes the climb, intake and feeler notes above)
- Checked: HIGH RUNG collision claim and hook-short claim are consistent with my own numbers (rung at 5.8 from pivot, link 7.6). Dropped L3 rather than redesign with a J link: too many unchecked clearances for this team.
- Checked tipping: reviewer's 29 N at CG 7.5 reproduced (30 N).
- Ways weighed for climb: (a) drop climb, park only: gives up 12+ points; (b) rigid hooks on lift (chosen); (c) separate climb motor: eighth motor and more packaging.
- Ways for intake: keep roller with narrow funnel (rejects crosswise pieces); claw (chosen).
- Hook seats at the TIP side when the robot pitches, not at a notch at the shank; XN in geometry.py is that position. The first model's notch assumption was wrong.
- Pose model: minimum CG height over pitch with rung fixed, floor and a solid 1 x 2 barrier. No friction, no dynamics. A jump from pitch 3 to 23 degrees between crowns 18.4 and 16.8 is the swing when the rear wheel clears the barrier.
- Tongue release by pull-down has 0.5 margin only; raise tongue if the built lift bottom is higher than 9.6.
- Prongs were the lowest point when down during the climb, hence the servo to stow them.
- Claw arms are 10.5 long: droop and twist not analysed.
- Lift-claw jaws and intake claw share no sensor; the "one piece" interlock uses jaw command state.
- Start box: claw jaws front-most at -3.0, hook outer at 14.1.
