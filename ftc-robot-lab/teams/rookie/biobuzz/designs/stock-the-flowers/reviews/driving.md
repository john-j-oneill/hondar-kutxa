# Driving review: stock-the-flowers (after the fix round)

Opinions from judgment. Numbers are from the concept, `layout.md` and `layout.json`; many layout sizes are placeholders. Nothing was tested.

## Earlier objections

1. **NECTAR at the lip: fixed on paper.** The lip is now 2.1 short of the FLOWER centre: 3.99 to the backstop, 4.1 to the far edge. That is 0.2 a side for a 3.6 ball, 0.12 for 3.75.
2. **Gate sized for POLLEN: partly.** At 3.8 the closed finger clears a lone NECTAR by about 0, and opening swings it down into that ball.
3. **Docking: partly.** Omni wheels in front let the nose swing as the fork centres. By my sketch of the V (mouth 4.6, ring 4.8), the faces meet the ring properly only within about 0.6 sideways; beyond that a tip hits it.
4. **Fifth ball: partly.** The bump should send it back; small balls are marginal and the driver still counts.
5. **Lift takes docking hits: partly.** TPU faces and slow drive help; the 12.5 in. printed links still take the load.

## What is wrong now, worst first

1. **Lift height must be nearly exact (test it).** The fork seats only from about 47 to 54 degrees, not 44 to 57. Low, the hopper floor hits the ring; high, the fork passes over. **From the station:** a bump that will not seat, or balls landing from a floating lip. A taller fork face is a small fix (depends on assumed fork and ring thickness). **Test:** hang 1 kg on one mock side; raise 20 times and measure lip height.
2. **NECTAR release (test it).** The finger may kick the ball, stall on it or pin it. At the 57 degree stop the open gate reaches about 29.2 (limit 29). Moving the rocker pivot and slowing the servo should clear it. **Test:** cardboard channel, hand rocker, 20 releases.
3. **The free end is the scoring end (hunch).** An opponent leaning near the front can now slide the lip off the ring. **From the station:** a robot that looked docked drops balls outside.
4. **The robot does not fold as drawn (confident, from the layout).** The roller overlaps both lower links by 1.08 and the cross shaft by 0.3. Narrowing the roller from 5.4 to about 4.4 clears the links, and TPU flaps can bend round the shaft; pickup gets narrower. Link sections are placeholders, but the 5.4 roller and 4.6 link gap are not.
5. **Stocked POLLEN is slow and fiddly (hunch).** The rake reaches the opening but only squeezes the ball, and the intake is at the other end: pull, back out, turn round, collect. The frame stops 0.34 short of the lower ring (FLOWER base size unknown). Floor POLLEN still works without it.

## B: scores match after match

| Hardware step | Count |
|---|---|
| Pick up (roller on ramp) | 1 |
| Hand-over, ramp over bump into hopper | 1 |
| Placing (gate, lip, FLOWER) | 1 |
| **Total** | **3: score 4 (before: 4)** |

No jam deduction: releasing, pressing again or lowering should clear each one.

## E: driving difficulty

- **Aim room:** (4.0 - 2.8) / 2 = 0.6 in. for POLLEN, about 3 degrees or less at the lip. Column 0.
- **Driver actions:** hold intake, count to 4, press FLOWER, hold release, press LOW = 5. Column 0. (If counting could be dropped, 4.)
- **Score 0 (before: 0).**

## F: this team can build it

| Item | Practices |
|---|---|
| Drive base, control system, wiring | 2.5 |
| Intake, lift, gate (powered, 1 each) | 3 |
| Hopper, V fork, rake (unpowered, 0.5 each) | 1.5 |
| Cut, drill or glue steps on made parts | 0 |
| **Total** | **7.0: score 2 (before: 2)** |

Without the rake it is 6.5, still 2.

## Scores and verdict

**B 4, E 0, F 2** (before: B 4, E 0, F 2)

- **Old verdict:** fix
- **New verdict:** fix (folded clash, gate pivot, taller fork; each looks small, none is tested)
- **What dies first:** docking, where lift height and sideways aim both have to be right before a ball can go in.
- **What I'd steal from this:** the FLOWER's own top ring as the physical stop, with a level hopper and no launcher.
