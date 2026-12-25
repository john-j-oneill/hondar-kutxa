# Rules inspection: yellow-basket-runner (INTO THE DEEP)

Checked: `concept.md`, `concept.json`, `flight.json`, `sketch.svg` against the manual text. Legality only. Page numbers are manual pages. Figures marked "my estimate" come from the concept's own numbers and are not measurements.

No outright ban is broken: motor and servo counts, control system, bought parts and the climbing method are all of allowed kinds. Three things need fixing or proving.

1. **Expansion (R104, p94).** The stated ranges are 31 in of slide and +45 deg of tilt. My estimate at both together: the carriage is about 24 in behind the rear face, so the lift alone, with the bucket arm, can pass 42 in, and with the front extension out (about 14 in) it is over 50 in. The concept's "22 with lift back" is evidently a smaller tilt. Software limits are allowed, but every reachable position must stay inside the box, so tilt, lift and extension need a combined limit.
2. **Starting size (R101, p93).** 16.8 in long and 17.6 in high leave 1.2 and 0.4 in. The claw's stowed position is not given. The top view draws it about 2 in long at the end of the extension; if it sits ahead of the front face when retracted, length is about 18.8 in.
3. **LEVEL 3 (10.5.3, pp65-66; G420, p83).** The sequence reads as valid: it starts outside the zone, holds only the LOW RUNG, and ends 2.4 in above it. It depends on the computed 1.4 in of floor clearance while the hooks reach the HIGH RUNG. If the robot touches the TILES then, LEVEL 3 is void until it disengages and retries. The manual also disagrees with itself on the chassis swinging into the SUBMERSIBLE ZONE after the start: p66 allows it, the p83 box says the chassis "remains" outside. My estimate is that the rear swings about 6 to 7 in in.

## Findings

| Rule | Page | Requires | Concept | Result |
|---|---|---|---|---|
| R101 | 93 | Start inside an 18 in cube; only a preload may stick out | 16 x 16.8 x 17.6; claw stow not stated | risk |
| R102 | 93 | Holds start size unpowered or by the initialised OpMode, not leaning on the sizing tool | Tilt has a forward stop; holding of extension, bucket and claw not described | can't tell |
| R104 / G418 | 94, 83 | 20 x 42 in box fixed to the chassis, level with the floor, over the whole range of motion, also when the robot tips | 31 long extended, 22 lift back; no combined limit stated; hanging poses not given | risk |
| R201, R207 | 97, 98 | Floor-safe traction; no air devices | Mecanum wheels; no pneumatics | pass |
| R202, R203 L | 97 | No hazardous sharp edges or needless entanglement risk | Hooks, latches, drive strings; edges not detailed | can't tell |
| R204 | 98 | Pieces and robot removable with power off | Robot lifts off the hooks or through the open-bottom latches (11.7 kg, up high). Claw release unpowered not stated | can't tell (claw) |
| R206 / G409 | 98, 80 | Do not damage pieces | TPU jaw pads | pass |
| R306, R307 | 99 | No bought game-task mechanisms; bought items single degree of freedom | Slide kits and mecanum wheels are both listed as allowed; rest is printed | pass |
| R401-R403, G415 | 100-102, 81 | Two signs, 90 deg or more apart, 6.5 x 2.5 in, set format, stay readable | "Robot signs" on the parts list; no location | can't tell |
| R501, R504 | 104, 106 | Listed motors only; unmodified (other gear stages are fine) | REV-41-1600 bundle. Table 12-1 lists the HD Hex as REV-41-1291; confirm the bundle holds that motor | can't tell |
| R502 | 104-105 | Servo at most 8 W mechanical and 4 A stall at 6 V | 5 x REV-41-3334, not among the examples; no specification in the concept | can't tell |
| R503 | 105 | At most 8 motors, 12 servos | 8 motors, 5 servos. No spare motor | pass |
| R505, R701 | 106, 113 | Approved power devices; one Control Hub plus at most one Expansion Hub | Control Hub and one Expansion Hub | pass |
| R601, R609, R610 | 107-109 | One approved battery with 20 A fuse; one approved, labelled, reachable switch | REV battery (owned), 20 A fuse, REV-31-1387; switch position and label not shown | pass (parts); can't tell (placement) |
| R606 | 108 | Battery secure in any orientation, protected | Position not given; robot hangs tilted about 52 deg | can't tell |
| R608 | 108 | Stored energy only from height or deforming parts | Sprung latch gates | pass |
| R714, R715 | 117 | Single-sensor supported USB camera | UVC model not named ("needs part number") | pass if the bought model is UVC, single sensor |
| G303 | 77 | Start against own wall, clear of NET and OBSERVATION ZONES, at most the preload, not hung | Preload only; start position not in concept | can't tell (position) |
| G403, G405, G406 | 78-79 | AUTO ends on time; no powered movement between periods or after the end | Latches and ratchet hold unpowered. AUTO touch pose may sag when power drops, which is allowed but may lose the contact | pass |
| G404 | 78 | In AUTO, no contact with opposing preset pieces or robots on their half; no pushing pieces there | Own-side yellow SPIKE MARKS and basket | pass |
| G408 | 79 | No deliberate ejection from the field | Drops into own baskets | pass |
| G410 | 80 | Control one SAMPLE at a time; intentional pushing counts; brief excess allowed only while collecting in the SUBMERSIBLE ZONE | Jaws stop at 2.2 in, so no two side by side; stacked pieces not addressed. Nothing stated that blocks a new pick while the bucket is loaded. Raking the pile with the claw could count as herding | risk |
| G411 | 81 | Only momentary control of the opponent's coloured pieces | Camera picks yellow, colour sensor checks, then releases | pass if release is immediate |
| G413 | 81 | Nothing the robot is or holds may touch outside the field | Scores rear-first at a corner; a large tilt near the wall could reach over it | risk (same limit as R104) |
| G416 | 82 | Attach or hang only on own RUNGS; do not grab other structure or damage it | Hooks and latches on RUNGS only; front rests against the SUBMERSIBLE frame while picking (leaning is not addressed) | pass; must be own colour's RUNGS (10.5.3 A) |
| G417 | 82 | No launching; "short distance" is not defined | 22 in/s tip from about 5 in above the lip | pass (low risk) |
| 10.5.3 (LEVEL 1, 2) | 65-66 | Contact with LOW RUNG; or fully supported by RUNGS | Hook touch in AUTO; latches hold it clear of the floor (computed 1.4 in) | pass if built to the model |
| 10.5.3 (LEVEL 3), G420 | 65-66, 83 | Start with chassis outside the zone; no HIGH RUNG contact while on the floor; end fully above LOW RUNG top, on HIGH RUNG only | See item 3. Cords or anything hanging lower than the chassis must also clear 20 in | risk |

- **Verdict:** fixable
- **Most likely inspection failure or penalty:** failing the expansion demonstration because the tilt and lift can reach past the 42 in box unless a combined limit stops them (R104).
- **Missing information:**
  - Allowed lift length at each tilt angle, with the front extension in and out, and the footprint of each climb pose
  - Stowed position of claw, extension and bucket, and what holds them
  - REV-41-3334 datasheet figures at 6 V; motor part number in the REV-41-1600 bundle
  - Sign, battery, switch and Control Hub positions
  - Interlock that stops a second pick while the bucket or claw holds a SAMPLE
  - Lowest point of the robot through climb step 3, and whether the claw can be opened by hand with power off
