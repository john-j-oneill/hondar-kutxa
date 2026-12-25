# Rookie team, BIOBUZZ: Tip the Hive

A two-wheel-drive robot that collects up to 4 POLLEN and launches them into the raised CELL of the HIVE. Nothing has been printed, built or run on real hardware.

How it went: [report.pdf](report.pdf)

| What | Where |
|---|---|
| Build guide | [build_guide.md](designs/tip-the-hive/robot/build_guide.md) |
| Print files (print robot parts only from here) | [robot/cad/print](designs/tip-the-hive/robot/cad/print/) |
| Test pieces to print first | [PETG fits](designs/tip-the-hive/cad/print/fit-coupon-petg.stl), [TPU fits](designs/tip-the-hive/cad/print/fit-coupon-tpu.stl), [power switch](designs/tip-the-hive/robot/drive/cad/print/fit-coupon-switch.stl) |
| Parts list | [bom.csv](designs/tip-the-hive/robot/bom.csv) |
| Wiring and software needs | [build guide, section 5](designs/tip-the-hive/robot/build_guide.md), [software.md](designs/tip-the-hive/robot/software.md) |
| Code, loading and tuning | [code/README.md](designs/tip-the-hive/robot/code/README.md) |
| CAD source | [intake](designs/tip-the-hive/cad/model.py), [drive](designs/tip-the-hive/robot/drive/cad/model.py), [launcher](designs/tip-the-hive/robot/launcher/cad/model.py) |

**Changing the CAD:** edit the `model.py` for that module, run `scripts/cad.py` on the folder above its `cad/`, then `scripts/robot.py` on the whole robot. From the `ftc-robot-lab` folder:

```
R=teams/rookie-claude/biobuzz/designs/tip-the-hive
python3 scripts/cad.py $R                  # intake and ramp
python3 scripts/cad.py $R/robot/drive
python3 scripts/cad.py $R/robot/launcher
python3 scripts/robot.py $R/robot          # whole robot
python3 scripts/code.py $R/robot/code      # compile and test the code
```

## Still open

- Build time is about 6 two-hour practices; the brief asked for 4 to 5.
- Set `TEAM_NUMBER` in the drive `model.py` (now `00000`) before printing signs.
- Print the coupons; measure the balls, motor shaft depth and cable lengths.
- Untested: the shot, FLOWER pickup, ramp feed, tower shaking, gate positions, AUTO.
- The flaps can still touch a NECTAR (G408 risk). The mouth is narrow.
- Motor directions and all values in `Tuning.java` are unchecked.
- The gate jam fix is shown only in simulation; a shot cut at the wrong moment can still pinch a ball.
