# Rules inspection: known-spots-only

Legality only. Checked `concept.md`, `concept.json`, `flight.json`, `geometry.py` and `sketch.svg` against the manual text (manual pages). No ratings or scores read.

**Main finding.** `geometry.py` leaves the wall stubs out of `body()`, so the climb's "2.0 in off the tiles" is wrong. With the stubs as drawn (tips at u = 16.75, centre z = 1.5, about 0.5 thick), I re-ran the same statics: at 52 to 53 degrees nose down the stub centre is 0.1 to 0.2 in above the tiles, so its lower side touches or digs in. That is the state in which the slide hooks catch the HIGH RUNG (steps 3 and 4), and 10.5.3 C i voids LEVEL 3 for that. With the centre of mass 1 in off, the stub centre ranges from -0.1 to 1.7. Raising, shortening or folding the stubs should fix it, but must be re-checked against wall seating.

| Rule | Page | Requires | Concept does | Result |
|---|---|---|---|---|
| R101 | 93 | Start inside an 18 in cube; preload may stick out | 16.5 x 17.75 x 17.85; height margin 0.15. Signs, gates, wires and bolt heads are not in the figure | **risk** |
| R102 | 93 | Self-supported; powered holding after INIT allowed | Tower upright, arm down, held by motors or resting | **pass** |
| R104, G418 | 94-95, 83 | All possible extension stays in 20 x 42 in; software limits allowed | Software limits only, nothing physical. Without them my run spans u -22.3 to 32.1 (54 in); the listed poses span about -16 to 21 (about 37), not 36.5 but inside 42. Climb pitch included: inside | **pass**, if the limits work at inspection and through the climb; home routine and hand-moved states are untested |
| R201, R207 | 97, 98 | Floor-safe traction; no air | Mecanum, no pneumatics | **pass** |
| R202, R203 | 97 | No sharp edges or hazards | Cut aluminium hooks, extrusion ends, chain, pawl; edge treatment not stated | **can't tell** |
| R204 | 98 | Robot comes off FIELD elements quickly and safely with power off | Ends hanging at 36 in, 9.6 kg, lift ratcheted, hooks behind sprung gates. No release method given; a loaded pawl may not free by hand | **risk** |
| R206, G409 | 98, 80 | Don't damage pieces | Printed jaws with TPU tips | **pass** |
| R306, R307 | 99 | No bought game mechanisms; bought assemblies one degree of freedom (slides, ratchets allowed) | Slide kits, mecanum, ratchet; claw and wrist printed | **pass** |
| R401-R403 | 100-102 | Two signs, 6.5 x 2.5 in minimum, 90 degrees apart, colour and number | "Two robot signs" bought; no place drawn, and tower, arm and 18 in box leave little room | **can't tell** |
| R501 | 104 | Listed motors only | HD Hex (bundle REV-41-1600; the listed motor number is REV-41-1291) and Core Hex REV-41-1300 | **pass** |
| R502 | 104-105 | Servo at most 8 W and 4 A at 6 V, with proof | 3 x REV-41-3334: not found in the manual; no datasheet. REV-41-1097 is a listed example | **can't tell** |
| R503, R505 | 105, 106 | At most 8 motors, 12 servos; hub ports | 8 motors, 3 servos, two hubs | **pass** |
| R601-R616 | 107-111 | One legal battery, fuse, listed switch, accessible and labelled; insulated, inspectable, sized and coloured wire | REV-31-1302, REV-31-1387, 20 A fuse. Switch place, label, battery retention, wiring not drawn | parts **pass**; layout **can't tell** |
| R608 | 108 | Stored energy only from height or elastic parts | Sprung gates only | **pass** |
| R701 | 113 | Control Hub, or phone plus Expansion Hub, and at most one extra hub | Control Hub ("assumed to get one") plus Expansion Hub | **pass** if the Control Hub is obtained |
| G303, p61 | 77, 61 | Legal preload; touching own wall; not in NET or OBSERVATION ZONE | One yellow preload | **pass** |
| G405, G406 | 79 | No powered movement in the transition or after the match; drivers stop operating | Ratchet and -20 degree stop hold the hang | **pass**, if the pawl is in and tilt rests on its stop before the buzzer |
| G410, G411 | 80-81 | One SAMPLE or SPECIMEN; no opponent colours | Single claw, picks from known spots | **pass** |
| G413 A | 81 | Robot and held piece touch nothing outside the FIELD | Wall pickup: claw at u = 20.3, 3.5 past the stub tips, at z = 13. If stubs or chassis seat on the wall, it can cross it; wall height not found | **risk** |
| G416 | 82 | No damage; grab or hang only from own RUNGS; scoring on CHAMBERS excepted | Hangs from own RUNGS, skids ride the LOW RUNG; stubs only lean on walls | **pass** |
| G417, G408 | 82, 79 | No launching or ejecting | Drops and placements only | **pass** |
| G419, G431, G432 | 83, 88, 89 | Not in the zone while the HUMAN PLAYER is; no shared contact with a piece; the player waits while a robot is in | Zone drop and wall pickup put the front of the robot at or in the zone; only the driver prevents it | **risk** |
| G420, 10.5.3 B | 83, 65 | CHASSIS wholly outside the SUBMERSIBLE ZONE when the ascent starts; may swing in later | Rear face 7.1 in out from the rung at the start (rung position picture-read) | **pass** |
| 10.5.3 C | 65 | No HIGH RUNG contact while supported by the TILES | Wall stubs reach the floor in the transfer pose (above) | **risk** (fail as drawn) |
| 10.5.3 LEVEL 3 | 65 | Fully on HIGH RUNG, completely above the LOW RUNG top | Lowest point 21.3 (20.7 to 22.2) against 20; side-view statics, no swing | **pass**, small margin |
| G404 | 78 | No opponent contact or pre-set pieces on their half in AUTO | Own preload, own-half neutral marks, LOW RUNG touch | **pass** |

- **Verdict:** fixable
- **Most likely inspection failure or penalty:** the climb loses LEVEL 3 because the front wall stubs touch the tiles while the slide hooks take the HIGH RUNG (10.5.3 C i, p65).
- **Missing information:** REV-41-3334 datasheet at 6 V; stub height, thickness and whether it retracts; how the ratchet and hooks are released with power off; sign, switch, battery and wiring placement; a start-pose height including signs and hardware; field wall height; the software limits for lift, tilt and arm combinations.
