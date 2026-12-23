# Stage 2: robot concepts, competitive team, BIOBUZZ

Four robots, each designed alone by an agent that couldn't see the others. All four pass the limits check. Nothing here has been tested or built, and no winner is picked: that's stage 3.

**Points are averages over many matches**, from assumed times and success rates, with a partner that does nothing. A robot that only leaves and parks averages 14.2 / 18.1 / 20.2.

| Concept | Play | Average points (low / middle / high) | TIPS | Bad day (middle) | Heavy HIVE (middle) | Motors / servos | Worst unproven part |
|---|---|---|---|---|---|---|---|
| [tip-then-flowers](tip-then-flowers/concept.md) ([sketch](tip-then-flowers/sketch.svg)) | Launch POLLEN, then a NECTAR into each of 2 FLOWERS | 36.2 / 73.5 / 170.4 | 0 / 2 / 7 | 34.5 | 66.3 | 7 / 2 | Launch speed has to repeat within about 2% |
| [tip-nonstop](tip-nonstop/concept.md) ([sketch](tip-nonstop/sketch.svg)) | Launch to the end | 39.8 / 66.5 / 167.0 | 0 / 3 / 8 | 34.6 | 64.9 | 8 / 1 | Two ball sizes narrowing to single file without jamming |
| [one-tip-flowers](one-tip-flowers/concept.md) ([sketch](one-tip-flowers/sketch.svg)) | First TIP, then fill FLOWERS | 29.6 / 48.0 / 87.8 | 0 / 1 / 1 | 31.6 | 48.0 | 7 / 1 | Placing gently with the launcher |
| [flower-keeper](flower-keeper/concept.md) ([sketch](flower-keeper/sketch.svg)) | Never launch; fill and own FLOWERS | 15.2 / 34.0 / 80.3 | 0 / 0 / 0 | 17.6 | 34.0 | 6 / 1 | Pulling POLLEN out of a FLOWER's bottom |

Bad day: robot and drivers at their low values. Heavy HIVE: 15 POLLEN for the first TIP, 21 for later ones. Details and alternatives: [points.md](points.md).

## What we learned

- **Only the two launchers can reach the ranking points for 4 and 7 TIPS, and only in the high case.** No robot earns SWARM alone.
- **tip-then-flowers can also play tip-nonstop's match** by skipping the FLOWERS (39.8 / 66.5 / 167.0 in the model). In return it has a second mechanism and a tighter layout.
- **Its room for a 4th ball is tight.** If it holds only 3, its TIP numbers are too high.
- **The two FLOWER robots wait a lot** under the stricter rule reading. If POLLEN may go in early, one-tip-flowers averages 58.7 in the middle case and flower-keeper 55.4.
- **Their high cases use FLOWERS on the opponent's half.** With our half only, they drop to 67.5 and 53.5.

## Still open

- **Parts to buy.** Both launchers need mecanum wheels, a camera and sensors; flower-keeper needs slides. No part numbers or prices for these yet.
- **Two legality checks** from stage 1: which motor is in the UltraPlanetary sets, and the servo's power limits.
- **Rules question for the official Q&A.** May POLLEN go into a FLOWER before the last 60 seconds? The scoring note (p. 86) says no FLOWER scoring; G410 (p. 107) bans only NECTAR.
- Ball flight was computed without air drag, apart from one check on tip-then-flowers.

## Questions for the coach

1. Go on to stage 3 with all four, or drop flower-keeper now? We suggest keeping it: it's the only one that works however heavy the HIVE is.
2. Is buying mecanum wheels, a camera and sensors fine for this team?
