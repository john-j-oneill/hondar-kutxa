# known-spots-only: drive

**What it is.** Two 330 mm rails of owned 15 mm extrusion and three 296 mm cross members; 5.4 mm printed motor plates (two a side); four 18.9:1 HD Hex, direct to 75 mm mecanum wheels; two decks with the hubs; battery tray; switch wall; stub extrusions with sliding carriers and TPU noses; signs. 20 printed parts, about 380 g, 13 h (PrusaSlicer). M3 only.

**Assembly** (bench, wheels off the table)
1. Drill the rails: 3.4 for the cross screws; 2.5, tapped M3, under each hub's two outer holes (use the hub as the jig).
2. Slide nuts into all slots first (rail outer and top, cross-member top). Screw rails to cross members (12 M3 x 20).
3. Motors to plates (4 M3 x 10 each). Plates to rails (M3 x 10). The cross-screw heads sit in the plates' pockets.
4. Stubs into the motors: socket on a flat, set screw down, tightened through the 3.2 hole under the plate. Spacer, adapter and wheel (adapter on the wheel's inner face, 4 M3 x 6), washer, M3 x 8 into the stub's tapped end.
5. Decks, hubs (M3 x 16: nuts under the inner two, outer two into the rail), tray (countersunk M3 x 6), battery, strap, switch wall, label.
6. Stub extrusions: back against the front plate's end, on its shelf (2 M3 x 8 from below). Carriers and noses. Sign posts and signs.
7. The lift's J1 and J3 screws then go into the front slot of the Y -92.6 cross member and the rails.

**Fits and ratios.** Motor to wheel 1:1 (317 rpm free, 1.26 m/s). Stubs 36 long: 8 in the gearbox, 11 in the adapter; spacer 6.0 bore holds the wheel in, the end screw holds it on. Clearance 3.4, inserts 4.0 x 4, boss hole 22.5, button heads clear the wheels by 2 mm.

**Stubs.** One M3 pair per carrier in the extrusion's top slot: loosen, slide across for spacing, along the slot for length (-25 to +8; tips Y 214). Default half spacing 180 (basket 6.5 in from each wall). Screws sit inboard of the nose for 163..210; **swap the two carriers** for 137..162. Full -25 only at half spacing 137 or less and 163..185; elsewhere -13 (the tongue meets the front wheel). Checked at 137, 162, 163, 180, 196, 210 (162 and 210 hit a wheel at -25, as said). The nose's rounding meets a 45 degree corner wall 3 mm beyond the tip line.

**Poses checked:** OBSERVATION ZONE wall (height assumed 12.25 in), the 2 in barrier, BASKET corner, a lengthwise floor SAMPLE from in front to the bulkhead (22 mm either way sideways), battery out to the right, switch from behind, hub plugs and a hand from above.

**Reach.** Switch: rocker at the rear face. Battery: undo the strap, unplug, slide out to the right. Hub top ports: from above. **Control Hub side ports (USB, HDMI): take the right sign off** (4 screws); a permanent USB device would need a right-angle plug or a notch in the sign. Motor set screws: from below.

**Cables** (not modelled): motor leads up at |X| 41..52, tied at the deck's inner front holes; battery lead out of the tray's left notch to the switch, then under the left deck and along the Y -92.6 cross member to the Control Hub (ties at Y -74); arm loop tied to the tray's rear wall (4 holes).

**Changed from interfaces.md / concept**
- Switch body and terminals reach Y -159 (not -170): the part is 38 long. Rocker at Y -197.5.
- Stubs are retained by a tapped end, washer and M3 x 8 (hex adapter has nothing to hold it).
- Front plates have a shelf to Y 147.7 for the stub extrusion, and a notch at Z 54..61 for the carrier's tail.
- At half spacing 210 the carrier reaches |X| 218 (space 213; robot limit 228).
- Battery slides out to the right only (switch is on the left).

**Measure before printing.** Wheel web holes and adapter (8.1 hole, 8.5 boss: modelled 8.1); motor set screw position; hub holes and port heights; battery (90.5 x 113.5 x 23 maximum) and which corner the lead leaves; switch cutout (print a test piece); extrusion slot with an M3 nut; sign.

**Worries**
- Hub outer screws tap into the rail where its own lengthwise hole runs: only about 1.5 mm of thread. The inner screws and nuts do the holding.
- Each motor hangs from its face by four M3 in a 5.4 mm PETG plate, 110 mm long: check for droop and loosening. Plate split at Y -25 is joined only by the rail.
- A carrier is held by friction of two screws 12 apart (about 100 N at the nose, estimate): push-test it. The 6 mm printed tongue is the part to break in a hit; print spares.
- A SAMPLE lying crosswise (88.9) does not fit between the front motor plugs (82).
- Mecanum rollers are drawn as a plain ring: wheel clearances are envelope only.
- The lift had no CAD: its side plates, spacer, bulkhead, beam, channels and latch room are checked only as boxes from interfaces.md.
