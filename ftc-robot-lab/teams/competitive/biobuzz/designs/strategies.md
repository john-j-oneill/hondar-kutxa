# BIOBUZZ strategies, competitive team

Goal: playoffs at the MN State Championship (brief-01). The brief has no `must` lines.

**Biggest unknown:** how many balls it takes to TIP a HIVE (`gaps.md` 1). In the model's one-at-a-time swings, time to collect 4 balls moves the middle case more (`match_model.md`), so test both.

Totals below are quoted from `match_model.md`. They are averages over many matches, built on assumed times and success rates, with a partner that does nothing and no modelled opponent. "Low / middle / high" are the model's cases.

**Shared by all four**

- LEAVE in AUTO, 3 points (score-46, score-48). PARK at the end of AUTO and of TELEOP, 5 points each (score-47, score-49, score-50).
- Start with 4 pre-loaded POLLEN (score-10, match-39). Never control more than 4 elements (match-51) or any opponent NECTAR (match-54).
- One robot cannot earn the SWARM RP alone: it needs 16 (score-62, score-65), and the model gives one robot at most 13.
- Ranking order is ranking points, then match points without fouls, TIPS, AUTO points (score-84 to score-87). RP thresholds may change (score-69).

---

## 1. `tip-then-flowers`

**The play.** AUTO: leave the wall, launch the pre-loads into the up CELL, collect and launch more if time allows, park. TELEOP: TIP as often as possible until the last minute, then put one NECTAR into each of two FLOWERS and park.

**Jobs**

- Launch POLLEN into an opening 20 wide x 14 to the peak, lower edge 53.5 up, leaning outward 30 degrees up.
- Do it from both the audience side and the far side, since the up CELL switches with each TIP.
- Collect POLLEN (about 2.8) from the TILES, from GARDENS (23 x 2 strips on the walls) and from the FLOWER bottom (3.55 high opening, lower ring hole 2.79).
- Take NECTAR (about 3.6) from the LOADING ZONE (23 x 11).
- Put a NECTAR into a FLOWER from the top: opening 4.0, top at 21.5, with a 1.25 backstop on the wall side.

**Model total:** 36.2 / 73.5 / 170.4, with 0 / 2 / 7 TIPS.

**What it skips.** GARDEN scoring (1 per element) and filling FLOWERS with many elements. The model ranks this the default plan for the goal, since it averages more in the middle case than launching to the end.

**What would sink it**

- A heavy HIVE: the low case gets no TIP. Cheapest test: on any real HIVE, count POLLEN to a TIP, from 3 NECTAR and from empty.
- Slow collecting. Test: a driver gathers 4 loose real balls with any stand-in robot, 10 times; repeat from a printed FLOWER bottom.
- Missed launches. Test: a cardboard opening at the CELL's size, height and lean; launch or throw 40 balls and count.
- The opponent puts a NECTAR on top and takes the FLOWER (score-39). Keep the FLOWER run late.

**Facts:** TIP 20 (score-51, score-52), launching is the only way (score-32, match-67); leftovers in own up CELL 2 each (score-34, score-53); owned FLOWER 2 per element (score-39, score-55), Bottom NECTAR 5 (score-38, score-54); NECTAR in FLOWERS only in the last 60 s (match-57, match-58); NECTAR entry (score-20, score-21, match-90); FLOWER top in, POLLEN bottom out (match-70, match-71).

## 2. `tip-nonstop`

**The play.** AUTO: as in plan 1. TELEOP: collect and launch until the last moment, with no FLOWER visit, then park. It chases 4 and 7 TIPS (score-63, score-64).

**Jobs**

- Launch into the 20 x 14 opening at 53.5, from both sides of the HIVE.
- Collect POLLEN fast, above all the balls spilled by a TIP, wherever they land.
- Collect from GARDENS and FLOWER bottoms when the floor runs dry.
- Take NECTAR from the LOADING ZONE and launch it too (about 3.6 as well as 2.8).

**Model total:** 39.8 / 66.5 / 167.0, with 0 / 3 / 8 TIPS. Fewer average points than plan 1 in the middle case, but more TIPS, and TIPS are also the second tiebreaker (score-86).

**What it skips.** All FLOWER and GARDEN scoring. One job fewer to build and practise (placing on top of a FLOWER). The catch is that alone it still reaches a POLLINATOR RP only in the high case.

**What would sink it**

- Spilled balls scattering far or to the other side (`gaps.md` 2). Test: TIP a real HIVE about 10 times and film from above.
- A heavy HIVE, as in plan 1. Same count test.
- Catching the spill is not allowed (match-55), so the robot must wait for balls to touch something else. Time this in the same test.

**Facts:** score-31, score-32, score-51, score-52, score-63, score-64, match-55, match-67; leftovers 2 each (score-53).

## 3. `flower-keeper` (does not depend on the TIP count)

**The play.** AUTO: leave and park. TELEOP: move POLLEN from FLOWER bottoms, the GARDEN and pre-loads into the tops of FLOWERS; in the last minute add NECTAR to take the Bottom NECTAR Bonus and the top spot, then park. It never launches.

**Jobs**

- Pull POLLEN out of a FLOWER bottom (3.55 high opening).
- Place POLLEN and NECTAR into a 4.0 opening at 21.5 (NECTAR at about 3.6 has little room to spare).
- Visit FLOWERS on all four walls, at about (-24, +69), (+69, +24), (+24, -69) and (-69, -24).
- Take up to 5 NECTAR from the LOADING ZONE in the last 60 s.

**Model total:** not modelled. Model it before relying on it.

**What it skips.** TIPS, so no POLLINATOR RP and nothing toward the TIP tiebreaker. That is acceptable only if wins matter most and the HIVE proves very heavy. The 3 NECTAR already in the up CELL stay there and count (score-16, score-34), unless someone else's launches TIP that HIVE.

**What would sink it**

- The opponent topping your FLOWERS late and taking everything in them (score-39).
- A low NECTAR blocking the POLLEN supply (`gaps.md` 3). Test: a printed middle and lower section with real balls.
- A FLOWER holding few elements (`gaps.md` 7, assumed 5 to 9). Test: a printed top section and backstop, filled by hand, then by a stand-in placer.
- Early POLLEN being penalised: Section 10.5.2 says FLOWER scoring waits for the last minute (score-36), while G410 names only NECTAR (match-57). Ask in the official Q&A before anything else. If all scoring waits, this plan has one minute.

**Facts:** score-36, score-38, score-39, score-54, score-55, match-57, match-70, match-71, match-88.

## 4. `one-tip-flowers`

**The play.** AUTO and early TELEOP: launch until the first TIP, which starts with 3 NECTAR already in the CELL. Then stop launching and fill FLOWERS with POLLEN, add NECTAR in the last minute, and park. It is the fallback if later TIPS prove slow.

**Jobs**

- Launch into the 20 x 14 opening at 53.5, needed from one side only if the first TIP is the only one.
- Pull POLLEN from FLOWER bottoms and collect it from the TILES and GARDEN.
- Place POLLEN and NECTAR into the 4.0 opening at 21.5.
- Take NECTAR from the LOADING ZONE.

**Model total:** not modelled. The model does show the first TIP paying much better per second than a later one (1.17 against 0.39 in the middle case), even after giving up the 6 staged NECTAR points (score-16, score-53).

**What it skips.** Later TIPS, and so both POLLINATOR RPs. Fine if the field shows 4 TIPS are out of reach for one robot.

**What would sink it**

- The first TIP itself being out of reach: then it is plan 3 with wasted launching. Test: the HIVE count from 3 NECTAR.
- Everything that sinks plan 3 (ownership taken, FLOWER capacity, early POLLEN ruling), with the same tests.

**Facts:** score-16, score-36, score-39, score-51, score-52, score-55, match-57, match-70, match-71.

---

## Dropped

- Drive base only (LEAVE, PARK, push POLLEN into GARDEN): 14.2 / 18.1 / 20.2, the floor every concept must beat; does not serve the playoff goal (brief-01, score-43, score-56).
- GARDEN as a main plan: 1 per element and either alliance may remove it (score-45, score-56).
- Launch and stop short of a TIP to bank balls in the CELL: counted once at the end, gives up every further TIP, and the count is unknown (score-53, `match_model.md`).
- SWARM RP plan (LEAVE and PARK focus): needs the partner to add points (score-62).
- Planning on a launching partner to reach 4 or 7 TIPS: depends on the partner (score-63, score-64). Plan 1 can still switch to launching if it happens.
- Taking over FLOWERS the opponent filled, as the whole plan: depends on the opponent (score-39).
- Launching into the opponent's CELL: depends on the opponent and the manual is silent (`gaps.md` 4).
- Placing into a CELL or moving a HIVE by contact: not allowed (score-32, match-67).
- NECTAR into FLOWERS before the last minute: MAJOR FOUL (match-57, match-58).
- Catching spilled balls, or holding more than 4: not allowed (match-55, match-51).
