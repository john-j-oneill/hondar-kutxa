# Competitive team, INTO THE DEEP

A mecanum robot with two vertical slides, an arm and a claw, for HIGH BASKET, HIGH CHAMBER and a LEVEL 2 hang. **Designed and coded, never built.**

Read the [report](report.pdf) first: **the scorecard would now pick a different concept**, and **the force to seat a CLIP is unknown**.

| What | Where |
|---|---|
| Build guide (shopping, printing, steps) | [build_guide.md](designs/known-spots-only/robot/build_guide.md) |
| Print files | [robot/cad/print/](designs/known-spots-only/robot/cad/print/), [fit coupon](designs/known-spots-only/cad/fit-coupon.stl) |
| Cutting files | [cross-plate.dxf](designs/known-spots-only/cad/cross-plate.dxf), [lift plates](designs/known-spots-only/robot/lift/cad/dxf/) |
| What to buy | [build guide, section 1](designs/known-spots-only/robot/build_guide.md). Do not order from `bom.csv`: it is generated from CAD, lists the mecanum set on three rows and has no cables |
| Wiring and software needs | [build guide, section 5](designs/known-spots-only/robot/build_guide.md), [software.md](designs/known-spots-only/robot/software.md) |
| Code, install and tuning | [code/README.md](designs/known-spots-only/robot/code/README.md) |
| CAD source | [arm and claw](designs/known-spots-only/cad/model.py), [lift](designs/known-spots-only/robot/lift/cad/model.py), [drive](designs/known-spots-only/robot/drive/cad/model.py) |
| Bench tests | [test_plan.md](designs/known-spots-only/cad/test_plan.md) |

**To change the CAD:** edit that module's `model.py`, run its `cad.py` check, then `robot.py`. If a pose or port changes, update the code too.

Check again, from `ftc-robot-lab/`, with `K=teams/competitive/intothedeep/designs/known-spots-only`:

```
python3 scripts/cad.py $K               # arm and claw; takes several minutes
python3 scripts/cad.py $K/robot/lift
python3 scripts/cad.py $K/robot/drive
python3 scripts/robot.py $K/robot       # the whole robot
python3 scripts/code.py $K/robot/code   # needs a JDK
```

## Still open
- **CLIP force: measure first.** Front wheels lift at about 21 N. Up to 20 N is fine; 20 to 30 N needs front weight (over 25 N, plan a stronger arm motor); over 30 N, stop.
- Barrier to LOW RUNG distance: measure before cutting the hooks. Also BASKET, CHAMBER, wall and RUNG positions.
- Third SPIKE MARK SAMPLE cannot be picked in AUTO. The concept choice was not revisited.
- Hang never load tested; slides have no load rating. Hang 20 kg first.
- Code never run on a robot: directions, servo positions, gains, aim and AUTO time (1.3 s spare in simulation).
- Loose SAMPLES can get under the front (rule G410): drivers' rule, no skirt.
- LOW RUNG touch at the end of AUTO: never drawn in CAD, only suggested in software.
- Before printing: does a real UltraPlanetary output have a set screw? If not, stop. Carry spare wheel stubs.
- Team number for the signs. Do AUTO pieces count again at the end of the match?
