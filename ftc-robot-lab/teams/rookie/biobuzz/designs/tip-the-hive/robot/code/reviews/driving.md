# tip-the-hive code: drive coach review

Opinions from reading the code. Nothing was run on a robot. Worst first.

**1. Turning is far too fast, and it coasts.** (`Drive.arcade`, `update`; speed computed: confident. How badly a first-year copes: hunch.)
When: every line-up. Full right stick is +1/-1, about 470 deg/s free speed on the 14.4 in track. The 0.4 s ramp also applies when the stick is let go, so from the drive station the robot keeps spinning after the thumb is off (up to about 90 deg from full turn) and rolls about 12 in after full forward. Slow mode is still about 165 deg/s.
Fix: multiply turn by about 0.5 (a `TURN_SCALE`), ramp only the forward part, apply turn at once.

**2. The driver learns nothing without looking down.** (`Shooter` WAIT/BLOCKED, `TipTeleOp.matchText`; confident)
When: flywheel off, after X (next to A), after FAILED, or at 105 s. Right bumper then does nothing for 5 s, with the gate closed and no sound. The note says "press A first" even when the flywheel is FAILED. Pressing A at second 4 can still end in BLOCKED. PARK NOW is text only, so the park is missed.
Fix: rumble once when READY, twice on BLOCKED or FAILED, three long at `PARK_WARN_S`. Make bumper switch an OFF flywheel on, and restart the wait limit then. Give FAILED its own note.

**3. A loose drive encoder cable makes one wheel run flat out.** (`Drive` uses `RUN_USING_ENCODER`; test it)
When: a cable pulls out after a bump. The hub sees no speed and drives that side toward full power, even on a small stick push or in slow mode. The robot whips into a circle. AUTO's stuck check catches it after 1 s; TeleOp has none.
Test (10 min): on blocks, unplug the left encoder, push the stick a quarter.
Fix: `RUN_WITHOUT_ENCODER` for TeleOp (counts still read); keep the encoder mode for AUTO.

**4. AUTO always drives the long route.** (`AutoBase.STEPS`; hunch on the risk)
When: after the shot, about 100 in and four turns around the HIVE on dead reckoning, for a park worth about 3.5 average points (`action_values.md`, assumed rates). A heading error, a partner in the way or a HIVE clip ends it ABORTED somewhere odd, or worse. The only way to shoot and stay is to edit code.
Fix: in `init_loop`, a dpad choice "SHOOT ONLY / SHOOT + PARK", shown large, starting on SHOOT ONLY until the route has worked repeatedly in practice.

**5. One flywheel encoder cable ends all scoring.** (`Flywheel` FAILED; confident from the code)
When: the cable is loose. A retries, fails in 0.5 s, and the shooter never opens. The motor is fine, but the only scoring action is gone until someone finds the cable.
Fix: a deliberate backup button (not A) that runs `setPower(target / 6000)`, calls it ready after 2 s, and shows BACKUP on screen.

**Good, leave it:** release during a feed finishes the step; B is one pulse however long it is held; picking the wrong AUTO colour changes nothing but the label.

## Verdict

- **Scorecard:** none in code mode.
- **Verdict:** fix
- **What dies first:** the first line-up, with a nervous driver over-turning back and forth while the clock runs.
- **What I'd steal from this:** one AUTO step list that is correct for both alliances, so a wrong pick is harmless.
