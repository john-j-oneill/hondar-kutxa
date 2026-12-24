# Notes, one-tip-flowers

## Hardest job
Getting a 3.6 NECTAR into a 4.0 ring at 21.5, from balls collected at floor height, while also launching.

## Ways considered
A. Lift carrying a gravity hopper with a gate. Deterministic drop, but needs a separate conveyor to fill it and a second exit for the launcher.
B. Fixed tall conveyor with a fold-up spout. Spout balls are not driven past the belt end; more joints.
C. Pivoting arm magazine. Exit position moves along an arc, bad for a small ring.
D. (picked) The channel itself is the magazine and the carriage. No hand-over from intake to exit; one inclined slide gives height and rear reach together, so the chassis stays clear of the FLOWER.

## Rejected on the way
- Flywheel below the channel: raised, it sat inside the FLOWER ring. Moved above.
- Vertical lift: the lip could not reach past the launcher/chassis.
- Rails parallel to the 65 deg channel: too little rearward reach.
- Mecanum: not owned; tank plus V seat first. If V approaches fail, mecanum is the fix.
- Turret, hood adjust, camera: one launch spot is enough for one TIP.

## Worries
- The flap design is the cleverest and least tested part. Fallback: a second servo gate and a fixed drop chute on the carriage.
- Intake and launch are at opposite ends, so every collect-to-place run needs a turn.
- 4-motor tank is partly habit; 2 would free motors but the team has spares.
- Flywheel holding the first ball while stopped is assumed; an unpowered motor may be back-driven.
- Flap wheel diameter is not in the files (2.0 assumed).
- FLOWER projection from the wall, middle ring thickness and V height are unknown; V height must be adjustable.
- Drive wheels / front bumpers against the wall with the roller folding back is assumed.
- Red side only worked through; blue mirrors by 180 deg rotation (field.md), not checked separately.
- V arms sit just behind the sprung floor when the carriage is down; with a NECTAR under the flywheel the gap is about 0.4. Check in CAD.
- concept.md is near the two-page limit.

## Fix round
- Flap rotates about the exit lip because an offset-hinged hood could not clear the path inside 29 high.
- Offset channel chosen over a full-width roller (would need long funnel and hit wheels).
- Flap needs one arm per side at its leading end only; full side plates would hit the V arms when stowed.
- Flywheel 45:30 gear centre distance and UltraPlanetary 3:1 cartridge being in the kit are unchecked.
- Flap wheel diameter 2.0 still assumed.
- Raising the lift with the flap stowed would put it below the ring top; software sets the flap first.
