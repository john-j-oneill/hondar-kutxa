# Driving review: known-spots-only, whole robot

Opinions from a drive-coach seat. Numbers are from the CAD files unless marked **mine**. No pictures were supplied.

## Five objections, worst first

**1. The CHAMBER hang, the main TELEOP scorer, stacks unmeasured things. Test it.**
The pipe offset is a picture read (CAD needs 0.5 in beyond the barrier face; the picture suggests 1.0 short), the arm angle is set once on a field, and the CLIP force is unknown (above 25 N the arm wants another motor). The stub axis is only 0.15 in below the barrier top, so a worn tile or nose-dive may let a nose ride over. You see the SPECIMEN bounce, hang tilted or leave with the claw. The cross plate and tower may hide the CLIP at the "look" (**hunch**).
*Test:* 2 in board and pipe on a frame, real CLIPS, 20 approaches from driver eye height with the pipe at +1, 0 and -1 in; count hangs, and whether "seated" is called right.

**2. The basket times will not hold, and AUTO pays. Confident on the lift, hunch on the total.**
The lift tops out at 440 mm/s and FLOOR to BASKET is about 600 mm, so up plus down is at least 2.8 s before release, ramps or load; shared `lift_s` is 2 s for all of it. "Raise first, then drive in" stops overlap going up. You see the robot waiting under the basket, and the fourth AUTO SAMPLE still aboard at 30 s.

**3. Lift up, it is a 49 in tower on a 9.4 in wheelbase. Test it.**
At BASKET height it tips **rearward at about 0.3 g**, forward at 0.46 g, against 0.63 and 0.97 at start (**mine**: CAD poses, with cross plate, 40T and arm tube weighed as aluminium; `figures.json` uses steel and only the start pose). Stopping the automatic 8 in back-off loads the weak side; so does a student snapping the stick. Acceleration limits must also cover braking, stick release and CANCEL. An unintended tip from one opponent hit is not a foul (G422), and the CHAMBER has no protection.
*Test:* ballast to 9.8 kg, helper's hand ready; full-stick reversals and releases at BASKET and CHAMBER height.

**4. The "known spots" are narrower than they sound. Confident on basket, test the wall.**
Stubs cover a basket 5.3 to 7.5 in from each wall (5.0 to 7.8 by changing arm angle), not the concept's 5 to 9; we have to allow 4 to 9. Outside that it is by eye (0.45 to 0.80). At full height the claw servo clears the near lip by 0.7 in before sag, with 0.3 in of lift left. At the WALL stubs give distance and square, **not left-right**: 0.5 in each side, wherever the HUMAN PLAYER hung it, no wrist roll. FLOOR is the same. You see the claw close on air.
*Test:* a student hangs 20 SPECIMENS; another grabs them from station distance.

**5. The lift is slow to fix between matches. Hunch.**
A 45T plastic gear is about at its limit at full stall, BASKET sits 0.3 in below the top of travel, and only the bottom has a sensor. One d-pad-up too many strips teeth, and the cross shaft threads through pulleys, hubs, blocks, plates and gears. Write a top limit, power cap and stall cut-off before the first drive, and time one gear swap. For the climb, float the drive (braked wheels may fight the barrier face) and make HANG two buttons.

## Can the real robot keep the times?

| Shared mid time | Verdict (**mine**, untested) |
|---|---|
| `lift_s` 2 + `line_basket_s` 1 | No. Expect 4 to 5 s together |
| `line_ch_s` 1 + `hang_s` 2 | Unlikely with raise, look and second press: 4 s, if CLIPS behave |
| `collect_floor_s` 1.5, `collect_wall_s` 1.5 | Only when the first grab hits; allow 2 to 2.5 |
| `drop_s` 1, `asc2_s` 7 + `latch_s` 1.5 | Yes |
| AUTO, 25.9 s of 30 for 4 yellow | No. 1.5 s more on each of 4 is about 32 s: plan 1+2 and the touch |

TELEOP survives: the middle case uses 72 of 120 s, so there is room for slower cycles. AUTO does not: in the middle case I would take off one AUTO SAMPLE, about 6 points net after scoring it late instead (`points.md` 124.8). The success rates matter more than the seconds, and objection 1 is where they are at risk.

## Result

- **Verdict:** fix. No SUBMERSIBLE and fixed pick spots are a sound plan for nervous drivers; do the CHAMBER frame test before cutting more metal, and re-time AUTO.
- **What dies first:** the first-try SPECIMEN hang, on a field whose pipe and barrier are not where the CAD put them.
- **What I'd steal from this:** one adjustable pair of front stubs that squares the robot and sets distance at the wall, chamber and basket.
