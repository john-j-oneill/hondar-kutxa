# Decision log

Every choice that shapes the program gets an entry: what was decided, why,
and what would make us revisit it. Entries are never deleted; a reversed
decision gets a new entry that supersedes the old one.

Status: **accepted** (in force) · **proposed** (in force until the CEO
says otherwise, flagged for the next gate) · **open** (needs a CEO decision;
the requirement it touches is marked `tbr`).

Decided by: the CEO, or the PM agent (shown as "PM") within its authority.
Everything in this first batch was made by the PM agent during Phase 0 and
awaits CEO review.

---

## Process and infrastructure

### DEC-001: The program starts in `agentic-aircraft/` of the sandbox repo
*accepted · PM · 2026-12-07*

The work started in an existing personal sandbox repo, so the program lives in
its own top-level folder with no dependencies on the other folders. Every path
inside is relative to `agentic-aircraft/`, so `git subtree split` can move it
to its own Forgejo repo with history intact.
**Revisit:** when Forgejo is up, or when agents need repo-wide settings such
as CODEOWNERS or branch protection.

### DEC-002: Repo layout
*accepted · PM · 2026-12-07*

One folder per kind of artifact, not per discipline: `requirements/`,
`params/`, `interfaces/`, `src/airprog/` (deterministic code), `analysis/`
(models that produce derived values), `tests/`, `docs/`. Disciplines
own **files and parameter groups** (the `owner` field), not folders, because a
discipline's work cuts across all of these. Folders planned for later phases
(`geometry/`, `verification/`, `rigs/`, `agents/`, `ops/`) are not created
until something goes in them. See README.md for the map.

### DEC-003: YAML for data, Python for logic, one master parameter file
*accepted · PM · 2026-12-07*

YAML gives readable diffs and comments, and agents and people can both edit
it. Every number lives in `params/master.yaml` (inputs) or
`params/derived/*.yaml` (outputs of analyses), with value, unit, status,
owner, source and (where uncertain) a low/high range. Code never holds a
design number. Status `vendor` marks an untrusted number: anything from an
Amazon listing stays `vendor` until incoming inspection replaces it with a
`measured` value.

### DEC-004: Derived values are generated files with an input snapshot
*accepted · PM · 2026-12-07*

An analysis writes `params/derived/<namespace>.yaml` holding its outputs and
a snapshot of **every input it actually read**. `airprog.model.Program`
records those reads automatically, so the list cannot drift from the code.
The `staleness` check compares the snapshot with the current repo. Any
difference fails CI and names the analysis to re-run, plus every requirement
and interface entry that consumes its outputs. This is principle 5
(automatic downstream flagging) with no graph to maintain by hand.
`tests/test_real_program.py::test_payload_change_propagates` runs it end to
end for planned stress test 1 (payload 200 g to 300 g).
**Limit:** it flags *that* something is stale, not *how much* it moved.
The re-run shows that.

### DEC-005: A small unit whitelist instead of `pint`
*accepted · PM · 2026-12-07*

`src/airprog/units.py` is one screen long: unit, dimension, factor to SI.
Unknown units are errors, never guesses. Readers ask for a dimension
(`P.si("wing.span", "length")`), so a mass cannot be read where a length was
meant. Load factor has its own unit (`g0`) so it cannot be mixed up with
m/s². `pint` would do more, but we need no offsets or compound algebra, and a
whitelist is easier to audit and has no dependency.
**Revisit:** if analyses start needing derived-unit algebra.

### DEC-006: Requirement statuses and when CI fails
*accepted · PM · 2026-12-07*

Requirement statuses are `baseline`, `tbr` (open conflict, which must name
its decision), `tbd` (value not set) and `proposed` (a derived requirement
awaiting the CEO). CI fails on any **integrity** error (bad unit, dangling
ref, stale derived data, broken interface contract such as an over-limit
current) and on noncompliance with a **baseline** requirement.
Noncompliance with a `tbr` or `proposed` requirement is reported loudly but
does not block. Otherwise one open conflict would turn CI red for every
unrelated change and hide new failures. Only the CEO moves a requirement
between statuses. (In this first batch the PM marked two requirements `tbr`;
see DEC-011 and DEC-020.)

### DEC-007: Checks publish metrics; a requirement with no metric is UNVERIFIED
*accepted · PM · 2026-12-07*

Each check publishes named SI metrics (`mass.auw_with_growth`,
`power.endurance`, ...). A requirement names the metric that verifies it, or
`param:<id>`. The compliance check compares the two. With no metric the
verdict is UNVERIFIED, **never PASS**. Five requirements are UNVERIFIED today
and become verifiable as Phase 1 adds geometry, slicer data and propulsion
selection.

### DEC-021: CI workflow in GitHub Actions syntax at the repo root
*accepted · PM · 2026-12-07*

`.github/workflows/agentic-aircraft-tier0.yml` is path-filtered to this folder.
Forgejo Actions runs the same syntax. It reads `.github/workflows` when no
`.forgejo/workflows` exists; check this when migrating. The job installs only
pyyaml, numpy and pytest, then runs `python -m airprog check` and the unit
tests, and posts the markdown report as the job summary.

### DEC-022: Tier 0 stays light; analyses are Tier 1
*accepted · PM · 2026-12-07*

Tier 0 must run in seconds on Unraid CPU with no heavy dependencies, so it
does not run AeroSandbox. If someone changes an input and does not re-run the
sizing, the staleness check catches it. `tests/test_analysis.py` (sizing is
bit-for-bit reproducible) runs where AeroSandbox is installed and is skipped
elsewhere. A Tier 1 job that re-runs analyses on PRs comes with the
Unraid job queue.

### DEC-024: Nothing installed on Unraid yet
*accepted · PM · 2026-12-07*

Phase 0 ran in a disposable cloud container (`pip install aerosandbox` there
only). No services, containers or packages were set up on the Unraid server
or the gaming PC. Each of those needs a CEO go-ahead first, as the brief asks.

---

## Requirements interpretation

### DEC-008: Payload bay and "defined CG range"
*proposed · PM · 2026-12-07*

Read as: the payload CG may be anywhere within ±20 mm of a bay reference point
(`payload.bay_x_ref`, placed near the target CG). For every payload from 0 to
200 g at the front, middle or back of that range, the aircraft must trim into
the CG envelope **by battery position alone, set before flight**
(REQ-PAY-002, proposed). The bay's size and volume are undefined, so
REQ-PAY-003 is TBD. **CEO:** what is the payload, physically (size, density,
does it need power or a view outside)?

### DEC-009: Hand launch means static thrust/weight ≥ 0.6
*proposed · PM · 2026-12-07*

"Hand-launchable" has no number. The usual rule for powered hand launch is
T/W of at least 0.5 to 0.7, so 0.6 is proposed (REQ-LAUNCH-002). It sets the
full-throttle power (154 W estimated), which sets current limits. A
comfortable throw also wants stall speed well under the throw speed (see
findings).

### DEC-010: Gaps made explicit as TBD requirements
*accepted · PM · 2026-12-07*

Negative limit load factor (REQ-STR-003), design atmosphere (REQ-ENV-001:
sea-level ISA is assumed, but stall rises about 5% on a hot day at 700 m),
hardware budget (REQ-COST-001) and payload bay size (REQ-PAY-003). Leaving
them implicit would hide them.

### DEC-011: Endurance mission definition
*open · PM · 2026-12-07*. REQ-PERF-003 is **tbr** pending this.

"40 min endurance" can mean very different flights. Proposed mission
(`interfaces/power_budget.yaml`): 60 s climb at 2 m/s, then loiter at the
best-endurance speed (but never below 1.3 × stall, DEC-015) until **10% of
usable energy** is left. The result depends heavily on the reading:
at loiter speed the baseline gets 76 min (nominal); flown at the 15 m/s cruise
speed it gets 48 min, and in the Monte Carlo only 57% of cases reach 40 min.
**CEO:** at what speed, and with how much reserve, must the 40 min be flown?

### DEC-012: "All parts fit one Bambu H2D bed" means each part fits
*open · PM · 2026-12-07*. REQ-MFG-001 is **tbr**.

Read as "each part fits the build volume". The other reading, "a whole
airframe on one plate", is likely impossible for a 1.4 m wing at a 40 h total
print time. H2D volume is a vendor number (350 × 320 × 325 mm single nozzle;
325 mm wide with both nozzles) to verify on the machine. Read this way, the
wing splits into at least 2–3 spanwise segments per side.

---

## Design (Phase 0 baseline)

### DEC-013: Wing: span 1.40 m, root chord 200 mm, taper 0.65
*proposed · PM · 2026-12-07*

Span at the REQ-GEO-001 maximum: induced drag pushes it there, and going
further barely helps (1.8 m buys only 88 → 92 min, so span is not the lever).
Area: every endurance optimum sits exactly on the stall limit (S ≈ 0.21 m²,
stall 9.00 m/s), but that leaves no margin for the CLmax and density
uncertainty. The baseline takes S = 0.231 m² (stall 8.58 m/s nominal at
1.3 kg) at a cost of about 25 g of wing. Even so, P(stall < 9 m/s) is only
78% in the Monte Carlo. Taper 0.65 gives near-elliptic loading with a tip
chord (130 mm) that still prints well and fits the spar.
**Revisit:** after glide tests measure CLmax.

### DEC-014: Airfoil SD7062
*proposed · PM · 2026-12-07*

NeuralFoil comparison of 10 low-Re airfoils at Re 1–2 × 10⁵ and n_crit 5–9:
SD7062 has the highest clmax (1.48–1.59) with tolerable drag, and at 14%
thickness leaves room for the spar (28 mm deep at the root, 19 mm at the
spar end, against a 10 mm tube). Thinner sailplane sections (SD7037, E387)
have less drag but 15–20% lower clmax, and stall is the binding constraint.

### DEC-015: Never plan to loiter below 1.3 × stall speed
*accepted · PM · 2026-12-07*

The min-power speed is close to stall, which is a hazard in gusts for a
small aircraft. In this design the 1.3 Vs floor is the active limit (loiter
11.1 m/s).

### DEC-016: Spar 10/8 mm CF tube, design allowable = 50% of vendor claim; 10 in folding prop
*proposed · PM · 2026-12-07*

Root bending moment at 7.5 g ultimate is 10.5 N·m, giving 182 MPa in a
10/8 mm tube against a 350 MPa allowable: MS +0.92, and +0.58 at the 5th
percentile. The allowable is half the typical Amazon claim (700 MPa)
because cheap tubes are often roll-wrapped rather than pultruded. Element
bend tests (test pyramid level 3) replace it with a measured value, which is
planned stress test 2. The printed skin is assumed to carry no bending
(conservative). Folding prop: belly landings.

### DEC-017: Battery: Li-ion 21700, 3S1P; untrusted current ratings derated
*proposed · PM · 2026-12-07*

Pack-level specific energy is about 205 Wh/kg for Li-ion against about
150 Wh/kg for cheap LiPo. In the trade, Li-ion gives 88 min against 60 min
(nominal, CBE). With mass growth taken out of the battery, LiPo falls to
36 min, below the requirement. Li-ion is limited on current, but the loiter
draw is under 1C, and the full-throttle 17.1 A fits a single P45B-class cell
even when derated to 22.5 A. 3S1P is 235 g, 48.6 Wh. Vendor current ratings
are derated (battery × 0.5, ESC × 0.7) until bench-tested.
**Revisit:** cell capacity and IR tests at incoming inspection.

### DEC-018: Mass growth allowance by maturity
*accepted · PM · 2026-12-07*

Added on top of the current best estimate (CBE): requirement 0%, measured 2%,
decided 5%, vendor 10%, proposed/derived/estimated 15%, assumed 25%.
These are the low end of the usual aerospace conceptual-design ranges
(roughly 15–30%). REQ-MASS-001 is judged on CBE + growth, the honest Phase 0
number. As parts get weighed, allowances shrink.

### DEC-019: Flight-test instrumentation flies outside the payload
*proposed · PM · 2026-12-07*

The test pyramid needs a power-required curve, stall and endurance
measurements, which means a flight controller, GPS, airspeed sensor and power
module: 47 g. They are budgeted as aircraft mass, not payload, which costs
14.5 min of endurance at fixed AUW (102 vs 88 min). **CEO:** may they ride
inside the 200 g payload allocation on test flights?

### DEC-020: OPEN CONFLICT: the 1.3 kg mass limit does not close with growth allowance
*open · PM · 2026-12-07*. REQ-MASS-001 is **tbr** pending this.

Baseline CBE is 1279 g (21 g margin), but with growth allowance it is
**1430 g (130 g over)**. Monte Carlo: P(CBE ≤ 1.3 kg) = 54%. The airframe is
45% of AUW, and the printed wing's areal density is the largest single
uncertainty (wing 238–380 g, 5–95%). The ~1 kg of non-battery mass is
mostly fixed by the payload, the stall limit (which sets wing area), the
instrumentation and the cheap hardware. Options, each re-runnable in about
2 s with `analysis/feasibility_sizing.py`:

1. Judge REQ-MASS-001 on CBE until measured masses exist (coupons, slicer
   masses, weighed parts), and track the growth allowance as a risk with a
   gate at the end of Phase 1.
2. Let flight-test instrumentation count as payload on test flights (DEC-019).
3. Raise the AUW limit. Note that stall is defined at maximum weight, so a
   higher limit also forces a bigger wing.
4. Relax stall to about 9.5–10 m/s. This saves wing mass, but hurts hand
   launch, so it is **not recommended**.

**PM recommendation:** 1 + 2. Weigh printed wing coupons early in Phase 1,
because wing areal density decides this conflict.

### DEC-023: Sizing model fidelity (Phase 0)
*accepted · PM · 2026-12-07*

A NeuralFoil polar is fitted as a quadratic drag polar (fit rms < 0.0002)
and scaled with Re^-0.4. One drag area covers everything that is not wing.
Mass comes from areal densities. The optimiser is `asb.Opti`. The Monte
Carlo uses n = 4000 with fixed seed, independent triangular distributions on
every uncertain input the model reads, and n_crit folded into the
profile-drag factor. Because several ranges are lopsided, the median
endurance (64 min) sits well below nominal (76 min), so quote medians and
percentiles, not nominal. Known gaps, all for Phase 1: no fuselage or tail
from AVL, NP is a guess (0.40 MAC), no prop/motor matching (QPROP), no
battery voltage sag, and inputs are assumed uncorrelated.
