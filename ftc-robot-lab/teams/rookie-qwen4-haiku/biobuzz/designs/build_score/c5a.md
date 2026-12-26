# C5 Build and print plan: hive-tips and residue-park (rookie, biobuzz)

Read: scorecard C5 and section 5; team brief.jsonl, coach_notes.md, printer.json; for each concept concept.md, concept.json, layout.md, layout.json, sketch.svg (labels), reviews/mechanism.md. Nothing else.

Bed: Bambu P2S, 256 mm = 10.08 in (printer.json). Supports: none of the files gives a print orientation or support plan, so the no-supports rule can only be checked on the slopes shown.

## Bed and support check (layout.json sizes, concept.json printed lists)

hive-tips
- Top sign post: 13.4 in (340 mm), one piece, no split plan. Over the bed. Anchor 0 trigger.
- Hub and battery tray: 11.75 in (298 mm) in layout.json, printed qty 1 with no split. Over the bed. Anchor 0 trigger.
- Magazine front wall: 12.0 in, not matched to any printed-list entry, not split. Unresolved.
- Transfer ramp: 26.6 deg slope. Below the 30 deg line if printed in use orientation; orientation not stated.
- Other printed parts are under 10.1 in.

residue-park
- Deck rear and front: 10.5 in (over the bed). Concept names "split to fit 256x256 mm bed" (6 plates). Join method not stated.
- Magazine walls: 10.0 in (254 mm), fits.
- Magazine channel 58 deg, cap convex with slopes at or above 50 deg: above 30 deg.
- All other printed parts are under 8 in.

## Joints, chains, gears, hand-fits

hive-tips: 2 chains (lift #25 loop; 10T to 15T intake chain), 4 sprockets, 0 external gears, 6 chain flights, about 10 printed-to-printed joins, 36 to 38 printed pieces, 4 motors, 1 servo, 15 declared joints (ok_with). Hand-fitted: chain tension (no tensioner in layout), pushrod (not modelled), S1 blade guides, clear door, ramp. 15 unproven items.

residue-park: 0 chains, 2 external gears (15T and 45T, module unknown, needs a gauge), 8 pivot parts (2 brackets, 2 stubs, 2 bearings, 2 collars), about 6 printed joins, 41 printed pieces on the robot (plus 2 spare pawls), 4 motors, 2 servos, 21 declared joints. Hand-fitted: 0.457 in flywheel rim gap, gear mesh, pivot alignment, pawl, flip cap. 11 unproven items. Tilt hard stop not placed.

## Practices (my rate card, applied to both)

Rates are my assumptions, not the team's: joint 10 min; single printed part 5 min; motor with cartridges 20 min; wheel fit 5 min; servo 15 min; chain loop with tension 30 min; chain flight 3 min; powered device wiring 10 min; hand-fit item 15 min; electronics install 30 min.

- hive-tips build: drive 132, intake 75, lift 149, magazine and ramp 125, launcher 60, electronics and signs 125. Total 666 min = 5.6 practices.
- residue-park build: drive and chassis 138, electronics and signs 128, launcher 135, magazine and gate 70, carriage 108. Total 579 min = 4.8 practices.
- Test and debug, kept out of the step count (the anchor 5 margin): hive-tips 180 min (ramp drop, magazine seat, launcher, bench); residue-park 260 min (day-one measurements, spin-up and feed, elevation sweep, gate timing, software, gym). With tests: about 7 practices each.

## Scores

**hive-tips: 0.** Anchor 0 applies twice: "is larger than 256 mm in any direction with no split-and-join plan" (13.4 in post, 11.75 in tray), and the build is 5.6 practices, which is "more than about 5 practices". The bed rule alone decides it; it needs no rate.

**residue-park: 3.** Anchor 3 fits: the step count is 4.8 practices ("fits ~4-5 practices"), and it has parts that are "split, hand-fitted or untried" (deck plates, rim gap, 11 unproven items). Not 5: the build is well above "about 3 practices" and, with tests, about 7 practices leaves no margin. Not 0: no part is over the bed without a split plan (the deck join method is still missing and should be named), and no support need shows in the files.

Sensitivity: residue-park would reach 5 only if its build fell to about 3 practices (360 min), about 38% below my rate card. hive-tips stays 0 whatever the rates.
