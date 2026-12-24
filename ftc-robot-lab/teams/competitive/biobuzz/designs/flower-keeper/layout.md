# flower-keeper: blocky layout

101 parts, 90 with assumed sizes. 6 motors, 1 servo, 2 sensors, 4 wheels, hub, battery, switch, 2 signs. Size limits pass in all 8 poses: start 17.76 x 17.75 x 17.27 (18 cube), tray low 21.03 long (24), raised 27.55 high (29).

## Does not fit (the script still reports these)

| Fault | By | Depends on |
|---|---|---|
| Drive motor plus chain sprocket across a pod, all four | 0.15 into the outer wall | 2-cartridge placeholder length (1 cartridge fits, 0.25 spare); pod wall thickness assumed |
| Flaps (7 dia) against the FLOWER middle ring at the loading and pouring position | must fold 2.5 of a 3.0 flap | ring outer width 4.8 assumed |
| Flaps against a FLOWER pipe | 0.78 cu in | pipe positions invented (not given) |
| Flaps over the right funnel plate and ramp wall | fold 0.35 and 0.2 | wall heights assumed (1.4 and 1.2) |
| Tray floor and right wall through the stopped flaps, lift travel about 0.75 to 6 | fold 0.8 | agrees with the concept's 0.82 |

Flaps are soft, so the last four may work; only a test shows it.

## Closest clearances (rigid parts)

- Metering wheel to left ramp wall 0.07; to the flaps 0.1 (sideways).
- 3 NECTAR (3.72) in the tray: 0.08 spare, front one pushed 0.4 into the wheel. At 3.75 they need 11.25 against 11.24.
- Brace to Control Hub 0.32 (under the 0.5 wiring space). Lift chain to right rail 0.47.
- Intake hub to middle ring 0.46. Tray floor to ramp 0.3, to spool shaft 0.7.
- Raised tray over backstop 0.65, over top ring 1.9.
- No rigid part hits another in the lift travel (swept every 0.25). Raising the lift while against a FLOWER would hit it; the 4 in interlock is what prevents this.

## Parts the concept did not place (my choice)

- Pods: inner and outer walls, a deck over the wheels at z 3.8 to 4.0, bumpers.
- Drive motors at x +/-3.6 inside the pods. **A motor cannot sit on a wheel axle** (4.6 needed, under 2.4 beside the wheel), so each wheel needs a chain or gears. The bought list names chain only for the intake.
- Lift motor on the right deck with a chain to the spool: **coaxial with the spool it would cross the rear wheel**. That chain is not listed either.
- Spool shaft at x -6.5 (sketch -6.0, shifted 0.5 to clear the rail foot).
- Intake motor in the left pod, Control Hub on the left deck, battery and switch on the right deck.
- Ramp sensor moved rearward to x -0.35, out of the flaps. Wall sensor over the right front wheel.
- Fixed rails are held only by the braces; nothing is drawn at their feet. Middle-stage stops and string are not modelled.

## Text and sketch

- The sketch's top view is mirrored (flaps and metering wheel are on the opposite sides from a normal top view). I followed the text: flaps y -3.2 to 0.4, wheel on +y.
- Start height 17.27 against 17.1 (rail depth 1.5 assumed). Raised 27.55 against 27.8.

## Other things seen

- Ball handoff: the ramp ends at z 1.3, the tray floor at the lip is 1.72, so a 0.42 step up. The flaps lose a POLLEN when its centre is about 0.7 behind the lip.
- A ball leaves the lip against the tray's right wall: POLLEN centre 0.6 off the robot's centre line, its edge just at the 4.0 ring edge.
