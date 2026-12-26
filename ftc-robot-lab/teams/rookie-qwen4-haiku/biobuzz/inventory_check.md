# Inventory check — team rookie, game BIOBUZZ

Stage 1B, step B2. Written 2026-12-25.

Sources read: `teams/rookie-qwen4-haiku/brief.md`, `brief.jsonl`, `parts.csv`, `printer.json`, `coach_notes.md`;
`games/biobuzz/facts/robot.jsonl`, `limits.json`, `gaps.md`; manual text pp. 129–136 (Section 12) to verify the allowed-parts tables.

**Starting fact (measured):** `parts.csv` is empty — header row only. `coach_notes.md` confirms: "We own no parts."
So for every part category, **how many we have is unknown, not zero**. Where a count matters below, the design
target is the smaller of the rules limit and the brief limit, with "what we have" left out.

Fact marks: **[sourced]** = from a fact id / rule ref or a named file; **[measured]** = read directly from a file in this
workspace; **[assumed]** = our estimate. No part specs are supplied from memory anywhere in this report; anything that
needs a datasheet says so.

---

## 1. Limited parts

Only two brief lines are `must` limits: brief-05 (max 4 motors) and brief-06 (max 4 servos) **[sourced: brief.jsonl]**.
Everything else in the brief is `prefer` or `context`, so it shapes choices but is not a hard limit.

Coach note: the motor and servo limits are for this one robot **[sourced: coach_notes.md]**. Note also that rule I302
counts motors, servos and other electronics across **all** mechanisms and configurations used at an event, whether run
at the same time or not [sourced: robot-03, I302 p. 22]. Designing to 4 + 4 on this robot leaves headroom under the
event total of 8 + 8 [sourced: robot-93, robot-94, R503 p. 131], but no second configuration may push the event total
over the rule limits.

| Part | How many we have | Rules allow | Brief allows | **Design to** | Our part number on the allowed list? |
|---|---|---|---|---|---|
| Motors | unknown (own none) [measured: parts.csv] | 8 [sourced: robot-93, R503 p. 131] | max 4 [sourced: brief-05, must] | **4** | Nothing to check — we own no motors |
| Servos | unknown (own none) [measured: parts.csv] | 8 [sourced: robot-94, R503 p. 131] | max 4 [sourced: brief-06, must] | **4** | No part-number list exists; legality is spec-based (below) |
| Main battery | unknown (own none) [measured: parts.csv] | exactly 1 [sourced: robot-105, R601 p. 132] | not mentioned | **1** | Table 12-4 exists (listed below); nothing of ours to match |
| Main power switch | unknown (own none) [measured: parts.csv] | exactly 1 [sourced: robot-119, R603 p. 132] | not mentioned | **1** | Table 12-5 exists (listed below); nothing of ours to match |
| Robot controller | unknown (own none) [measured: parts.csv] | exactly 1 (+ max 1 extra Expansion Hub) [sourced: robot-150, robot-151, R701 p. 136] | not mentioned | **1** | Only REV-31-1595 or REV-31-1153 (+ Android phone); nothing of ours to match |

### 1.1 Motors — allowed list (Table 12-1, R501 p. 129)

Verified against manual text p129.txt [sourced]. Only these motor part numbers are allowed [sourced: robot-70–82]:

| Motor | Part number(s) | Notes |
|---|---|---|
| AndyMark NeveRest 12V DC | am-3104, am-3104b | robot-70 |
| AndyMark NeveRest Hex 12V DC | am-3104c | robot-71 |
| goBILDA Yellow Jacket 520x Series 12V DC | 5201-0002-0026, etc. | 5201/5202/5203/5204 series; "etc." means other numbers in the series are covered [sourced: robot-72; manual p129] |
| goBILDA 5000 Series 12V DC | 5000-0002-4008, etc. | "etc." as above [sourced: robot-73] |
| Modern Robotics / MATRIX 12V DC | 5000-0002-0001 | discontinued [sourced: robot-74] |
| NFR Products Yuksel 12V DC | NFR-600-100-000 | robot-75 |
| REV Robotics HD Hex 12V DC | REV-41-1291 | robot-76 |
| REV Robotics Core Hex 12V DC | REV-41-1300 | robot-77; see unknown 6 (Table 12-8 prints REV-14-1300) |
| Studica Robotics Maverick 12V DC | 75001 | robot-78 |
| SWYFT Robotics Spike Motor | SR-MOTOR-DC-01 | robot-79 |
| TETRIX MAX 12V DC | 739530, 39530 | discontinued [sourced: robot-80] |
| TETRIX MAX TorqueNADO 12V DC | W44260 | robot-81 |
| WATTOS Stingray 12V DC | WDM12 | robot-82 |

Motors do not count toward the limit if they are factory-installed in a COTS computing device (used only as part of
that device) or integral to a COTS sensor, unmodified except for mounting [sourced: robot-84, robot-85, R501/R503].

**Bundles (motor sold with a gearbox).** Legal gearmotors are often labeled as a whole assembly; a legal motor may be
used with or without its provided gearbox and/or any other compatible gearbox [sourced: robot-83, manual p129]. When we
judge a bundle, each item is judged by its own rule: the motor must match Table 12-1 above, and the bundled gearbox is
a COTS component subject to the single-DoF limit — single-speed gearboxes are an example of a legal single-DoF COTS
mechanism [sourced: robot-47, R303 p. 124]. If a bundle description names an allowed item but gives no part number for
it, treat it as "allowed if it contains <part number>" and count it as usable. (No bundles are in our list yet — there
is no list.)

**Modifications.** Motors/servos may only be modified for: mounting brackets and output shaft incl. pinions, trimmed
leads and added connectors, maker-specified settings (e.g. continuous rotation where the maker specifies it), labels,
terminal insulation, repairs that keep specs, maintenance [sourced: robot-95, R504 p. 131].

**Power/control path.** All actuator control must come from an approved power regulating device [sourced: robot-96,
R505 p. 131]. Hub motor ports take 2 motors per port [sourced: robot-98, Table 12-3]; SPARKmini takes 2 motors per
device [sourced: robot-102]. With a 4-motor budget that is 2 ports/devices minimum — a design consequence, not a limit
on our count.

### 1.2 Servos — no part-number list; spec-based legality (Table 12-2, R502 p. 130)

There is **no allowed servo part-number list** in the manual. A servo is legal if it meets both limits at 6V
[sourced: robot-86, robot-87]:

- Rotary servo: mechanical output power ≤ 8 W and stall current ≤ 4 A. Power = 0.25 × stall torque (N·m) × no-load
  speed (rad/s), using 6V manufacturer data.
- Linear servo: no power limit; stall current ≤ 1 A [sourced: robot-88].

If a maker publishes no 6V specs, higher-voltage specs may be used, but the team must be able to document them
[sourced: robot-89]. Table 12-2 gives **example** servos "including, but not limited to": am-4954, Axon MAX+,
DS3235MG, FT5335M-FB, goBILDA 2000-0025-0003, REV-41-1097, Studica 75002; linear: Actuonix P8-100-252-12-R, Hitec
HLS12-3050-6V, Studica 75014 [sourced: manual p130.txt]. These are examples, **not** a whitelist — matching an example
number does not by itself prove the spec limits. The manual points to a separate "Inspection Quick Reference" document
for pre-approved servos; that document is not in this workspace **[unknown]**.

**Every servo candidate needs its datasheet** for output power, stall current and operating voltage range: "needs
datasheet". Nothing may be filled in from memory.

Servo supply voltage matters [sourced: robot-91, robot-92]: REV Control/Expansion Hub gives servos 5V; goBILDA Servo
Power Injector, REV Servo Power Module, Studica Servo Power Block and REV Servo Hub give 6V. Servos whose operating
range is e.g. 6–8.4V may not work properly on the hub's 5V [sourced: robot-91; manual p130].

Ports: approved servo devices take 2 servos per port/device [sourced: robot-97–101, Table 12-3 p. 131]. With a 4-servo
budget that is 2 ports minimum — design consequence only. Servo modifications are limited as for motors (robot-95);
continuous rotation only where the maker specifies it.

### 1.3 Main battery — exactly 1, from Table 12-4 (R601 p. 132)

The robot must contain 1 and only 1 approved 12V NiMH main battery; it is the only energy source for control and
actuation [sourced: robot-105, R601]. Only its fuse (replaceable with a COTS equivalent in-line 20A ATM mini blade
fuse [sourced: robot-106]) and connectors (Powerpole, XT30 or comparable rating [sourced: robot-107]) may be changed.

Legal batteries — only these makers and part numbers are legal [sourced: robot-108–114; manual p132]:

| Battery | Part number |
|---|---|
| AndyMark Flat Pack Battery DC 12V | am-5290 |
| goBILDA 12V NiMH Nested Battery | 3100-0012-0020 |
| Matrix 12V 3000mAh NiMH | 14-0014 |
| REV 12V Slim Battery | REV-31-1302 |
| Studica 12V 3000mAh NiMH | 70025 |
| TETRIX MAX 12V 3000mAh NiMH | W39057 (formerly 739023) |
| WATTOS 12V Battery | WT-NMH1230 |

The manual is explicit that many similar batteries exist but only the listed ones are legal [sourced: manual p132].
The brief sets no battery budget and no battery limit, so the design target is the rule's **1**. Extra USB battery
packs (≤ 100Wh) are allowed only for self-contained peripherals and LEDs, never to power actuators, and must stay
electrically isolated from hub-signal devices except powered USB hubs and the controller phone [sourced: robot-115–118,
R602 p. 132].

### 1.4 Main power switch — exactly 1, from Table 12-5 (R603 p. 132–133)

Exactly one main power switch must control all battery power to the power regulating devices [sourced: robot-119,
R603]. Legal switches [sourced: robot-120–125]: AndyMark am-4969, goBILDA 3103-0005-0001, REV REV-31-1387, Studica
70182, TETRIX W39129, WATTOS WTS-SW1220. It must be mounted where it is accessible and away from high-speed moving
parts and pinch hazards [sourced: robot-126]; secondary switches are allowed downstream on the 12V line
[sourced: robot-127]. Design target: **1**.

### 1.5 Robot controller — exactly 1 (R701 p. 136)

One programmable robot controller, the only source of actuator control [sourced: robot-150]: either a REV Control Hub
(REV-31-1595), or an Android phone connected to a REV Expansion Hub (REV-31-1153). At most one additional Expansion
Hub on top [sourced: robot-151]. Design target: **1** (+0–1 Expansion Hub).

Manual note relevant to a rookie team: the REV Control Hub is the only officially supported controller; teams choosing
a phone must test and verify compatibility, functionality and performance themselves [sourced: manual p136.txt].
Devices receiving signals from a REV hub must be powered by the main battery [sourced: robot-118, R602].

### 1.6 Rule-constrained items with no count limit (for when parts are chosen)

- **Grounding straps:** only needed if electronics are grounded to the frame; the frame must not carry current
  [sourced: robot-129]. Legal straps: AndyMark am-4648a, REV REV-31-1269, Swyft SR-Ground-01, and the strap must
  connect to a fully COTS component with XT30 [sourced: robot-130–133, Table 12-6 p. 133].
- **Wire gauge (R609):** 18 AWG minimum for main battery power and 11–20A circuits; 22 AWG for TETRIX MAX/Core Hex
  motors, servos, LEDs and fused circuits up to 10A; 28 AWG for small signal circuits. Wires supplied with legal COTS
  devices are exempt. Smaller wires in parallel do not count [sourced: robot-137–141, p. 135].
- **Vision:** only the Limelight 3A (LL_3A) may be reprogrammed; OpenMV Cam, Luxonis OAK-1 and Limelight 3G are
  prohibited [sourced: robot-153, robot-154, R702 p. 137]. Single-sensor UVC webcams are allowed as USB vision devices
  [sourced: robot-161, R708 p. 140]. The brief does not ask for vision.
- **Relays, electromagnets, solenoid actuators:** prohibited [sourced: robot-104, R506 p. 131].
- **Pneumatics/vacuum/airflow:** prohibited; sealed factory pre-charged gas springs and dampers are allowed; flywheels
  and rollers handling scoring elements are not "airflow devices" [sourced: robot-165–167, R801 p. 141].

---

## 2. Required parts we don't have

**The brief lists no part numbers at all, so nothing is known to be missing against the brief** [measured: brief.jsonl
contains no `part` values]. But the team owns nothing [measured: parts.csv; sourced: coach_notes.md], so **every**
rule-required item below is unowned and must be bought or fabricated before the robot can run or pass inspection:

- 1 legal main battery from Table 12-4, plus its 20A ATM mini blade fuse [sourced: robot-105, robot-106, R601 p. 132]
- 1 approved main power switch from Table 12-5 [sourced: robot-119, R603 p. 132]
- 1 robot controller: REV Control Hub, or Expansion Hub + Android phone [sourced: robot-150, R701 p. 136]
- Any motors and servos used must be legal per Table 12-1 / Table 12-2 — we own none [sourced: R501/R502 pp. 129–130]
- Wiring meeting the R609 gauges, in the R610 colors for the 12V/5V buses [sourced: robot-137–143, pp. 135]
- At least 2 robot signs, each ≥ 6.5 × 2.5 in with a solid opaque alliance-color rectangle and unpowered white team
  numbers ~2.25 in tall, supported by the frame [sourced: robot-53–68, R401–R403 pp. 126–127]. These are fabricated
  items (printable), not purchased parts, but they are required.

Inspection context: the robot must pass inspection before Qualification or Playoff matches [sourced: robot-01, rule
3.3 p. 21], presenting the complete robot and operator console with all match components [sourced: robot-02, I301
p. 22]; changes that may make the robot noncompliant should be re-inspected [sourced: robot-04, I303 p. 23].

Per the brief's own framing this is a buying plan, not a repair plan — but no purchase suggestions are made here.

---

## 3. Brief against the rules

Checked every brief line against the facts:

- **brief-05 / brief-06 (must: ≤ 4 motors, ≤ 4 servos):** stricter than the rules' 8 + 8 [sourced: robot-93/94]. No
  conflict; we design to the brief's 4 + 4.
- **"3D print everything else if possible" (brief-07):** nothing in the facts prohibits printed structure — raw
  materials and legal COTS parts may be cut, drilled, painted etc. [sourced: robot-46, R302 p. 124]. One boundary:
  current-season scoring elements or **replicas** may not be used as part of robot construction [sourced: robot-52,
  R305 p. 125] — so a printed fake POLLEN/NECTAR is not legal construction material.
- **"Cheap skateboard bearings if possible" (brief-10):** the facts do not mention bearings at all, in either
  direction, and a search of the manual text available in this workspace (pp. 76–171) finds zero occurrences of
  "bearing" [measured]. Not a conflict with any known rule, but **unverified** — see unknown 4.
- **Budget lines (brief-04, brief-09, brief-11):** wishes only; the rules set no cost limits. No conflict. Whether
  $250–350 actually covers legal motors + servos cannot be checked from these files (no price source anywhere) — that
  is an unknown (2), not a rules conflict.
- **Printer (brief-08):** Bambu P2S, 256 × 256 × 256 mm bed [sourced: printer.json, "maker specs, search result"].
  No rule bears on printability; no conflict.

Nothing in the brief asks for anything the rules disallow.

---

## 4. Size check

- **No stock is listed** (parts.csv is empty [measured]), so there is nothing to cut yet.
- The constraint for whatever arrives: at match start the robot must be fully self-contained in an **18 × 18 × 18 in
  cube** and all parts fully stationary [sourced: robot-13/14/15/16, R102 p. 119]. Any straight stock longer than
  18 in cannot lie along a cube edge and must be cut, or shown to fit inside the cube another way. Pre-loaded scoring
  elements may extend outside the starting cube [sourced: robot-17].
- After match start the robot may expand but must stay within 18 × 24 in horizontal and 29 in vertical, enforced
  **physically, not by software** [sourced: robot-20/21/22/23, R105/G416 p. 120]. Note gaps.md: anything that must
  pass under the HIVE frame should stay ≤ 28 in because of tolerances [sourced: gaps.md §10].
- Printed parts larger than the 256 mm bed must be split into pieces and joined; each joint adds assembly steps, which
  matters against brief-03's ~4–5 practices wish [sourced: printer.json; brief-03].

---

## 5. Unknowns (most important first)

1. **Servo choice and legality.** No servo exists in any file yet, and there is no servo part-number whitelist —
   legality is spec-based (≤ 8 W and ≤ 4 A stall @6V rotary; ≤ 1 A linear) and every candidate needs its datasheet for
   power, stall current and operating-voltage range, including whether it works on the hub's 5V: **"needs datasheet"**
   [sourced: robot-86–92]. The pre-approved servo list lives in an "Inspection Quick Reference" document not in this
   workspace [sourced: manual p130]. This also sets how much of the brief-09 budget servos take.
2. **Prices vs the budget.** No file contains any prices. Whether ≤ 4 legal motors + ≤ 4 legal servos fit brief-09's
   $250–350 (and brief-04's $450 with filament), and what the battery, switch and controller add, is unknown. Needs
   vendor quotes; not guessable from memory.
3. **Controller architecture.** Control Hub vs phone + Expansion Hub [sourced: robot-150] depends on whether the team
   owns a compatible Android device — unknown. The manual says the phone route is not officially supported and the
   team must verify it [sourced: manual p136]. This also changes port planning (2 servos/port, 2 motors/port) and how
   simple assembly stays for kids (brief-03).
4. **Skateboard bearings (brief-10).** No rule mention anywhere in the available manual text [measured]; legality,
   fit and the "cheap" claim are all unverified. Needs the full manual, a vendor page, or inspection.
5. **Battery runtime.** Table 12-4 names capacities (mostly 3000mAh) but no fact gives runtime per match; any
   endurance estimate will be assumed until tested.
6. **Core Hex part-number conflict.** Table 12-1 prints REV-41-1300 [sourced: robot-77] while Table 12-8 prints
   REV-14-1300 [sourced: robot-140]; gaps.md says to ask at inspection or in the Q&A. Only matters if that motor is
   chosen.
7. **goBILDA "etc." numbers.** The 520x and 5000 series rows give one example number plus "etc." [sourced: robot-72/73;
   manual p129]; exact part-number matching for those series needs the full vendor listing.

---

## Stage 2 impact

Nothing here blocks stage 2 (concepts): the design envelope is known — ≤ 4 motors, ≤ 4 servos [sourced: brief-05/06],
18 in starting cube [sourced: robot-13–15], no weight limit [sourced: robot-19] — and no brief line conflicts with the
rules. What stage 2+ must carry forward: servo legality needs datasheets before any concept is committed to a servo
plan (unknown 1), the budget feasibility of legal actuators is unpriced (unknown 2), and the controller choice is open
until we know whether the team has an Android device (unknown 3).