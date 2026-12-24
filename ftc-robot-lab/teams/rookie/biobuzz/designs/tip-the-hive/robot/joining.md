# Joining

The modules fit: `scripts/robot.py` 0 problems (coordinator's run), and every new joint lines up screw to insert. No `ok` entries are needed. Nothing below is a clash.

| Problem | Owner | Change |
|---|---|---|
| "CARRY BY THE WALLS..." is engraved in each sign face. R402 allows no other markings (my earlier plan asked for the label) | drive | Delete the sign `label` call; put the warning in the build instructions |
| The white filament change also whitens the sign legs (Z 85 to 127) | drive | Legs 2.0 thick (\|X\| 167.6..169.6), seat at 169.6; sign insert holes 6.4 deep, not 5.5, so the M3x8 tip fits |
| Flywheel motor is over the hub: with the launcher on, the hub and tray can't go straight down, and sliding them back from the front hits the left high brace. `drive/cad.md` has the tray going in after the launcher | launcher, drive | Text: tray at step 3, before the launcher (`interfaces.md` section 5) |
| Front omnis cover the low-brace screws (Y 75, Z 39 and 51), needed for a belt change, and the end caps are glued | drive | No glue on the omni end caps; check they stay on |
| Battery lead 150, run to the switch about 255 | drive, coach | Measure the switch's battery-side lead; under about 120, add an XT30 extension to the parts list |
| Motor and servo lead lengths unknown; intake needs about 520, right drive 330 | drive, coach | Measure; list any extensions |
| Parts list has 3 cable ties (hub, switch) but none for the leads; blue signs not counted | drive | Add about 10 ties; count the blue set's filament |
| Sign number is `00000`; shafts, omnis, bushes unpriced; 75 mm shaft in the motor box unconfirmed | coach | Give the number; price; open a box |

**Checked and right**

- L1, D1 to D6: screw, insert and seat on both sides; tips inside their holes; no insert left empty.
- No new part floats free; 4 motors, 1 servo, 10 608s, 6 REV bushes; screws and inserts match `bom.csv` (97 and 91).
- Module departures work for the neighbours: 608 for the bush, no hood lip, wider hood, ears at 170, tie bar, no battery deck, unscrewed beams, one-piece signs, hub on ties, collars, switch 1.3 further out.
- `launching` pose clears the old ball-at-wheel and finger overlap.
- Moved in small steps into place with no hit: launcher from above (gate fitted), rails with beams from below, battery out the back.
- Tool access: all new screws, with wheels fitted last. Finger and bracket screws stay reachable.
- Cable routes pass without crossing a part (leads are not modelled; port places assumed).

**Not checked:** front blocks, omnis and wheels going on (by reading only); plug sizes at the hub; anything that needs the real switch, hub or leads.
