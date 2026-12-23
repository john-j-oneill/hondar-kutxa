# stock-the-flowers: blocky layout

130 solids, 89 with assumed sizes. Inches. Script: 3 overlaps left, all in `start`. A clean check elsewhere does not prove the mechanism works.

## Does not fit

| Fault (folded intake, `start`) | By how much | Depends on |
|---|---|---|
| Folded roller (5.0 dia x 5.4) through both lower four-bar links (y +/-2.45) | 1.08 deep, 0.63 cu in each | roller 5.0 dia and link positions (concept); link 0.6 x 0.3 (assumed) |
| Folded roller into the lift cross shaft (at the lower tower pivot) | about 0.30, 0.21 cu in | same; shaft 0.22 dia |

The roller is wider than the gap between the links (4.6), and the concept's checks cover neither pair. TPU flaps may take 0.3 at the shaft, not 1.08 at a printed link.

**Top stop range (no overlap flagged).** The fork rises with the hopper. It seats on the 21.0..21.5 ring only at a rise of about 19.2 to 20.2 (roughly 47 to 54 deg), not over 44 to 57. At 57 it passes 0.13 above the ring. At 44 (arithmetic, not a pose) it is under the ring and the hopper floor, at about 20.9, hits the ring's top. Depends on fork 0.5 thick and ring 0.5 thick (both assumed).

## Fits (closest clearances)

- Start 17.61 L x 17.75 W x 14.95 H (limit 18). Longest 23.00 mid-lift, intake down (24). Highest modelled 28.58, gate open at NECTAR angle, nominal stop (29).
- Folded roller: lift motor 0.33, rear hopper wall 1.13. Arm up: lift motor 0.51.
- FLOWER docked: ring to frame 0.34, hopper floor over ring 0.55, lip to backstop 3.99.
- Control Hub: lower link 0.07, inner rail 0.02. Intake motor to tower 0.02 (mounted). Fork to front cross member 0.30. Arm to tower 0.30. Drive motor to hopper floor 0.56. Coupler plate to Hub 0.37.
- The wiring allowance of 0.5 is **not** met at the Hub.

## Parts the concept did not place (put in free spots, assumed)

- Gate servo: outside the right hopper wall, shaft across. Rocker pivot at x 5.0, z 7.1. Open angle 47 deg (POLLEN), 57 (NECTAR).
- Switch: bracket on the left rails between the wheels. Latch pin and tab: on the left tower.
- Ramp posts, bearing blocks, motor mounts, intake pivot brackets, rail ties, third cross member, rake posts.
- Not modelled: tubing (counterbalance, arm spring), fuse, wiring. The concept names no sensors beyond motor encoders.

## Text, sketch and drawing problems

- `concept.json` buys **rear** omni wheels; text and sketch put omni wheels **front**. Modelled front.
- Control Hub (5.63 x 4.06, sourced) is bigger than the drawn bay (5.0 x 3.6). It fits by moving into the margins.
- Sketch puts the gate finger at z 4.85..5.45, inside a held ball. Modelled closed at 6.75..7.0. Finger x 3.1 (text) not 3.3 (sketch). A lone NECTAR clears it by about 0.
- With the assumed pivot, opening drops the finger into the space a lone NECTAR occupies until it rolls out, so `release_nectar` shows the ball already out. At the 57 deg stop that pose would reach about 29.2 (limit 29). Set the pivot before trusting either.
- Arm pivot cannot be a through shaft: it would cross the hopper. Modelled as two stubs.
- Rake tips stop 0.4 short of the centre of a ball in the lower ring, so they squeeze it and do not hook behind it.
- Drive motor top is 2.78 (concept: under 2.7); it still clears the hopper.
- Intake motor with placeholder length runs out to y -7.95, further than drawn.
- Shifted 0.5 or less: ramp foot (x -8.8), rail and cross member heights, omni width (0.59 sourced).

## Rests on placeholders

Motor sizes (unknown cartridge count, 2 used), gear diameters, switch, link and wall sections. FLOWER pipe layout (4 at 45 deg, above the middle ring only) and ring thickness are guesses; the rake and fork results depend on them.
