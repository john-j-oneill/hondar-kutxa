# Rules review, code: known-spots-only

Checked `TeamCode/`, `plan.md` and `software.md` against the manual (game rules V12, Section 10 V9). Nothing has run on a robot. Positions come from the repo's pretend robot, run on a copy with a footprint recorder; its sizes are the plan's assumptions, so they are computed, not measured.

**No rule fails.** AUTO stays on its own side apart from about 1 in of overhang, starts nothing before PLAY, uses its own RUNG, and cuts every motor at 29.5 s. The pretend 1+2 is DONE at 27.3 s. TeleOp knows nothing of the clock, the opponents or the field, so most in-match rules rest on the drivers.

## What to tell the drivers, or change

1. **The claw swings ahead of the stubs (G413 A).** Between BASKET and FLOOR the claw centre reaches about 1.8 in past the stub tips. Nothing stops A being pressed with the stubs on a wall or in the basket corner. SCORE is safe: it lowers only after a back-off that arrived (`Superstructure.java:240-245`). Drivers: back off first.
2. **A blocked basket approach is taken as arrived (G404, G416).** After 2 s `AutoBase.java:130-133` writes the corner position whether or not the robot got there. If something stopped it up to 8 in short, later points shift by up to about 5.7 in, and the right side could reach about 7 in past the middle line near the rung.
3. **AUTO's clock starts at the press of start (G402, G405).** A press d seconds late moves the 29.5 s cut to 29.5 + d. It matters only if the real robot is still moving then.
4. **A latch that doesn't close leaves the lift powered (G406).** `Superstructure.java:284-289` holds the robot and warns. Stopping the OpMode then drops it. Start the hang early enough to see the warning.
5. **Drivers only:** release the controls or press stop at the buzzer (G406); after HUNG, don't press Back twice (it pulls the latch, `Superstructure.java:179-182`).

## Findings

| Rule, page | Requires (my words) | What the code does, or who keeps it | Result |
|---|---|---|---|
| G303, p77 | Legal start, motionless after INIT | No motor power or servo command in `init()` (`AutoBase.java:23-27`, `TeleOpMode.java:14-18`). Start pose S is against the blue wall, outside both zones (computed). Team places the robot | pass |
| G303 I, p77; 10.3.1, p61 | Preload touching the robot | Claw is not commanded until PLAY (`Hand.java:36-44`), so nothing powered holds the preload during set-up | can't tell: do unpowered jaws keep a SAMPLE? |
| G304, p77 | Select and INIT an OpMode | Four OpModes, TeleOp preselected after AUTO; no default. Drivers | pass if they INIT every match |
| G401, p78 | No driver input in AUTO | AUTO reads no gamepad | pass |
| G402, p78 | Press start promptly | Drivers; item 3 | pass if prompt |
| G403, p78 | AUTO OpMode ended by 30 s | Motors off at 29.5 s (`AutoBase.java:43-64`). The OpMode keeps looping unpowered until the DRIVER STATION timer or stop; the timer must be on | pass |
| G404, p78 | In AUTO don't touch opponents in their half, their staged SAMPLES, or push pieces across | All points are at negative X. Footprint reaches about X +1.1 in near the rung; their staged SAMPLES are at +24 | pass; see item 2 |
| G405, p79 | No powered movement between periods | `end()` cuts drive, lift and arm; lift sinks by gravity, which the box allows. TeleOp INIT moves nothing; the 40 mm lift off the rung waits for PLAY (`Superstructure.java:41-50`) | pass; item 3 |
| G406, p79 | No driver control after TELEOP | No code; an automatic back-off or hang runs on until stop | driver |
| G407, G408, p79-80 | No misuse of pieces; no ejecting them from the FIELD | Claw only places or drops. Timed-out basket approach would drop the preload where it is, not eject it | pass in code; aim is the driver's |
| G409, p80 | Don't damage pieces | Jaw force is a servo position, unset on the bench | can't tell |
| G410, p80 | One SAMPLE or SPECIMEN at a time | One claw; AUTO takes one per trip. Nothing sees a piece carried under the frame; `software.md` drivers' rule only | risk |
| G411, G412, p81 | No opponent-colour pieces; no de-scoring | No colour sensing | driver |
| G413, p81 | No hazard; nothing outside the FIELD | Back stops drive and sequences; stall cuts and soft ends; arm power capped. Item 1 | risk |
| G414, p81 | Stop when told | SDK stop; the code does not override it | pass |
| G416, p82 | Don't grab, hang from or damage field parts, own RUNGS excepted | AUTO rests the claw on the +Y (blue) LOW RUNG, rotated correctly for red; lift unpowered or a 0.15 push (`AutoBase.java:207-219`). Arm stall at CHAMBER stops and lifts off (`Superstructure.java:311-321`). Which RUNG in TeleOp: driver | pass |
| G417, p82 | No launching | Pieces are released by opening the claw | pass |
| G418, p83; R104, p94 | Stay in 20 x 42 in | Longest computed reach, hooks to claw, is about 21 in along the 42 in side; code has no other extension | pass |
| G419, G431, p83, p88 | Keep clear of the human player and their pieces | TeleOp has no field position. WALL close lifts and backs off 152 mm by itself (`Superstructure.java:208-216`) | driver |
| G420, p83; 10.5.3 B, p65 | Start ASCENT with CHASSIS outside the SUBMERSIBLE ZONE | AUTO: wheels end at least 4 in outside; only the claw reaches in (computed). HANG only from HANG UP (`Superstructure.java:168-176`); where is the driver's | pass in AUTO; driver in TeleOp |
| G421-G424, p84-85 | No damaging, tipping, pinning, shutting down play | No automatic move seeks a robot; AUTO stops at a blocked leg except the creep legs, which have time limits | driver |
| G425, G426, p85 | NET and OBSERVATION ZONE protection | AUTO enters neither of the opponents' zones | pass in AUTO; driver |
| G427, p86 | Don't touch a protected climber in the last 30 s | No code | driver |
| 10.5, p63; 10.5.3, p65 | Scored as things rest after the period | Latch closes only with sensor and height agreeing (`Latch.java:16`), then lift power 0. AUTO leaves the claw on the rung for LEVEL 1 | pass (no legality issue) |

- **Verdict:** legal
- **Most likely inspection failure or penalty:** carrying a second SAMPLE under the frame while holding one, which the program cannot see (G410).
- **Missing information:** whether the unpowered claw holds a preload; jaw closing force; where the claw passes relative to the real wall and BASKET during a BASKET to FLOOR swing; AUTO's real running time; whether powered holding counts after the buzzer (the manual section read does not say).
