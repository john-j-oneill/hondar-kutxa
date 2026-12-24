# Notes (not for reviewers)

## Ways considered for the hardest job (get 3.6 in balls from floor to above 21.5 in, one at a time, four FLOWERS)
- A. Single-ball claw/cup on a pivot arm. Simple, but one ball per LOADING ZONE trip: four long round trips in 60 s. Rejected.
- B. Fixed belt/roller elevator to a top chute. Must be 23+ in tall but start is 18, so it needs folding. Belts, many parts. Rejected.
- C. Flick/launch into the ring. Rules say enter from the top; aim and bounce risk. Rejected.
- D. Two-stage linear slide carrying a magazine. Works, but slide rigging is hard for rookies and costs bought slides.
- E (picked). Tray that is both intake floor and magazine, on a four-bar. No internal hand-over.

## Choices
- Arms point rearward so mid-lift bulge goes back, not into the FLOWER.
- 2 drive motors, not mecanum: budget is 4 and the lift needs one. A 4th motor has no job I found; the roller on a servo saves mass on the tray. Not done to save money.
- Tank drive and REV kit parts are partly habit; goBILDA would do as well.
- The team may not own the REV kit; parts.csv is empty. The kit CSV is only used for part numbers.

## Worries
- Height margin 0.3 in. Lip could drop to 23.0 (ring only needs 21.5 plus sag; backstop is beyond the lip). Make hard stop a screw.
- Side angled backstop segments might reach further toward the field than assumed; CAD would tell.
- Ball-capture claim ignores bounce and rim shape.
- V gets little depth inside the 18 in start box. Gravity-drop flaps to about 20.5 in would deepen it.
- Two half-chassis joined at one bridge is the structural weak point.
- Cross shaft: 5 mm hex over ~7.6 in with 0.9 N m, fine on paper, not checked.
- Pre-load POLLEN beside the robot: they must touch it and stay on our side; check they don't get under wheels.
- Geometry script: lip z = 0.1 + 14(sin t + sin 56.7), lip x = 17.5 - 14(cos t - cos 56.7); tray floor rises 4 deg rearward.
- Printed grams are guesses. The strategy gives little score if the opponent caps FLOWERS late.

## After review
- Motors: considered longitudinal motors with printed bevels (more parts) and widening alone (still under 4 in). Crosswise at front chosen. Top of stack 17.2.
- Rear stop tabs at rail width so POLLEN passes; crossbar then traps it. Accepted: racking matters more.
- Rails change which height the ball rides at; rail edges on holed balls is a new unknown.
- Geometry: lip z 0.1 to 23.2, L 14, script kept in scratch only.
- Tank drive is still partly habit.
