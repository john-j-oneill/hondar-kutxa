# Rules inspection, second pass: yellow-basket-runner (INTO THE DEEP)

Checked: `concept.md`, `concept.json`, `layout.md`, `layout.json`, `clashes.json`, `flight.json`, `sketch.svg`, the servo ruling in `inventory_check.md`, and the manual text. Legality only. Page numbers are manual pages. The layout uses simple solids, and many of its sizes and positions are the modeler's assumptions.

## What was fixed

| First-pass finding | Now |
|---|---|
| R104: tilt and lift could pass the 42 in box | **Fixed.** Tilt is gone. Longest pose is 32.1 in (layout). My estimate with arm back and extension out together is about 35 in. This relies on the 19 in of travel having a hard stop |
| R101: claw stow not stated | **Fixed as a question**: parked over the bucket. A new height problem replaces it (item 1) |
| LEVEL 3 floor clearance and validity | **Gone.** LEVEL 3 is dropped |
| G410: second pick, raking | **Fixed**: bucket sensor blocks a second grab; claw lowers only at rest; jaws open 2.6 in, under the 3.0 of two pieces side by side |
| R501, R502 motor and servo proof | **Settled**: REV-41-3334 passes (inventory_check.md). The concept cites a vendor drawing listing REV-41-1291; I have not seen it. Bring both to inspection |
| R204 claw, R202 edges, R401, R606, R609, G303 position, R714 camera | **Stated**, and passing or nearly so (table) |

## What still needs work

1. **Starting height (R101, p93).** The stated 16.6 in cannot be built as laid out: the lift slides overlap both rear drive motors by 1.29 in. Raising the slides 1.32 in gives 17.9 in, leaving 0.1 in. Moving them at least 0.63 in forward would clear the motors but is not modelled, and it moves the bucket, hooks and basket reach. The overlap rests on the sourced slide length and motor size, and on the modeler's choice of motor and slide positions.
2. **Reaching in from a CHAMBER face (G416, p82; G412, p81).** The camera and claw rack meet the low chamber pipe (layout, on assumed claw and bracket shapes). Snagging there risks entanglement, and on the opponent's face it could knock off their SPECIMENS: a MAJOR FOUL for each fully clipped one. The concept names no face. The RUNG faces clear.
3. **The hang is not yet shown to work (10.5.3).** The layout finds nothing that can hold the latches' outer walls without crossing the rung's path, and they carry about 103 N. This is not an illegality, but LEVEL 2 depends on it.
4. **LEVEL 1 in AUTO (10.5.3, p65).** "Lift lowered, arm straight back" puts the bucket about 8.5 in under the LOW RUNG (layout). The lift must stay about 11 in up, or there is no contact and no points.

## Findings

| Rule | Page | Requires | Concept now | Result |
|---|---|---|---|---|
| R101 | 93 | Start inside an 18 in cube | 17.2 long x 16 wide; height 16.6 stated, 17.9 if the slides are raised | risk |
| R102 | 93 | Holds start size unpowered or by the initialised OpMode | Tubing holds the extension, lift and bucket rest at the bottom, OpMode holds the claw | pass |
| R104 / G418 | 94, 83 | Stay in a 20 x 42 in box over the whole range of motion | 16 wide, 32.1 longest; hanging at most 18.4 | pass (hard stop on extension) |
| R201, R207, R608 | 97, 98, 108 | Floor-safe traction; no air; stored energy only from height or deformation | Mecanum; tubing and sprung gates | pass |
| R202, R203 L | 97 | No sharp edges or needless entanglement risk | Plate edges deburred and capped; cords and camera cable exposed | pass (edges); inspector's judgement (cords) |
| R204 | 98 | Pieces and robot removable with power off | Jaws open by hand (claimed); two people lift the robot and the rung leaves the open bottom | pass |
| R206, G409 | 98, 80 | Do not damage pieces | TPU pads | pass |
| R301, R306, R307 | 98-99 | Modified stock allowed; no bought game mechanisms; bought items single degree of freedom | Slide kits, mecanum wheels, couplers, cut shaft | pass |
| R401-R403, G415 | 100-102, 81 | Two signs 90 deg or more apart, set size and format | 6.5 x 2.5 in boards on both side plates, above the wheels; colours and numbers not drawn | pass (places); can't tell (format) |
| R501-R504 | 104-106 | Listed motors, servos within limits, at most 8 and 12, unmodified | 7 motors, 6 servos | pass (documents to bring) |
| R505, R701 | 106, 113 | Approved power devices; one Control Hub, at most one Expansion Hub | As required. R503's note on hub servo current (p105): split the 6 servos across both hubs | pass |
| R601, R606, R609, R610 | 107-109 | One approved battery, 20 A fuse, secured; one approved, labelled, reachable switch | Strapped closed box on left plate; REV-31-1387 on right plate, labelled | pass |
| R612, R711 | 110, 115 | Wiring, fuse and controller can be shown | Hubs on inner faces of side plates; battery in a box that must open | can't tell |
| R615, R616 | 111 | Wire sizes and colours | 18 AWG listed; wiring not drawn | can't tell |
| R714, R715 | 117 | Supported single-sensor USB camera | Logitech C270 (model assumed by the designer; the manual names it) | pass |
| G303 | 77 | Start touching own alliance wall, outside NET and OBSERVATION ZONES, at most the preload | Rear against "the wall beside the own NET ZONE"; it must be the ALLIANCE AREA side wall | pass if that wall |
| G403, G405, G406 | 78-79 | AUTO ends on time; no powered movement between periods or after the end | Latches hold unpowered. The AUTO rung touch may sag when power drops, which is allowed | pass |
| G404, G408 | 78, 79 | No AUTO contact on the opponent's half; no deliberate ejection | Own-side pieces and baskets | pass |
| G410 | 80 | One SAMPLE at a time | Sensor interlock, claw lowers at rest. Manual claw mode should keep the block | pass |
| G411 | 81 | Only momentary control of opponent's colour | Colour check, then opens. Manual mode relies on the driver | pass if released at once |
| G412, G416 | 81, 82 | No de-scoring; attach only to own RUNGS; do not entangle with or damage structure | Hooks and latches on RUNGS only. Chamber pipe in item 2. At the BASKET, 0.54 in clearance (from picture-read basket shape), touching if it is 1 in closer: contact is not banned, snagging or damage is | risk |
| G413 | 81 | Nothing outside the field | Docked with both rear corners on the walls; bucket stays well inside | pass |
| G417 | 82 | No launching; "short distance" undefined | Tipped from a few inches above the lip | pass (low risk) |
| 10.5.3, G420 | 65-66, 83 | LEVEL 2: start outside the zone, end fully supported by RUNGS | Lowest point 2.8 in (computed), above the 2 in barrier. Chassis swings about 4 in into the zone (my reading of the sketch): p66 allows it, the p83 box says "remains" outside | pass if built to the model |

- **Verdict:** fixable
- **Most likely inspection failure or penalty:** exceeding 18 in of height once the slides are moved to clear the rear motors, since raising them leaves only 0.1 in (R101).
- **Missing information:**
  - Where the slides and rear motors actually go, and the resulting height, including slide hardware
  - Which SUBMERSIBLE faces the robot may reach in from
  - A hard stop on the extension at 19 in
  - How the latch outer walls are supported
  - Sign colours and numbers, wiring, and whether the hubs and fuse can be seen
  - A test that the claw opens by hand with power off
