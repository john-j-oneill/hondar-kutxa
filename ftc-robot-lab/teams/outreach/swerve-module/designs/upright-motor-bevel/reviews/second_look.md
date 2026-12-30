# Second look: upright-motor-bevel

Method and inputs: `../../second_look.md`. Print directions from `design.md`. Strengths assumed; forces are rough hand sums on the drawn solids.

**Sideways, 250 N (fails)**
1. Arm to fork top: the two M3 sit mid-thickness, 4.75 from either edge, and the 2 deep slot does not resist tipping. **Opens at 135 N** on the far arm (270 if the near 608's press fit makes the arms share); inserts pull out near 315. Kind of change: screws far from the pivot edge, or a tongue that resists tipping.
2. Lower plate on four posts, one screw each, no spigot (J3): **post tops open near 160 N**; posts at 30 of 30 MPa across layers. Change: locate the post tops, or tie the plate to the pillars.
3. Swivel tube, printed upright, 17/7.5 with a sharp step at the lower 6003: **breaks at 180 to 195 N** (175 to 190 at 0.2 worse; 140 to 150 with a 1.3 factor). Even solid it gives only about 205: it needs another print direction or a separate tube.

Then: wheel side disc, 3 mm, 310 (155 on one tread); fork top by the 608 about 340; arm 640; 6003 1,000. **660 N up:** journals 24 MPa of 30 across layers, fails at the 1,320 peak; they rely on the M3 bolt's clamp. **Corner:** 2 MPa. **Snag:** servo gives at 0.98; steering belt 86 N, over 75. Bevel pinion 40 MPa (about 55 by the mean cone section).

**Checker problems**

| Problem | How serious | Smallest fix |
|---|---|---|
| S4, 110 square | Serious. The motor alone is also 1 past 100 | Cut the frame joint into the faces, not 10 proud; 32T drive pulleys (centres 48). The joint must also move clear of the gearbox pocket |
| S2, 1.6 over | Must, small | Axis 31.6 from both edges, with the above; trim 1 off the bracket's back |
| S6, plugs at -2 | Serious; no stock plug turns in 3 mm | Raise motor and belt 12 (height 157) |
| 0.00 gap, fork bearing to pinion sleeve | None: the sleeve sits in that bearing | List the contact in `ok_with` |

**Build (fails as written).** Servo, horn, pulley, cap and bracket make a closed ring through the belt loop, so at step 78 the belt cannot get onto the servo pulley. Fix, words only: loop it on the servo pulley before the cap (step 70), and pass it down over the swivel tube at step 78. All drivers and other moves pass; belts treated as flexible.

**Also:** zip ties are not in the parts list; nylocks have no washers (J1, 4 more pieces); no supports under the pulley hub, as stated, so P5 is met there.

**Counts:** 86 pieces (servo-bag horn and screws out), 16 printed, 29 screws, 19 inserts, 4 nylocks, 18 bought lines, 100 steps, 16 hard, 2 parts needing support, 12 coupon fit types.

**Verdict: fix.** Most likely failure: the arm joint works loose.
