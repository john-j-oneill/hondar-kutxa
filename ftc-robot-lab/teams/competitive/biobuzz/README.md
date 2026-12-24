# Competitive team, BIOBUZZ

A mecanum robot that collects balls and launches them into the HIVE, nonstop. It is designed and coded, but not printed or built.

Report on how it was chosen: [report.pdf](report.pdf)

| What | Where |
|---|---|
| Build guide (shopping list, assembly, wiring, pit card) | [build_guide.md](designs/tip-nonstop/robot/build_guide.md) |
| Print files (print the robot from here) | [robot/cad/print/](designs/tip-nonstop/robot/cad/print/) |
| Test pieces to print first | [fit-coupon-petg](designs/tip-nonstop/cad/print/fit-coupon-petg.stl), [fit-coupon-tpu-bore](designs/tip-nonstop/cad/print/fit-coupon-tpu-bore.stl), [fit-coupon-switch](designs/tip-nonstop/robot/drive/cad/print/fit-coupon-switch.stl) |
| Parts list | [bom.csv](designs/tip-nonstop/robot/bom.csv) |
| Ports, directions and software needs | [software.md](designs/tip-nonstop/robot/software.md) |
| Code, and how to load and tune it | [code/](designs/tip-nonstop/robot/code/README.md) |
| Launcher test plan | [test_plan.md](designs/tip-nonstop/cad/test_plan.md) |
| CAD source | [launcher](designs/tip-nonstop/cad/model.py), [intake](designs/tip-nonstop/robot/intake/cad/model.py), [drive](designs/tip-nonstop/robot/drive/cad/model.py) |

To change the CAD, edit the sizes at the top of a `model.py` and run the checks below. Print only after they pass. What each module must leave clear is in [interfaces.md](designs/tip-nonstop/robot/interfaces.md).

From the `ftc-robot-lab` folder (needs build123d, trimesh, PrusaSlicer and a JDK):

```
C=teams/competitive/biobuzz/designs/tip-nonstop
python3 scripts/cad.py $C                 # launcher
python3 scripts/cad.py $C/robot/intake
python3 scripts/cad.py $C/robot/drive
python3 scripts/robot.py $C/robot         # the whole robot
python3 scripts/code.py $C/robot/code     # code and tests
```

## Still open

- Nothing has been tested on real hardware. Start with the test plan and the code's first-run steps.
- Shaking: keep the flywheel out of 2800 to 3250 rpm; sweep slowly on the first spin-up.
- The camera code has never run. Use the short autonomous until the long one is reliable.
- Measure the assumed sizes (camera, beam sensors, chain, plugs; [measured.md](designs/tip-nonstop/robot/measured.md)) and check motor shaft depth.
- Set `TEAM_NUMBER` in the drive's `model.py` before printing the signs.
- A fifth ball is stopped only by software. Test with 8 balls.
- Design two cable routes (right "full" sensor, right launch motor); confirm the kit motor and servo power for inspection.
