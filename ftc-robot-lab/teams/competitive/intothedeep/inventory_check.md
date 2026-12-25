# Inventory check: competitive team, Into The Deep

Sources: `teams/competitive/parts.csv`, `teams/competitive/brief.jsonl`, `games/intothedeep/facts/robot.jsonl`, and manual Section 12 (ROBOT Construction Rules, V11) pages cited below. Starter kit contents come from `inventory/kits/rev-ftc-starter-v3.1.csv`, a vendor list. Nobody has counted the kit, so kit items are **assumed**.

The brief has no `must` lines, so it sets no limits. Its counts are holdings only.

## 1. Limited parts

| Part | Have | Rules allow | Brief allows | Design to | Status (rule, page) |
|---|---|---|---|---|---|
| Motor bundle REV-41-1600 (UltraPlanetary gearbox kit and HD Hex motor) | 11: 8 confirmed (brief-03) + 3 assumed (kit) | 8 motors total across all mechanisms (R503, p105; robot-66) | none | 8 motors combined, shared with Core Hex | allowed if it contains REV-41-1291 (Table 12-1, R501, p104). The bundle description gives no motor part number. Gearbox may be removed or swapped (R501; robot-61). |
| Core Hex motor REV-41-1300 | 3: 2 confirmed (brief-05) + 1 assumed (kit) | same 8-motor total (R503) | none | counts against the same 8 | allowed (Table 12-1, R501, p104). Part-number conflict, see section 5. |
| **All motors combined** | **14: 10 confirmed, 4 assumed** | **8** | none | **8** | Holdings exceed the cap by 6. |
| Servo REV-41-3334 (Smart Robot Servo V2) | 11: 8 confirmed (brief-04) + 3 assumed (kit) | 12 servos total (R503, p105; robot-67) | none | 11 | **not listed**. The Table 12-2 example is REV-41-1097, and the examples are "not complete list" (R502, p104-105). Legal only if the datasheet meets the spec below. Power and stall: **needs datasheet** (limit is 8 W mechanical and 4 A stall at 6 V, Table 12-2, p104). |
| Main battery REV-31-1302 (12V Slim) | 1 assumed (kit) | exactly 1 main battery (R601, p107; robot-76) | none | 1 | allowed (Table 12-4, p107). |
| Expansion Hub REV-31-1153 | 1 confirmed (brief-11) | 1 additional hub beyond the controller (R701.C, p113; robot-105) | none | 1 | allowed (Table 12-3, p106; R701, p113). The brief says "plenty"; only 1 is counted. Brief-12 is a preference, not a limit. |
| Robot controller (REV Control Hub REV-31-1595, or an allowed Motorola phone with an Expansion Hub) | **unknown**: no Control Hub or phone is listed | exactly 1 controller (R701, p113; robot-104) | none | 1 | REV-31-1595: **not listed** (none owned). Phone: **not listed**, and no model is named. Table 12-10, p114 lists the only legal models. An Expansion Hub alone is not a controller (R701.A or B). |

## 2. Required parts we don't have

The brief lists no parts that are required, so nothing is known to be missing from the brief side. The rules require the following, and none is in `parts.csv` or the kit list:

- **Robot controller**: one REV Control Hub (REV-31-1595), or an allowed phone with an Expansion Hub (R701, p113). Unknown; see section 1.
- **Main power switch**: exactly one, from Table 12-5 (R609, p108): AndyMark am-4969, REV-31-1387, or Studica 70182.
- **Main battery fuse**: COTS 20 A ATM mini blade in-line fuse (R601, p107; robot-77).
- **Wire**: 18 AWG for main battery and most motor power, 22 AWG for PWM and servo, 28 AWG for signal (R615, p111, Table 12-8). None is listed.
- **Two robot signs**: at least 6.5 in wide by 2.5 in tall, on solid red or blue background, on two surfaces at least 90 degrees apart (R401, p100; R402, p101; robot-52 to robot-56). None is listed.
- **Driver Station device** (operator side): REV Driver Hub REV-31-1596, or an approved Android device with an OTG cable (R901, p118). None is listed.
- **Gamepads** (operator side, optional but limited): only Table 12-12 models, maximum 2 (R904, p119). None is listed.

Not required: a grounding strap (R611, p109, only if the team grounds control electronics to the frame).

## 3. Brief against the rules

- **No conflict** between the brief's asks and the rules.
- **Motor holdings**: the brief's own 10 motors (8 UltraPlanetary and 2 Core Hex), plus 4 from the kit, are 14 motors. One robot may use 8 (R503). This is not a brief request, but it means the team owns more motors than one robot can use.
- **brief-09, camera and sensors**: a USB camera must be single-sensor and natively supported (R715, p117; robot-119). Programmable vision coprocessors are restricted (R703, p113).
- **brief-10, mecanum wheels**: allowed. Omni and mecanum wheels are exempt from the 1-DoF limit (R307 H-K; robot-50).
- **brief-07 and brief-08, printed parts (PLA, PETG, TPU)**: no fact in `robot.jsonl` restricts printed parts. No conflict found.
- **brief-12**: a preference against needing an Expansion Hub. Not a limit.

## 4. Size check

The starting configuration is 18 in (457.2 mm) on each side (robot-16 to robot-18; R101, p93). Stock longer than that must be cut:

- **REV-41-1365, #25 roller chain 10 ft** (3048 mm): longer than the starting size. Must be cut.

All other listed stock is 420 mm (16.5 in) or shorter. The longest is REV-41-1432 15 mm extrusion, 420 mm, which fits.

## 5. Unknowns, most important first

1. **Robot controller**: no Control Hub and no phone is listed. The brief says "old cell phone" Expansion Hubs, but no phone model is given. Only Table 12-10 Motorola models are legal (R704, p114). Without a legal controller the robot cannot be run legally (R701, p113).
2. **Smart Robot Servo V2 (REV-41-3334)**: not on the Table 12-2 example list. Power (8 W max) and stall (4 A max at 6 V) need the datasheet. Hub servo budget is 5 A across hub servo ports and the 5 V aux port, and 2 A across paired ports (R503, p105; robot-68, robot-69). The number of servo ports per hub is not in the facts.
3. **Kit contents are assumed**: the vendor list gives 3 UltraPlanetary bundles, 1 Core Hex, 3 servos, and 1 battery. If the kit is short, motors drop from 14 to 10, servos from 11 to 8, and the battery from 1 to 0. The battery is required, so a short kit means it must be bought.
4. **Core Hex part number conflict**: Table 12-1 (p104) lists REV-41-1300. The wire table (Table 12-8, p111; robot-97) lists REV-14-1300. The wire-size row for Core Hex (R615) depends on which number is meant. Needs a manual clarification, not an assumption.
5. **Bundle REV-41-1600**: the HD Hex motor's part number is not in the description. Legal only if it is REV-41-1291.
6. **Wheel surfaces (R201, p97)**: the 90 mm Traction Wheel (REV-41-1354-PK2) and the grip wheels (REV-41-1267, REV-41-2150-PK4, REV-41-2702-PK4) are traction devices. R201 bars surface features that damage TILE, and gives high-traction wheels as examples of damaging ones. The wheel surface data is not in the facts: **needs datasheet**.
7. **Hub port counts**: Table 12-3 gives load limits per port (2 motors per motor port, 2 servos per servo port). The number of ports per hub is not in the facts: **needs datasheet**.
8. **Parts list hygiene**: the Expansion Hub row in `parts.csv` has a blank category. Every row has a part number.

## Settled later, by the main session

**REV-41-3334 passes R502.** REV's page gives 13.5 kg-cm (1.32 Nm) of stall torque, 0.14 s per 60 degrees and a 2.1 A stall at 6 V. The manual's formula (0.25 x stall torque x no-load speed) makes that 2.5 W, against limits of 8 W and 4 A. A team must bring this page to inspection, because the manual's example list doesn't name this servo. Source: https://docs.revrobotics.com/rev-crossover-products/servo/smart-robot-servo-v2/srs-v2-specifications
