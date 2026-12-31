# Stage 3: scores

Five designs on the [scorecard](../scorecard.md) frozen on 2026-12-30. `upright-motor-bevel` is the coach's own Swervo, copied from its CAD into the same format and scored blind.

| | C1 assemble (25) | C2 buy, print (15) | C3 accurate (20) | C4 steers under drive (12) | C5 compact (18) | C6 survives kids (10) | Total |
|---|---|---|---|---|---|---|---|
| motor-on-axis | 4 | 3 | 4 | 4 | 2.5 | 0 | **63.6** |
| upright-motor-bevel (Swervo) | 2.5 | 2.5 | 3.5 | 4 | 2 | 0 | **50.8** |
| ring-drive-axis-sensor | 3 | 1.5 | 3.5 | 2.5 | 2 | 0 | **46.7** |
| top-belt-crown | 2 | 2 | 4 | 3.5 | 1.5 | 0 | **45.8** |
| two-belt-bevel | 1 | 2 | 3.5 | 4.5 | 1.5 | 0 | **41.2** |

The order at the top holds when any one weight is halved: `motor-on-axis` stays at least 10 points ahead of second place.

**Gates.** The four new designs pass, provisionally. Swervo fails three as it stands: 250 N sideways (its arm screws open at about 135 N, its neck breaks at about 190), size (110 mm square, wheel 0.5 to 1.6 mm past the edge, motor plugs below the floor) and build order (the steering belt can't go on after the bearing cap; put it on first).

**How fair this is**

- The new designs had one or two rounds of fixes for these exact checks. Swervo had none. Before their fixes, the new ones failed sideways at 110 to 150 N and three had build stops or order faults.
- Swervo is further along: full CAD and printed fit coupons. The card gives no points for that.
- `motor-on-axis` had one more round than the others, after the coach asked for a smaller square.
- The scorecard was repaired once after four designs had been seen, and before Swervo was scored.
- C6 is 0 for all five, so it doesn't separate them.

**The winner's open problems:** the neck (280 N, but 215 to 230 with a 1.3 stress factor, against 250), the axle at a hard drop, no give in a snag, the sensor lead's way out, and 230 mm of height.

Data: [scores.json](scores.json), [counts.json](counts.json), [judged.md](judged.md), [second_look.md](second_look.md).

**The coach's choice (2026-12-30):** go on with `ring-drive-axis-sensor`. It isn't the highest score; the coach likes it and wants to see it built. The scores stay as they are.

## Test prints: assumed to pass (coach, 2026-12-30)

The coach said to go on to full CAD as if the three test prints (neck, clutch pulley, frame joint) had passed. **Nothing has been printed or measured yet.** Every strength that rests on them stays marked assumed, and the tests still come before a module goes on a robot with children driving it.

## Module CAD done, frame next (coach, 2026-12-31)

The module's CAD passed every script check, and its print files went to the coach. Told that the neck test could still change the module, the coach said to keep going, so the frame is being drawn on the same assumption: that the tests pass. The frame gets one design and no scoring round, since the coach calls the rest of the chassis "quite straightforward". The face comes later.
