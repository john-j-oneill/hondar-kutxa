# Scorecard: one swerve module (outreach)

For concepts in words, 3D layouts and CAD. Freezes when the coach approves it. Anchor numbers are assumed, set before any design was seen.

## Rules for every design

- **Compare like with like.** In one round every design is read at the same level (words, layout or CAD). A design added later faces the same gates, counts and assumptions, and reviewers aren't told which it is.
- **Our numbers, not the design's.** Use `duty.py` mid values and the MG995 at 62 rpm, 0.98 Nm (also if the design allows the REV servo). A design's own test results or claims don't replace them.
- **Show it or don't get it.** Each design gives a piece list (printed and bought, every fastener), an assembly order, its wheel size, ratios and dimension chain. The scorer adds what is missing (an unfastened joint gets 2 screws and 2 inserts). A claim with no numbers behind it scores 0.

## Gates (pass or fail, before scoring)

"First" is the earliest stage that can settle it. Before then a pass is provisional. A failed design is still scored for information but cannot win.

| Gate | Pass when | First | Decides |
|---|---|---|---|
| Parts: D3, B1, B2, B4, B9, P1, P3, D10, R1 | Listed parts only, or a reason; one MG995 (or REV-41-3334); 608 / 6003; 160 / 200 mm belts; PETG (TPU tread); metal drive shafts (stainless OK); FTC-legal | words | `rules-inspector` |
| Drive: D1, D2, D7 | Endless steering, axis within 1 mm of the tread's middle; one HD Hex per module; 1.35 to 2.2 m/s on tiles (80 % of free); tread TPU or PETG | words | `match-modeler` |
| Steering: D4, D5, D12 | Reading error (root-sum-square) 2.0 deg or less, one angle per reading; play **added by the design** 2.0 deg or less; 90 deg with no drive load in 0.36 s or less; wheel:servo 1:1 to 2:1 | words | `match-modeler` |
| Modules: S3, A2 | Four identical; a module comes off whole | words | `rules-inspector` |
| Size: S1, S2, S4, S6, S9 | 100 mm square at the corner holds everything, plugs with 15 mm straight out; steering axis within 0.5 mm of equal distance from both outer edges; floor gap 10 mm (frame 15) | layout | script (words: `match-modeler`) |
| Knocks and sensor: D11, coach | Holds 2,000 N at the corner and 660 N up through the wheel; magnet stays within 1 mm, nothing rubs | layout | `mechanism-skeptic` |
| Build: A1, A6, E3, F1 (joint) | Goes together in order with plain tools; stock REV cables (one soldered sensor lead OK); legal gauges, one port per sensor; stated frame joint | layout, then CAD | `assembly` |
| CAD: B3, B5, B6, J1, J3, J4, J6, P2, P4, P5, P10, C1 to C4 | As written in `requirements.md` | CAD | scripts, then `assembly` |
| Bench: D4, D5, D7, D11, D12, D13, F1 | Measured on a built module | bench | coach |

## Scores (0 to 5, weights sum to 100)

The order follows the brief: rookie can build it (C1, C2: 45), drives well (C3, C4: 33), fun at outreach (C6: 10). "Compact" is a goal word outside that order, so C5 gets 12. Between anchors use a straight line, round to 0.5, apply deductions, and keep within 0 to 5. A broken `should` costs 0.5 where named, at most 1 per criterion; one that can't be judged yet counts as met.

| | Criterion (weight) | 0 | 3 | 5 | Scorer |
|---|---|---|---|---|---|
| C1 | Easy to assemble (25) | 150 steps or more | 90 | 60 or fewer | `assembly` |
| C2 | Easy to source and print (20): mean of three | see below | | | `rules-inspector` |
| C3 | Accurate (18): pointing error E, deg | 4.5 or more | 3.0 | 2.0 or less | `match-modeler` |
| C4 | Steers well under drive (15): 90 deg time t, s | 0.80 or more, or stalls | 0.50 | 0.36 or less | `drive-coach` |
| C5 | Compact (12): side of smallest corner square, mm | 100 | 94 | 90 or less | script (words: `match-modeler`) |
| C6 | Survives kids (10): one point per check | none | three | five | `mechanism-skeptic` |

No scorer scores a design it made or changed. The same scorer does a criterion for all designs in a round.

**C1.** A step is one part placed, fastener driven, insert set, cut, solder job, print pause or adjustment (`duty.md`). Take off 0.5 for each **hard step** beyond three: adjustment by feel or measurement, mid-print drop-in, cutting metal, soldering, press fit, or a part held blind while another goes on. Shoulds: J2 (captured bolts), A5 (tool-free holders), C6 (symmetry, identical parts).

**C2.** Per module:

| Part | 0 | 3 | 5 |
|---|---|---|---|
| Distinct bought lines (each screw length is one) | 23 or more | 17 | 13 or fewer |
| Print trouble: parts needing support, plus fit types beyond 3 that need a coupon | 8 or more | 3 | 1 or fewer |
| Print hours (one slicer profile, else volume / 12 mm3/s) | 35 or more | 20 | 12 or fewer |

Shoulds: B7, B8, P6, P7, P8, P9, P11, P12, E5, E7, C5, F6. Report cost but don't score it: there is no module budget.

**C3.** E = R + (design play + 1.5 x n) / 2, where n is wheel turns per servo turn and 1.5 deg is the servo's assumed play.
- R is the root-sum-square of sensor 1.0, magnet 0.5 (held within 0.25 mm; 2.0 if only within 1 mm), noise 0.3, zero 0.3 and play between sensor and wheel.
- If the sensed part turns once per m wheel turns, multiply the first four by m.
- Each moving contact (mesh, belt, sliding joint) has 0.2 mm play at its radius, or its stated clearance if larger. Clamped joints have none.

**C4.** t = 0.04 + 88 / (372 x n x (1 - n x T / 0.833)). T = 0.19 + (6.47 x wheel radius in m + 0.08) / (0.85 x k) Nm. k is the drive reduction after drive crosses the steering axis; if nothing crosses, the second term is zero.
- Take off 1 if a full push turns the wheel (k below 1.15 x n).
- Take off 1 if n is over 1.35. This is the bad case for the biggest unknown: a servo that can't creep below 8 rpm then fails D13.

**C5.** Count the whole module, wheel swept 360 deg, plugs included. Take off 1 if height from floor exceeds 155 mm (S8), and 1 if wiring needs more than the 25 mm band along the frame (S7).

**C6.** One point each, shown with numbers:
1. Takes the springy peak of 1,320 N up through the wheel (shaft below yield, bearings within static rating).
2. Takes the springy peak of 4,000 N at the corner, sensor unmoved.
3. An 8 Nm snag about the steering axis breaks nothing (give or a stop).
4. Spare swap in 5 minutes: 4 fasteners and 3 plugs or fewer, at most one software zero value.
5. Wires guided past moving parts (A8), with no sharp shaft steps (J8) and 7 mm blind insert holes (J7).

## Baseline: only just meets every must

| | Assumed | Score | Points |
|---|---|---|---|
| C1 | 100 steps, 4 hard | 2 | 10.0 |
| C2 | 18 lines, trouble 4, 24 h | 2.5 | 10.0 |
| C3 | R 2.0, play 2.0, n 1 (E 3.75) | 1.5 | 5.4 |
| C4 | n 1, k just holds a push (t 0.61) | 2 | 6.0 |
| C5 | 100 mm | 0 | 0.0 |
| C6 | one check | 1 | 2.0 |
| **Total** | | | **33.4** |

A design that doesn't beat 33.4 is out.

## Close calls

Totals within **5 points** are a tie. Break it by C1, then C2, then C3. Still tied: the coach picks after one test print of each riskiest joint.

## For the coach

**Least sure weights**
- **C5 compact (12).** At 20, taken evenly from C1 and C2, each 2 mm of side would be worth about 4 points and could outweigh an easier build. At 5, compactness hardly matters once it fits.
- **C3 accurate (18) against C4 (15).** C3 favours a low ratio and few play stages; C4 favours less drive torque on the steering. If accuracy matters more than steering under drive, move 5 points to C3, and the reverse if not.

**Please confirm with the scorecard**
1. D12 passes at 1:1 in about 0.35 s, and D5 covers only the play the design adds. C3 still counts servo play, so a step-up costs accuracy points.
2. D2 is read as speed on tiles.
3. Knocks: the gate uses your 2,000 and 660 N. The roughly doubled peaks only earn points (C6).
4. The servo's play, speed and slowest steady speed are unmeasured. Testing one MG995 would firm up C3 and C4, but changing those numbers means reopening the card.
