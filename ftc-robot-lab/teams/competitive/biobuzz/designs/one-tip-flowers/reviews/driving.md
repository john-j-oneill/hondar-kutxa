# Drive coach review: one-tip-flowers (after the fix round)

Opinions from judgment, using the revised concept and the blocky layout. Nothing was built or tested. Launching with a flat bumper against the audience wall is still the best part.

## Earlier findings

| Finding | Status | Check |
|---|---|---|
| 1. First ball waits on the wheel | Partly fixed | A gate is the right answer, but the drawn finger swings into the flywheel before it clears a POLLEN (about 0.8 deep) |
| 2. Long placing chain, tight backstop | Partly fixed | Backstop margin now 1.13 to 1.15, over the +/-1 tolerance. The chain and the pushable tail remain |
| 3. GARDEN pickup misses | Not fixed as drawn | The roller now reaches, but the left side frame sits 1.65 inside the mouth and the ball hits it |
| 4. Robot forgets what it holds | Partly fixed | The gate sensor protects the NECTAR lockout. The mouth count can still be wrong |
| 5. Arching and two sizes | Partly fixed | Sprung floor gone. Funnel arching remains, and NECTAR now overlaps the bare shafts by 0.26 |

## What is still wrong, and the layout clashes

| Problem | Small change, or broken? |
|---|---|
| Gate hits flywheel; gate shaft runs through a flap wheel | Small: a pin that drops out through a slot in the rigid floor. **Test it:** 20 single releases with balls touching, since two may go |
| NECTAR on the shafts. **Test it:** it may wedge, and then only the hatch clears it | Small if the real flap wheel is bigger than the assumed 2.0: raise the shafts about 0.3. Raising them alone loses POLLEN grip |
| Left frame, funnel and bumper in the mouth | Small: start the left frame behind the intake and drop the left bumper (frame height is from the sketch) |
| One bumper left for squaring | Small: make the right bumper wide and proud of the fins (1.5 past the chassis), or launches start crooked |
| Centre fins overlap the FLOWER middle ring by 1.25, sides by 0.5 | Probably not broken: the shaft is below the ring and TPU folds. **Test it:** this drag is on the conveyor motor |
| Rails pass through the funnel on the way up | Small: slot the funnel walls (funnel size is a placeholder) |
| Left slider sits in the side frame when down; arm stops have no mount | Small: notch the frame, add a bracket |

None of these needs a different concept. Together they are the first weeks of fixing, and the lift, funnel and gate all have to be redrawn.

## Counts

### C5: reliability

| Powered function | Count |
|---|---|
| Intake roller and conveyor (one motor) | 1 |
| Flywheel, with its feed gate (part of that hand-over) | 1 |
| Carriage lift | 1 |
| Exit flap | 1 |

4 functions: starting score 2. Stuck places the drivers can't clear: 0, assuming the shaft and gate changes above. If NECTAR wedges under a shaft it is 1. Counting the gate servo as its own function would also lower the score to 1.

**Before 2, now 2.**

### C6: driving difficulty

| Line-up | Guide |
|---|---|
| Launch spot | Wall; sideways by eye |
| Collect loose balls (TILES, GARDEN, LOADING ZONE) | Funnel; the wall in the GARDEN |
| Collect from a FLOWER bottom | Nose in; sideways by eye |
| Place into a FLOWER top | V arms |

4 kinds: starting score 2. No deduction. **Before 2, now 2.**

### C7: can this team build it

| Group | Items | Count |
|---|---|---|
| Moving assemblies | fin roller arm; conveyor; flywheel arm with gate; exit flap; lift | 5 |
| Sensor software | velocity hold; lift presets; mouth count and reject; gate NECTAR lockout (new); AUTO by encoders and IMU | 5 |
| Bought, not in `parts.csv` | cord; springs or elastic; colour sensor | 3 |

13 new things: starting score 0. **Before 0 (12 things), now 0.**

## Scores before the scoring share

**C5: 2. C6: 2. C7: 0.**

- **Old verdict:** fix
- **New verdict:** fix
- **What dies first:** the feed gate, which as drawn hits the flywheel before it lets a ball through.
- **What I'd steal from this:** squaring on the audience wall to launch, with no aiming.
