# Driving review — garden-herd (stage 3 kill round, team rookie)

Drive coach's read. These are my opinions, not measurements. The core is sound and worth saying before
the objections: the scoring action is one short approach at capped speed and one button; AUTO is nearly
zero-risk (drive off the wall, LEAVE); degradation is designed in (a stalled lane is 3 of 4, "degraded,
not fatal"); the gravity-closed flap holds with no power through the transition (match-45). Nothing here
is clever for its own sake. The chain to a full pass is long — carry 4 through the transition, reach the
corner, park in X *and* Y, flap opens, all four lanes feed, balls land in band, reverse clean — about
seven links, but there is exactly one attempt per match and no clock pressure, which is the right trade
for rookies. The problems live at the edges: what happens when the park is imperfect, and what the driver
is told afterwards.

## Objections (worst first)

**1. The park the whole payload rests on is unproven for rookie hands, on three stacked uncertainties.** — **test it**
What happens: the 4-point pass needs the chute parked so the placed row fits the open window (11.6 nominal
/ 11.0 worst, concept-computed) without touching the staged row — a ±0.63 in worst-case X tolerance, no
vision, worn tiles. Three things can move under you: the staged row may run longer than nominal (score-14
variance shrinks the window); the venue's GARDEN may sit up to ±2 in off the tape plan (field-21 "~",
gaps #9 — coach says keep the assumed ranges); and forward scatter from the 3.2 in drop is unmeasured
(concept risk 3) and eats the remaining margin. When: every match, starting the first one. From the drive
station: repeated near-misses — 3 of 4 count, or one lands on the staged row — and no resupply to try
again. The concept's own risk-1 test covers X at a known position only. Extend it before buying the servo:
20 approach-and-drop trials with the tape moved ±2 in and a simulated longer staged row, counting balls
that end counted (in band, not touching the staged row). Under an hour on gym tiles.

**2. The safety net is the mechanism the concept rejected: hand-herding beside your own staged balls.** — **confident**
What happens: after an imperfect pass (see 1), the only recovery is flat-bumper nudging. The concept's own
analysis of mechanism B says pushed-ball direction is uncontrollable, and those nudges happen inches from
your alliance's staged 4 (field-76). Gardens are unprotected (score-45) and GARDEN points go to the
garden's own alliance (score-44/56) — an over-eager shove that knocks staged balls out of the band costs
your own points; a hard one sends a ball somewhere it stops counting. When: any match where the pass lands
imperfectly and a nervous driver sees loose balls and wants to push. From the drive station: you watch a
gentle nudge turn 3 counted balls into 1. This is also where practice time evaporates — herding feels like
driving, never gets fast, and the fix is a coaching rule ("leave stray balls alone unless the nudge is
trivial and far from the staged row"), not a mechanism.

**3. Parked at the garden you are a pushing target, and the gate assembly takes the damage invisibly.** — **hunch; test it**
What happens: nothing protects a robot dropping into a garden (the manual is silent on protection — gaps #4).
An opponent leaning on you mid-drop moves the park point exactly when ±0.63 in matters, and a rear bump
loads the ≥358 mm shaft and its four printed bearing blocks (concept-computed) in bending — the widest,
tallest printed assembly on the robot. A bent shaft binds the flap, and with no sensor or indicator the
seat sees only "the button does nothing"; the driver may pulse again or drive off leaving balls half out.
Between matches a fix needs a straight spare shaft and spare blocks; a team that owns no parts and prints
once may have neither. Test (under an hour): park at a taped window, have a partner shove from behind at
walking pace and bump a tile seam, then pulse the gate — does everything still feed and land in band?

**4. Reversing blind over your own drop can disturb or collect balls, and you never see it.** — **hunch; test it**
What happens: the lip clears a worst-case 2.95 in ball by 0.25 in (concept-computed), but a ball that landed
cocked, bunched or half-out presents higher, and one stalled at the mouth can drop late, under the robot.
Reversing over it scrapes it out of the band or carries it off — and an element stuck on or under the robot
is "controlled" (match-98), invisible from the seat. When: every pass, for every ball that did not land
where the driver believes. From the drive station: the reverse looks clean; the count at 0:00 is one lower.
Test: drop 4, reverse over them at crawl speed ten times including one deliberately misaligned ball, count
disturbances. Under an hour.

(No fifth objection. The open-top magazine can shed a ball over a divider on a hard bump — unrecoverable
with no intake — but that is a small loss next to the four above.)

## C4 scorecard counts (scorecard §3, C4 tables as written; separate from the opinions above)

Anchors used verbatim: **0** = no repeatable scoring action (a one-shot, or nothing at all), or the action
needs more speed, precision or driving skill than these rookies have. **3** = the action repeats inside the
model's mid-case cycle bounds (collect 10 s, drive 7 s, align 6 s, score 10 s, return 5 s = 38 s per trip)
and a rookie driver can run it after one demonstration. **5** = it repeats inside the high-case bounds
(6 / 5 / 3 / 6 / 3 s = 23 s per trip), a miss is recoverable without stopping the match, and no phase needs
hand-eye skill beyond driving to a spot. Designer performance claims excluded; only task geometry from the
concept (tolerances, distances) is used, and achievability is judged here.

| Phase | Mid bound | High bound | garden-herd (drive-coach estimate) | Inside? |
|---|---|---|---|---|
| collect | 10 s | 6 s | 0 s in match — 4 preloads loaded at setup (score-11/12) | yes, both |
| drive | 7 s | 5 s | ~29 in approach + short reverse exit, capped tank drive: a few seconds each way | yes, both |
| align | 6 s | 3 s | task = park within ±0.63 in worst-case X (concept-computed), no vision; venue position ±2 in and row-length variance unproven (gaps #9, score-14) | **unproven — objection 1 test pending** |
| score | 10 s | 6 s | one button, ~1 s flap pulse, fall and settle ≈ 3–4 s; no confirmation it happened | yes on clock; feedback missing |
| return | 5 s | 3 s | reverse over placed balls + back off ≈ a few seconds; disturbance risk (objection 4) | yes on clock |

Trip clock: far inside 38 s mid-case; plausibly inside 23 s high-case, with the align clause unresolved.

Anchor clauses, item by item:
- **0-anchor:** a repeatable scoring action exists (GARDEN points via score-43/56; post-pass nudges
  continue per the concept's own strategy pricing; the action repeats match to match) — not a one-shot-only
  robot. It does not need more speed or skill than these rookies have: short, capped, slow. **Not 0.**
- **3-anchor:** repeats inside mid-case bounds — yes, every clocked phase well inside. Run after one
  demonstration — yes for the drop pass itself (approach, park, button, reverse is demonstrable in one
  practice; its repeatability is the pending test). **3 met.**
- **5-anchor:** high-case bounds — clock yes, align unproven. "A miss is recoverable without stopping the
  match" — **no**: recovery is hand-herding whose direction the concept itself calls uncontrollable, beside
  the alliance's own staged balls, and can lose points (score-45/56). "No phase needs hand-eye skill beyond
  driving to a spot" — **no/unproven**: a ±0.63 in window with consequences, on a target that may sit ±2 in
  elsewhere at the venue. **Not 5.**

Between anchors: 3 fully met; 5 excluded on two clauses; single-pass shape and weak recovery hold it below
the top of the range. **C4 = 3.5 / 5.** (A reasonable second reader could land at 3 or 4 — within the
card's one-point band.) No total computed, per instructions.

**C4: 3.5 / 5**
**Verdict:** fix — run the extended park test before buying the servo, and coach the nudge rule hard.
**What dies first:** the no-vision ±0.63 in park against a garden that may not be where it was practiced.
**What I'd steal from this:** the top-hinged flap that hangs closed on its own stop ledge and opens on one
timed servo pulse — the whole scoring action becomes one button with nothing to hold, nothing to stall
against in the transition, and nothing that can drain the battery while parked.