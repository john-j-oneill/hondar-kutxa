# Driving review: specimen-chamber-first (after changes)

Second pass, on the LEVEL 2, two-claw version. These are a drive coach's opinions; the counts follow `scorecard.md`.

## Earlier objections

| Was | Now |
|---|---|
| Two-pull climb | Fixed: LEVEL 3 gone, one held pull |
| Flat tray in a pile | Tray gone; the claw brings an aiming problem (2 below) |
| Soft, narrow feeler | Fixed: two wide prongs and a heading button. Nothing can protect the CHAMBER spot |
| Wall pickup by eye | Mostly fixed: prongs, heading, same staging. Sideways is still by eye |
| Lift is also climber | Stands, smaller: bottom switches and spares. Slide rating at 9.1 Nm per side still unknown |

## Objections now, worst first

**1. The CLIP may not seat, and the macro lets go anyway. (test it)**
Front wheels lift at 30 to 48 N of pull-down and the CLIP force is unknown. `layout.md` also has the claw hitting the pipe near grip 27.75, short of 25. D-pad right pulls "to 25 or current limit, opens, lifts 1": from the station the nose comes up, the claw opens, and the SPECIMEN falls. Pressing again adds no force. Make the software open only after reaching a tested seated height, and keep hold on a current-limit stop.
*Test:* real CLIP, 1.05 in pipe, spring scale; then a claw mock-up at the drawn offset.

**2. The busiest pickup has very little sideways room. (test it)**
Jaws open 2.4 on a 1.5 SAMPLE: under half an inch each side, less when the 45 degree steps leave it skewed. The operator can move the slide in and out but not sideways, so the driver strafes or turns a robot with up to 20 in of arm out, among other pieces. From the station: close on air, B, re-aim, again.
*Test:* the concept's own 60-piece box, with a hand-held 2.4 in gripper on a 20 in stick, 20 timed picks.

**3. The right bumper does two jobs. (confident, on the text as written)**
Step 2 rotates the intake wrist with the bumpers; step 5 closes (and reopens) the lift claw with the right bumper. Rotating during a pick would also work the lift claw, unless the software has an unstated mode. A 12-year-old will not know which mode they are in. Give the lift claw its own button, and write down what operator B does (driver B means "face the zone wall").

**4. The climb is now plausible but only computed as still poses. (test it)**
Swing and impact are not modelled, the hook throat allows about -0.45 / +0.25 of rung position on a picture-read dimension, and the tongues hold only after the full pull. A late start or a released button leaves the robot half up with no LEVEL 2. Call it earlier than 0:20 until practice says otherwise.
*Test:* the concept's plywood side profile, including one hard back-in and one crooked back-in.

**5. Setting it on the field depends on posing limp servos. (hunch)**
`layout.md`: the start box is 19.0 in with the intake claw level and 17.5 with it tipped 60 degrees, and nothing is commanded at INIT. Prongs must also lean back. A nervous student gets this wrong, or a bump lets the claw droop. Add a rest or detent that holds both, and a stop that takes hits on the prongs instead of their one servo.

## Counts (scorecard.md)

**C5 Reliability**, SPECIMEN cycle from the SUBMERSIBLE plus LEVEL 2

- **a** "Hand-overs: each time a game piece passes from one part of the robot to another. Picking it up and the final release don't count."
  None: intake claw to zone floor, HUMAN PLAYER, then lift claw picks it up. **a = 0**
- **b** "One-time changes: each thing that must unfold, latch, shift or change mode once in the match for the plan to work. Count each once."
  Prongs (unfold from the start lean; counted once though they also go upright to climb); tongues (latch on the LOW RUNG). **b = 2**
- **d** "Stuck points: each place on the piece's path, or step of the climb, where `concept.md` gives no way for the driver to clear or undo it without touching the robot."
  Climb step 3 (the pull: it can be stopped, but no reverse is given and the tongues are one-way). Path steps 1, 2, 4, 5 have moves; step 3 is off the robot; climb steps 1 and 2 can be lowered or driven out of. **d = 1**

R = 3, so **C5 = 4**.

**C6 Driving load**, SUBMERSIBLE cycle (5 per match, middle case, LEVEL 2 model; the most used)

- "**Commands:** each separate button press or manual mechanism adjustment the driver or operator makes in one cycle. A software sequence started by one press counts as 1."
  A; right stick (slide); bumpers (rotate); right trigger; B; Y; right bumper (close lift claw); X; D-pad up; D-pad right. **10**
- "**Lineups:** each time the robot must be placed by eye, with no sensor, software assist or physical locator described in the concept (pickup and scoring each count)."
  SAMPLE pickup in the SUBMERSIBLE. Wall pickup and CHAMBER have prongs and a heading button, so neither is counted. **1**

D = 11, so **C6 = 0**. It is on the edge: a cycle needing no wrist rotation gives D = 10 and C6 = 1.

**C7 Can this team build it**

- "1 for each separately powered motion other than driving (motors or servos working together on one motion count once; from `concept.json`)."
  Lift and LEVEL 2 climb; intake slide; intake pitch; intake wrist rotate; intake jaws; lift claw jaws; squaring prongs. **7**
- "1 if parts the team prints carry the robot's own weight."
  **0**: the concept says the load path at the printed tongue post bases is aluminium. If the built base carries it in plastic, B = 8 and C7 = 0.
- "1 if any part it needs is marked "needs part number"."
  None marked. **0**

B = 7, score 2. "**Hub mark (brief-12):** take 1 off (not below 0) if the robot needs an Expansion Hub added to its robot controller." It does. **C7 = 1**

## Result

**C5 = 4, C6 = 0, C7 = 1** (before the C5 and C6 share)

- **Verdict:** fix
- **What dies first:** The CLIP seating pull, which tips the nose up and drops the SPECIMEN.
- **What I'd steal from this:** Prongs plus a heading button, so the same locator squares the robot at both the wall and the CHAMBER.
