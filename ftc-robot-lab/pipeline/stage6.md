# Stage 6: robot code

The Java for one finished robot, compiled against the real FTC SDK and tested on a pretend robot. Needs stage 5's `software.md` and CAD. One team at a time.

| Step | Who | Model | Writes (in `designs/<concept>/robot/code/`) |
|---|---|---|---|
| J1 | `code-planner` | Sonnet | `plan.md`, the hardware configuration file |
| J2 | `code-writer` and `code-tester`, at the same time | Sonnet | `TeamCode/`; `sim/` |
| J3 | main session | | runs `scripts/code.py`, sends each failure to whoever got it wrong |
| J4 | `code-reviewer`, `rules-inspector`, `drive-coach`, the last two in code mode | Sonnet | `reviews/` |
| J5 | `code-writer` and `code-tester` again, one round | Sonnet | fixes, a test for each bug found, `README.md` |
| J6 | main session | | `designs/stage6.md`, a zip of `TeamCode/` |

That is 8 agent runs per robot, plus any that J3 sends back.

## Rules for the main session

- The rules in the earlier stage files still apply. Tell the coach how many runs are coming.
- **Check the SDK version first.** Compare `SDK` in `scripts/code.py` with the newest release of `FIRST-Tech-Challenge/FtcRobotController`. A new season's SDK usually changes what the camera code can use.
- If `plan.md` changes what `software.md` says, or finds a mistake in it, correct `software.md` before J2. If it changes how the robot plays, ask the coach.
- **The tester doesn't see the code, and the writer doesn't see the tests.** Otherwise both make the same mistake and everything passes.
- When a test fails, decide from `software.md` which side is wrong. Don't let anyone change a test just to make it pass.
- Give the reviewers the code, not the writer's explanations.
- Break the code on purpose in two or three places, such as a wrong motor direction or a missing time limit. If no test fails, the tests need work. Do it again after J5, in the fixes.

## Finishing

`stage6.md` gives: what the code does, the tests and what they can't show, what the reviewers found, what's still open, how to install it, and what to tune on the real robot, in order. Then stop. Anything the coach learns on the robot goes into `Tuning.java`, marked **measured**.
