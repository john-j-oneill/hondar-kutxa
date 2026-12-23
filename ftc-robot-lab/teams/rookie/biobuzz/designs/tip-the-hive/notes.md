# Notes (not for reviewers)

## Hardest job: getting a 2.8 in. ball into a 20 x 14 opening at 53.5 to 65.6 in.

Ways sketched:

A. **Single wheel plus fixed hood** (chosen). One motor, no synchronising, one test module. Feeds one ball at a time, so it needs a gate.

B. **Two opposed wheels.** Less spin, more contact control, but two launcher motors (leaving 1 for drive and intake together, which fails) or a printed gear train at 3000 rpm. Rejected on motor count.

C. **Catapult cup that throws all 4 at once**, wound by one geared motor with elastic. No flywheel speed control and no gate. Rejected: four balls scatter off each other, printed arm takes impact, the wind-and-release is a harder part for rookies, and there's no easy tuning. It is the thing to revisit if A fails the 4% repeatability test.

D. Lift and dump: impossible, 29 in. limit vs 53.5 in. lip.

## Angle choice

58 deg needs 350 to 440 in/s and enters rising 53 deg. 72 deg needs the least speed (about 200), the widest distance window, and enters slightly falling. 68 deg has a wider distance window on one side but enters rising.

## Choices

- Shooting forward over the nose (U-turn through the hood): the driver sees what they aim at, and the shot and intake face the same way.
- Tank, not mecanum: mecanum needs all 4 motors. Brief-12 says don't drop needed motors; here all 4 are used, so nothing is saved by dropping one.
- REV part numbers come from the kit file because it is the only file with numbers. That is partly habit; goBILDA motors are just as legal. Price both.
- Flywheel motor uses the rule-file number REV-41-1291; if the UltraPlanetary kit's motor comes apart from its gearbox, that may be the same motor. Don't assert it.
- Printed drive wheels follow the brief (brief-07) over the lab's "buy wheels" convention. Omni and flywheel wheels bought: balance and rollers.
- Side-shaft motors and layout dimensions are assumed; motor lengths were not on file. Check the drive motors fit between wheel and ramp wall (4.4 in. each assumed).
- 90 mm wheel bore and omni bore need confirming (hex assumed).

## Worries

- The nose reaches the FLOWER only if funnel walls and side plates don't hit the pipes first. Pipe spacing and stand-off are unknown (gap 6). This may not work at all; I would not tell the team it does.
- Ball control limit: no sensor. A break-beam or touch sensor at the 4th position would be cheap insurance.
- Belt under the ball with a plate over it: balls move at half belt speed. Feed rate into the wheel may be slow, or the ball may stall where the belt ends and the hood begins.
- Gate clearance 0.16 in. is inside printing plus ball-size variation. Adjustable finger needed.
- Both rollers need opposite spin, hence the crossed belt; a gear pair is the fallback.
- AUTO path to the LOADING ZONE is long (about 90 in.) from the audience side.
- Budget: branded motors with gearboxes may not fit $350 for four plus a servo. Unverified.
- TIP count may make all of this score only leftover balls (gap 1).

## Fix round
- Gate kept but moved back; belt now steps per ball, so no between-ball timing.
- Rejected a second sensor for counting: 4th-ball-at-nose is visible.
- NECTAR bar vs FLOWER is the weakest new item; the field tolerance swamps the 0.08 in.
- Narrowing the mouth below 3.6 was the other NECTAR guard; rejected, POLLEN capture becomes +/-0.3 in.
