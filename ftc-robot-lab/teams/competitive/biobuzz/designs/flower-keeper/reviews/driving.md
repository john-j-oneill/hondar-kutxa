# Drive coach review: flower-keeper

These are opinions from judgment. Nothing here has been built or tested, so no number is measured. Ball, ring and channel sizes are sourced (`field.md`) or from the concept; robot heights and clearances are the concept's assumed values; test counts and offsets are my assumed suggestions.

## Objections, worst first

**1. The pour has almost no room for error (test it).**
- What and when: in the last 60 s, a NECTAR leaves a tray 23 in up on two rails with no top crossbar, into a ring with 0.2 in to spare a side. The FLOWER's distance from the wall is only read off a picture, and its width is unknown, so the funnels are guesses.
- From the station: a ball sits on the ring or drops outside it, and the driver can't tell depth from across the field. An opponent leaning on the robot makes it worse.
- Test (under 1 h): a printed top ring and backstop, a ledge at lip height, 20 releases at each offset from 0 to 1 in, sideways and in depth, with both ball sizes.

**2. Pulling POLLEN from the FLOWER bottom is unproven (test it).**
- What and when: a TPU flap has to drag the ball up over the lower ring while the swing arm sits against the middle ring. On a low battery or with a dented ball, it may spin and only polish it.
- From the station: the motor runs, no ball comes, the driver rams harder. If a NECTAR is low in that FLOWER, pulling it out is not allowed (G418), and the driver has to spot that from far away.
- Test: a printed bottom section and a flap roller on a drill, 30 pulls with a full stack.

**3. The driver can hit the ring with the lip (confident).**
- What and when: the tray must be up before arriving, and the robot must back off before lowering. A nervous driver will get the order wrong.
- From the station: the lip catches under the ring, the robot hangs on the FLOWER, then a cracked tray, a bent slide or a slipped string.
- Software can't know where the wall is, because there is no sensor for it.

**4. One wheel meters two ball sizes, and nothing counts them (test it).**
- What and when: to hold a 2.8 in POLLEN in a 4.0 in channel, the flaps must reach far enough in that they squash a 3.6 in NECTAR hard.
- From the station: one tap gives two POLLEN, or none. Last in is first out, so one collection in the wrong order puts the wrong ball in the FLOWER.
- Test: a tray section and the servo, 30 releases of each size, mixed, on a part-used battery.

**5. A side hit racks the lift (hunch).**
- What and when: two separate pods, tied low, each carry one rail. A corner collision twists one pod.
- From the station: the tray rises crooked or stalls halfway. Re-squaring the frame and both slides is not a few-minute job between matches.

**What the students would spend three weeks on:** objections 1 and 2. **Clever for its own sake:** nothing much.

## Scorecard counts (before the scoring share)

### C5: reliability

| Powered function | Count |
|---|---|
| Intake flap roller (motor) | 1 |
| Tray lift (motor) | 1 |
| Metering wheel (servo) | 1 |
| **Total** | **3, starting score 2** |

| Place an element can stick | Drivers can clear it? | Take off |
|---|---|---|
| Roller at floor or FLOWER bottom | Yes: reverse, back off | 0 |
| Ramp and tray mouth | Yes: reverse both, the arm lifts | 0 |
| In the tray at the wheel | Yes: pulse out and in | 0 |
| Open middle behind the ramp: a ball pushed past the ramp top while the tray is up, held by the ramp, both pods and the low cross-member | No: no roller reaches it (my reading of the geometry; test it) | 1 |

**C5 = 1.** It would be 2 if a guard, or a test, shows a ball can't get into that pocket. Test: raise the tray, run the intake with balls, then try to drive a trapped ball out.

### C6: driving difficulty

| Kind of hand line-up | Count |
|---|---|
| Collecting from a fixed spot (FLOWER bottom) | 1 |
| Collecting loose elements (NECTAR in the LOADING ZONE, POLLEN on tiles) | 1 |
| Placing into a small opening (FLOWER top) | 1 |
| **Total** | **3, starting score 3** |

No software line-up and no sensor. The pour needs better than 1 in, but the concept has a wall face and V funnels to guide it, so nothing comes off.

**C6 = 3.** It would be 2 if the funnels turn out not to fit a real FLOWER.

### C7: can this team build it

| New thing | Kind | Count |
|---|---|---|
| Intake roller on swing arms | moving assembly | 1 |
| Slide lift with tray | moving assembly | 1 |
| Metering wheel | moving assembly | 1 |
| Lift presets and soft limits from the motor encoder | software using a sensor | 1 |
| Linear slide pair | bought, not in `parts.csv` | 1 |
| Lift string | bought, not in `parts.csv` | 1 |
| Elastic cord | bought, not in `parts.csv` | 1 |
| **Total** | | **7, starting score 2** |

Judgment calls: AUTO park is not counted, because the concept names no sensor for it (counting it gives 8, same score). String and elastic are counted as two kinds (as one kind the total is 6, score 3).

## Result

**C5 = 1, C6 = 3, C7 = 2** (all before the scoring share)

- **Verdict:** fix
- **What dies first:** the tray lip or a slide, the first time a driver arrives at or leaves a FLOWER with the tray at the wrong height.
- **What I'd steal from this:** squaring up on the wall with V funnels, so the wall and the FLOWER set the aim instead of the driver's eye.
