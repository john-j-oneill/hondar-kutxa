# Rules review: tip-nonstop

Manual TU12. Checked against `concept.md`, `concept.json`, `sketch.svg`, `field.md` and the team's parts list. Legality only.

**What has to change**

1. **Motor ports (R505, R701).** Eight motors are listed with one Control Hub and no other power regulator. The manual allows 2 motors per hub port but does not say how many ports a hub has. From general hardware knowledge, not the manual, a Control Hub has 4. Mecanum drive needs all 4 separately, which leaves none for the flywheel, intake and ramp. Add a REV Expansion Hub (REV-31-1153, allowed by R701) and put it in the parts list.
2. **The four-piece limit (G407).** The ramp path fits 5 POLLEN, the 13.4 in. mouth and funnel can hold more balls in front of it, and only software counts. Two balls entering side by side can break the mouth beam once. A physical stop, or a path that fits only 4, would be sturdier.
3. **Opponent NECTAR (G408).** Nothing tells colours apart or keeps the other alliance's NECTAR out.

**Findings**

| Rule (page) | Requires | Concept | Result |
|---|---|---|---|
| R102, R103 (119) | Starts within 18 x 18 x 18 in., still, self-supported; pre-loads may stick out | 17.6 x 17.8 x 17 (assumed). Only 0.2 in. a side in width and 0.1 in. in length for signs, screw heads, camera and wheel hubs | risk |
| R105, G416 (120, 109) | Stays within 18 x 24 x 29 in., held physically; nothing detaches | Nothing deploys; only the banded hood moves. Give it a hard stop | pass |
| R101 (118), R301, R303 (124-125) | Team-built; no bought game mechanisms; bought parts 1 DoF | Printed and kit parts, mecanum wheels | pass |
| R501 (129) | Only listed motors; HD Hex is REV-41-1291 | REV-41-1600 bundle; the concept has not confirmed the motor inside is REV-41-1291 | can't tell |
| R502 (130) | Servo up to 8 W and 4 A stall at 6 V, documented if not pre-approved | One REV-41-3334. Its specs and the pre-approved list are not in the files | can't tell |
| R503 (131) | 8 motors and 8 servos at most | 8 motors, 1 servo. No spare motor | pass |
| R505, R701 (131, 136) | Actuators run only from approved devices, 2 motors per port at most | 8 motors, one Control Hub (see above) | fail |
| R506 (131) | No relays, electromagnets or solenoids | None | pass |
| R601 (132) | One listed main battery | REV-31-1302 | pass |
| R603 (132-133) | One listed main switch, accessible, clear of moving parts | Switch has no part number or position | can't tell |
| R604, R605, R609, R610, R613 (133-136) | Fuse, frame isolation, wire size and colour, sensor power | 18 and 22 AWG listed; 20 A fuse listed; no wiring layout | can't tell |
| R707, R708 (140) | USB cameras must be single-sensor UVC | "USB camera", no model. A UVC webcam would comply | can't tell |
| R201, G406 (122-123, 105-106) | No mess; no gouging or routine marking of balls | TPU fingers, grip wheels. No test yet | pass |
| R202, R203 (123) | No hazards; balls and robot removable with power off | Balls sit behind a gate on an enclosed ramp. How they come out unpowered is not stated | can't tell |
| R204, R305, R801 (123, 125, 141) | No floor grabbing, no ball replicas in construction, no airflow devices | Flywheel only | pass |
| R401-R403 (126-128) | Two signs, at least 6.5 x 2.5 in., on the frame, 90 degrees or more apart, with colour and number | "Alliance sign holders" only; no size or position | can't tell |
| G304 (102) | Own side, on a wall, not in a LOADING ZONE or FLOWER, touching 4 pre-loads | Red at x about -13 on the audience wall with 4 loaded | pass |
| G402 (104) | No disrupting the opponent's AUTO | Start, GARDEN, left FLOWER and LOADING ZONE are all on red's side | pass |
| G403, G404 (105) | No powered motion after AUTO or after the match | Not stated for the flywheel. Cut power at both ends; coasting is allowed | risk |
| G405 (105) | No deliberate ejection | Shots aimed at the CELL; misses in scoring attempts are excused | pass |
| G407 (106) | Control at most 4. Control includes herding with a flat or concave face (glossary p. 167) | See above | risk |
| G408 (106-107) | Do not control opponent NECTAR | No colour sorting | risk |
| G409 (107) | Do not catch or deflect spilled balls before they touch something else | The driver waits. But the ramp and hood show no cover, and a TIP caused by its own shots may spill toward the robot | risk |
| G410, G418.A (107, 110) | No early NECTAR in FLOWERS; enter only from the top | No FLOWER-top scoring | pass |
| G415, G418 (109, 110) | No grabbing or tangling with field elements; take only POLLEN, only from the bottom | Finger tips sweep 2.1 to 7.1 in. up (assumed); the middle ring underside is 3.55. Fingers could catch the ring or pipes, drag out a low NECTAR, or pull at balls through the side | risk |
| G417 (109-110) | Move a HIVE only by launching into an upward CELL | (a) Feeding does not stop when the HIVE starts to tip, so later balls can hit the moving CELL's outside. (b) Aim is not said to use only its own HIVE's tag IDs, so it could launch NECTAR at the opponent's HIVE | risk |
| G426, G427 (114-115) | NECTAR enters by hand, touches the LOADING ZONE tile before any robot | Drive team must not drop it onto a waiting intake | pass |

The manual is silent on how many motor ports a hub has. It does not forbid software ball counting, but G407's notes encourage systems and guards that prevent a fifth piece.

**Verdict:** fixable.

**Most likely inspection failure or penalty:** controlling a fifth ball, or herding extras in the wide mouth, during a spill sweep (G407).

**Missing information**
- A second hub, or how 8 motors are otherwise wired (R505).
- Motor label inside the REV-41-1600 bundle (R501); servo specs for REV-41-3334 (R502).
- Camera model; main switch part and position; wiring layout.
- Sign size and position, and the outer width with signs fitted.
- How balls are removed with power off; whether the ramp and hood are covered.
- Whether software stops feeding on a TIP, filters tag IDs by alliance, and stops the flywheel at period ends.
