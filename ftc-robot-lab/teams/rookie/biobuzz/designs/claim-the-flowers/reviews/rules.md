# Rules inspection: claim-the-flowers, after the fix round (manual TU12)

**Gate: pass.** Nothing in the changed design breaks a rule. One layout clash stops the lift from moving as drawn. That is a build problem, and it has to be fixed without breaking the size limits.

## Checks on the changed design

| Rule (page) | Requirement | What I found | Result |
|---|---|---|---|
| R102, R103 (119) | 18 in. cube at start, self-supported | 17 x 17.5 x 17.2 (layout: 17.0 high). Tubing must be tuned so the unpowered tray rests down | pass |
| R105, G416 (120-121, 109) | 18 x 24 x 29 in., held physically | Top 28.2 (16.2 + 14 x sin 55.6 + 0.45; roller and finger servo also 28.2). Longest about 21.7 at mid-lift. Hard stops both ends | pass |
| R501, R503 (129, 131) | Listed motors, at most 8 (team 4) | 3 motors, REV-41-1291 inside REV-41-1600. 3 of 4 Control Hub motor ports | pass |
| R502, R503, R505 (130-131) | 8 W and 4 A servos, at most 8 (team 4), approved power | 2 x REV-41-3334, 1.73 W, 2.1 A, on hub servo ports | pass |
| R601, R603, R701 (132-133, 136) | Approved battery, switch, controller | REV-31-1302, REV-31-1387 on left pod rear, REV-31-1595 | pass |
| R401 (126) | Two 6.5 x 2.5 signs, 90 degrees or more apart | Opposite pod faces. Pre-loaded POLLEN cover part of each at the start | pass; to-do |
| G304 (102) | Start position and pre-loads | 4 POLLEN touch the pod faces, tray empty, against the wall | pass |
| G407 (106) | Control at most 4 elements | 3.05 rail slot: a POLLEN is not lifted. The lowered tray can still gather POLLEN | risk (low) |
| G409, G417 (107, 109-110) | No catching from a TIP, no HIVE contact | Route legs stay outside the frame and CELL footprints (checked from field.md positions). Never drives under | pass |
| G410 (107) | NECTAR in FLOWERS only in the last 60 s | "Place" locked until then | pass |
| G425, G427 (114-115) | No human contact with robot, wall or a ball on the tiles | Ball released 6 in. or more ahead of a stopped robot, hand withdrawn | pass (drive practice) |

## Earlier findings
- **Height margin:** fixed (0.15 to 0.8 in.).
- **POLLEN in the tray:** partly fixed. Lifting leaves POLLEN behind, but the lowered tray can still hold several. The layout's rear tabs (assumed size) leave a 2.4 in. gap, so a 2.8 in. POLLEN would **not** pass between them as the concept says. This does not change the result.
- **Hand loading:** fixed. Drivers should drop the ball, not set it down.
- **Switch, signs, servo specs:** fixed or settled.
- **HIVE contact:** fixed by the route.

## Layout clashes
- **Roller servo against the left tower and both arms:** real; the lift cannot travel. The 1.5 in. body is sourced, its position assumed. A small change should clear it: move the servo inside the tray walls, behind the roller and beside the finger servo, and drive the roller by gears or a belt. Its top must stay at or below the finger servo's (about 5.1 in. with the tray down) to keep 28.2 raised. Mounting it above the roller would go over 29. I have not run a sweep on this.
- **Tubing against the servo:** clears with the same move (tubing position assumed).
- **40T sprockets:** as modelled outboard there is no overlap and no size limit is affected. This depends on the placeholder motor size.

## Inspection to-do
Team number and colour on both signs; keep the POLLEN from covering them; wire sizes and colours (R609, R610); hub lights visible (R606); Driver Station and gamepad (R901); set the servo to continuous mode only as the maker specifies (R504); measure height with wires and bolt heads fitted; re-check size after moving the servo.

- **Old verdict:** fixable.
- **New verdict:** legal (gate: pass).
- **Most likely inspection failure or penalty:** a drive-team hand touches a NECTAR on the tiles, or the robot, during loading (G425).
- **Missing information:** REV-41-3334 continuous mode; new roller drive position; real motor length; hard stop tolerance.
