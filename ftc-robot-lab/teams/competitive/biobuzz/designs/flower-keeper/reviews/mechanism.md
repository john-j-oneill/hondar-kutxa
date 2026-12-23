# flower-keeper: mechanism recheck (after the fix round and 3D layout)

Sourced: field sizes, 18 in start, 29 in limit. Assumed: robot sizes, middle ring 4.8 wide x 0.45 thick. Computed: by my script. x is forward of robot middle.

**Earlier findings**

| Finding | Now | Check |
|---|---|---|
| 3 NECTAR do not fit | fixed, barely | Needs 11.16 of 11.2 at 3.6 in. A rigid 3.75 needs 11.7, so the soft wheel must give, or carry 2 |
| NECTAR wedges under the swing arm | fixed | Fixed axle: hub clears a 3.75 NECTAR on the ramp by 0.25 (not 0.36). Flaps fold 2.75 of 3.0 |
| Flaps meet the near side of the ball | not fixed | See 1. GARDEN pickup is now given up |
| Pour has little fore-aft margin | fixed | Lip at 5.5 suits a FLOWER centre about 0 to 5 in from the wall |
| Lift layout and start pose | fixed on paper | Top 27.55. Start needs 11.86 of 12.0 carriage travel; if the middle rail moves first, about 28.7 (limit 18) |
| Intake mount missing | fixed | Cross-axle and bearing plates clear the FLOWER |

**Open, worst first**

1. **The flaps hardly reach the bottom POLLEN.** The concept's 0.40 overlap ignores the middle ring. A flap must bend round the ring's lower front corner (x 3.5, z 3.55) and then misses a centred ball by 0.05; with the ball 0.38 nearer it overlaps 0.32. A ring front at x 3.3 misses; at 3.9 it reaches well. So this hangs on the assumed ring and FLOWER position. I assume the pull works once the intake is in the opening (gaps.md 6), but that is not shown here. **Change:** 4.0 in flaps (overlap 0.16 centred, floor fold 3.25 of 3.5). If they fail, side wheels at ball height, which is a new intake.
2. **Step and lips at the tray handoff.** The ramp ends at 1.3; the tray floor is at 1.72. Climbing 0.42 takes a push of about 1.0 x POLLEN weight from a lightly pinching wheel and the flap ends. The ramp is also wider (4.8) than the tray (4.0), so an off-centre ball can hit a wall end. **Change:** raise the ramp top to the lip (about 27 degrees) and taper its walls to the tray.
3. **Drive motor and sprocket overrun each pod by 0.15** (layout, placeholder motor length). Small change clears it: move each inner wall 0.15 inward and trim the funnel plates, or set the sprocket into the wall. Also list the drive and lift chains.

**Other layout clashes:** flaps against the middle ring and a pipe, funnel plate, ramp wall, and tray floor and wall during the lift are all soft flap. None breaks the concept: trim or shift the flap stack 0.1 to 0.35 for the plate and wall. The ring clash is finding 1. Pipe positions are invented.

**Old verdict:** fix

**New verdict:** fix (small changes first; the FLOWER pickup decides it)

**Most likely failure:** The flaps fold over the FLOWER's middle ring and spin past the bottom POLLEN without gripping it.

**Cheapest test that would settle it:** Print the FLOWER bottom with its middle ring at the CAD size, spin 3.5 and 4.0 in flaps on a drill at the axle position, 30 pulls each, then roll a NECTAR under the same roller.
