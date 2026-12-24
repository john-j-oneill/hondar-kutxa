# Joining

`scripts/robot.py`: 337 parts, 10 poses, 0 problems. This check found one joint that couldn't be built, the upper disc-guard insert sitting in a lightening hole. It is fixed, and `scripts/cad.py` now reports any insert with too little plastic round it. The insert holes that ended level with their screws (rails, front blocks, wall splices, band pegs) are deeper too.

| Problem | Owner | Change |
|---|---|---|
| Front omnis cover the low-brace plate screws (\|X\| 167.6, Y 75, Z 39 and 51) | build instructions | Omni off before a right side plate comes off |
| Intake motor lead cannot pass a plate (tie holes are 4.4). It crosses behind the right rear plate, outside, above the wheel | drive | Tie it at the (Y -128, Z 100) hole; check it in the first practice |
| Motor, encoder, servo and switch lead lengths unknown (routes in `interfaces.md` section 4) | drive, coach | Measure; list extensions. Intake needs about 540, right drive 330 |
| Sign number is `00000`; hex shafts from the motor boxes, grubs, M3x30, bands, strap, ties unpriced; 75 mm shaft in the box unconfirmed | coach | Give the number; price; open a box |
| A ball can rest in small windows in the open side bays (`drive/cad.md`) | coach | Decide whether a lid is worth it |

**Checked and right**

- All screws: clearance and insert, pilot or motor hole in line; engagement 3 mm or more. All inserts have material round them and a screw or grub.
- Launcher wall screws (two a side): 4 in the insert, 0.9 spare. Left ones have 64 to the hub: short L key.
- Switch: recess, hole and clips fit the rear plate; snaps in from outside, clear inside.
- Notches: the upper motor screws' key passes. Tail bar and beams sit in the rail slots. Hub drops between its end stops.
- Front bush recesses, collars, spacer and omni stack with 0.2 play. Servo ears seat on the bracket, 0.8 spare.
- Grubs: all reach a shaft, and a key reaches each when it is fitted.
- Order: tray, tray with hub, launcher, rail unit, front blocks, omnis, rear hubs, signs and battery moved into place in steps with no unintended hit. No screw is covered before its step; rear wheels last.
- Cable routes, switch in its new place, pass without crossing a part. Hub rear end and switch stay open.

**Not checked:** side plates coming off for a belt change (by reading only); plug and bend sizes; the real switch, hub and leads; print fits.
