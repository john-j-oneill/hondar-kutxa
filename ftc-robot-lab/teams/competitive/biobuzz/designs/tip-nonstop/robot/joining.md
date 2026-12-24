# tip-nonstop: joining (after the fix round)

776 parts, 0 overlaps, 17.48 x 17.71 x 14.97 in. Checked in CAD: all screws probed along their axes, the plastic round all 149 inserts, parts moved in steps for the build and each repair, the gate and hood poses, balls dropped on top. mm. **A** assumed.

## Found

Nothing stops the geometry going together. Fixed since this check: deeper holes for the head tie screws, a trimmed corner on the flywheel braces, and the service text (hubs pull out sideways; the roller cover comes off before the launcher or its lid). The build guide's author then found two battery tray screws and the launcher's right middle foot screw out of a straight driver's reach: the tray floor now has holes for them, and the foot screw moved to X 78. Still open, in order of weight:

| Problem | Owner | Change |
|---|---|---|
| **XT30 hub-to-hub link too short:** XT30 ports are at Y -193 behind the signs, the way through the plates at Y -52. About 720 (**A**); 2 x 30 cm is 600 | drive (buy) | 2 x 50 cm extensions |
| Head tie top screw is under a band post | none | L key, long arm pointing outward |
| Camera post screw heads are drawn 1 above their counterbore floor | drive | Cosmetic: screws still reach their nuts |
| `bom.csv` lacks cables, joiners, master links, spare fuses, 4 spare hubs | drive | Add to the shopping list |

## Checked and right
- **Screws:** each lines up with its insert, nut, motor or tapped hole, on both sides; heads cover their holes (the top cross rail screws' heads overhang the plate by 0.5, under the side rail); no motor screw past 5.2 of 7; no other tip bottoms (hood pins and straps end flush, as before). All inserts have solid plastic round them (at least 1.2), including the new cheek row, head ties, cover, end caps and the launcher's rear feet; every nut has its slot and screw.
- **Set screws:** motors 3 launcher + 1 intake tightened, 4 drive left out; collar screws face down, key clear; hub pinch screws are done with the cartridge out.
- **Build order** (`interfaces.md` 5): funnel drops onto the joined drive; launcher lowers past funnel and head ties with 0 hits; cheeks on from the side; cartridges slide in after. The rear rail takes 4 top nuts, clear of each other.
- **Repairs:** battery, all 4 cartridges (bore spacer may stay), all 4 motors (16 inward, down), roller with cover on (fingers bend past brace and funnel), flywheel shaft and wheels, ramp motor (foot notch works), both hubs (as above), lid (cover off).
- **Gate:** every gate and hood pose stays more than 8 from anything of the drive or intake.
- **Balls on top** (67.3, 75, 95.3): only the hood dip, 9.2 and 5.6 deep at (-2, -158); none for NECTAR.
- **Cables and plugs:** 25 between hub face and sign back for XT30 and motor plugs (**A**: measure one); USB clear on top. Drive motor leads about 385 direct (520 if run square), cable 500; flywheel right and intake about 750 on 1 m; RS485 780 on 1 m; battery 450 on 600. Servo and sensor leads reach.
- **Rear end:** nothing behind Y -215.9; 3.7 to spare at 18 in with gauge, ties and cables to keep inside.

## Stock (used of owned) and buying
- HD Hex 8/11 (the 3 spares), servo 1/11, grip wheels 2/4, short bearings 20/24, long 5/24, collars 13/40, 10T 7/8, **15T 4/4**, 30T 2/4, 60T 2/8, chain 258/480 links, 420 extrusions 6/16, 400 shafts 3/4 (4th: spare roller), 90 shafts 5/12 (+5 for spare axles and motor shafts), 75 shafts 2/8, Expansion Hub 1/1, **battery 1/1**. Nothing over.
- **Buy:** mecanum set, 4 + 4 spare goBILDA hubs, Control Hub, switch, camera, colour sensor, 2 beam pairs, horn, square tube, bands, strap, screws (M3x6 to x25, M4x18), inserts, nuts, nylocs, washers, set screw, ties, thread locker, filament; motor and encoder cables, joiners, 1 m RS485, XT30 2 x 30 and 2 x 50 cm, #25 master links, fuses, a second battery.
- Set `TEAM_NUMBER` before printing the sign panels.
