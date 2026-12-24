# tip-the-hive: launcher

Two flat towers on the channel walls, a curved hood between them, and one 90 mm wheel with a printed inertia disc on a single hex shaft, driven directly by a REV-41-1600 with no cartridge. **8 printed parts, 221 g, 8.1 h** (plan 350 g, 14 h). **15 screws, 13 inserts** (plan 20 and 12): 14 M3x8 and one M3x4 grub, both sizes the intake already uses.

## Go together

Inserts first: 6 into the channel walls (holes are cut there by this module), 4 into the hood's ends, 2 into the right tower's outer face, 1 into the disc hub.

| Step | Do | Screws |
|---|---|---|
| 1 | Motor boss through the left tower, 38 mm flats facing front and back. 2 screws from the inside face | 2 M3x8 |
| 2 | Push the shaft into the motor. Slide on the left (plain) spacer and the wheel | |
| 3 | Press the 608 into the right tower from outside, up to its lip (it stands 2 mm proud) | |
| 4 | Slide the right (stepped) spacer on, thin end out. Put the tie bar and hood against the left tower, add the right tower | 4 M3x8 (hood, both sides, in the middle of the slots) |
| 5 | Disc on the shaft, small boss against the bearing. Push it home, tighten the grub on a shaft flat through the hole in the rim | M3x4 grub |
| 6 | Guard | 2 M3x8 |
| 7 | Set the towers down over the channel walls, before the hub goes in. Motor lead: two ties through the left tower's holes | 6 M3x8 |

On a bench the module stands on the finished intake, which is screwed to a board.

## Fits and figures

- Wheel axis (Y -40, Z 277). Hood inner radius 106, 162 to 234 deg, exit 72 deg. Squeeze on a 74.9 ball 13.9 mm, 6.3 on a 67.3 ball (computed).
- **Squeeze adjustment:** loosen the 4 hood screws and slide the hood. The slots give radius 103.5 to 108.5.
- Shaft REV-41-1349, 135 mm, X -66.5 to 68.5: 8 mm past the motor face into its socket (assumed). Ratio 1:1.
- What turns: wheel and disc on the hex. What holds them: spacers between motor boss, wheel and 608; disc grub. The guard's end wall stops the shaft moving more than 2 mm outward.
- Holes: screw 3.4, head 6.4, insert 4.0, 608 pocket 22.1, hex 5.15 (spacers) and 5.1 (disc), spacer end 7.95 in the 608.
- Print: towers inside face down, hood on one end (no supports), disc and guard with their outer face down. Print from `robot/cad/print/` only.

## Changed from interfaces.md

| Change | Why |
|---|---|
| 608 in the right tower instead of REV-41-1326 | The REV part is an acetal bush that would spin in a PETG hole at motor speed. The team already buys 608s. The right spacer's end fills the 8 mm bore |
| No straight lip on the hood | It was 5 mm long, and a lip narrowed to pass the walls printed with a flat underside. Belt ends at s 282, wheel grips from s 267, hood starts at about s 295 |
| Hood 105 wide, not 84.4 | It sits behind and above the walls, clear through its whole travel |
| Upper hood screws at 170 deg, not 175 | Keeps the tower inside Y -160 round the slot |
| Disc X 60.5 to 68.5 | Clears the 608 |
| Tie bar is a plain 8 x 6 bar trapped in two pockets | No screws or inserts; the hood and walls hold the towers 105 apart |

Towers have round holes to save filament. No other module's part changes beyond the 6 wall insert holes.

## Measure before printing

Motor socket depth and boss; wheel width and bore (spacer lengths depend on it); 608; shaft length; motor lead exit. Neighbours in the check: all real intake and drive parts.

## Still worries me

- **Pose "ball at wheel":** `robot.json` uses the intake's "plate at top of travel", where the gate is shut. The ball then overlaps the gate finger (692 mm3). With the gate open there is no overlap (checked). The intake needs a pose with the plate up and gate open, and `robot.json` should use it.
- Nothing above the walls centres the ball except the towers, 105 apart.
- The spacer's thin end has a 1 mm wall round the hex.
- A 340 g motor hangs from 2 screws in a 6 mm tower; add two more face holes if it shakes.
- Disc balance, and whether PETG ribs keep the hood radius under launch load, need a test.
