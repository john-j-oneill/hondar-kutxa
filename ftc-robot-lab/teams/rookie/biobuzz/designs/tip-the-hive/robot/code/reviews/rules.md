# Rules check of the code: tip-the-hive (BIOBUZZ, manual TU12)

Read: `software.md`, `code/plan.md`, `code/TeamCode/`. File names below are in `.../org/firstinspires/ftc/teamcode/`. The program has no ball sensor or camera, so it cannot count, tell colours or see a TIP. Nothing here was run on a robot.

No rule is broken by what the program does on its own in a normal match. Three risks, worst first.

| Rule, page | What it requires | What the code does | Result |
|---|---|---|---|
| G404, p105 | No powered movement after TELEOP ends | `TipTeleOp.java:22,31`: the 120 s cut counts from this robot's PLAY, so it always comes after the field's 0:00, by however late PLAY was pressed. A held stick or shoot button keeps moving until then; a gate that is open at the cut closes after it (`Shooter.java:142`) | **risk**. Only the driver keeps to it (stop, controller down). Fix: `TELEOP_S` about 119 (`Tuning.java:101`) |
| G403, p105 | No powered movement between AUTO and TELEOP, including a twitch at TeleOp INIT | `TipTeleOp.java:15` calls `stopAll`, which sends the gate servo a position (`Shooter.java:142,151`). No motor moves. If the finger is not already exactly closed, it moves. Plan test 14 ("TeleOp INIT moves nothing") is not what the code does | **risk**, small. Fix: no servo command in TeleOp `init` (the first `loop` sends it), or the driver presses INIT only once TELEOP begins |
| G409, p107; G417, pp109-110 | Do not catch or deflect balls a TIPPED HIVE releases before they touch something else; move the HIVE only by LAUNCHING into an upward CELL | `AutoBase.java:127-139` fires 5 blind steps standing at about (-12.75, -51), nose near Y -36, on the side of the CELL being filled. If it TIPS mid-volley, spill may hit the nose (my estimate, not measured) and later balls hit the tipped CELL | **risk**, low: the manual treats accidental catches and misses as not likely STRATEGIC. Code cannot see a TIP. Watch it on a field |

## Other rules checked

| Rule, page | Kept by | Result |
|---|---|---|
| G304, p102 (start set-up) | INIT moves only the gate, then still (`AutoBase.java:66`). Wall, own side, 4 pre-loads, not in LOADING ZONE: driver | pass for code |
| G305, p103 (OpMode, 30 s timer) | `@Autonomous` with preselected TeleOp (`AutoRed.java`, `AutoBlue.java`); selecting and INIT: driver | pass |
| G401, p104 (no input in AUTO) | `AutoBase` reads no gamepad | pass |
| G402, p104 (own side in AUTO) | `AutoBase.java:32-41` stays at X below 0 for red, mirrored for blue; a drive or turn that fails stops the robot (`115-118`). Dead reckoning, untested | pass by computation |
| G403, p105 (end of AUTO) | `AutoBase.java:82,195-198`: all off and gate closed at 29 s or when done. A PLAY more than 1 s late relies on the Driver Station's 30 s timer, which also counts from PLAY | pass if PLAY is on time |
| G405, p105 (no ejecting from FIELD) | B is one 0.2 s reverse pulse (`Intake.java:98-103`); aiming the shot: driver | pass |
| G407, p106 (4 at most) | No count in code; the 10 s limit (`Intake.java:94`) is not a count. AUTO never collects on purpose | only the driver |
| G408, p106; G410, p107 (opponent NECTAR; early NECTAR in FLOWER) | No colour or time logic | only the driver |
| G412, p108; G413, p108 (under control; stop) | X and Stop switch everything off (`TipTeleOp.java:33-35,93-97`, `AutoBase.java:213-216`) | pass; stopping is the driver |
| G415, p109; G416, p109 (no grabbing; size) | Code extends nothing | pass for code; driving: driver |
| G417, p109 (HIVE frame) | Route clearance 7.1 in, computed (plan section 5); TeleOp: driver | pass in AUTO by computation |
| G418, p110 (FLOWERS) | AUTO route passes none closely; removing only POLLEN, only from the bottom: driver | only the driver in TeleOp |
| G411, G419-G421, pp108-112 (hoarding, opponents) | Nothing in code | only the driver |

**Verdict:** fixable (legal in a normal match; two small timing fixes)

**Most likely inspection failure or penalty:** powered movement just after the buzzer, because the program's 120 s starts at this robot's PLAY (G404).

**Missing information:**
- Whether the HIVE TIPS during the AUTO volley, and where the spill lands relative to the shooting spot.
- Measured AUTO route drift and time on a real field.
- Bench values for `GATE_CLOSED` and `GATE_OPEN`.
