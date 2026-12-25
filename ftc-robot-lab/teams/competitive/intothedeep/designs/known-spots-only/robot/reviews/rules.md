# Rules inspection: known-spots-only, finished robot

Manual V11/V12. Read: `interfaces.md`, `figures.json`, `bom.csv`, `cad/report.json`, the three `cad.md` and their `model.py`. Sizes are from the CAD. "Not drawn" means no part for it in the CAD.

**One thing fails as drawn: the Main Power Switch label.** It is 31 x 5.5 mm (`drive/cad/model.py`, "switch label POWER ON-OFF"). R609 C asks for a "Main Power Switch" label at least 1 x 2.5 in (25 x 64 mm) on a flat surface near the switch. The switch wall is only 35 mm wide, so the label needs a wider wall or another flat plate.

**Also to sort out before inspection**
- **Signs (R402, R403).** One plain 165 x 63.5 mm panel a side, listed "with number". No alliance colour, number height or second colour is drawn or in the BOM. Matches need red and blue.
- **Motor count.** `figures.json` says 9 motors. The robot has 7: four drive, two lift (HD Hex), one Core Hex. The count pattern also matches the two "REV-41-1600 plug space" boxes. Rename them, or an inspector reading the sheet sees more than the 8 allowed.
- **Servo data (R502).** No torque, speed or stall current for REV-41-3334 was found in the files read. Bring the maker's sheet.

## Size

| Case | W x L x H in | Limit |
|---|---|---|
| Start | 16.77 x 17.49 x 17.59 | 18 x 18 x 18 |
| Start, stubs at full +8 mm (my sum) | 16.77 x 17.80 x 17.59 | 18 long |
| Longest pose, swing_halfway | 16.77 x 20.69 x 22.39 | 20 x 42 horizontal |
| Tallest pose, basket | 16.77 x 17.49 x 48.95 | no height limit |

Stub half spacing 210 makes the width about 17.2 in. Cables and ties are not all drawn, and height and length margins are under 0.5 in.

## Findings

| Rule | p | Requires | Robot | Result |
|---|---|---|---|---|
| I303 | 17 | All configurations inspected | Stub spacing and length adjust; carriers swap | pass, show the extremes |
| I306 | 18 | Presented off, stored energy lowest | No springs; lift rests on its jaws | pass |
| R101 | 93 | 18 in cube; preload may stick out | Table above | pass, small margin |
| R102 | 93 | Holds itself, mechanically or by INIT | Lift settles on the claw; arm held by Core Hex or sags to its stop | pass; try it powered off |
| R103 | 94 | No weight limit | 11.0 kg (mostly assumed masses) | pass |
| R104 / G418 | 94, 83 | 20 x 42 in horizontal, also when tipped | Arm and slides cannot exceed 20.7 long, 16.8 wide: geometry limits it, not software. Pitched in the hang it stays under 42 | pass |
| R201 | 97 | Traction must not damage tiles | Mecanum wheels | pass |
| R202 | 97 | No hazardous sharp edges | Aluminium hooks, plates, cut extrusion; "filed and capped" is stated, no caps drawn | can't tell: inspect the built edges |
| R203 | 97 | Nothing unsafe; no undue entanglement | No listed material. 750 mm of free arm cable loops between the hooks; chain and gears are open | risk (cable); cable not drawn |
| R204 | 98 | Elements and robot removable unpowered | Hooks lift off the rung, no gate; latch is internal. Jaws rely on an unpowered servo giving way. The concept's latch pull knob is not drawn | pass for the rung; test the jaws by hand |
| R205 | 98 | No contaminants or loose ballast | No ballast; lubricants not stated | pass on parts; keep chain grease from dripping |
| R206 / G409 | 98, 80 | Do not damage SCORING ELEMENTS | Rubber pads, rounded printed jaws, prongs | pass; watch for marks |
| R207, R801, R506, R608 | 98, 118, 106, 108 | No air, relays or solenoids; energy from gravity or flexing parts | None | pass |
| R301-R304 | 98-99 | COTS may be modified; no SCORING ELEMENT as a part | Drilled extrusion, cut shafts; none used | pass |
| R306, R307 | 99 | No COTS game mechanism; COTS single DoF | Slide kits; claw and wrist are team-made | pass |
| R401 | 100 | Two signs 90+ degrees apart, 6.5 x 2.5 in, robust, on the frame | One each side on printed posts, above the wheels, not hidden by lift plates | pass (165 mm against "16.5 cm"). Right sign comes off for USB: refit it |
| R402, R403 | 101-102 | Solid red or blue; white 2 in numbers, 1/4 in margin | Blank panel in CAD. 2.5 in height leaves exactly 1/4 in above and below | can't tell; see above |
| R501 | 104 | Listed motors | REV HD Hex (in the REV-41-1600 gearmotor) and Core Hex REV-41-1300 | pass; table names REV-41-1291, so check the motor label |
| R502 | 104-105 | Servo at most 8 W and 4 A at 6 V | 3 x REV-41-3334 | can't tell: data sheet figures |
| R503 | 105 | 8 motors, 12 servos | 7 and 3 | pass |
| R504 | 106 | Motors and servos unmodified inside | Output stubs, horns, mounts only | pass |
| R505 | 106 | Approved controllers, 2 per port at most | Control Hub and Expansion Hub, one actuator a port | pass |
| R601, R605 | 107-108 | One listed 12 V battery with 20 A fuse; no others | One REV-31-1302 | pass; check the fuse is in |
| R602, R617 | 107, 111 | USB packs and hubs limits | None | pass |
| R603, R604 | 108 | Charger connector, 3 A maximum | Charger not listed | can't tell: which charger |
| R606 | 108 | Battery cannot come out in any attitude; protected | Walled tray, strap, inside the rails; printed rear wall | pass; shake it upside down |
| R607, R615, R616 | 108, 111 | Insulated, gauged, colour coded | Paths described, 18 AWG for battery; no wiring drawn | can't tell |
| R609 A, B | 108-109 | Listed switch, accessible | REV-31-1387, rocker on the rear face, clear of moving parts. Flush with the rear wheels, so bumps can reach it | pass |
| R609 C | 109 | Label 1 x 2.5 in | 31 x 5.5 mm | **fail** |
| R610 | 109 | Fuses not upsized | No added fuses | pass |
| R611 | 109-110 | Frame carries no current; only approved ground strap | Metal frame; no strap drawn (manual permits one, does not require it) | can't tell: test over 120 ohms when wired |
| R612, R711 | 110, 115 | Power devices and hub lights visible | Hubs flat on open decks | pass |
| R613, R614, R618, R619 | 110-112 | No altered or mixed power; hubs fed from the battery | No custom circuits | pass on parts; wiring not drawn |
| R701 | 113 | Control Hub, at most one Expansion Hub | REV-31-1595 and REV-31-1153 | pass |
| R702-R705, R714-R717 | 113-117 | Coprocessor, phone, camera and laser limits | None fitted | pass |
| R706-R710, R718 | 114-118 | Network, names, password | Configuration | can't tell: set at build |
| R712 | 116 | Core devices untampered | Screwed down through their holes; drilling is in the rails | pass; drill with the hub removed from the rail |
| R901-R907 | 118-120 | Driver station and console | Not part of the CAD | can't tell: Driver Hub and gamepad models |

## In-match penalties the design invites

| Rule | p | Requires | Robot | Result |
|---|---|---|---|---|
| G303 E-I | 77 | Start in bounds, at the wall, within size and preload | Sizes pass. Preload is in the claw, not drawn in the robot CAD | pass; try the preload on the build |
| G405, G406 | 79 | No powered motion after AUTO or the match | Hang is held by hooks and latch | software and driver; hang pass |
| G410 | 80 | Control one element, including herding | The open front bay (about 82 mm) lets a lengthwise floor SAMPLE run under to the bulkhead while the claw holds another | risk: referee may call herding |
| G413 A | 81 | Nothing contacts outside the FIELD | Jaw tips stop 0.19 in short of the wall face, on an assumed wall | risk: check on a real wall |
| G416 | 82 | Grab or hang only on own RUNGS | Hooks are for the own LOW RUNG; stubs and wheels only push wall and barrier | pass; driver keeps the hooks off other rungs |
| G417 | 82 | No launching | Drops and set-downs | pass |
| G420 | 83 | Chassis outside the SUBMERSIBLE ZONE when ascent starts | Rear face 0.15 in outside the barrier's outer face | pass |
| 10.5.3, LEVEL 2 | 65 | Fully supported by RUNGS at the end | My sum at 85 degrees pitch: stub tips, the lowest point, about 2.4 in up against a 2 in barrier (2.1 with stubs at +8). On the way up, wheels and stubs press the barrier | risk: a smaller pitch or a swing could rest the stubs on it |
| G404, G411, G419, G425-G427 | 78-89 | Opponent, zone and human limits | No mechanism forces a breach | driver and code |

**Verdict:** fixable. One drawn failure (the label); signs, servo data and wiring are still open.

**Most likely inspection failure or penalty:** the undersized Main Power Switch label (R609 C), with the unfinished robot signs (R402, R403) close behind.

**Missing information**
- A 25 x 64 mm or larger label and where it sits.
- Sign artwork in red and blue with the team number.
- REV-41-3334 torque, speed and stall current at 6 V.
- Wiring, wire gauges and colours, cable loop routing, charger.
- Edge caps and a chain guard if the inspector asks; Driver Hub and gamepad models.
- Measured wall height, barrier position and built centre of mass, for G413 and the hang.
