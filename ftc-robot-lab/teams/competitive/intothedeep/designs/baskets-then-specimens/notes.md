# Notes

## Correction after the first version
The first version hooked the HIGH RUNG from the tiles and called it LEVEL 3. score-47 / manual 10.5.3 C forbids that. Under score-51 it is only LEVEL 2. I had read the LEVEL 3 definition and not its conditions.

## End of match: picked LEVEL 2 on the HIGH RUNG
1. LEVEL 3 in two stages (hang on LOW RUNG, re-reach the HIGH RUNG, climb past the low one). Needs a second hook set with its own actuator (one motor and several servos are free), and the hard part is getting the body from under the LOW RUNG to above it. Not designed; I could not check it, so I did not claim it. Cost: 30 becomes 15. strategies.md quotes the match model's LEVEL 2 variant as 76.4 / 146.6 / 219.8 against 74.5 / 155.4 / 224.6 and calls the choice unsettled.
2. LEVEL 2 on the LOW RUNG: short lift travel, but with the lean the hook at z 21 is 2.7 in ahead of the rear face, so the CHASSIS would start inside the SUBMERSIBLE ZONE (score-46). Longer hooks stick out past the walls at basket height. Rejected.
3. LEVEL 2 on the HIGH RUNG (picked): same hooks, lift and ratchet; only the stroke stops at z 29.
4. LEVEL 1 or park only: too little.

The 13 degree lean was chosen for the dropped LEVEL 3 path. It still sets the hook, hand-over and arm positions, so I kept it; a redesign could try a vertical lift.

AUTO LEVEL 1 was also wrong before: a rear hook at z 20 put the CHASSIS inside the zone. Now the arm touches from the front. PARK (same 3 points) is the fallback.

Main architecture alternative: one pivoting telescoping arm with one claw (no hand-over). Rejected on pivot torque with REV gearboxes and because it would swing through 4 SPIKE MARK cycles slowly. I did not work it out numerically, so this is judgement.

Also rejected: bucket for SAMPLES plus a separate rigid specimen claw (the rigid claw hit the basket column and broke the 18 in start); wall pickup of SPECIMENS (arm couldn't reach past the rear at wall height); roller intake (more than one piece in the pile, gap 9).

## Conditions checked, by scoring action

| Score | Condition | How the design meets it |
|---|---|---|
| SAMPLE in a BASKET (score-32, 36) | Inside or supported by the BASKET; neutral with no CLIP | Dropped over the opening; CLIPS are never put on yellow |
| SPECIMEN on CHAMBER (score-37, 77) | Our colour with a CLIP, fully supported by our own CHAMBER | Claw opens fully and the robot drives clear; a CLIP not fully on can be knocked off (match-59) |
| LEVEL 1 (score-13, 46) | Touching own LOW RUNG when assessed, CHASSIS starting outside the zone | Claw rests on the rung; front face stops at the barrier, 14.75 from centre against a zone edge of 13.75 |
| LEVEL 2 (score-41, 45, 46, 52) | Supported only by own RUNGS; starts outside the zone | 6.4 in off the tiles; rear face at y 15.4 when hooking; touches only the two RUNGS |
| One piece at a time (match-51, 58) | Never two; no opponent colour | Intake locked while the arm holds; colour sensor; no raking in the pile |
| OBSERVATION ZONE (score-125, 141, 142) | Robot and HUMAN PLAYER not in it together; delivery ends inside | Wait outside while the SPECIMEN is laid; drop inside and leave |
| Throughout (score-118, 122, 124) | Nothing outside the FIELD; no launching; inside 20 x 42 | Drops only; longest 30.5 in; arm never passes over a wall |

Also: preload is one off-field yellow SAMPLE, touching the robot (score-66, match-16); start touches the side wall outside the zones (match-35, 36); no opponent contact in their half in AUTO (score-102); only drops, so score-122 is met; the LOW CHAMBER, NET ZONE and PARK are not used.

## Habit
Claw-to-claw hand-over, mecanum, belt slides: chosen partly from habit. The printed nest hand-over is the fallback.

## Worries
- Two slide kits are about 3 kg (vendor 1544 g each) and USD 460. Mass of 12.5 kg is a guess; a heavier robot slows the climb.
- The motor-to-pulley coupling is unchecked (goBILDA pulley shaft against a 5 mm hex output).
- Slide bearings have play; two slides joined only at the carriage crossbar and cross shaft may rack. Might need a top crossbar, which must not enter the basket.
- flight.json only tests fore-aft; lateral position rests on the two-wall touch.
- Basket clearance depends on a picture-read position. If the real opening sits nearer the field, move the arm preset; nearer the corner, the arm has little more reach.
- AUTO time budget not checked here (match model).
- A partner who can do LEVEL 2 or 3 shares our 44.5 in RUNGS; we are 17 wide, so it fits on paper (gap 3).
- The HIGH RUNG hang loads the SUBMERSIBLE, which may move (gap 3).
- Ding for the Expansion Hub (brief-12): unavoidable with mecanum plus a two-motor lift unless lift motors shared one port; not done.
