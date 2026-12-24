# The whole robot's CAD

The robot is split into **modules**. Each is one `cad/model.py` in the format of `cad-format.md`, with its own bench check. `scripts/robot.py` joins them.

```
designs/<concept>/cad/                 the stage 4 mechanism, one of the modules
designs/<concept>/robot/robot.json     which modules, which poses
designs/<concept>/robot/interfaces.md  who owns what, and where modules meet
designs/<concept>/robot/<module>/cad/  a new module
designs/<concept>/robot/cad/           written by robot.py: print files, report, view
designs/<concept>/robot/figures.json   size, mass, balance, cost
designs/<concept>/robot/bom.csv        parts list
```

Same axes everywhere: millimetres, X right, Y forward, Z up, Z = 0 on the TILES, every part where it sits on the robot.

## robot.json

```json
{"modules": {"intake": {"path": "../cad", "rest": "empty", "drop": ["*bench foot*", "fit coupon*", "keepout *"]},
             "launcher": {"path": "launcher/cad", "rest": "idle"}},
 "poses": {"start": {"intake": "four held", "launcher": "idle"}, "launch": {"launcher": "ball at wheel"}},
 "start": ["start"],
 "wheels": ["drive: * wheel"],
 "count": {"motors": "REV-41-(1600|1291)", "servos": "REV-41-3334"},
 "ok": [["drive: axle bolt *", "intake: * side plate front", "bolt through its clearance hole"]]}
```

- **path** is relative to `robot/`. **rest** is the module's pose when a robot pose doesn't name one. **drop** lists parts that aren't on the robot, or stand in for another module.
- **poses:** the first is used for mass, balance and the parts list, so it must show every bought part once. Together they must show every module pose that reaches outside its own space.
- On the robot, every part is called `<module>: <part name>`.
- **apart** (optional) lists starts of part numbers the brief keeps out of the parts budget, such as the control system. They're added up separately.
- A module's own `OK` entries come along, except ones that excuse a ball meeting another module: the robot's poses must show that it really clears.
- **ok** is for pairs in different modules, with the real reason. Never use it to hide a clash.

## In a module

```python
from robot import neighbours

CUTS = [("intake: left side plate rear", hole, "M3 for the tower")]     # take away from another module's part
ADDS = [("intake: left side plate rear", boss, "thicker at the bolts")]  # join on to it
PARTS = [...] + neighbours(__file__, "intake", "drive", cuts=CUTS, adds=ADDS)
```

- **neighbours** gives the other modules' real parts as stand-ins, so your own check finds clashes with them. A module that isn't written yet is skipped, so build to `interfaces.md` there.
- **CUTS** and **ADDS** change a part another module owns. Use them for bolt holes and small bosses. Anything bigger is a request to that module, in `interfaces.md`.
- A bought part's `"part"` starts with its part number, which finds its price and mass. Bought parts take two more keys: `"mass_g"` if it's known and not in `dimensions.csv`, and `"uses"` if a piece takes less than one of what the shop sells: 0.4 for 160 mm cut from a 400 mm rod.
- A module's own check counts the holes other modules cut in it, but its `print/` leaves them out. **Print from `robot/cad/print/` only.**

## Checks

```
python3 scripts/cad.py teams/<TEAM>/<GAME>/designs/<concept>/robot/<module>
python3 scripts/robot.py teams/<TEAM>/<GAME>/designs/<concept>/robot
```

`robot.py` checks overlaps between modules, printer fit, overhangs, slicing, the game's size limits in every pose, and that the mass sits between the wheels. `--fast` skips slicing and guesses printed mass. It guesses bought parts with no known mass as solid steel, and lists the heaviest of those.

`tips_at_g` is how hard a push or acceleration lifts the wheels on the other side: 0.5 means half its own weight.
