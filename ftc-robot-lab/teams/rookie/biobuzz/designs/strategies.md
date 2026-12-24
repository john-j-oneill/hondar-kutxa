# Strategies: rookie team, BIOBUZZ

The biggest unknown is how many balls it takes to TIP a HIVE (gap 1; the `first_need` row in `match_model.md`).

Each play has one scoring action (brief-02). All four also take LEAVE (3, AUTO only; score-48, score-46) and PARK (5 in AUTO, 5 in TELEOP; score-49, score-50, score-47), and stay within 4 motors and 4 servos (brief-05, brief-06). Cost (brief-04) and assembly time (brief-03) are not judged here.

Totals for comparison, from `match_model.md` (low / mid / high averages): a robot that only drives and parks scores 7.7 / 10.3 / 12.2.

Every play must start within 18 x 18 x 18 in. (robot-13 to robot-15) and stay within 18 x 24 x 29 in. after the start (robot-20 to robot-22).

---

## 1. tip-the-hive

**The play.** In AUTO the robot leaves the wall, launches its 4 pre-loads into our up CELL and parks. In TELEOP it keeps collecting 4 POLLEN and launching them to TIP our HIVE, then parks.

**Must be able to**
- Collect 2.8 in. POLLEN off the floor, and possibly from a FLOWER's bottom opening (3.55 in. high; hole 2.79 in.) (score-108, field-55, field-58, match-71).
- Hold no more than 4 (match-51).
- Launch into an opening 20 in. wide by 14 in. to the peak, lower edge 53.5 in. and upper edge 65.6 in. above the TILES (field-42, field-43, field-39, field-40). The model assumes a launch spot about 29 in. from the nearer edge.
- Launch from both the audience side and the far side, because the up CELL swaps after each TIP (Figure 9-10).
- Cover 15 to 53 in. between the FLOWERS or wall and the launch spots, and 51 or 97 in. from a launch spot to the LOADING ZONE (approximate).

**Skips.** FLOWERS, GARDEN, NECTAR. This is fine because the brief asks for one way.

**Points.** TIP 20 (score-51, score-52), by launching only (score-32, match-67). Balls left in the up CELL 2 each (score-53). Model total: **26.9 / 48.8 / 136.6**. Some of the low-case and mid-case total comes from leftover balls and depends on the same robot.

**Would sink it.** A TIP takes so many balls that the team gets none (the low case has no TIP), or a rookie launcher misses too often. If the count is high, the driver can stop one ball short on the last CELL and keep 2 points a ball; the conditions are in "When to leave balls instead of tipping".

**Cheapest early test.** Make a 20 x 14 x 12 in. five-sided cardboard box at 53.5 in., tilted as in `field.md`. Throw or launch 50 real POLLEN from about 29 in. and count what stays. Separately, count balls to a TIP on a real HIVE if any team or event near you has one (3 NECTAR start in the CELL; score-16).

---

## 2. claim-the-flowers

**The play.** In AUTO the robot leaves and parks. In the last 60 seconds it takes our NECTAR from the LOADING ZONE and puts one into each of as many FLOWERS as it can, then parks. Before that it practises lines or waits; it doesn't need to collect POLLEN.

**Must be able to**
- Pick up a 3.6 in. NECTAR from the floor in the LOADING ZONE (23 x 11 in.) (score-107, match-90, field-15 to field-18).
- Put it into the top of a FLOWER: a 4.0 in. opening with its top at 21.5 in. and a backstop 1.25 in. higher, so only about 0.2 in. of room each side (field-52, field-53, field-54, gap 7).
- Drive between FLOWERS on all four walls, about (-69, -24), (-24, +69), (+24, -69) and (+69, +24), from a LOADING ZONE at X -72 to -61, Y +24.5 to +47.5 (red).
- Do all of it inside 60 seconds (match-57, match-88).

**Skips.** The HIVE, GARDEN and POLLEN collection. This is fine because it needs no launching and does not depend on the TIP count.

**Points.** Bottom NECTAR Bonus 5 per FLOWER (score-54, score-38). 2 per ball in a FLOWER we own, including ours (score-55, score-39). Placement by the top only (score-37). Our ALLIANCE has 5 NECTAR to enter (score-17). Full match total: **not modelled**. Per placement the model gives "1 NECTAR on a FLOWER" 2.1 / 6.6 / 11.0 points in 25 / 15 / 9 s.

**Would sink it.** A rookie driver can't thread the NECTAR into the ring in time. The opponent can put NECTAR on top and take ownership; our 5 bonus should stay if our NECTAR went in first and is lowest (score-38, score-39). Whether POLLEN already in a FLOWER counts for us is unverified (gap 3, gap 7).

**Cheapest early test.** Print a top ring and backstop, mount it at 21.5 in., and time a student placing a real NECTAR with a hand-pushed stand-in. Ask in the Q&A about the bonus and ownership wording.

---

## 3. stock-the-flowers

**The play.** In AUTO the robot leaves and parks. In TELEOP it spends the first minute filling one or two FLOWERS near our side with POLLEN, then in the last 60 seconds puts a NECTAR on top of each to own it, and parks.

**Must be able to**
- Collect 2.8 in. POLLEN from the floor or from the bottom of another FLOWER (3.55 in. opening) (match-71, field-55).
- Hold up to 4 (match-51) and put them in through a 4.0 in. opening at 21.5 in. (field-52, field-53).
- Also pick up a 3.6 in. NECTAR and place it in the same opening, only in the last 60 seconds (match-57).

**Skips.** The HIVE and GARDEN. This is fine because it needs no launching and does not depend on the TIP count. It asks more than claim-the-flowers, for many more balls scored.

**Points.** 2 per ball in an owned FLOWER (score-55, score-39), 5 bonus if our NECTAR is the lowest (score-54). With only NECTAR on top, the POLLEN below is ours while we stay on top. Capacity is assumed 5 to 9 balls (gap 7). Full match total: **not modelled**. Per action the model gives "4 POLLEN into a FLOWER already owned" 2.4 / 4.8 / 6.8 points.

**Would sink it.** The opponent puts a NECTAR on top at the end and gets every ball we stocked (score-39). Also, a FLOWER holds less than assumed.

**Cheapest early test.** Count how many real POLLEN and NECTAR fit in a printed or borrowed FLOWER. Ask someone who knows the game how late a FLOWER can realistically be re-taken, or try it with two students and stand-ins.

---

## 4. fill-the-garden

**The play.** In AUTO the robot leaves, and if it can, moves some POLLEN into our GARDEN before parking. In TELEOP it gathers loose POLLEN and leaves it in our GARDEN, then parks.

**Must be able to**
- Gather 2.8 in. POLLEN off the floor, at most 4 at a time, pushing included (match-51, match-98).
- Leave them at least partly in a 23 x 2 in. strip along a wall; ours (red) is at X -72 to -49 by the audience wall (score-43, score-103, score-104, field-19 to field-23).
- Not nudge out balls already there.

**Skips.** The HIVE and FLOWERS. This is fine for the simplest build. It does not depend on the TIP count.

**Points.** 1 per ball, judged at the end of TELEOP (score-56, score-26). The 4 staged there count without the robot (score-08), so only added balls are its work. Full match total: **not modelled**. Per trip the model gives 4 points in 16 / 8.7 / 4.8 s.

**Would sink it.** The GARDEN is not protected and the opponent can empty it (score-45). Room in the strip has not been worked out. It is also a small return and may not feel "meaningful" (brief-02).

**Cheapest early test.** Tape a 23 x 2 in. strip at a wall and see how many real POLLEN stay in it while a student pushes loads in with a box.

---

## Dropped

- LEAVE and PARK only: not a meaningful way to score (brief-02).
- Fill the CELL and never TIP: same jobs as tip-the-hive, so it is that play's fallback. The model says it wins only when the balls barely cover one TIP.
- Tip-the-hive plus a FLOWER ending, or any other two-way plan: a second ability, against one way (brief-02).
- Second AUTO trip for more POLLEN: an add-on to tip-the-hive, not a different play.
- Launching into the opponent's up CELL: the points go to them (score-34).
- Catching balls as a HIVE spills: not allowed (match-55).
- TIPPING or holding a HIVE by contact: not allowed (match-67, score-32).
- NECTAR in a FLOWER before the last 60 seconds: MAJOR FOUL (match-57, match-58).
- Humans scoring into a HIVE or FLOWER: not allowed (match-91).
- Chasing the SWARM RP: one robot can't reach 16 LEAVE and PARK points without the partner (score-65).
- Chasing the POLLINATOR RPs as a plan of its own: same play as tip-the-hive, reached only in favorable cases (score-66, score-67).
- Blocking or defence: scores nothing for us (brief-02).
