# Structures review: hive-tips intake and lift (stage 4)

**Read:** `cad/model.py`, `cad/cad.md`, `cad/report.json` (188 parts, 44 printed, 0 problems), `pipeline/cad-format.md`, `teams/rookie-qwen4-haiku/brief.jsonl`, `inventory/dimensions.csv`, `inventory/motor_specs.csv`.
**Scripts (hand calcs, scratch only):** `/tmp/claude-0/s/510045132956/scratchpad/qh/structures/hand.py` and `joints.py`.

**Inputs and their basis.** Sourced: Core Hex 3.2 Nm stall at 4.4 A, 12 V (motor_specs.csv); S1 servo 1.638 N m at 7.4 V (vendor); 15T #25 sprocket pitch diameter 30.54 mm; 5 mm hex, 5.0 across flats, stainless SUS303 (no strength given). Assumed, not in the files: shaft yield 200 MPa (300 MPa shown for comparison), PETG tensile 40 MPa, grip friction 0.8, M3 pull-out and bearing strength in PETG, POLLEN mass (games gaps say do not assume it; it does not drive these loads), robot mass. Printed parts are modelled as solid PETG; the CAD prints at 30% infill, so the joints below are optimistic.

**Load cases**
- **Motor stall (governs).** One motor drives grip and lift. Both chain sprockets are 15T at 1:1, so chain tension at stall = 3.2 Nm / 15.27 mm = 210 N. Torsion in each shaft = 3.2 Nm, tau = 123 MPa (corner, round-bar approximation).
- **Grip pinch (ball jammed).** Normal force on the grip bounded by the lift stall force, 210 N; friction 0.8 gives 168 N tangential. All torque on the grip alone would be 252 N tangential.
- **Collision (mechanism only).** Assumed 2.5 kg, 1 m/s, 5 mm crush: 100 m/s^2, 250 N. Robot-level collision waits for stage 5 (robot mass is not in the files).
- **Lifting by the wrong part.** Assumed 150 N hung from one part.
- **S1 servo stall.** 1.638 N m at the horn gives 25 N at the pin (64.8 mm crank). Not limiting: the crank arm is at 24 MPa (SF about 1.7 at an assumed 40 MPa PETG).

**Findings, worst first**

1. **Top bearing block to +Y side plate (weakest).** The top sprocket is 91 mm (3.6 in) out from the plate face, so the chain's 210 N puts 19 N m into a joint of two M3 screws 25 mm apart in x (lever 13.9 mm for that moment axis). If the screws alone carry it, each takes about 1.4 kN; at a 1 N m stall cap it is still about 430 N each. Smallest change that is a real fix: a second support on the sprocket's inboard side (the layout says the column and ramp block that), or a four-screw face on a stiffer plate. A current cap alone does not fix this one. The floor rails and the rail bridge are drawn but not fastened, so they share nothing here.

2. **Top shaft cantilever.** The sprocket sits 0.9 in outside the inner bearing, with no support on that side. Inner bearing reaction 305 N, moment 4.8 N m, bending 368 MPa, von Mises 425 MPa, SF 0.47 at 200 MPa (SF 1 needs 425 MPa yield). The bush puts about 11 MPa on the PETG seat. Smallest change: cap lift current to about 1 N m (loads scale with torque: von Mises 133 MPa, SF 1.5), and move the inner bearing as close to the sprocket as the collar allows.

3. **Intake shaft under a grip pinch.** The grip sits 78.7 mm from the inboard bearing, with the outboard bearing 68 mm on the other side. Max moment 9.8 N m (grip alone) or 7.5 N m (with chain 2 stalled): bending 570 to 750 MPa, von Mises 610 to 780 MPa, SF 0.26 to 0.33 at 200 MPa. Smallest change: move the inboard intake bearing from y 0.9 in to about 3.0 in (roughly halves the moment) and cap intake current to about 1 N m (von Mises 190 to 245 MPa). The Core Hex's internal output bearing (not in the files) would share this load; I did not count it. The inboard block sits on the motor face, so check PETG temperature at stall.

4. **Lift bottom shaft.** Two loads (carry strand at 4.0 in, chain 2 at 5.75 in) between bearings at 1.2 and 6.68 in. Max moment 5.3 N m, bending 405 MPa, von Mises 458 MPa, SF 0.44 at 200 MPa. Smallest change: the same current cap (von Mises about 143 MPa, SF 1.4).

5. **Inboard tall lift block to base.** Two M3 x 25 screws straight down into the bench board, 17.8 mm apart in x. The shaft lifts the block 70 N and pushes it 24 N sideways at 67 mm above the base; overturn is 1.6 N m, so the windward screw pulls about 126 N. Block bending is about 1 MPa (fine). The real limit is M3 pull-out from the board, which is not in the files and depends on the actual bench. Smallest change: a fourth screw, nearer the base's board screws (nearest is 2.4 in away), or a wider footprint.

6. **Parts that only touch, and the outboard standoff.** The servo post stands on the base with no fastener (only the ear screw into its insert), so a 150 N lift by the post or the servo pulls it off on friction alone (post bending is only 22 MPa, so the fault is attachment, not strength). The ramp bracket has no fastener. The magazine bracket is screwed to the -Y plate only, not wall R. The outboard bottom standoff has two M3 stacked in z at the same x, so the 2.3 N m moment about z from the outboard bearing has no screw lever. Smallest change: two M3 screws up through the base into the post, and two screws side by side in x at the standoff.

**Print notes.** Overhang areas are listed on 10 printed parts (up to 91 mm^2 on the tall lift block and 64 mm^2 on the top block) while the report's problem list is empty; the bearing seats need a true round bore. Layer direction across each screw line is not checked in the report; check the top block and standoff first.

**Not run:** FEM. The hand calcs miss the required strength by more than 2x and the decisions turn on screw pull-out, PETG bearing and interlayer strength, which a solid-PETG mesh would not answer.

**Limits and other items:** the #25 chain rating is not in the files; 210 N is small against typical #25 ratings (assumed). Fatigue and creep are not covered by these numbers. Note on process: my grep for ball mass in `games/biobuzz` matched two lines from `memory.md`; I did not use them, and I did not open `notes.md`, scores or other concepts.

**Weakest part:** top bearing block to the +Y side plate (two M3), lift stall. Load 19 N m into the joint, about 1.4 kN per screw if the screws alone carry it. SF below 1 unless an M3 in this joint holds more than about 1.4 kN, which is assumed far beyond printed PETG.

**How sure:** the loads are sourced and simple (stall torque, 1:1 sprockets, lever arms), so the load side is firm. The strengths are assumed (shaft yield, PETG, M3 pull-out), so the SF numbers are indicative. The input that matters most is the stall torque the motor really reaches (a fresh battery may give more than the 12 V sheet value); every load here scales with it, so a measured stall or a current cap sets the answer.

**Break test:** print the top bearing block as the report orients it (30% infill, 4 walls), bolt it with two M3 x 12 and nuts to a 5.1 mm PETG plate, and hang a load on a 91 mm arm ending at the sprocket centre. Predict: the joint gaps or a screw pulls out below 210 N at the arm end (the stall load). If it holds 210 N with no gap, this estimate is too pessimistic; if it gaps below 210 N, the joint fails at stall, as predicted.
