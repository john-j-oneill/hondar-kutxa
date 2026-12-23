# Rules recheck: stock-the-flowers (BIOBUZZ manual TU12)

**Basis:** fixed `concept.md`, `concept.json`, `sketch.svg`, `layout.md`, `layout.json`, `clashes.json`. Extents recomputed from the blocky layout; many of its sizes are placeholders.

## Earlier findings

| Finding (rule, page) | Now | Check |
|---|---|---|
| 24.2 in. mid-lift (R105.A, G416; pp.109, 120) | fixed | 23.00 in. recomputed; limit 24. The roller is furthest back with its arm level, so the deploy swing adds nothing |
| Intake stop (R105.B, p.120) | fixed | Low and up stops stated |
| Latch pin, loose parts, sharp prongs (R105.C, R201, pp.120-123) | fixed | Pin tied, tubing hooked, prongs rounded |
| Signs, servo, battery, switch (R401, R502, R601, R603) | fixed | 6.5 x 2.5 on opposite sides; REV-41-3334 is within 8 W and 4 A; REV-31-1302 and REV-31-1387 are listed parts |
| Fifth ball (G407, p.106) | partly | Bump sends a full-size fifth ball back (centre 12.6 against 12.0). Small ones are marginal (11.9) |
| Opponent NECTAR, spill catching (G408, G409, p.107) | not fixed | Driver rules only; risk |
| Rake dragging NECTAR out (G418, p.110) | not fixed | Driver rule only; risk. POLLEN removal is legal |
| POLLEN in a FLOWER before the last 60 s (p.86 note against G410, p.107) | not fixed | Plan unchanged; manual unclear; ask the Q&A |

## Problems from the fix or found in the layout

| Rule, page | Finding | Small change? | Result |
|---|---|---|---|
| R102, R103, p.119 | As drawn, the folded roller passes through both lower links (1.08 in.) and the cross shaft (0.3), so the start position cannot be built | Yes: fold only to the arm's up stop (about 52 degrees, not 67.5) and latch there. That pose has no clash and length stays 17.6. Depends on assumed link section | fixable |
| R105.A, p.120 | Gate beam is the highest part: 28.58 at the nominal stop, 29.2 with the screw stop at 57 degrees and the gate at the NECTAR angle; limit 29. The concept's 28.1 leaves out the gate | Yes: limit the lift stop to 54 degrees (28.84). Depends on the assumed gate pivot and rocker | can't tell |
| R105.B, p.120 | No hard stop on the gate rocker. In the layout it passes 29 if the servo drives it beyond about 95 degrees (nominal lift stop) | Yes: printed rocker stop at the NECTAR angle, 57 degrees | can't tell |
| R102, p.119 | Start 17.75 W x 17.6 L x 15 H | Margins 0.25 and 0.4 in.; check in CAD | pass (tight) |

**Actuators:** 4 motors and 1 servo (R503 allows 8 and 8, p.131). Motors use 4 Control Hub motor ports, one each, leaving none spare; 1 servo port. A spare Expansion Hub is not needed. Motor part is legal (REV-41-1291 inside the kit, R501).

**Inspection to-do (nothing in the design prevents these):** sign colour and numbers (R402, R403); wire sizes and colours (R609, R610; wiring is not modelled, and the layout has almost no clearance at the Hub); switch reachable behind the left sign (R603); Hub lights visible (R606); one listed battery and fuse (R601).

`concept.json` still says the omni wheels are bought for the rear; text and layout put them in front. Correct the parts list.

## Gate result: can't tell

Everything checked passes or has a clear fix except height, which depends on where the gate pivot and rocker end up. With the lift stop at 54 degrees or less and a rocker stop at 57, the modelled robot is 28.84 in. or less and this becomes **pass**.

**Most likely inspection failure or penalty:** height over 29 in. with the lift and gate at full travel (R105.A).

**Missing information:** gate pivot and rocker geometry with its stop; final folded arm angle and latch; official answer on early POLLEN.

**Old verdict:** fixable (failed on length). **New verdict:** fixable (length cleared; folded intake and gate height need the small changes above).
