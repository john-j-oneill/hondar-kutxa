# Stage 6: the code, known-spots-only

**The robot has a full program: TeleOp and three AUTOs (1+0, 1+1, 1+2). It passes all its tests on a pretend robot and has never run on a real one.** So the logic is tested. Speeds, gains, aim, servo positions and motor directions are not.

The code is in [robot/code/](known-spots-only/robot/code/), for FTC SDK 12.0.0, the newest release. Its [README](known-spots-only/robot/code/README.md) covers installing, the first run, tuning in order, the buttons and the drivers' rules.

## What it does

- One button per pose. The code keeps the claw out of the decks and the arm off the floor, whatever order the buttons are pressed in.
- SCORE snaps a SPECIMEN on the first press and lets go on the second. At the BASKET it drops, backs off and lowers.
- HANG lifts the robot, puts the latch pin in when the bottom sensor agrees with the encoder, then cuts the power.
- Motors that stall are cut within 0.25 s. The exceptions are the arm at CHAMBER, which has to push, and the lift holding a climb.
- AUTO skips a trip there isn't time for, keeps its preload if the BASKET is blocked, and cuts everything 29.5 s after the press of start.

AUTO 1+2 ends at about 28.2 s on the pretend robot, turning included. That leaves 1.3 s, so a slightly slow robot misses the touch on the LOW RUNG. The code still puts the third SAMPLE first: about 13 points against under 3.

## What the reviewers found

All of this was in code that passed its first 105 tests.

| Finding | Now |
|---|---|
| At CHAMBER the arm gave way at about 12 N and took it for a stall, so most SPECIMENS would have failed (CLIP force assumed) | Holds 30 N within 5 deg |
| A climb that stopped partway could not be restarted | Start goes on, left bumper goes back down |
| A lift that had settled before INIT made the climb fail | Zeroes on its sensor at INIT |
| Blocked on the way to the BASKET, AUTO dropped the preload and lost its position | Keeps the SAMPLE, goes to the RUNG |
| At AUTO's end a raised lift fell | Brakes |
| SCORE pressed early dropped the piece | Ignored until lift and arm arrive |
| With the lift up the robot rolled 13 in after full stick | A third of full speed with the lift up |
| The arm's own weight could stop FLOOR short | The motor carries the weight |
| Under 30 N the snap ended 5.1 mm short with 5 allowed, so the claw would never open (found by the writer) | 10 mm allowed for the snap |

The rules review found nothing illegal. The likeliest penalty is G410: carrying a second SAMPLE under the frame, which the robot can't sense.

## The tests, and what they can't show

I planted 22 bugs in copies, one at a time. 21 made tests fail. The one that didn't was SCORE no longer waiting for the arm; three tests were added, and they catch it. There are 146 tests now.

The first plan left out the arm's weight and the pipe's push, so the first tests did too. Planting bugs checks the tests against the plan. Only the reviewers found what the plan itself had missed.

## Decided for the coach

- The third SAMPLE comes before the RUNG touch when AUTO is short of time.
- A third of full speed with the lift up.
- INIT of an AUTO closes the claw on the preload. The robot itself stays still, as G303 asks.

## Open: measure on the real robot, in this order

1. Force to seat a CLIP. Up to 20 N is fine; 20 to 30 N needs weight at the front; over 30 N, stop.
2. Motor directions, servo positions and both touch sensors, wheels off the ground.
3. The arm's sag with a SAMPLE, on a low battery.
4. Drive and strafe scales, then braking with the lift up.
5. A low climb over padding: does the latch go in?
6. AUTO's real time.
