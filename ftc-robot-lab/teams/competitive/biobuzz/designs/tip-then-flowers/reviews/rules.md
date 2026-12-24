# Rules recheck: tip-then-flowers after the fix round (manual TU12)

**Gate: pass.** Nothing in the design fails a rule or blocks passing inspection. Sizes rest on the concept and a blocky layout with many assumed parts; nothing is built or measured.

## Size and counts

| Check | Result |
|---|---|
| Start, R102 p.119 (18 x 18 x 18) | 15.5 long, 17.5 wide with side signs, 17.0 high: **pass**. Spare: 0.5 wide, 1.0 high (webcam size assumed) |
| After start, R105 p.120 (18 x 24 x 29), hard stops | 23.2 long with a NECTAR held level (I get the same), claw top 26.1 to 26.5: **pass** |
| Motors and servos, R503 p.131 (8 + 8) | 7 motors (4 drive, launch, intake, arm), 2 servos: **pass** |
| Ports, R505, R701 pp.131, 136 | Control Hub plus one Expansion Hub: 7 of 8 motor ports, one motor each; 2 servos: **pass** |
| Actuators, R501, R502 pp.129-130 | REV-41-1600 holds REV-41-1291; REV-41-3334 is 2.1 A, 1.73 W (both from search results): **pass** |
| Signs, R401 p.126 | Left and right faces, 6.5 x 2.5, on posts from the frame: **pass** |

## Earlier findings

| Finding | Status |
|---|---|
| R102 length, 0.2 spare | **Fixed** (2.5 spare) |
| R105 with held NECTAR | **Fixed** (0.8 spare) |
| G407 p.106, fifth piece | **Partly fixed.** The lane holds 4; software blocks the claw at 4 and stops intake at 3 when loaded. This depends on a correct count. The open notch could also herd a NECTAR while 4 POLLEN are aboard |
| G409 p.107, spilled balls | **Fixed.** Lid over ramp and funnel. The notch has no floor, so a ball falling there reaches the TILE; I overstated that part |
| G418 p.110, low NECTAR | **Fixed** by the driver rule: no FLOWER-bottom pickup in the last 60 s |
| G415 p.109, flaps snagging | **Not fixed**, left to test. Flaps are now radius 2.5, top about 5.9 in. against a 3.55 opening |
| G408 p.106, opponent NECTAR | **Not changed**, low risk: driver and roller reverse |
| R203 p.123, unpowered removal | **Fixed** (lid lifts, jaws push open); show it at inspection |

## New from the fix and the layout

- **G418, risk:** above the middle ring the larger flaps reach about 1.5 in. past its front edge (computed, FLOWER front assumed). They can hit the next POLLEN from the side. Contact while removing from the bottom is allowed; dragging one out over the ring is not. Test it; a smaller flap radius must still give the 2.75 reach.
- **Flaps through funnel walls:** a small change clears it (cut or curve the walls back to s 10.5). The mouth narrows to about 6.9 in.; the NECTAR block is the hub, so no rule is affected. Depends on the assumed flap radius and sketched walls.
- **Flaps against middle ring and pipes:** intended folding of soft flaps, not a concept breaker. The G415/G418 test above decides it. The hub clears the ring by 0.32, so the intake reaches the opening. Depends on the assumed FLOWER front.
- **Jaws grazing stop fingers:** trim 0.4 from the fingers or jaw corners.
- **Width:** the right-side motor touches the side plate. A motor more than 0.5 longer than assumed would break 18 in.; check with real parts.

## Inspection to-do

- Sign colours and numbers (R402, R403).
- Main switch REV-31-1387 on the right plate, clear of the chain (R603); wire size and colour, fuses (R604-R610).
- Hub lights viewable with the hubs stacked (R606).
- Single-sensor UVC webcam (R708). Count sensors at 5 V or less, any laser Class I invisible (R607, R710).
- Guard chains; no sharp edges (R201).
- Demonstrate maximum arm travel and unpowered ball removal; bring servo and motor datasheets.

**Old verdict:** fixable. **New verdict:** legal (gate pass).

**Most likely penalty:** five pieces controlled, from a miscount or a NECTAR herded in the notch with 4 POLLEN aboard (G407).
