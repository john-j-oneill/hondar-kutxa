# Notes

## Hardest job: LEVEL 3 (30 points, and the geometry is the tightest)

Ways sketched:
1. Two stage: hook the LOW RUNG, pull up, transfer to the HIGH RUNG. Rejected: hanging under the low rung puts the body under it, needs a second hook set, more actuators, more time.
2. Vertical lift, hooks on a long arm behind the rear face. Rejected: the hook ends up 8 in behind the centre of mass, the robot pitches 40 degrees or more and the front corner hangs below 20 in.
3. Lift hook far down the carriage with a free swinging link so the chassis stays level. Rejected: link tension against the low rung was about W or more, one more part to fail.
4. Picked: lift leaning rearward, hooks on the carriage. Retraction itself walks the hook from behind the robot to over it. No extra actuator beyond the ratchet.

Main architecture alternative: one pivoting telescoping arm with one claw (no hand-over). Rejected on pivot torque with REV gearboxes and because it would swing through 4 SPIKE MARK cycles slowly. I did not work it out numerically, so this is judgement.

Also rejected: bucket for SAMPLES plus a separate rigid specimen claw (the rigid claw hit the basket column and broke the 18 in start); wall pickup of SPECIMENS (arm couldn't reach past the rear at wall height); roller intake (more than one piece in the pile, gap 9).

## Habit
Claw-to-claw hand-over, mecanum, belt slides: chosen partly from habit. The printed nest hand-over is the fallback.

## Worries
- Two slide kits are about 3 kg (vendor 1544 g each) and USD 460. Mass of 12.5 kg is a guess; a heavier robot slows the climb.
- The motor-to-pulley coupling is unchecked (goBILDA pulley shaft against a 5 mm hex output).
- Slide bearings have play; two slides joined only at the carriage crossbar and cross shaft may rack. Might need a top crossbar, which must not enter the basket.
- flight.json only tests fore-aft; lateral position rests on the two-wall touch.
- Basket clearance depends on a picture-read position. If the real opening sits nearer the field, move the arm preset; nearer the corner, the arm has little more reach.
- AUTO time budget not checked here (match model).
- Ding for the Expansion Hub (brief-12): unavoidable with mecanum plus a two-motor lift unless lift motors shared one port; not done.
