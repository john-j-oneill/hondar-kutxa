# Rules inspection: one-tip-flowers

Checked `concept.md`, `concept.json` and `sketch.svg` against manual TU12. No rule is failed outright. Several passes depend on parts or stops that are not yet drawn. The official Q&A and Inspection Quick Reference were not read.

**Fix before building**
1. **A fifth ball fits.** The channel is 14.2 long and five POLLEN are about 14.0. The 9 wide mouth can also take two side by side. Only a sensor count holds the limit of 4. Shorten the channel or add a physical gate (G407).
2. **Not enough motor ports on one hub.** Paired drive uses 2 ports, and intake, flywheel and lift need 3 more, so 5. The plan names only a Control Hub, which has 4. Add one Expansion Hub (allowed, R701) or another approved regulator (R505).
3. **Physical stops.** Draw the lift top stop, a stop for the floating intake arm and the flap's travel. The raised length has only 0.8 spare (R105).
4. **Flap in the up position is not drawn.** The sketch and the 27 height show it down. Check start height with carriage down and flap up, and raised height with carriage up and flap up, which happens when ejecting (R102, R105).

## Findings

| Rule | Page | Requires | Concept does | Result |
|---|---|---|---|---|
| R102, R103 | 119 | Start inside 18 cube, still, self-supported; pre-loads may stick out | 16 x 17 x 17.2, carriage resting at the bottom | pass as drawn; flap-up pose can't tell |
| R105, G416 | 120-121, 109 | At all times inside 18 x 24 x 29, held physically, not by software | 16 x 23.2 x 27 raised; "hard stops" on the lift | risk: front bumpers or a drooping intake reaching past s -1.5 use up the 0.8; flap pose not given |
| R501 | 129 | Listed motors only | REV-41-1600 (parts list: gearbox kit with HD Hex motor); flywheel without reduction | pass; the listed motor number is REV-41-1291, so show that the motor is the HD Hex |
| R502 | 130 | Servo at most 8 W and 4 A at 6 V | 1 REV-41-3334 | can't tell: not among the manual's examples; bring its data sheet |
| R503 | 131 | 8 motors, 8 servos | 7 and 1 | pass |
| R505, R701 | 131, 136 | Approved regulators, 2 motors per hub port; at most one extra Expansion Hub | 7 motors, no second hub listed | risk (fix 2) |
| R601, R603, R604 | 132-133 | One listed battery, one listed main switch, proper fuse | REV-31-1302 owned; switch and fuse to be confirmed | battery pass; switch can't tell |
| R609 | 134-135 | Motor wire 18 AWG, except wires supplied with legal devices | Longer motor cables to the carriage, no part given | risk: state the gauge or use maker-supplied cables |
| R613 | 136 | Sensors powered by the hub they plug into | Colour sensor on the carriage | pass if wired that way |
| R606 | 134 | Hub and wiring can be shown to the inspector | Hub position not given | can't tell |
| R201, G406 | 122, 105 | No damage; no routine marking of balls | TPU fins; NECTAR squeezed about 1.0 at the flywheel | pass; watch ball wear on the bench |
| R202 | 123 | Safe, no needless entanglement | Lift cord, chain, open flywheel | pass if the cord and chain are guarded |
| R203 | 123 | Balls and robot removable unpowered | Sprung floor pulls open; open V; gravity lift | pass |
| R204, R301, R303, R305, R801 | 123-125, 141 | No downforce device, bought game mechanism or ball replica in the build | Printed parts and kit parts; flywheel | pass |
| R401-R403 | 126-127 | Two signs, 6.5 x 2.5 minimum, at least 90 degrees apart, on the frame | Named as needed; no location drawn | can't tell: show two flat frame areas the carriage does not cover |
| G304 | 102 | Own side, touching wall, 4 POLLEN pre-loads, clear of FLOWER and LOADING ZONE | Front to audience wall at x -12.75, 4 in channel | pass (16 wide spans x -20.75 to -4.75) |
| G401, G402 | 104 | No driver input or opponent disruption in AUTO | AUTO stays on the red half | pass |
| G403, G404 | 105 | No powered motion after AUTO or after the match | Not mentioned; flywheel could keep running | can't tell: OpModes must stop all actuators on time |
| G405 | 105 | No deliberate ejection from the field | Raised eject points toward the wall side of a FLOWER | risk, low: lower and turn away before ejecting |
| G407 | 106 | Control 4 balls at most | Room for 5; count by sensor | risk (fix 1) |
| G408 | 106-107 | Do not control opponent NECTAR; repeats count even with auto-reject | Colour sensor reverses it out after it enters | risk |
| G409 | 107 | No catching balls from a tipped HIVE before they touch something else | Launches from the wall; no open top | pass |
| G410 | 107 | No NECTAR into a FLOWER before the last 60 s; major foul each | Software timer lockout; one channel, first in first out | risk: lockout depends on the sensor telling NECTAR from POLLEN and on the timer matching the field clock |
| G410 note on p. 86 | 86 | The note says FLOWER scoring starts at 1:00; G410 itself names only NECTAR | TELEOP fills FLOWERS with POLLEN after the first TIP | risk: unsettled; keep the concept's own fallback of placing in the last 60 s |
| G415 | 109 | No grabbing or attaching; wrapping a FLOWER to align is allowed | V arms open to the rear, resting on the top ring | pass |
| G417 | 109-110 | Move a HIVE only by launching into an up CELL | Aimed launches; 27 high passes under the down CELL (30.6) | pass; stop firing once the CELL tips, above all in AUTO; flap-up height to check |
| G418 | 110 | Balls in only at the top; only POLLEN out, only at the bottom | Fins pull from the bottom opening; V places at the top | risk: fins could pull a low-sitting NECTAR out, which is not allowed |
| G426, G427 | 114-115 | NECTAR enters by hand through the LOADING ZONE, on time | Taken there at 1:00 | pass |

**Verdict:** fixable.

**Most likely inspection failure or penalty:** controlling a fifth ball, because the channel and mouth have room for it and only a sensor count prevents it (G407).

**Missing information**
- Flap envelope in the up position, carriage down and raised
- Front-most point of the bumpers, and the intake arm's stops
- Second hub or other regulator, and where the hubs and main switch mount
- Sign locations
- Servo data for REV-41-3334
- Cable gauge or part numbers to the carriage
- Colour sensor part, and how it tells POLLEN from each NECTAR
- Whether OpModes stop every actuator at the end of AUTO and of the match
