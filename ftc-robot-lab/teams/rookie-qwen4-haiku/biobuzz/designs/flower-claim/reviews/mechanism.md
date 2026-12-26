# Mechanism review — flower-claim (stage 3, kill round)

Independent recomputation in `/tmp/flower_check.py` (the concept's own script was not used or trusted).
Tags: **[S]** sourced fact/inventory · **[C]** computed here · **[A]** assumed. gaps.md "Until then"
lines followed; ball masses unknown [gaps#5], so inertia is bounded by solid-sphere (5/7) and
thin-shell (3/5) cases. Units inches/s unless noted.

**Checks that passed [C from S]:** STOW 16.7×13.2×16.94 fits the 18³ cube; max-in top 28.4 ≤ 29
[robot-22] (0.6 margin); PLACE reach R≈20.6–20.9 vs 23.0 cap; motors 4/4, servos 2/4 [brief-05/06];
slot excludes two-ball pass (3.9 < 2×2.95 and < 2×3.75) [field-52 + gaps#5]; largest panel 248.9 mm
fits the 256 bed (7.1 mm margin, warp risk); fuse 4×4.4=17.6 < 20 A; 2:1 elbow gears in stock;
assembly order plausible. gaps#10 (pass-under ≤28): head top 28.4 exceeds the line, but the
wall-to-wall path never passes under the HIVE frame — verify the route plan.

**Findings, worst first.**

1. **NECTAR dump misses the bore at every specified tilt.** Max-NECTAR clean-entry corridor is
   **0.14 in wide** (centre u∈[−0.125,+0.015] from B; Ø4.0 [field-52/59], backstop face 1.89
   [field-67]) [C]. The specified −8…−10° dump tilt on the 7.4° ramp rolls the ball 3.63 in → exit
   **21–24.5 in/s** (≥16 even with level head) → landing **u=+0.5…+1.6** [C]: the forward edge meets
   the backstop inner face near the ring plane at ~1.2 m/s; roll-in vs bounce-out is untested and
   silent [gaps#7]. The concept's "exit ≤0.3 in/s, drift ≤0.033" claim [L84] describes pre-positioned
   POLLEN on a closed tongue — it cannot apply to a rolled NECTAR. Driver aim offset (~0.9 in accepted,
   L143) and stand-off c∈[2,5]±2 [gaps#9] alone exceed the corridor. **Smallest fix:** ramp ≤3.5–4°
   and release without dump tilt → u≈−0.1…+0.1, inside the corridor but with zero tolerance margin
   [C]; the robust fix is a vertical trap-release over the bore centre (tongue as trap).

2. **SCOOP capture is impossible as specified.** At −45° nose-down [concept.json] the capture ramp
   becomes a 52.4° face against gravity; climb ≥2.9 in → entry speed **≥37–44 in/s** (full toe→nest
   path ≈57) vs the direct-drive no-load rim cap **≤23.2 in/s** [S L26-31: 125 rpm × 11.13 in ÷60],
   and loaded is slower [C]. With the gate open there is also a 3.9-in throat void under the described
   contact path — the ball drops through the throat at any pitch [C]. **Smallest fix:** close the gate
   as the scoop floor and approach level/nose-up: climb 1.12 in → entry 22.8–24.9 in/s vs cap 23.2 →
   margin **0.93–1.02×** — no margin even after the fix; needs geared-up drive or impact-assisted
   capture, settled only by the concept's own bench-scoop test (unproven #1, "no success rate claimed").

3. **The POLLEN queue feeds only 1 of its 3 balls.** Side-by-side span 8.85 in vs slot y-width 3.9
   [L59-61]: side balls (centres y=±2.95) rest on solid floor ≥1.0 in beyond the slot edge and nothing
   feeds them laterally (wrist only pitches; the ramp runs fore-aft) [C]. The sketch puts POLLEN at
   x=6.05, so even the centre ball does not reach the slot at level head without a tilt that would
   release the NECTAR first (order lost). Single-file does not fit at max diameter (8.85 > ramp+slot
   8.5) and collides with the nest [C]; and any ball rolling the full ramp exits ≥16 in/s → lands
   u≈+0.5, outside the POLLEN corridor (+0.415). Only a ball pre-positioned on the tongue drops clean
   — and only one ball can be there. **Smallest fix:** re-layout the queue single-file over the tongue
   with sequential release; coupled to finding 1's trap-release.

4. **The open gate blade hangs inside the scoring volume.** The ~3.9-in blade hinged at the slot rear
   edge (x=7.45) must rotate ≥90° to uncover the slot → it hangs from z=23.8 down to z≈19.9, 0.05 in
   off the bore's field-side wall, tip 1.6 in below the ring top — inside the scoring volume during
   every drop [score-35]; a perfectly centred max NECTAR (surface at u=−2.0) grazes the blade plane
   (u=−1.95) [C]. A front hinge instead intersects the backstop solid. The sketch also draws the ramp
   at 20.6° (pixels) vs its own 7.4° comment, and the gate hinge at the wrong x — built-from-sketch
   yields the wrong funnel. **Smallest fix:** side-sliding or >100° swing-clear blade; check the open
   state against the Ø4.0 × (z 21.5–22.75) envelope; correct the SVG to its comments.

5. **Actuator specs are missing exactly where margins are thin.** Elbow CARRY demand 5.24 N·m ÷2 ÷0.9
   = 2.91 vs 3.2 N·m stall [S dimensions.csv] → **1.10×**; break-even payload 57 g/ball, masses unknown
   [gaps#5]; the library has no continuous-torque figure. Hard stops carry pose gravity [robot-18], so
   holding is defensible, but motion margin is thin and unverifiable. Wrist servo REV-41-3334:
   dimensions only [S]; static demand 0.47 N·m [L49]; needs a datasheet showing stall ≥~1.4 N·m at
   6 V (hub supplies 5 V [robot-91]) and legality ≤8 W / ≤4 A stall [robot-86/87] — below that it
   fails. Shoulder gas spring has no part number; at 0% assist the structural margin is 3.2/3.2 = 1.00×.
   **Smallest fix:** obtain the servo datasheet, a spring part number, and ball masses before stage 4.

6. **Worst-case tolerance stack cannot be cleared under the height cap.** Tongue lowest 23.25 vs
   backstop top 22.75: −0.5 interference at single +1 (acknowledged); double +1 [field-01/02] → −1.5;
   raising the head to clear puts its top at exactly 29.0 = the cap [robot-22] → no margin left [C].
   Stand-off could be c=1 (gaps#9 ±2 on the picture-read ~3): chamfer–wall clearance is already −0.45
   at c=2 [L142]. Printed play (~0.02 in) plus unquantified arm flex add scatter to a 0.14-in corridor.
   **Smallest fix:** state tongue retraction that clears +2-in backstop or document accepting single-+1;
   measure flex on the bench.

Nothing above is unfixable by numbers alone, so this is not a kill — but findings 1–3 mean the
scoring hand-over as drawn cannot place all four pieces, and each "smallest fix" still lands on a
bench test the concept already lists as unproven.

**Verdict:** fix
**Most likely failure:** the NECTAR dump — rolled release lands 0.5–1.6 in past the bore centre and
meets the backstop/ring structure near the ring plane at ~1 m/s, so the scoring ball bounces out
silently or rides the rim instead of entering the 0.14-in clean-entry corridor.
**Cheapest test that would settle it:** one bench drop-rig run — print the Fig 9-12 ring/backstop
section to size, load real (or replica-for-geometry) balls in the as-designed queue, cycle gate-open →
POLLEN dribble → dump tilt for the NECTAR, 50 drops per size, recording one-at-a-time feeds and every
landing point; it settles findings 1, 3 and (blade left open) 4 in a single setup.