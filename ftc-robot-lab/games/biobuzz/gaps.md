# BIOBUZZ gaps: what the manual leaves out, leaves unclear or contradicts

Manual version TU12. Worst first within each group. "Searched" lists the words tried in `manual/text/`. The field CAD, Event Field Setup Guide, Field Acceptance Checklist (Section 9.1, p. 61) and the official Q&A (Section 1, pp. 17-18, open since 28 Sep 2026) have not been read, so any of them may close a gap. Check them first.

## Could change the whole strategy

### 1. How many POLLEN or NECTAR it takes to TIP a HIVE
- **Missing:** The manual says only "enough" (Section 9.6, p. 67; Section 10.5.1, p. 85). No count, weight, damper resistance or pivot torque. It does not say whether launch speed, or where a ball comes to rest in the CELL, changes the count. The first TIP starts with 3 NECTAR already in the CELL (Section 10.3.1, p. 82), so it likely differs from later ones.
- **Searched:** weigh, mass, grams, oz, enough, to TIP, how many, number of POLLEN, damper, counterweight, calibrat.
- **Why it matters:** A TIP is 20 points and the POLLINATOR RPs need 4 and 7 TIPS (Tables 10-2, 10-3, p. 89). The count sets how fast the robot must collect and launch, and whether holding only 4 (G407) means one trip or several per TIP.
- **Find out:** Field Acceptance Checklist functional tests first. Then count balls on a real HIVE: POLLEN only, NECTAR only, and starting from 3 NECTAR.
- **Until then:** Don't assume one number. 3 NECTAR alone do not tip it (sourced, staging). For estimates, try 4 to 15 additional POLLEN (assumed) and see where the answer changes.

### 2. What happens to the balls after a TIP
- **Missing:** Whether the CELL empties completely, where and how far the balls scatter, how many roll to the opponent's side or under the frame, and how long the HIVE takes to settle. G409 (p. 107) only says a robot may not catch or deflect them before they touch something else.
- **Searched:** spill, roll out, fall out, released, drop out, empt, TIPPED.
- **Why it matters:** There are 40 POLLEN. Reusing spilled balls may decide how many TIPS are possible, and whether to collect under the HIVE or go elsewhere. The up CELL also switches between the audience and far side each TIP (from Figure 9-10, p. 69), so the launch spot moves.
- **Find out:** Physical test on a HIVE, filmed from above. Repeat about 10 times.
- **Until then:** Don't assume. Do not count on balls landing in a known spot.

### 3. Whether a NECTAR low in a FLOWER locks in the POLLEN above it
- **Unclear:** POLLEN is removed from the bottom (G418, p. 110). Figure 10-5 (p. 87) draws the lowest NECTAR sitting in the middle ring and poking out below it. The middle ring's hole size is not given, and no text says whether a 3.6 in. NECTAR passes it or blocks it. NECTAR may not be removed (G418.B).
- **Searched:** middle ring, FLOWER, Retrieval, remove.
- **Why it matters:** It decides whether a bottom NECTAR (5 points) also cuts off that FLOWER's POLLEN supply for both alliances for the rest of the MATCH. NECTAR may only go in during the last 60 seconds (G410, p. 107).
- **Find out:** Field CAD for the middle ring hole, then drop a NECTAR and POLLEN into a real or printed FLOWER.
- **Until then:** Assume it blocks (assumed, read from Figure 10-5).

### 4. What the opponent may do to your scoring and supply
- **Silent or unclear:**
  - No launch zone or shooting position is defined, and no rule protects a robot that is lining up a shot. The manual is silent.
  - G417 (p. 109) allows launching into "an upward-facing CELL" without saying whose. It treats launching to impede an opponent's TIP as likely STRATEGIC, but the manual is silent on launching into the opponent's up CELL to add to it or tip it.
  - No rule protects a LOADING ZONE from an opponent, although NECTAR must enter there (G427, p. 115) and PARK is scored there. The manual is silent.
- **Searched:** protected, block, defense, defensive, opponent's HIVE, opposing CELL, LAUNCH.
- **Why it matters:** Whether the robot needs to shoot from several places or shoot quickly, and whether late NECTAR and PARK can be relied on. PINS are limited to 3 seconds (G421, p. 112); other blocking is ordinary play as far as the text goes.
- **Find out:** Official Q&A.
- **Until then:** Don't assume any protection. Don't plan to use the opponent's CELL either way.

## Could change a mechanism

### 5. POLLEN and NECTAR physical properties
- **Missing:** Mass, stiffness, bounce, surface friction and hole pattern. Size and roundness "may vary" with no limits (Section 9.8, p. 72). Only the nominal 2.8 and 3.6 in. and part numbers am-5851 and am-5852 are given.
- **Searched:** weigh, mass, grams, oz, durometer, hardness, compress, stiff, bounce, restitution, friction, deform, variation.
- **Why it matters:** Launcher wheel material, compression, spin and speed; intake grip; how two sizes feed through one path; whether balls bounce out of a CELL.
- **Find out:** Buy the real balls. Weigh and measure several of each, drop them on TILE, and squeeze them with a known force.
- **Until then:** Don't assume mass or stiffness. Allow diameter +/- 0.15 in. (assumed).

### 6. The bottom of a FLOWER: how POLLEN comes out
- **Missing:** The force needed to pull a POLLEN out of the lower ring (2.79 in. hole, 2.8 in. ball), whether the next one then drops by itself or can jam, and how many of the 4 staged POLLEN start at retrieval height. Middle ring thickness, pipe diameter and spacing, and how far the FLOWER stands off the wall are not given (Section 9.7, Figure 9-12, pp. 70-71).
- **Searched:** FLOWER, Retrieval, middle ring, extrusion.
- **Why it matters:** Intake height and shape. A ball on the 0.43 in. ring leaves about 0.3 in. under the middle ring (3.55 - 0.43 - 2.8, computed from nominals, each +/- 1 in. by the general tolerance).
- **Find out:** Field CAD, then a pull test on a real or printed FLOWER with a full stack.
- **Until then:** Assume a robot with an intake that reaches the bottom opening can pull POLLEN out (the coach's decision, for every concept alike). It is still untested. Use the Figure 9-12 sizes to start a test rig.

### 7. The top of a FLOWER: placing and capacity
- **Missing:** How many balls fit in the scoring volume. Figure 10-5 D draws about 8 in it (read from picture; mix of sizes). Whether a ball dropped with some error rolls in or bounces off the 1.25 in. backstop is not said.
- **Searched:** FLOWER, scoring volume, backstop.
- **Why it matters:** Accuracy of the placer: a NECTAR has about 0.2 in. a side in the 4.0 in. ring (computed, nominal). Capacity limits the value of one FLOWER at 2 points per ball.
- **Find out:** Printed top ring and backstop with real balls; field CAD for capacity.
- **Until then:** Capacity 5 to 9 balls (assumed, read from Figure 10-5).

### 8. CELL entry: rebound, surfaces and capacity
- **Missing:** Panel and floor material, how hard a shot can be before it bounces out or passes through, rim width, and how many balls the CELL holds. Only the opening (20 x 14 in.) and depth (12 in.) are given (Section 9.6.2, pp. 68-70).
- **Searched:** CELL, bounce, hold.
- **Why it matters:** Allowed launch speed and arc, and so shooting distance and launcher consistency.
- **Find out:** Field CAD for geometry; launch tests into a real or mock CELL.
- **Until then:** Don't assume a bounce-out limit.

### 9. Positions only known from pictures
- **Missing:** FLOWER centres, how far the CELL opening edges are from the field centre line, AprilTag cluster positions and heights, and NECTAR tray position are not given as numbers (see `field.md`, "Read off the picture" and "Not given"). The labelled heights 53.5 and 30.6 differ from the tilt geometry by 1.4 in. (computed in `field.md`; within two tolerances).
- **Why it matters:** Launch table, autonomous paths, camera aim.
- **Find out:** Field CAD; then measure the event field during calibration time (T405, p. 147).
- **Until then:** `field.md` values, +/- 2 in. (assumed). Keep them adjustable in software.

### 10. Driving under and around the HIVE Structure
- **Missing:** Crossbar, panel and base member sizes, what stands above the TILES at the base, and the clear space under the frame. Panels "may not be present at all events" (Section 9.6.1, pp. 67-68).
- **Searched:** frame, crossbar, clearance, under the HIVE, mounting strips.
- **Why it matters:** The down CELL's lowest point is 30.6 in. and the robot limit is 29 in. (Figure 9-10; R105, p. 120): a 1.6 in. margin with a +/- 1 in. tolerance. Whether the robot can cross the middle shapes every path.
- **Find out:** Field CAD.
- **Until then:** Keep anything that must pass under at 28 in. or less (assumed). Don't assume you can cross the frame base.

### 11. AprilTags move with the HIVE
- **Gap:** The only tags the manual describes are under the CELLS (Section 9.9, pp. 72-75), which tilt 30 degrees and swap between two heights at each TIP. It describes no tag fixed to the field or wall.
- **Searched:** AprilTag, cluster.
- **Why it matters:** Camera height and pitch, and whether localisation needs odometry as well.
- **Find out:** Field CAD for the two tag poses; a camera test from likely shooting spots.
- **Until then:** Don't assume a fixed reference. Rough tag heights 49.9 in. (up) and 34.2 in. (down), computed in `field.md`.

### 12. Perimeter wall
- **Missing:** Height and thickness. Other perimeter versions than am-0481 may be used (Section 9.2, p. 62).
- **Searched:** wall height, perimeter height, wall tall, am-0481.
- **Why it matters:** Reaching FLOWERS, wall alignment, PARK and GARDEN approaches, and whether missed shots leave the field.
- **Find out:** Part page or field CAD; measure.
- **Until then:** Don't assume.

## Minor

- **RP thresholds contradict themselves.** Table 10-3 (p. 89) lists Regional Championship values, and the note below says they "will be announced in Team Updates". Also failed our fact check (score-69, unclear). Find out: Team Updates. Until then: 16, 4, 7 (sourced, may change).
- **Bottom NECTAR and owner wording.** "The bottom-most NECTAR of its color" (p. 86) can read as one winner per color. Figure 10-5 (p. 87) marks one TOP and one BOTTOM per FLOWER. Until the Q&A says otherwise, use the figure.
- **Start positions, Figure 11-1 (p. 103), checked by eye.** It draws legal starts on all four walls of a robot's own half, at angles, as non-square shapes, wrapped around a FLOWER and notched around a LOADING ZONE, and one beside a GARDEN with staged POLLEN. It has no dimensions and shows no pre-loads. It adds no conflict with G304 (p. 102). How close a wrap may come to a FLOWER is judged only by "not contacting or in the scoring volume" (G304.D).
- **When a TIP counts.** The definition needs damper contact, but volunteers are not expected to watch for it (p. 85). Matters only for TIPS at the end of AUTO or the MATCH. Leave a margin.
- **Core Hex part number.** Table 12-1 (p. 129) gives REV-41-1300 and Table 12-8 (p. 135) gives REV-14-1300. Ask at inspection or in the Q&A if it matters.
- **FIRST Championship and Premier Events** may change element numbers and thresholds (Sections 10.3.1, 10.5.5).

## Ranges to use in every match model

Facts about the field are the same for every team, so every team's model uses these. All **assumed**. Low is the pessimistic case.

| Unknown | Low | Mid | High | Gap |
|---|---|---|---|---|
| POLLEN that must land for the first TIP, on top of the 3 staged NECTAR | 15 | 8 | 4 | 1 |
| POLLEN that must land for each later TIP, from an empty CELL | 21 | 12 | 7 | 1 |
| Share of balls pushed towards a GARDEN that end up scoring (the strip is 2 in. deep) | 0.4 | 0.7 | 0.9 | - |

**When POLLEN may go into a FLOWER.** The note on p. 86 (score-36) says no FLOWER scoring before one minute remains, "per G410". G410 itself (p. 107, match-57) bans only NECTAR. Until the official Q&A settles it, every model's main case puts nothing into a FLOWER before the last 60 s. Show early POLLEN as an alternative.

## Questions for the coach

1. Can you get real POLLEN and NECTAR (am-5851, am-5852), and weigh, measure and drop-test a few of each?
2. Can you get time on a full or partial field with a HIVE (yours, another team's or a practice site) to count balls to a TIP and film where they spill?
3. Can someone open the official field CAD and read off the FLOWER middle ring hole, CELL positions, frame base and wall height?
4. Can your team's Q&A account search for, or ask about, launching into the opponent's CELL and any protection for shooting or the LOADING ZONE?
5. Do you have access to a FLOWER, or should we plan to print a test copy to try pull-out force and whether a low NECTAR blocks the POLLEN?
