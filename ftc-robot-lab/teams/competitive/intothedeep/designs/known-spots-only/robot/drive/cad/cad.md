# known-spots-only: drive

**What it is.** Two 330 mm rails of owned 15 mm extrusion and three 296 mm cross members; 5.4 mm printed motor plates (two a side); four 18.9:1 HD Hex, direct to 75 mm mecanum wheels, each tied to the frame at its far end; two decks with the hubs; battery tray; switch wall; stub extrusions with sliding carriers and TPU noses; rear bumpers; signs. 26 printed parts, 536 g, 19.3 h (PrusaSlicer). M3 only. `scripts/cad.py`: 0 problems, checked against the lift's real CAD.

**Nuts: load these first.** The rails close the cross members' ends. Each side:

| Slot | Nuts |
|---|---|
| Rail outer (by Y) | -172, -130, -108 plate; -81, -60, -40 lift J3; -12, 8 plate; 28 post; 55, 105 plate; 126 post |
| Rail top (Y) | -72, 96, 114 deck; left rail also -190 (switch) |
| Rear cross member | top: 64 tray, left side also 110 (switch); bottom: 60, 68 motor tie; rear face: 126, 138.5 bumper |
| Mid cross member (Y -92.6) | **front: 26, 78, 130 lift J1**; top: 64 tray; bottom: 60, 68 motor tie |
| Front cross member | top: 100 deck; bottom: 60, 68 motor tie |
| Stub extrusion | top: 60, 68 motor tie, two for the carrier; bottom: 150, 160 shelf, 78, 120 ballast |

**Assembly** (bench, wheels off the table)
1. Drill the rails: 3.4 for the cross screws; 2.5, tapped M3, under each hub's two outer holes (the hub is the jig). Load nuts; screw rails to cross members (12 M3 x 20).
2. Motors to plates (4 M3 x 10 each). **Label each gearbox "18.9 drive" and its corner, each plate L or R.** Plates to rails (M3 x 10).
3. Slide a motor tie onto each motor's free end, before plugging it in. Tabs under the cross members (M3 x 8 from below).
4. Stubs into the motors: socket on a flat, set screw down, thread locker, tightened through the 3.2 hole under the plate. Spacer, adapter and wheel (1656 front right and rear left; 1657 the other two), 4 M3 x 6, washer, M3 x 8 into the stub's tapped end.
5. Decks, hubs (M3 x 16), tray (countersunk M3 x 6), battery, strap, switch wall, label.
6. Stub extrusions from the front, on the plates' shelves (2 M3 x 8 from below) and under the front ties' top tabs (2 M3 x 8). Carriers, noses, bumpers (M3 x 10 down the deep holes), sign posts, signs.

**Fits and ratios.** Motor to wheel 1:1 (317 rpm free, 1.26 m/s). Stubs 36 long: 8 in the gearbox, 11 in the adapter; a spacer holds the wheel in, the end screw holds it on. Clearance 3.4, inserts 4.0 x 4, boss hole 22.5, tie bore 0.25 round the motor.

**Stubs.** Two M3 per carrier: slide across for spacing, along the slot for length, **0 to -25 only** (the slot's end stops it at tips Y 214). Default half spacing 180. 163..210 as drawn; swap the carriers for 137..162. Full -25 for half spacing to 137 and 163..185; elsewhere -22 (the tail meets the front wheel). Corner walls meet the noses 3 mm beyond the tip line.

**Ballast, off by default.** Up to four 1/4 x 1.5 in steel flat bars, 90 long, under each stub extrusion (2 M3 x 30 each side; 14 mm ground clearance): 1.36 kg in all. Computed: about 10 N more before the front wheels lift at the CHAMBER, and the centre of mass 24 mm forward, about the edge of what the climb was checked for (25). Hang it before using it.

**Signs.** Red film one face, blue the other, 2 in white numbers on both (placeholder zeros). Turn each sheet over top for bottom between matches; the holes match. Take the right one off for the Control Hub's USB and HDMI.

**Label.** "Main Power Switch", 66 x 27, on the switch wall above the rocker (R609 C).

**Hang.** `hang_start` and `hang_end`: barrier Y -233.7..-208.3, rung seated at Y -217.3, end pitch 83.1 (computed from joining.md's 82.8). At the end the noses are 56 from the barrier, 52 from the TILES. A 2D sweep (my own, assumed centre of mass, no friction or swing) keeps the bumpers 10 or more above the barrier, least with the robot flat, so the rear wheels meet it first.

**Cables** (not modelled): motor leads up at |X| 41..52, tied at the deck's inner front holes; battery lead out of the tray's left notch to the switch, under the left deck and along the mid cross member to the Control Hub. The arm cable no longer ties here. Still to buy or find, not drawn: motor power and encoder extensions, hub data and power leads (the Control Hub box has them), wire in the right colours. File and cap cut extrusion ends.

**Spares.** 2 wheel stubs cut and tapped beyond the 4 fitted (from owned 75 mm shaft: 4 more), one motor already geared with its stub, both stub carriers.

**Departures.** Switch to Y -159. Plate shelf and notch. Stub extrusions reach |X| 52 (carry the ties and ballast). Bumpers reach Y -238.3, outside drive's space, level with the lift's hooks: start length 451.6 = 17.8 in. 436 wide at the widest stubs. Battery out rightward only.

**Measure before printing.** Wheel web and adapter holes; **the motor's set screw (if there is none, the stub needs another stop)**; hub holes; motor can across flats; battery and its lead corner; switch cutout; an M3 nut in the slot; rung to barrier on a field.

**Worries**
- Wheel stubs yield in a 10 cm drop (structures). Never set the robot down hard.
- Hub outer screws have about 1.5 mm of thread in the rail; the inner screws and nuts hold.
- Carriers hold by friction (about 100 N, estimate) and their 6 mm tongue breaks first.
- The bumpers pass over the barrier; what the SUBMERSIBLE has behind it at Z 61..76 is not in field.md.
- A crosswise SAMPLE (88.9) does not fit between the front motor plugs (82).

## Review findings and what I did

| Finding | Done |
|---|---|
| Ruling 5; mechanism 3; rules (stubs at +8) | Slot ends at 0. +8 pose removed |
| Ruling 6; mechanism 1 | Ballast place, above |
| Ruling 7; joining rear plates | Nothing below Z 60 behind Y -193 on the plates |
| Ruling 8; structures 3 | Four printed ties: a ring round the can at \|X\| 56..72, tabs both ways. About 99 mm from the plate's screw row, not 7.5 |
| Ruling 9; structures 2 | 5 hex kept, spares listed. **No outer support:** it fits the width (438 at \|X\| 219) but not the stiffness. The stub deflects about 0.11 mm at its 115 N yield; a printed 30 x 8 bridge over the wheel, 50 long, deflects 2 mm at 125 N, so it would take about 5% (computed). 3.2 aluminium is still 9 times too soft |
| Ruling 10; structures 5; rules R609 (bumps reach the rocker) | TPU bumpers on the rear cross member, to the hooks' rearmost point |
| Ruling 12; joining hang poses | Drawn, with the rung at the lift's -217.3 |
| Ruling 13; rules R609 C, R402, R403 | Label and two-colour numbered signs. Team number still to fill in |
| Joining J1 nuts; assembly 2 | Nut table above |
| Joining part names | Socket screws, nuts, inserts, adapter start with their price row. No row yet: M3 button and flat heads, M3 x 20 and x 30, set screws, washers, strap, zip ties, vinyl, steel bar |
| Assembly 6 (look-alikes) | Labels in step 2; hands in step 4. 5:1 cartridges: take from spare kits |
| Assembly 7 (set screw) | Thread locker; check the real gearbox before drilling |
| Assembly, Hub side ports | Right sign off. The lift's side plate stays behind Y -30, clear of the USB ports |
| Assembly, leads not in the BOM | Listed under Cables |
| Driving 1 (noses over the barrier) | **Not changed.** The nose touches at Z 47, 3.8 under the top; to ride over, the front would have to rise more than that while creeping in, and braking dips it. The height is fixed by interfaces. Put a worn tile under it in the 20-approach test |
| Driving 3, 5; mechanism 5 | Code: cap acceleration while raised, float the drive on the climb. Ballast lowers the centre of mass a little |
| Driving 4 (basket range) | Unchanged: spacing 137..210 covers 5.3..7.5 in |
| Rules G410 (SAMPLE runs under the front) | **Not changed.** A skirt under the Y 20 member would push the SAMPLE instead, which a referee could also call herding, and interfaces.md lets it pass under. For the main session |
| Rules R202 | File and cap |
| Structures, carrier breaks | Spares |
