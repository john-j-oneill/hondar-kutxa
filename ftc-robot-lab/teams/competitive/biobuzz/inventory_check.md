# Inventory check: competitive team, BIOBUZZ

Sources: `teams/competitive/parts.csv`, `teams/competitive/brief.jsonl`, `games/biobuzz/facts/robot.jsonl`, `inventory/kits/rev-ftc-starter-v3.1.csv`. Rule numbers and pages come from the facts file.

Counting conventions:
- "owned" = the brief says the team has them (**sourced**, brief-xx).
- "kit" = the starter kit's vendor list gives the quantity. Nobody has counted the kit, so these are **assumed**. The vendor list (rev-ftc-starter-v3.1.csv) matches the kit column in parts.csv.
- The brief has no `must` lines (its kinds are goal, context and have), so it sets no limits. Owning 8 of something is not a limit of 8.

## 1. Limited parts

### Motors: one overall design-to number

**Design to: 8 motors total** (rule cap, R503, p.131, robot-93). Available motors exceed this: 3 Core Hex plus 11 UltraPlanetary bundles, which is 14 motors.

| Motor kind | Part number | Available | Status |
|---|---|---|---|
| Core Hex motor | REV-41-1300 | 3 (2 owned + 1 kit, assumed) | **allowed**: REV Robotics Core Hex 12V DC, REV-41-1300 (R501 Table 12-1, p.129, robot-77) |
| HD Hex motor, inside the UltraPlanetary bundle | REV-41-1291 (per the bundle description; part number not given in parts.csv) | 11 bundles (8 owned + 3 kit, assumed) | **allowed if it contains REV-41-1291** (R501 Table 12-1, p.129, robot-76). Counts as usable. |
| UltraPlanetary Gearbox Kit & HD Hex Motor | REV-41-1600 (bundle) | 11 (as above) | The bundle's gearbox is judged on its own: COTS gearboxes are allowed with a legal motor (R501, robot-83, p.129). Single-speed gearboxes are the example of a single-DoF COTS part (R303, p.124, robot-47). The bundle's part number itself is **not listed** in Table 12-1. |

Motor ports take 2 motors each (R505 Table 12-3, p.131, robot-98). 8 motors need 4 motor ports. Brief allowance: none (no `must` lines).

### Servos

**Design to: 8 servos** (rule cap, R503, p.131, robot-94). 11 available (8 owned + 3 kit, assumed).

- REV-41-3334, "Smart Robot Servo V2": the rules are spec-based, not a part list (R502, p.130). The facts file has no servo part list, so the part number cannot be marked allowed or not allowed. Power ≤ 8 W at 6 V and stall ≤ 4 A at 6 V (robot-86, robot-87): **needs datasheet**.
- Servo ports take 2 servos each on approved regulating devices (robot-99, robot-101). 8 servos need 4 servo ports.

### Battery

**Design to: 1** (exactly one main battery, R601, p.132, robot-105). 1 available (kit, assumed).

- REV-31-1302, 12V Slim Battery: **allowed** (R601 Table 12-4, p.132, robot-111).

## 2. Required parts not listed

Every part below is required by a rule. None appears in `parts.csv` or in the kit vendor list. Each may be supplied by the team outside those lists, so they are marked not listed, not missing.

- **Robot controller, 1**: REV Control Hub (REV-31-1595), or an Android phone with a REV Expansion Hub (REV-31-1153). R701, p.136, robot-150.
- **Approved power regulating devices** for the motors and servos (R505, p.131, robot-96). Motors: 2 per port. Servos: 2 per port. The Control Hub or Expansion Hub ports are one option (robot-98, robot-99).
- **Main power switch, exactly 1** (R603, p.132, robot-119). Approved models: R603 Table 12-5, p.133, robot-120 to robot-125.
- **Main battery fuse, 20A** COTS ATM mini blade (R601, p.132, robot-106). Modifying or upsizing fuses is prohibited (R604, robot-128).
- **Robot signs, at least 2** in separate locations, each at least 6.5 in by 2.5 in red or blue, with team numbers (R401 to R403, p.126 to p.127, robot-53 to robot-68). Team-made.
- **Wire**: 18 AWG for main battery power (R609 Table 12-8, p.135, robot-137), 22 AWG for servo and motor circuits (robot-138). None listed.

## 3. Brief against the rules

- No conflicts. The brief sets no limits (no `must` lines), and every brief item that names a part is consistent with the rules, subject to the unknowns below.
- brief-03 (8 owned UltraPlanetary bundles): the bundle contains a motor that is allowed only if it is REV-41-1291 (unknown 1).
- brief-04 (8 REV servos): the rules are spec-based. Compliance needs the datasheet (unknown 2).
- brief-05 (2 Core Hex): allowed.
- brief-06 (starter kit v3.1): its mechanisms are allowed if they are official FTC StarterBot mechanisms (R301, p.124, robot-45). Other COTS major mechanisms built for a game task are prohibited (robot-43). See unknown 3.
- brief-07 and brief-08 (Bambu H2D; PLA, PETG, TPU): the facts file has no rule on print materials. Not checked.
- brief-01 (playoffs) and brief-02 (competitive): not rules.

## 4. Size check

The starting cube is 18 in (457.2 mm) per side (R102, p.119, robot-13 to robot-15). Every single-piece stock length in parts.csv fits:

- C channel 408 mm (16.1 in) and 248 mm.
- 15 mm extrusion 420 mm (16.5 in), 225 mm and 120 mm.
- 5 mm hex shafts 75 mm, 90 mm, 135 mm and 400 mm (15.7 in).

**Must be cut:** `REV-41-1365`, #25 roller chain, 10 ft (3048 mm), 1 roll. It is far longer than the starting size. Cut to length in the build.

## 5. Unknowns, most important first

1. **Bundle motor part number.** "UltraPlanetary Gearbox Kit & HD Hex Motor" (REV-41-1600) includes an HD Hex motor. It is allowed only if the motor is REV-41-1291 (R501 Table 12-1, p.129, robot-76). The vendor page should confirm this. It affects 11 of the 14 motors.
2. **Servo REV-41-3334 ("Smart Robot Servo V2") specs.** Power at 6 V and stall current at 6 V are needed for R502 (p.130). **Needs datasheet.** This decides whether the 8 servos can be used.
3. **Which kit parts are official StarterBot mechanisms.** R301 (p.124, robot-45) allows them. robot-43 prohibits other COTS major mechanisms built for a game task. The kit's mechanisms are not identified in the files.

Lower priority, not design-blocking:
- Core Hex part number conflict: Table 12-8 (R609, p.135, robot-140) lists REV-14-1300, while Table 12-1 (robot-77) lists REV-41-1300. Ours matches Table 12-1. Confirm before using the Table 12-8 wire sizes for Core Hex.
- Driver station: R901 (p.141, robot-168) limits the robot to one Android driver station. The facts file does not say one is mandatory.
- Kit contents are assumed, not counted.
