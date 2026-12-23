# Drive coach recheck: flower-keeper, after its fix round

Opinions from judgment. No number is measured. FLOWER and ball sizes are sourced (`field.md`); robot and layout sizes are assumed or computed from assumed ones.

## Earlier findings

| Finding | Now | Why |
|---|---|---|
| Pour has no margin | Partly fixed | Depth is better: lip at x 5.5, 1.6 in inside the near ring edge. Sideways is not (objection 2) |
| FLOWER bottom pull unproven | Partly fixed | Pull-out is now assumed to work. Getting there still depends on soft flaps (objection 1). A low NECTAR is still the driver's to spot (G418) |
| Lip catches under the ring | Partly fixed | The 4 in wall interlock covers raising and lowering; about 1.45 in is needed. It does not stop the drive (objection 4) |
| One wheel, no count | Partly fixed | A sensor now counts arrivals, not releases (objection 3) |
| Side hit racks the lift | Partly fixed | Braces added; nothing is drawn at the rail feet |
| Ball lost behind the ramp | Fixed, pending test | The guard flap closes the ramp top, and the descending tray pushes it rearward |

## Objections now, worst first

1. **The flaps have to squeeze under the middle ring (test it).** The layout has them folding 2.5 of a 3.0 in flap (ring width assumed), and hitting the ring top on every turn. From the station: a loud motor, worn flaps, balls that come sometimes. Test: printed bottom section, flap roller at the real axle position on a drill, 30 pulls. If it fails, the fallback (side wheels) is a new intake, not a tweak.
2. **Balls leave the lip off-centre (confident on the drawn geometry).** A POLLEN rides the right wall, 0.6 in off centre, with its edge at the ring edge; a NECTAR's edge is there too. Any sideways driving error then counts against you. Small change: shift the tray or lip about 0.4 in toward the wheel side.
3. **The count can drift (test it).** A double or empty tap leaves the software wrong. The tray holds 4 POLLEN, plus one on the ramp, so G407 is reachable. From the station: an extra ball nobody noticed. Small change: a driver button to correct the count, and check the tray by eye. Test: 30 releases of each size, mixed.
4. **A driver who keeps pushing forward during the lift (hunch).** The lift stops under 4 in, but the robot can still carry a half-raised lip into the ring. Small change: slow or block forward drive there until the tray is up.
5. **More to build and re-tighten than it looks (hunch).** The layout needs a chain or gears to every drive wheel and another for the lift. Fixed rails need feet on the rear cross member.

## Layout clashes

| Clash | Verdict |
|---|---|
| Drive motor and sprocket 0.15 in into each outer wall | Small change: one gearbox cartridge (0.25 spare). Depends on placeholder motor length. Widening the pods would break the 18 in start |
| Flaps on funnel plate and ramp wall (0.35, 0.2 fold); wheel 0.07 and 0.1 from wall and flaps | Small change: trim walls or flaps |
| Tray passes through stopped flaps (0.8 fold) | Likely works with TPU; test that it neither tears nor stalls the lift |
| Flaps on a FLOWER pipe | Pipe positions are invented; can't judge |
| Flaps on the middle ring | Could break the collecting from FLOWERS (objection 1) |
| 0.42 in step from ramp to tray | Test; a slightly higher ramp end clears it |

## Scorecard counts (before the scoring share)

### C5: reliability, before 1, now 2

| Item | Count |
|---|---|
| Powered: intake roller, tray lift, metering wheel | 3, starting score 2 |
| Stuck at roller, ramp or tray mouth: reverse | take off 0 |
| Stuck in tray: pulse the wheel | take off 0 |
| Pocket behind the ramp: now guarded (guard flap untested) | take off 0 |

**C5 = 2**

### C6: driving difficulty, before 3, now 3

| Kind of hand line-up | Count |
|---|---|
| Collecting from a fixed spot (FLOWER bottom) | 1 |
| Collecting loose elements | 1 |
| Placing into a small opening (FLOWER top) | 1 |

Starting score 3. The wall and funnels guide the pour, so nothing comes off. The wall sensor does no line-up. **C6 = 3**

### C7: can this team build it, before 2, now 0

| New thing | Count |
|---|---|
| Moving assemblies: intake roller, lift with tray, metering wheel, sprung guard flap | 4 |
| Sensor software: encoder lift presets, ramp ball count, wall interlock | 3 |
| Bought, not in `parts.csv`: slide pair, distance sensor, string, elastic | 4 |

Total 11, starting score 0. It is on the edge: 10 would score 1. AUTO park is not counted because no sensor is named for it. **C7 = 0**

## Result

**C5 = 2, C6 = 3, C7 = 0** (before the scoring share)

- **Old verdict:** fix
- **New verdict:** fix. The remaining changes are small, but the FLOWER intake has to be proven before anything else is built.
- **What dies first:** the flaps at the FLOWER middle ring.
- **What I'd steal from this:** squaring up on the wall with funnels, plus a sensor that refuses to move the lift too close.
