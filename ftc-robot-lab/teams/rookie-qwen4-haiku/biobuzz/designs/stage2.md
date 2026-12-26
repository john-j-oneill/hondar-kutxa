# stage2.md — concepts: team rookie, game biobuzz

Stage 2 report. Written 2026-12-25 by the main session (unattended run; coach asleep). No CAD in this
stage. Inputs: `designs/strategies.md` (C1a), `../action_values.json` / `../action_values.md` (C1b,
shared values), four concept folders from `concept-designer` (C2), and `points.md` plus each
`<concept>/analysis/` from the match-modeler in concepts mode (C3). Every check below is script output.

## The four concepts

| Concept | Play (one line) | Avg points (mid; low / high) | Motors | Servos | Worst unproven part |
|---|---|---|---|---|---|
| `hive-tips` | Collect FLOWER POLLEN, launch it ~35 in into the up CELL until the HIVE tips; misses stay as residue | **19.0** (11.0 / 57.0) | 4 | 2 | REV-41-3334 servo legality — no datasheet or whitelist in the workspace, 5 V hub rail; on the model side its points rest on gaps #1/#5/#6/#8, the largest swings in the game |
| `residue-park` | Fire the 4 pre-loaded POLLEN into the up CELL from one spot, then hold in the LOADING ZONE to the end | **14.0** (12.0 / 15.2) | 3 | 2 | Core Hex flywheel pair — ~1187 rim RPM is a requirement with no motor datasheet and ball mass unknown (gaps #5); whole plan rests on gaps #8/#5 (balls entering and staying in the tilted CELL) |
| `flower-claim` | Claim one wall FLOWER: 4 elements post-chime, NECTAR last, so every element between top and middle rings scores for us | **11.0** (11.0 / 11.0, flat) | 4 | 2 | Crescent nest's capture-and-release of the NECTAR; on top of that, ownership itself is binary and unmodelled (gaps #4 silent) — the top unpriced risk of all four |
| `garden-herd` | Drive the 4 preloads ~29 in to our GARDEN band and drop them onto tiles, adding to the alliance's staged four | **5.8** (4.6 / 6.6) | 2 | 1 | X-parking tolerance ±0.63 in worst case for rookie drivers with no vision; its spread is the GARDEN-share range alone |

Points are `scripts/match_model.py` output, averages over many matches, shared values from
`action_values.json` verbatim for all four (no designer claims in any main case). "Low" is the
pessimistic case. Free alliance points (own GARDEN 4, CELL nectar 6) are credited to no robot; the
only give-up subtracted anywhere is hive-tips' −6 when a TIP happens. Details and can't-do items:
`points.md`.

All four pass `scripts/check_concept.py` with 0 problems (re-run by the main session, not just the
designers): sizes fit the 18 in start cube and the after-start limits, motors ≤ 4 and servos ≤ 4 per
brief-05/06, holds ≤ 4, every bought entry has a source. Path steps: hive-tips 6 (2095 g printed),
residue-park 4 (1081 g), flower-claim 5 (1465 g), garden-herd 5 (1420 g). All sketches are to-scale,
one scale per drawing, labelled with field facts; checked for well-formedness and labels.

Distinctness: hive-tips and residue-park both launch into the CELL, but they are different plays —
one earns tips and keeps working after the tip, the other scores once and parks — so no concept was
sent back to the scout. No designer saw the scorecard, another concept or another's notes.

## Flags carried to stage 3

- **garden-herd's mid case (5.8) sits at or below the scorecard's C1 = 0 anchor (≤ 8 points)** — the
  same floor as move-and-park, which brief-02 rules out. It is kept in the comparison because stage 2
  does not score or eliminate; the coach decides whether it survives the kill round at all.
- **hive-tips' launch distance contradicts `strategies.md`**: the designer computed a reachable window
  at 35.5 in from the hive, not the ~4 ft the scout assumed. The model uses shared values either way,
  but stage 3's C3/C4 reviewers should see both numbers.
- **hive-tips' low case runs exactly 120/120 s** (2 cycles). If gaps #6 fails, supply collapses to 4
  and the cycle count overstates a real match; its honest floor is the no-TIP low case.
- **residue-park cannot recover a bounce-out** (one-shot supply, gaps #8) and its "4 pre-loads tip the
  hive" windfall is not counted (expected landed 3.6 < 4 threshold).
- **flower-claim needs one human drive-team action** (match-90/G427) and has no shared parameter for
  its NECTAR scoop; if the scoop fails, nothing is priced as a fallback.
- **Nothing here is physically tested.** No real-field testing is possible (coach_notes); every range
  above is the assumed range from `gaps.md`, untested.

## Decided without the coach

1. Ran the scorecard as written (pre-approved) and treated it as frozen for stage 2 purposes.
2. Took the scout's four strategies as given and ran one designer per strategy; did not add or drop
   plays.
3. Kept hive-tips and residue-park as distinct concepts (different plays despite a shared launch
   action) instead of sending one back to the scout.
4. Excluded the two labelled alternatives (flower-claim +Bottom Bonus, garden-herd deterministic
   drop) from the main cases — they are designer claims or contested bonuses; both are preserved in
   `points.md` / the analysis folders.
5. Marked unverifiable items as assumed or missing and went on: servo datasheets (none exist in the
   workspace), Core Hex motor specs, ball mass, skateboard-bearing legality, prices (no `prices.csv`
   until stage 3 K1).
6. Wrote this report without asking questions, per the unattended-run instruction.

## Questions for the coach

1. Do you want garden-herd kept through the kill round given its mid case is at the C1 = 0 floor, or
   replaced by a fifth strategy before stage 3?
2. hive-tips' launch-spot discrepancy (35.5 in computed vs ~4 ft in strategies.md): should the scout's
   number be corrected in `strategies.md` now, or left for stage 3's reviewers to weigh?
3. Stage 3's C6 cannot be scored until `parts-researcher` returns `prices.csv`. Run the kill round
   with C6 reported missing and its 14 points shown as a range (as the scorecard anticipated), or
   price first?
4. Any weight changes you want before the card is used for scoring — the scorecard's §9 asked about
   C3 (10) and C5 (16); nothing in stage 2 changed my view of them, but the flat 11.0 of
   flower-claim makes C3's "second mode still pays" anchor worth a second look.

Stage 2 is complete. Stopping here; stage 3 (kill round) needs your go-ahead.
