# Rules recheck: one-tip-flowers, after the fix round

Manual TU12. Read: `concept.md`, `concept.json`, `sketch.svg`, `layout.md`, `layout.json`, `clashes.json`. Many layout sizes are placeholders.

**Gate result: pass.** Nothing in the design breaks an inspection rule. The risks left are match penalties.

| Check | Rule (page) | Finding |
|---|---|---|
| Start size | R102, R103 (119) | pass: 17.0 x 16.2 x 17.0, or 17.4 high with the flap in placing position (limit 18) |
| Largest size | R105 (120-121) | pass: 22.6 long x 16.2 x 27.1 (limit 24 x 18 x 29). I turned the drawn flap through a full circle, lift up: at most 22.6 and 27.1. Lift stops are drawn. The unattached intake stops change length by only about 0.1 |
| Motors, servos, ports | R503, R505, R701 (131, 136) | pass: 7 of 8 motors, 2 of 8 servos. 5 motor ports used (drive 2 paired, conveyor, flywheel, lift) of 8 on two hubs |
| Motor and servo type | R501, R502 (129-130) | pass, on the settled figures (HD Hex; servo 2.1 A, 1.73 W) |
| Under the down CELL | G417 (109-110) | pass: 27.1 against 30.6 |
| Removal unpowered | R203 (123) | pass: floor hatch (draw it), open V arms |
| Start position | G304 (102) | pass |

## Earlier findings

| Finding | Status |
|---|---|
| Fifth ball (G407, p. 106) | **partly fixed**. In the channel a fifth sits 1.7 ahead of the roller: fixed, if the gate works. Two can still arrive side by side at the 9 wide mouth |
| Motor ports | fixed |
| Physical stops | fixed; the intake stops need a bracket |
| Flap up position | fixed |
| Cables (R609), end-of-period motion (G403, G404), eject direction (G405), signs placed (R401) | fixed |
| FLOWER NECTAR pulled out below (G418, p. 110) | fixed by a driver rule, not by hardware |
| Early NECTAR (G410, p. 107) | partly fixed: the gate sensor removes the reliance on memory; the software timer remains |
| Opponent NECTAR (G408, pp. 106-107) | not fixed: still reversed out after it enters |
| POLLEN into FLOWERS before 1:00 (note, p. 86) | unsettled; last-minute fallback kept |

**Missed last time (G407, herding).** CONTROL includes moving a ball with a concave face (glossary, p. 167). The front is open to the right of the intake, between the arm and the right bumper, about 4.8 wide and more than a POLLEN deep. A ball caught there while 4 are aboard could count as a fifth. Small fix: a low guard fixed to the frame, behind the roller.

## Layout clashes

None is a rule breach, and none looks fatal to the concept.

| Clash | Small change |
|---|---|
| Left frame in the intake mouth; left slider in the frame | End or notch the frame ahead of the left front wheel; check that the slider then clears (assumed sizes) |
| Left bumper has no place | Delete it; the right bumper and fins reach the same front line |
| Gate finger hits flywheel; gate shaft through a flap wheel | Move the pivot or reshape the finger. Not yet shown to work; the G407 and G410 answers depend on it |
| Fins 1.25 into the middle ring | The intake can reach the ball if the TPU vanes bend under the ring. Test; ring size assumed |
| Rails through funnel | Slot the funnel walls, or fix the funnel to the chassis |
| NECTAR 0.26 into bare shafts | Move shafts or use larger flap wheels (placeholder); watch for ball marking (R201) |
| Intake stops unattached | Add a bracket |

## Inspection to-do
- Make sign plates at least 2.75 tall: 2.25 numbers with 0.25 background above and below do not fit on 2.5 (R402, R403, p. 127).
- One listed main switch, clear of moving parts; fuse; 18 AWG and wire colours (R603, R609, R610).
- Guard the lift cords, chains and flywheel (R202). Bring the servo data sheet (R502).

**Old verdict:** fixable. **New verdict:** legal (gate: pass).

**Most likely penalty:** controlling a fifth ball, at the mouth or in the open front (G407).

**Missing information:** a gate that clears the flywheel, the front guard, the floor hatch.
