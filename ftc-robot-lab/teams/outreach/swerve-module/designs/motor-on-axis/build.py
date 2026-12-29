#!/usr/bin/env python3
"""Play the build order in build.json against design.json.

Each step's parts come in along a straight path, 0.75 mm at a time, past everything already in the same sub-assembly.
A path fails if it overlaps a part by more than it does when seated. Each screw also needs a clear 5.5 mm
driver, 60 long, behind its head. Writes build_check.txt. Run: python3 build.py
"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path += [str(ROOT/"games/swerve-module"), str(ROOT/"scripts")]
from check_design import solid
from build123d import Box, Cylinder, Location, Rotation

c = json.loads((HERE/"design.json").read_text())
b = json.loads((HERE/"build.json").read_text())
A = c["axis"][0]
S = {p["name"]: solid(p) for p in c["parts"]}
# the neck is one tube in the design; each half of the fork carries half of it
for n in ("neck", "neck boss"):
    s = S.pop(n)
    S[n] = s & (Location((A-20, A, 80)) * Box(40, 60, 100))
    S[n+"+half"] = s & (Location((A+20, A, 80)) * Box(40, 60, 100))
pod_fork = lambda side: [n for n in S if n.startswith("fork"+side+":")]

def expand(names, groups):
    out = []
    for n in names:
        if n.startswith("@"): out += groups[n[1:]]
        elif n == "fork+": out += pod_fork("+")
        elif n == "neck+": out += ["neck+half", "neck boss+half"]
        elif n in ("deck", "top"): out += [p for p in S if p.startswith(n+":")]
        else: out.append(n)
    return out

def vol(a, bb_a, bb_b, other):
    if any(getattr(bb_a.max, k) <= getattr(bb_b.min, k) or getattr(bb_b.max, k) <= getattr(bb_a.min, k) for k in "XYZ"):
        return 0
    x = a & other
    return sum(v.volume for v in x.solids()) if x else 0

# what each sub-assembly starts with: the printed part everything else is added to
groups = {"wheel": ["wheel", "crown gear"], "side": ["crown pinion", "crown pinion shoulder", "crown pinion sleeve"],
          "axis": ["axis spur", "axis spur boss", "axis spur sleeve"],
          "fork": pod_fork("-") + ["neck", "neck boss"], "deck": [p for p in S if p.startswith("deck:")],
          "sgear": ["sensor gear", "sensor stub"], "ngear": ["neck gear", "neck gear:hub"],
          "top": [p for p in S if p.startswith("top:")]}
BB = {n: s.bounding_box() for n, s in S.items()}
AX = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}
bad, placed_all, moves, drivers = [], set(), 0, 0
for step in b["build"]:
    into = step["into"]
    if not step["moves"]:
        continue
    moving = expand(step["moves"], groups)
    missing = [n for n in moving if n not in S]
    assert not missing, missing
    there = [n for n in groups[into] if n not in moving]
    v = [k * (1 if step["from"][0] == "+" else -1) for k in AX[step["from"][1]]]
    final = {}
    for m in moving:
        for t in there:
            final[m, t] = vol(S[m], BB[m], BB[t], S[t])
    worst = {}
    d = 0.75
    while d <= step["dist"]:
        T = Location(tuple(k*d for k in v))
        for m in moving:
            s = T * S[m]; bs = s.bounding_box()
            for t in there:
                over = vol(s, bs, BB[t], S[t]) - final[m, t]
                if over > 2 and over > worst.get((m, t), (0, 0))[0]:
                    worst[m, t] = (over, d)
        d += 0.75
    moves += 1
    bad += [f"{step['step']}: {m} hits {t} by {o:.0f} mm3, {d:.1f} short of home" for (m, t), (o, d) in worst.items()]
    groups[into] = there + moving
    name = step["screw"]
    if name:
        sc = b["screws"][name]
        sg = 1 if sc["dir"][0] == "+" else -1
        ax = sc["dir"][1]; i = "xyz".index(ax)
        head = 0 if name.startswith(("horn", "wedge")) else 3     # countersunk heads sit at the seat
        at = list(sc["at"]); at[i] -= sg * (head + 30)
        drv = Location(at) * {"x": Rotation(0, 90, 0), "y": Rotation(90, 0, 0), "z": Rotation(0, 0, 0)}[ax] * Cylinder(2.75, 60)
        bd = drv.bounding_box()
        drivers += 1
        bad += [f"{step['step']}: driver hits {t}" for t in groups[into] if t not in sc["head"] and vol(drv, bd, BB[t], S[t]) > 2]
# every printed piece made of several solids must hang together as one
for prefix in ("fork-", "fork+", "deck", "top"):
    names = [n for n in S if n.startswith(prefix+":")]
    whole = solid(next(p for p in c["parts"] if p["name"] == names[0]))
    whole = whole.fuse(*[S[n] for n in names[1:]])
    n = len(whole.solids())
    if n != 1:
        bad.append(f"{prefix} is {n} loose lumps, sizes " + ", ".join(f"{x.volume:.0f}" for x in whole.solids()))
out = [f"{len(b['build'])} steps, {moves} moves played, {drivers} screws checked for a driver"] + (bad or ["0 problems"])
(HERE/"build_check.txt").write_text("\n".join(out) + "\n")
print("\n".join(out))
sys.exit(bool(bad))
