# Phase 0 feasibility: which v0 requirements conflict

*PM agent, 2026-12-07. Every number here comes from
`analysis/reports/feasibility_sizing.md` (generated) or
`python -m airprog check`. Re-run them; don't trust this prose over them.*

## Bottom line

The v0 requirements **close at current best estimate (CBE) but not with a
normal mass growth allowance**, and they close **only about half the time**
once the uncertainty in the estimates is included. The binding constraint is
**mass (1.3 kg)**, pinned against the **stall limit (< 9 m/s)**. Endurance is
*not* the binding constraint with Li-ion cells at loiter speed. It becomes
borderline only if the 40 min has to be flown at 15 m/s, or with LiPo.

## Baseline (params/master.yaml)

1.40 m span, 0.231 m² (root chord 200 mm, taper 0.65, AR 8.5), SD7062, 10/8
CF spar, Li-ion 21700 3S1P (235 g, 48.6 Wh).

| | nominal | Monte Carlo 5% / median / 95% | requirement |
|---|---|---|---|
| AUW, CBE | 1279 g | 1217 / 1294 / 1378 g | ≤ 1300 g (P = 54%) |
| AUW, CBE + growth | **1430 g** | | ≤ 1300 g: **FAIL (−130 g)** |
| stall at 1.3 kg | 8.58 m/s | 8.42 / 8.80 / 9.24 m/s | < 9 m/s (P = 78%) |
| endurance, loiter 11.1 m/s | 76.5 min | 51 / 64 / 77 min | ≥ 40 min (P = 100%) |
| endurance, flown at 15 m/s | 47.8 min | 33 / 41 / 50 min | ≥ 40 min (P = 57%) |
| spar MS at 7.5 g | +0.92 | +0.58 / +1.12 / +1.91 | ≥ 0 (P = 100%) |
| all of AUW, stall, endurance | | | P = 46% |

## The conflicts, with numbers

1. **Mass vs. everything (open: DEC-020).** Non-battery mass is about 1.04 kg
   CBE: airframe 573 g (45% of AUW), payload 200 g, propulsion 108 g,
   instrumentation 47 g, and so on. Adding growth allowance leaves about
   130 g less battery than the 3S1P pack. The trade table shows that holding
   1.3 kg *with* growth gives 53 min with Li-ion (fine), but **36 min with
   LiPo (fails)**, and only with a continuous-sized battery that doesn't
   exist as a real pack. The swing factor is printed-wing areal density
   (wing 238–380 g, 5–95%).

2. **Stall < 9 m/s vs. endurance.** Every max-endurance optimum sits *on* the
   stall limit: the optimiser wants a smaller wing. Removing the stall limit
   gives 94.9 min instead of 87.7 (stall goes to 10.3 m/s), so the cost is
   about 7 min. Not fatal, but it means **stall sets wing area**, and with
   CLmax and density uncertain only 78% of Monte Carlo cases meet it.

3. **Stall vs. hand launch.** A stall speed of 8.6 m/s needs a throw of
   about 10 m/s or more, plus the proposed T/W ≥ 0.6 (DEC-009). That is
   workable but not comfortable. A gentler launch needs a bigger wing, which
   brings us back to conflict 1.

4. **Endurance definition (open: DEC-011).** "40 min" can mean 76 min of
   margin or a coin flip (57%), depending on whether it is flown at
   best-endurance speed or at 15 m/s. The requirement must say which.

5. **Requirement change to 300 g payload (planned stress test 1).** Energy
   still works (56.7 min at 1.3 kg CBE), but the mass budget, already
   negative with growth, goes 100 g further over. Expect that test to force
   the DEC-020 decision if it hasn't been made.

## Not conflicts

- **Span 1.4 m:** endurance gains only 88 → 92 min at 1.8 m. Mass is the lever, not span.
- **5 g × 1.5:** MS +0.92 even with the vendor strength halved.
- **Cruise 15 m/s:** about 45 W electrical including avionics, against about 154 W full-throttle
  capability. Verified properly once a motor and prop are chosen (QPROP, Phase 1).
- **Current limits:** peak 17.5 A against the derated limits of 22.5 A
  (battery) and 21.0 A (ESC).

## Unverified so far (no metric yet)

Print time ≤ 40 h and part fit (no CAD or slicer yet), cruise capability (no
propulsion selection yet), hand launch (needs a demonstration). The CG
envelope passes all 6 loading cases, but the battery sits at its aft stop in
4 of them. The layout is nose-heavy, so the motor/ESC position and payload
bay location get revisited in Phase 1.

## CEO decisions needed

| # | question | why it matters |
|---|---|---|
| DEC-020 | Mass: judge on CBE until measured, or raise the limit, or relax stall? (PM: CBE + measured-mass gate) | REQ-MASS-001 fails with growth |
| DEC-019 | May flight-test instrumentation (47 g) ride in the payload allocation? | +14.5 min, −47 g |
| DEC-011 | Endurance: at what speed, with what reserve? | 76 min vs. 48 min |
| DEC-008 | Payload: size and shape? | bay design, REQ-PAY-003 |
| DEC-012 | "One H2D bed": each part, or the whole airframe on one plate? | REQ-MFG-001 |
| DEC-010 | Design atmosphere (field elevation, summer temperature)? Negative g? Hardware budget? | stall, structure, cost |

## Suggested Phase 1 order

Settle the decisions above, then print and weigh wing coupons and a wing
section first, since wing areal density decides DEC-020. Then incoming
inspection of the cells (capacity, internal resistance) and the CF tube
(mass, element bend test), each with its prediction committed first.
