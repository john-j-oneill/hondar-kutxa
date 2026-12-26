# Rookie team, BIOBUZZ: hive-tips (stopped in stage 5)

**The robot isn't fit to build or print.** Hive-tips can't score as designed: its launcher can't throw a ball into the CELL, and its lift drops balls beside the magazine. The run stopped in stage 5. Nothing has been printed, built or run.

Hive-tips is a four-motor tank robot meant to tip the HIVE by launching POLLEN into the raised CELL. How far it got: [report.pdf](report.pdf).

Where the run stopped, and why: [stage 3, kill round](designs/stage3.md), [stage 4, intake and lift](designs/stage4.md), [stage 5, full robot](designs/stage5.md).

| What | Where |
|---|---|
| Build guide | Not written. The run stopped before stage 6. |
| Print files | Not for printing. The modelled parts are in [robot/cad/print](designs/hive-tips/robot/cad/print/), but the launcher and lift need fixing first. |
| Parts list | [bom.csv](designs/hive-tips/robot/bom.csv). Some small items have no price. |
| Wiring and software needs | Wiring is not drawn. Battery and switch are in the electronics model. No software is written. |
| Code | Not written. |
| CAD source | Intake and lift [model.py](designs/hive-tips/cad/model.py), drive [model.py](designs/hive-tips/robot/drive/cad/model.py), launcher [model.py](designs/hive-tips/robot/launcher/cad/model.py), electronics [model.py](designs/hive-tips/robot/electronics/cad/model.py) |
| Whole-robot CAD | [robot/cad/step](designs/hive-tips/robot/cad/step/) (STEP files), [robot/cad/report.json](designs/hive-tips/robot/cad/report.json) |

**Changing the CAD:** edit the `model.py` for that module, then run the checks again. From the `ftc-robot-lab` folder:

```
D=teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips
python3 scripts/cad.py $D                  # intake and lift
python3 scripts/cad.py $D/robot/drive
python3 scripts/cad.py $D/robot/launcher
python3 scripts/cad.py $D/robot/electronics
python3 scripts/robot.py $D/robot          # whole robot
```

There is no code to check yet.

## Still open

- Launcher: no layout that throws fits yet. The one that works needs 56 mm more room at the front.
- Lift: balls miss the ramp. The drop test has not been done.
- A jam at full power could bend the lift's bottom shaft. The current cap that would stop it is not coded.
- A fifth ball is stopped only by the sensor count, and one motor drives both the grip and the lift.
- Measure before printing: one POLLEN ball, the chain, and the chosen insert.
- Points depend on how many balls tip a HIVE, which the manual does not say.
