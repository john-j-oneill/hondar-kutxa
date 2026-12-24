# tip-the-hive: rules inspection of the joined robot

Manual version TU12. Sizes and positions are from the joined CAD (343 parts, `figures.json`); mm, Y forward, Z up. Ball overlaps and resting places come from points sampled on the CAD mesh with rigid balls; TPU flaps will bend, so read them as "touches", not as a force.

## Findings, worst first

| # | Rule (page) | What it requires | What the robot does (measured) | Result | Smallest change (module) |
|---|---|---|---|---|---|
| 1 | R402 (127) | No visible markings on a sign beyond number, fasteners and a few narrow exceptions | Both sign faces carry engraved "CARRY BY THE WALLS, NOT THE FLAP ROD" (137 x 6 mm, 0.6 deep, Z 131..137) inside the red rectangle. The colour change at 2.0 mm also turns the four 14 mm legs white (Z 85..127) | **fail** (text); risk (legs) | Delete the sign `label()` call and put the warning on a channel wall. Keep the legs red: end them at X 169.6 like the plate, then check screw depth (drive) |
| 2 | R403 (127), G303.D (101) | Team number in white; sign colour must match the match alliance | Number is the placeholder 00000. Only the red set is modelled; blue is "not modelled or counted" | **fail** as drawn | Set `TEAM_NUMBER`; print the blue pair and count its filament (drive) |
| 3 | G408 (106-107); CONTROL, p167 | No CONTROL of opponent NECTAR, including herding it | NECTAR (91.4) noses into the 85 mouth until the wall tips stop it at centre Y 239. The flaps then overlap it 27 mm and pull it in while the intake runs. The bar that kept it out was removed | risk, high | A rod across the mouth, underside Z 80, at about Y 242 (POLLEN passes, NECTAR stops out of flap reach). This adds length: see 6 and check the FLOWER rings. Else a colour sensor that reverses the intake (intake) |
| 4 | G407 (106) | At most 4 elements controlled at once | With 4 held, a 5th POLLEN touching the 4th is still under the flaps: overlap 16 mm (large), 11 mm (small). Nothing counts balls or stops the intake | risk | A sensor at the 4th-ball place that stops the intake motor (intake) |
| 5 | G409 (107), G407 (106) | Do not catch a TIP spill; no 5th element | Open-topped places hold a dropped POLLEN: the hood mouth on the wheel (20-25 mm deep), the left bay between side plate and channel wall (small ball centre Z 81, over 60 mm deep), a shallower one over the right front beam (about 35 mm) | risk (repeated catching is what gets called) | Cross-ties or a sloped cover over both side bays, hub still viewable (drive). The hood mouth is the shot path: cannot be covered; drivers stay out from under a tipping HIVE |
| 6 | R603.B, C (133) and its note | Switch clear of fast parts and pinch points; should be protected from robot contact | Clear of wheels and flywheel. But the switch bracket is the rearmost part (Y -214, 4 behind the wheels) and at Z 122..146 nothing else reaches as far left (sign stops 22 short). It hits the wall or another robot first | pass on location; risk on protection | Move bracket and switch 10 forward so the wheels take rear contact, and stand the lip a few mm beyond the lever (drive) |
| 7 | R606 (134), R609-R610 (134-135) | Hub lights viewable at inspection; wire gauge and colours | Hub stands lid inward behind the left sign, with two ties round it; which face has the lights is assumed. No wires drawn; battery-to-switch run of about 190 may exceed the switch lead | can't tell | Measure the hub and switch cable before printing tray and bracket (drive) |
| 8 | R502 (130) | Servo at most 8 W and 4 A at 6 V, with proof if not pre-approved | REV-41-3334 (Smart Robot Servo V2). The manual's example list names REV-41-1097; no V2 specification in the files | can't tell | Bring REV's specification sheet to inspection (no design change) |

## Rule by rule

| Rules (pages) | Result | Note |
|---|---|---|
| R101, R304 (118, 125) | pass | Team-built from the team's own design |
| R102, R103, R105, G416 (119-121, 109) | pass | 15.43 x 17.56 x 12.8 in. in every pose; 0.44 in. spare in length. Nothing unfolds or detaches; gate and plate move inside. Cable loops and tie tails are not drawn |
| R104 (119) | pass | No limit; 5.45 kg |
| R201, R202, G406 (122-123, 105) | pass, with a note | Flywheel top is open (Z 322); no rule names guards, inspector's judgement |
| R203 (123) | pass | Balls reachable at the nose, under the floating plate and at the hood; try it with power off |
| R204, R801 (123, 141) | pass | No downforce or air devices |
| R301-R303, R305 (124-125) | pass | No bought mechanism built for the task; omni wheels are an allowed exception |
| R401 (126) | pass | Two signs, opposite sides, 178 x 78, screwed to the side plates |
| R402, R403 (127) | fail | Findings 1 and 2. Digits 57 tall, about 7.5 side and 6 top margin: size is fine |
| R501, R503, R505 (129-131) | pass | 4 motors (HD Hex, table lists REV-41-1291; drawn as REV-41-1600 kit parts), 1 servo, on hub ports |
| R502 (130) | can't tell | Finding 8 |
| R504, R506 (131) | pass | Gearbox cartridges swapped only; no relays or solenoids |
| R601-R603 (132-133) | pass | One REV-31-1302 battery, REV-31-1387 switch; finding 6 |
| R604, R605, R607-R613 (133-136) | can't tell | No wiring drawn. Frame is printed plastic |
| R606 (134) | can't tell | Finding 7 |
| R701 (136) | pass | One Control Hub |
| R702-R711, R901-R904 (137-142) | can't tell | No camera or coprocessor drawn; names and driver station not specified |
| G304 (102) | pass | Holds the 4 pre-loads; starts touching the wall (at present with the switch bracket) |
| G403, G404 (105) | can't tell | OpModes not written; they must stop all motors, flywheel included |
| G415, G418 (109-110) | pass, test | Flaps reach Z 128 at the top of their circle, near a FLOWER's middle ring: check they do not push NECTAR out of it (G418) |
| G405, G410, G417 (105, 107, 109) | pass | Launches only; no way to place NECTAR in a FLOWER |

**Verdict:** fixable.

**Most likely inspection failure or penalty:** the robot is failed at inspection for the engraved warning and placeholder number on its signs (R402, R403).

**Missing information:** team number; wiring with wire sizes, colours and lengths; which hub face has the lights and ports; switch outline and cable length; servo V2 specification; OpModes; control system names; a test of NECTAR and a 5th POLLEN at the real mouth.
