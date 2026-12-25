# INTO THE DEEP: what we don't know

Worst first. Page numbers are manual pages. "Silent" means the manual says nothing: that is neither permission nor a ban. Every range and "until then" value is **assumed** unless a source is named. Searches were over `manual/text/`.

## Could change the whole strategy

### 1. Does a SAMPLE or SPECIMEN scored in AUTO count again at the end of TELEOP?

- **Unclear.** p63, 10.5: achievements are "officially scored at the end of each MATCH period based on the status of the FIELD". Table 10-3 (p66) has points in both the AUTO and TELEOP columns. Read plainly, an element still in place at the end of TELEOP is part of the status of the FIELD then, so it would score twice. The other reading is that each element is credited once, in the period it was put there. No passage says which. Searched "again", "twice", "double", "both periods", "cumulat", "remain", "additional points", "carry", "end of ... period".
- **Why it matters:** the worth of AUTO, and so how much of the design and programming time goes to multi-element AUTO. A HIGH BASKET SAMPLE would be 16 or 8, a HIGH CHAMBER SPECIMEN 20 or 10.
- **Quickest way:** official Q&A, or an official scoring sheet or score breakdown.
- **Until then:** run both. See the table.

### 2. How fast and how early SPECIMENS can be made

- **Missing or unclear** (pp54-55, p61, pp88-89; G419, G431, G432):
  - No time for a HUMAN PLAYER to attach a CLIP (match flow is silent).
  - G431 C limits *placing into and retrieving from the OBSERVATION ZONE* to AUTO and TELEOP. The manual is silent on clipping the off-field SAMPLES and CLIPS together outside the field before they are needed (before AUTO, in the 8 s transition, or during play). Searched "clip", "HUMAN PLAYER", "outside", "transition".
  - G432 stops the HUMAN PLAYER breaking the wall plane while a ROBOT "is in" the OBSERVATION ZONE. It does not say whether any part counts (10.5.3 uses "fully or partially" only for PARKING). It does not say how far inside a SAMPLE must be before it may be retrieved.
  - "Fully clipped" (G412) is not defined.
- **Why it matters:** SPECIMEN against BASKET as the main cycle; whether a robot hands over with an extension or drives in; how two partners share one HUMAN PLAYER and one zone.
- **Quickest way:** official Q&A for the rule points; time a student clipping real pieces.
- **Until then:** assume any part of a robot in the zone locks the HUMAN PLAYER out. Times are in the table.

### 3. Whether the SUBMERSIBLE takes a hanging robot, or two or three

- **Missing** (p49, p51, 9.5; 10.5.3; R103): no load rating, no statement that the SUBMERSIBLE is fixed to the floor, no stiffness or sway. There is no robot weight limit. Only the BASKETS are described as secured (p52). Searched "weight", "anchor", "secured", "sway", "tip", "move the", "support".
- **Why it matters:** LEVEL 2 (15) and LEVEL 3 (30) are the largest single scores. Climber reach, peak load, swing, and whether partners can both hang on one 44.5 in RUNG.
- **Quickest way:** field CAD and assembly guide for the feet and joints; hang a measured load on a real or built SUBMERSIBLE.
- **Until then:** don't assume it holds still under an off-centre or swinging load, and don't assume two robots fit while climbing.

### 4. What "motionless" means for a hanging robot

- **Unclear** (p63, 10.5 A; G406, p79; 10.5.3): ASCENT is assessed 3 s after the timer or when all robots come to rest, whichever is first. G406 says robots must no longer be "actively controlled by DRIVERS", done by pressing stop "or by discontinuing any operation". It is silent on an OpMode that keeps holding a motor after the buzzer. Pressing stop may cut that holding power. Searched "motionless", "de-energiz", "hold", "power".
- **Why it matters:** a climber that holds with no power (ratchet, self-locking drive, over-centre hook) against one that needs a powered motor. 15 to 30 points.
- **Quickest way:** official Q&A; then test that the climber holds with the robot switched off.
- **Until then:** don't assume powered holding is available.

## Could change a mechanism

### 5. SAMPLE weight, stiffness, grip and size variation

- **Missing** (p53, 9.7.1): only 3.5 x 1.5 x 1.5 in. Figure 9-12 shows rounded edges, recessed faces and an X-shaped cross-section, not a solid block; no dimensions for these, and no material. Searched "weigh", "mass", "gram", "ounce", "material", "foam", "hollow", "rigid", "soft", "friction", "grip", "bounc", "tolerance".
- **Why it matters:** intake type, roller compliance and squeeze, gripper force, extension sag, bounce out of BASKETS.
- **Quickest way:** parts page for the SAMPLE; weigh, calliper and drop real ones.
- **Until then:** don't assume a weight or that faces are flat.

### 6. CLIP forces and fit

- **Missing** (p54, 9.7.2; p64, 10.5.2; G412): no force to snap a CLIP onto a SAMPLE, to push it onto a CHAMBER pipe, or to pull it off; no throat size; no rule on how it must sit beyond "fully supported". The CHAMBER is HIPS pipe (p50) with no stated deflection. Searched "force", "push", "pull", "snap", "attach", "detach".
- **Why it matters:** SPECIMEN scoring stroke, direction and motor size; how rigidly the gripper holds; whether a ROBOT can clip its own SPECIMENS.
- **Quickest way:** CLIP CAD for the shape; spring-scale test on real CLIP and pipe.
- **Until then:** don't assume a force. Design the stroke to push past first contact.

### 7. FIELD wall height

- **Missing** (p46, 9.1; p55, Figure 9-15): SPECIMENS may hang on the wall, but no wall height, rail section or inside width is given. Two perimeter versions are allowed. Searched "wall height", "height of the wall", "perimeter", "inside width".
- **Why it matters:** the height of a wall pickup, and reaching over the wall (G413 bans contact outside the FIELD).
- **Quickest way:** perimeter CAD or a tape measure.
- **Until then:** design the pickup height to be adjustable; assumed 10 to 14 in to the top of the wall.

### 8. BASKET geometry

- **Missing** (p52, Figures 9-10, 9-11): the post-side lip height, opening tilt, distance of the opening from each wall, post position, inner depth and how much the zip-tied basket moves. Only the lowest lip (25.75 and 43 in) and opening sizes are given. Positions in `field.md` are read off pictures. Searched "BASKET", "lip", "depth", "angle".
- **Why it matters:** lift height, deposit reach and wrist angle, AUTO accuracy.
- **Quickest way:** field CAD, then measure.
- **Until then:** post-side lip 1 to 3 in above the low lip; opening centre 4 to 9 in from each wall.

### 9. The pile in the SUBMERSIBLE, and what counts as CONTROL there

- **Missing** (p61, F): 60 SAMPLES "randomly placed"; silent on layers, orientation or how staff place them.
- **Unclear** (G410, G411, pp80-81): more than one is allowed only MOMENTARILY "while collecting". Intentionally pushing a SAMPLE to a preferred place is CONTROL. So raking pieces aside to reach the wanted colour can be read as herding or as collecting.
- **Why it matters:** intake that picks from above against one that sweeps; wrist rotation; colour sensing.
- **Quickest way:** official Q&A; dump 60 printed or real pieces in a taped 42.75 x 27.5 in box.
- **Until then:** don't assume sorting by sweeping is allowed, or that pieces lie flat and apart.

### 10. How short is "a short distance" (LAUNCHING)

- **Unclear** (G417, p82; glossary p143): shooting into the air is LAUNCHING, but expelling "a short distance" in normal operation is not the target. No distance. Searched "short distance", "throw", "shoot", "LAUNCH".
- **Why it matters:** flicking or dropping into BASKETS, NET ZONE and OBSERVATION ZONE from a distance.
- **Quickest way:** official Q&A.
- **Until then:** release at or over the target, with no air travel beyond the drop.

### 11. LEVEL 3 and ascent wording

- **Unclear** (pp65-66, 10.5.3; G420, p83): "completely above the top of the LOW RUNG" does not say whether dangling cords, hooks or a lowered extension count. The G420 rule and p83 box say the CHASSIS starts, and the box says remains, outside the SUBMERSIBLE ZONE; the p66 box says CHASSIS parts may swing in once the ascent has started. Contact with the vertical frame is allowed for stabilising, not support, and the line between is the referee's.
- **Why it matters:** climber packaging and swing control.
- **Quickest way:** official Q&A.
- **Until then:** every part above the LOW RUNG, and no reliance on the frame.

### 12. Horizontal positions of RUNGS, CHAMBERS and barrier

- **Picture only** (p49): CHAMBER X about +/-23.4, RUNG Y about +/-14.4, frame member sizes, outrigger shape. The barrier underside differs: p50 text says it sits on the TILES; Figure 9-9 shows it 1 to 2 in above the floor on the RUNG faces.
- **Why it matters:** reach into the SUBMERSIBLE, climber hook offset, anything that rests on or slides under the barrier.
- **Quickest way:** field CAD.
- **Until then:** +/-1 in on positions; don't assume a gap under the barrier.

## Minor

13. **SPIKE MARK count** (p61, A to C): the text can be read as 3 SAMPLES on each mark. Totals (20 = 3 + 2 + 15) and Figure 10-2 give 1 per mark. Use 1.
14. **SPIKE MARK positions** (p62): measured from the tile tooth edge, and the X position is picture only. Teams may nudge their own. Use +/-1 in until the CAD is checked.
15. **CHAMBER and BASKET capacity** (10.5.1, 10.5.2): no limit is stated; supported-through-others counts. See the table.
16. **Re-using your own scored pieces** (G410 D, G412): only de-scoring the *opponent* is banned. The manual is silent on moving your own SAMPLE from NET ZONE to BASKET, or a SPECIMEN from low to high CHAMBER. Searched "remove", "de-scor", "again". Ask the Q&A before relying on it.
17. **Leaving the FIELD** (10.8 p70; G408 box pp79-80; G431 E p88): 10.8 says departed pieces do not return; the G408 box lets the DRIVE TEAM bring them back through the HUMAN PLAYER; G431 E allows only those lost at the OBSERVATION ZONE. Assume lost.
18. **Resting against field parts** (G416, p82): grabbing and attaching are banned; leaning or bracing on the barrier, frame or a BASKET is not addressed. Don't depend on it.
19. **AprilTags 12 to 16** (p55): positions along the wall are picture only (tag 11 is on seam V, p56). Measure in the CAD or let the code calibrate.
20. **Field assembly tolerances** (p45): in the Field Compliance Checklist, which we don't have.

Two notes on `limits.json`: the 20 x 42 in box (R104) turns with the CHASSIS and the team picks the chassis orientation in it, so "width 20, length 42" is one choice of which axis is which. `holds` is 1 SAMPLE or SPECIMEN; CLIPS are unlimited (G410).

## Ranges to use in every match model

All **assumed**. Low is the pessimistic case.

| Unknown | Low | Middle | High | Basis |
|---|---|---|---|---|
| Times an element scored in AUTO and left in place is counted | 1 | 2 | 2 | gap 1; middle follows the plain wording of p63. Report results with 1 as well |
| HUMAN PLAYER, from zone clear to one SPECIMEN staged (s) | 10 | 6 | 3 | gap 2; no source |
| Off-field alliance SAMPLES that may be clipped before a zone visit, per alliance | 0 | 2 | 2 | gap 2; p61 D stages 2, less any preloaded |
| SPECIMENS that fit on one CHAMBER | 7 | 10 | 15 | 26.5 in width; pieces 1.5 to 3.5 in along the pipe |
| SAMPLES that stay in one BASKET | 8 | 14 | 20 | opening 8.85 x 5.5 in, about 6 in deep, piece about 8 in3 |
| Alliance ROBOTS that can ASCEND at LEVEL 2 or 3 in one match | 1 | 2 | 2 | gap 3 |
| Powered holding counts after the buzzer (0 no, 1 yes) | 0 | 0 | 1 | gap 4 |
| Neutral SAMPLES from the SUBMERSIBLE that go to your alliance (of 30) | 10 | 15 | 20 | shared pile; even split in the middle |

## Questions for the coach

1. Can you find an official answer (Q&A, scoring sheet or score breakdown) on whether pieces scored in AUTO and still there at the end count again?
2. Can you get real SAMPLES and CLIPS? If so: weigh a SAMPLE, and measure the force to push a clipped SPECIMEN onto a 1.05 in pipe and to pull it off.
3. With real pieces, how many seconds does a student take to clip and stage one SPECIMEN?
4. Is there a field or SUBMERSIBLE you can hang a load from, or will you build one? Does it shift or tip, and how much?
5. Do you have a field perimeter to measure the wall height, and the official field CAD for BASKET and RUNG positions?
