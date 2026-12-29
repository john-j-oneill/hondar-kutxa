#!/usr/bin/env python3
"""Play the build order in design.json: move each part in along its path past what is already in its sub-assembly,
run a driver onto every screw, and slide the motor through its belt travel. Exits 1 on a problem."""
import json, math, sys
from pathlib import Path
F = Path(__file__).resolve().parent
ROOT = F.parents[4]
sys.path[:0] = [str(ROOT / "games/swerve-module"), str(ROOT / "scripts")]
from check_design import solid
from layout import allowed
from build123d import Location, Cylinder, Rotation

c = json.loads((F / "design.json").read_text())
P = {p["name"]: p for p in c["parts"]}
S = {n: solid(p) for n, p in P.items()}
BB = {n: s.bounding_box() for n, s in S.items()}
def near(a, b): return all(getattr(a.max, e) > getattr(b.min, e) and getattr(b.max, e) > getattr(a.min, e) for e in "XYZ")
def vol(a, b):
    x = a & b
    return sum(q.volume for q in x.solids()) if x else 0

subs, bad, moved, driven = {}, [], 0, 0
for i, b in enumerate(c["build"], 1):
    sub = subs.setdefault(b["sub"], []) if b["sub"] else None
    if sub is None:
        continue
    names = []
    for n in b["add"]:
        names += subs[n[1:]] if n.startswith("+") else [n]
    there = [n for n in sub if n not in names]
    if b["path"]:
        moved += 1
        length = math.hypot(*b["path"])
        hits = {}
        for k in range(1, int(length / 1.5) + 2):
            f = min(1, k * 1.5 / length)
            for m in names:
                s = Location(tuple(v * f for v in b["path"])) * S[m]
                sb = s.bounding_box()
                for t in there:
                    if not allowed(P[m], P[t]) and near(sb, BB[t]):
                        v = vol(s, S[t])
                        if v > 2:
                            hits[(m, t)] = max(v, hits.get((m, t), 0))
        bad += [f"step {i} ({b['step']}): {m} hits {t} on the way in, {v:.0f} cubic mm" for (m, t), v in hits.items()]
    for sc in b["screws"]:
        driven += 1
        screw, head = P[sc], P["head " + sc[6:]]
        ax = screw.get("axis", "z")
        k = "xyz".index(ax)
        out = 1 if head["at"][k] > screw["at"][k] else -1
        at = list(head["at"])
        at[k] += out * (1.5 + 30)                                  # 60 mm of hex key, 4 across, from the head
        rot = {"x": Rotation(0, 90, 0), "y": Rotation(90, 0, 0), "z": Rotation(0, 0, 0)}[ax]
        key = Location(tuple(at)) * rot * Cylinder(2, 60)
        kb = key.bounding_box()
        for t in there:
            if t in (sc, head["name"]) or not near(kb, BB[t]):
                continue
            if allowed(screw, P[t]) and near(BB[head["name"]], BB[t]):
                continue                                           # the part the head sits in (its counterbore)
            v = vol(key, S[t])
            if v > 2:
                bad.append(f"step {i}: a key on {sc} runs into {t}, {v:.0f} cubic mm")
    sub += [n for n in names if n not in sub]

# the motor's slots: 2 mm inward and 0.6 mm outward along the belt, with its pulley and screws
movers = [n for n in P if n.startswith(("motor", "screw motor", "head motor")) and n != "motor mount"]
for d in (-2.0, 0.6):
    v = (d / math.sqrt(2), d / math.sqrt(2), 0)
    for m in movers:
        s = Location(v) * S[m]
        sb = s.bounding_box()
        for t in P:
            if t not in movers and not allowed(P[m], P[t]) and near(sb, BB[t]) and vol(s, S[t]) > 2:
                bad.append(f"motor moved {d}: {m} hits {t}")
missing = set(P) - {n for s in subs.values() for n in s}
if missing:
    bad.append(f"never placed: {sorted(missing)}")
print(f"{moved} moves, {driven} screws keyed, motor slid -2.0 to +0.6")
print("\n".join(bad) or "0 problems")
sys.exit(bool(bad))
