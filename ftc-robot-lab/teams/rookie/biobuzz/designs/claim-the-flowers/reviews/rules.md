# Rules inspection: claim-the-flowers (manual TU12)

No rule is clearly broken by the design as described. It is not ready to pass: the height margin is very small, stray POLLEN can get into the tray, the hand-loading routine invites human fouls, and several electrical items are not specified.

Fixes needed:
1. **Height.** Keep real slack under 29 in. My check: upper pivot 16.7 + 14 x sin 56.7 = 28.4 in. at the arm end. A square 0.9 in. arm end reaches 28.65; a rounded 0.45 in. boss reaches 28.85, leaving 0.15 in. (about 4 mm) for print tolerance, joint hardware and play in the hard stops.
2. **POLLEN in the tray.** The 3.25 in. roller gap lets a 2.8 in. POLLEN in. Five POLLEN in a line (14.0 in.) fit the 15.5 in. tray, and a POLLEN behind a NECTAR would not simply roll out.
3. **Loading.** Write the human routine so the hand releases NECTAR inside the LOADING ZONE before the robot touches it, and never touches the robot, the wall, or a ball that is on the tiles.
4. **Unspecified items.** Name the main switch, show where the two signs go, and check the servo specs.

Length checked: lowered and raised, the lip is 17.5 in. from the rear; at level the tray sits 14 x (1 - cos 56.7) = 6.3 in. further back, which gives the concept's 21.8 in. (limit 24).

## Findings

| Rule | Page | What the rule requires | What the concept does | Result |
|---|---|---|---|---|
| R102, R103 | 119 | Starts inside an 18 in. cube, still and self-supported | 15 x 17.5 x 17.2. Tray rests on tiles. Counterbalance "tuned by hand": too much tubing would lift the arms unpowered | pass (check balance) |
| R105, G416 | 120-121, 109 | After start within 18 x 24 x 29 in., held physically, not by software | 15 x 21.8 x 28.7, hard stops at both ends. Margin 0.15 to 0.3 in.; signs, wiring and bolt heads not shown in the check | risk |
| R501, R503; brief 4 motor limit | 129, 131 | Listed motors only, at most 8 (team: 4) | 3 x REV-41-1600 (HD Hex with UltraPlanetary). Table lists the HD Hex as REV-41-1291; show the kit motor is that one | pass |
| R502, R503; brief 4 servo limit | 130-131 | Servo at most 8 W and 4 A stall at 6 V; team at most 4 | 2 x REV-41-3334. Not among the named examples; specs not in the files | count pass; specs can't tell |
| R504 | 131 | No servo changes except as the maker specifies | Roller servo run continuous; mode "needs check" | can't tell |
| R505 | 131 | Actuators only on approved devices, 2 per port | 3 motors, 2 servos, Control Hub | pass |
| R601 | 132 | One approved 12 V main battery | REV-31-1302 | pass |
| R603 | 132-133 | One approved main switch, accessible, protected | "needs part number", location not given | can't tell |
| R605, R609, R610 | 133-135 | Frame carries no current; wire sizes and colours | Wiring not described | can't tell |
| R606 | 134 | Electronics and hub lights can be shown | Hub in a side pod; access not described | can't tell |
| R701, R901 | 136, 141 | One Control Hub (or phone plus Expansion Hub); approved Driver Station | REV-31-1595. Driver Station and gamepads not listed | pass; DS can't tell |
| R101, R301, R303, R305 | 118, 124-125 | Team-built; no bought game mechanisms; no game balls as parts | Printed mechanisms, simple bought parts | pass |
| R201, R202, G406 | 122-123, 105 | No sharp, messy or hazardous parts; no damage | Chain, tubing, TPU roller. Edges and chain guard not described | pass (check at build) |
| R203 | 123 | Balls and robot removable with no power | Open tray; lift can be moved by hand (not stated) | pass (likely) |
| R204, R506, R801 | 123, 131, 141 | No floor grabbing, solenoids or air | None | pass |
| R401-R403, G414 | 126-128, 108 | Two 6.5 x 2.5 in. signs, at least 90 degrees apart, readable | Two printed sign plates; position not given. Arms and towers may hide them | can't tell |
| G304 | 102 | Own side, touching wall, not in LOADING ZONE or FLOWER, 4 POLLEN touching robot, motionless | As described | pass |
| G403, G404 | 105 | No powered movement in transition or after 0:00 | Stated in software list | pass |
| G407 | 106 | Control at most 4 scoring elements | 4 NECTAR fill 14.4 of 15.5 in. POLLEN, including own pre-loads left loose, can enter; a mix or 5 POLLEN could be held. No guard or sensor | risk |
| G408 | 106-107 | Never control opponent NECTAR | Loads only own NECTAR by hand; tray would also take a stray opponent one | pass (driver care) |
| G409 | 107 | Don't catch balls falling from a TIP | Tray is open on top and the route crosses the field. Accidental catches are not the target | risk (low) |
| G410 | 107 | No NECTAR into a FLOWER before the last 60 s | Loads early, places only after 1:00. A servo or driver error early is a MAJOR FOUL per NECTAR | pass (procedure) |
| G415 | 108-109 | No grabbing or attaching to field elements | Open V that rests against the FLOWER; the manual allows concave alignment shapes | pass |
| G417 | 109-110 | Touch the HIVE in no way but launched balls, including through a held ball | Drives slowly with tray raised, top 28.7 in.; down CELL lowest point 30.6 in. (1.9 in. nominal, field +/- 1) and the frame is mid-field. Path under or around the HIVE not given | risk |
| G418 | 110 | Balls enter FLOWERS only from the top; don't meddle | Drops into the top ring | pass |
| G425 | 114 | Drive team must not contact the robot, a ball touching robot or tile, or field elements | Human "sets" NECTAR on the tile just ahead of the funnel while the driver nudges forward | risk |
| G426 | 114 | NECTAR entered only after own TIPS or at 60 s | Loads 4 at 1:00, earlier only after partner TIPS | pass |
| G427 | 115 | NECTAR touches the LOADING ZONE tile before any robot or field element, no tools | Human sets it on the zone tile; a funnel or ball near the zone edge could break the order | risk (low) |

- **Verdict:** fixable.
- **Most likely inspection failure or penalty:** the raised lift measures over 29 in. because the design leaves only 0.15 to 0.3 in. of margin (R105).
- **Missing information:** REV-41-3334 torque, speed and stall current, and its continuous mode; main switch part and position; sign positions; wiring, hub placement and Driver Station; hard stop design and tolerance; highest point including hardware and wires; driving route relative to the HIVE with the tray raised.
