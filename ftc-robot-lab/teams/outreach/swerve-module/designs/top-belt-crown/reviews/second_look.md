# Second look: top-belt-crown

Method and inputs: `../../second_look.md`.

**Earlier findings**
1. Sideways, lid-to-fork joint 110 N: **fixed** (about 590 N).
2. Servo screws under the gear: **fixed**; every screw head is reached in step order.
3. Servo gear into the motor: **fixed** (7 mm clear). Belt tension travel of 0.6 mm outward: **not changed**.
4. Central shaft free, motor set screw: **fixed** (guard 0.5 over the pulleys, step 79).
5. Axle 188 / 377 MPa: **not changed**; passes 660 N, not the peak. 6003 lip: **fixed**.
6. Snag: servo still gives first; pod teeth 30 MPa, **fixed**.
- Counts: **fixed** (90, 109).

**New**
- The lid is now the weakest part: about 285 N, at y about 26 and 45 beside the neck clamp, where the plate carries the pad load across to the neck. The design says 391; this is a beam model with the posts taken at 18 from the axis. Cheapest test: the lid and neck on a fork, pulled to 300 N.
- Pads: the deck covers them at every wheel angle (contact 30 from the axis). Without contact the neck clamp opens near 140 N. A 0.1 gap on a turning pod may drag; step 100 allows for filing or tape.
- The axle enters through the +y cheek, and no hole is drawn there. Confirm it is a through hole.
- The magnet is glued (step 6); glue is not a listed part.
- 0.2 worse print: the pod tilts 0.57 deg before the pads touch; the 6003 and neck take up to 4.5 Nm, the lid takes less, and the neck screws open at about 355 N.

**Verdict: pass to the pull test.** Most likely failure: the lid plate by the neck.
