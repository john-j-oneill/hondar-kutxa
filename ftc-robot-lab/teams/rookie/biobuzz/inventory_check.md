# Inventory check: rookie team, BIOBUZZ

Sources:
- `teams/rookie/parts.csv`: header row only, no parts listed (measured).
- `teams/rookie/brief.jsonl`: brief-01 to brief-09. Lists limits and wishes, no parts or part numbers.
- `games/biobuzz/facts/robot.jsonl`: rule entries robot-01 to robot-175. Rule figures are sourced from the page and rule given in each entry.

**Headline:** parts.csv lists nothing, so how many of each part we have is **unknown**, not zero. The brief names no parts. So no part can be checked against the allowed lists, and no part is known to be missing from the brief.

## 1. Limited parts

| Part | We have | Rules allow | Brief allows | Design to | Part number check |
|---|---|---|---|---|---|
| Motors | unknown (not listed) | 8 (R503, robot-93, p.131) | 4 (brief-04) | **4** | No part number given, so not listed |
| Servos | unknown (not listed) | 8 (R503, robot-94, p.131) | 4 (brief-05) | **4** | No part number given, so not listed |
| Main battery | unknown (not listed) | exactly 1 (R601, robot-105, p.132) | none | **1** | No part number given, so not listed |
| Robot controller | unknown (not listed) | exactly 1 (R701, robot-150, p.136) | none | **1** | No part number given, so not listed |
| Main power switch | unknown (not listed) | exactly 1 (R603, robot-119, p.132) | none | **1** | No part number given, so not listed |

- The design-to number is the smallest of the figures that are known. With no "we have" count, it is the smaller of the rule limit and the brief limit. Where the brief sets no limit, it is the rule limit.
- Brief limits (4 motors, 4 servos) are within the rule limits (8 and 8). Rule R503 counts all configurations together, used at the same time or not (robot-03, I302, p.22), so the caps apply to every mechanism combined.
- **Servo power and stall:** needs datasheet. Rule limits are 8 W and 4 A stall at 6V (robot-86, robot-87, p.130). No servo has a part number here, so none can be checked. For servos with no 6V data, see robot-89.
- **Motor part numbers:** none given. The allowed list is robot-70 to robot-82 (R501 Table 12-1, p.129). Until a part number is listed, its status is **not listed**.

## 2. Required parts not listed

The brief lists no parts at all, so nothing from the brief is known to be missing. The rules below require these parts. None is listed in parts.csv, so whether we own them is unknown:

- One approved 12V NiMH main battery (R601, robot-105, p.132). Approved part numbers are robot-108 to robot-114.
- One 20A ATM mini blade fuse for the battery (R601, robot-106, p.132).
- One main power switch (R603, robot-119, p.132). Approved part numbers are robot-120 to robot-125.
- One robot controller: a REV Control Hub (REV-31-1595), or an Android phone with a REV Expansion Hub (REV-31-1153) (R701, robot-150, p.136).
- At least two robot signs on separate, adjacent or opposite faces at least 90 degrees apart, each at least 6.5 x 2.5 in, with a solid red or blue background and supported by the frame (R401 and R402, robot-53, robot-54, robot-56, robot-57, robot-58, robot-60, p.126-127).
- Team number in solid opaque white Arabic numerals, about 2.25 in tall, with about 0.25 in of background, not stacked (R403, robot-64 to robot-67, p.127).

## 3. Brief against the rules

- **brief-04, brief-05 (4 motors, 4 servos):** within R503 (8 and 8). No conflict.
- **brief-02 (something similar to the REV kitbot):** possible conflict. COTS major mechanisms purpose-designed for a game task are prohibited (R301, robot-43, p.124), except a COTS drive chassis (robot-44) and mechanisms from official FTC StarterBots (robot-45). The robot must also be built by the registered team (R101, robot-12, p.118). Our files do not contain the kitbot's contents, and do not say whether the REV kitbot is an official StarterBot. **Unresolved.**
- **brief-03 (one solid way to score), brief-08 and brief-09 (pollen launch as the ballpark):** no rule found that bans a scoring mechanism as such. Rules that apply:
  - Scoring elements or replicas may not be used as construction material (R305, robot-52, p.125).
  - Gouging, tearing off pieces or repeatedly marking scoring elements is a violation (R201, robot-30, p.122).
  - Pneumatics, pressure or vacuum generation, and high-speed airflow devices are prohibited (R801, robot-165, p.141).
  - High-speed flywheels or rollers that handle scoring elements are not, by themselves, airflow devices (R801, robot-167, p.141).
- **brief-06 (3D print what is not bought):** no rule found against it. Raw materials and legal COTS parts may be modified (R302, robot-46, p.124). Fabricated items are permitted (robot-51, p.125). A COTS part with added mounting holes becomes a fabricated item (robot-10, p.117).
- **brief-07 (printer is a Bambu P2S), brief-01 (rookie team):** no rule conflict found.

## 4. Size check

- No stock is listed in parts.csv, so there is no stock to check for cutting.
- Starting configuration: within 18 in wide, 18 in long and 18 in high (R102, robot-13 to robot-15, p.119). Pre-loaded scoring elements may extend outside this (robot-17).
- After match start: within 18 x 24 x 29 in (R105, G416, robot-20 to robot-22, p.120), physically constrained without software (robot-23).
- Measure each part once it is listed.

## 5. Unknowns, most important first

1. **parts.csv lists nothing.** How many of each part we have is unknown, and no part can be checked against the allowed lists. This affects every section above. The team needs to list what it owns.
2. **Kitbot status (brief-02).** Whether the REV kitbot, or any of its parts, counts as a COTS major mechanism under robot-43, an official StarterBot under robot-45, or a drive chassis under robot-44. This decides whether the "similar to the kitbot" goal is legal as written. The manual section or the coach needs to answer it.
3. **Servo and motor specs.** No servo or motor is listed, so none can be checked. Servo power and stall need a datasheet (robot-86, robot-87). The Core Hex part number conflicts between the two tables in the manual: REV-41-1300 in Table 12-1 (robot-77) and REV-14-1300 in Table 12-8 (robot-140). Check the manual before choosing one.

## Reply

- **Design-to numbers:** motors 4, servos 4, main battery 1, robot controller 1, main power switch 1.
- **Not allowed:** none found in the brief itself. The kitbot goal (brief-02) may conflict with R301 (robot-43), pending item 2 above.
- **Required and not listed:** all of section 2, because parts.csv lists nothing.
- **Top three unknowns:** (1) parts.csv lists nothing; (2) kitbot status under R301; (3) servo and motor specs and part numbers, including the Core Hex conflict.
