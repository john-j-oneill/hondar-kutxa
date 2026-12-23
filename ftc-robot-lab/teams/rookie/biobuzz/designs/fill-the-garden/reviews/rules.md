# Rules recheck after the fix round: fill-the-garden (manual TU12)

**Gate: pass.** No rule I checked is failed by the changed design. Sizes are the designer's and the blocky layout's (computed from assumed part sizes), not measured. I rechecked the gate swing from `layout.json`: 18.3 long, about 10.6 high, 0.6 past the cheek tips. `clashes.json` is empty.

**Count:** 2 motors, 1 servo (R503 allows 8 and 8, the brief 4 and 4). 2 of 4 Control Hub motor ports, 1 servo port, no Expansion Hub.

## My earlier findings

| Finding | Now |
|---|---|
| Pre-loads in the GARDEN may be penalized (10.5, p. 84) | Not fixed (only the Q&A can settle it). A fallback AUTO is described but untested |
| Servo can't tell (R502, p. 130) | Fixed: 2.1 A and 1.73 W at 6 V (search results), within 4 A and 8 W |
| Motor label (R501, p. 129) | Fixed: REV-41-1600 contains REV-41-1291 |
| Signs (R401-R403, pp. 126-127) | Fixed: two 7 x 3 plates on opposite sides, red or blue, 2.25 white numbers |
| Switch place (R603, p. 133) | Fixed: rear edge of the deck, accessible and clear of wheels |
| Wiring, driver station (R604-R610, R901) | Not specified yet; to-do below |
| PARK only 1.5 in into the zone (10.5.4, p. 88) | Fixed: body centre at X -62 puts about 8.5 in inside |
| Blue NECTAR in the pen (G408, p. 106) | Not fixed: driver care |
| More than 4 balls (G407, p. 106) | Partly fixed: 5 can't sit with the gate down; with it up at the wall, 5 undersize POLLEN could. Pushing balls outside the pen still counts |
| Spilled balls on the flat deck (G409, p. 107) | Not fixed: small risk |

## Changed parts, rechecked

| Rule | Page | Check | Result |
|---|---|---|---|
| R102, R103 | 119 | 15 x 17.7 x about 10.7, gate up; OpMode may hold the servo | pass |
| R105, G416 | 120, 109 | 15 x 18.3 at mid-swing, inside 18 x 24 x 29, fixed by the hinge | pass |
| G304.G | 102 | Four pre-loads touch the back bar, inside or partly in the strip | pass |
| G304.C, H | 102 | Touching the wall, motionless after INIT | pass with the procedure below |
| R606 | 134 | Control Hub on top, visible | pass |
| G403 | 105 | AUTO ends stopped | pass |

**Gate at setup (layout finding).** A lowered flap swung up while the cheek tips touch the wall would hit it (if the wall is higher than about 4.9 in.; height not given). Small change, not a design failure: initialize so the gate is up, then set the robot against the wall, and check it stays up. The gate down is also inside the starting size, so this is not a size problem. The pen reaching 0.8 past the GARDEN's end breaks no rule.

## Inspection to-do (nothing in the design prevents these)

- Make both sign pairs to R401-R403.
- Wire sizes, colours and fuse to R604-R610.
- Name a legal DRIVER STATION and gamepad (R901-R904).
- Bring the servo specification (R502).
- Round the cheek and flap edges (R201).

## Verdict

- **Old:** legal. **New:** legal; gate **pass**.
- **Most likely penalty:** blue NECTAR taken into the open pen (G408): a verbal warning, a YELLOW CARD if judged STRATEGIC.
- **Still open:** whether setup pre-loads in the GARDEN score or are penalized (10.5).
