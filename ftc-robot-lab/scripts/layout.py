#!/usr/bin/env python3
"""Build and check a blocky 3D layout of a robot concept.

    python3 scripts/layout.py teams/<TEAM>/<GAME>/designs/<concept> games/<GAME>

Reads layout.json (format: pipeline/layout-format.md). Writes layout/<pose>.step and clashes.json.
Checks every pose for size, overlaps and parts below the floor. Exits 1 on a problem.
Needs build123d.
"""
import json, sys
from itertools import combinations
from pathlib import Path

from build123d import Box, Color, Compound, Cylinder, Location, Rotation, Sphere, export_step

IN = 25.4
SLIVER = 0.01  # cubic inches of overlap to ignore


def turn(r):
    """Rotate about x, then y, then z, all fixed axes."""
    return Rotation(0, 0, r[2]) * Rotation(0, r[1], 0) * Rotation(r[0], 0, 0)


def in_mm(d):
    return {k: [x * IN for x in v] if k in ("size", "at", "move", "about") else v * IN if k in ("d", "hole", "len") else v
            for k, v in d.items()}


def solid(p):
    if p["shape"] == "box":
        s = Box(*p["size"])
    elif p["shape"] == "sphere":
        s = Sphere(p["d"] / 2)
    else:
        s = Cylinder(p["d"] / 2, p["len"])
        if p["shape"] == "tube":
            s = s - Cylinder(p["hole"] / 2, p["len"] * 1.1)
        s = {"x": Rotation(0, 90, 0), "y": Rotation(90, 0, 0), "z": Rotation(0, 0, 0)}[p.get("axis", "z")] * s
    return Location(p["at"]) * turn(p.get("rot", (0, 0, 0))) * s


def placed(p, pose):
    s = solid(p)
    m = p.get("moves", [])
    for name in [m] if isinstance(m, str) else m:  # innermost first
        t = pose.get("moves", {}).get(name, {})
        c = t.get("about", (0, 0, 0))
        s = Location(c) * turn(t.get("rot", (0, 0, 0))) * Location([-v for v in c]) * s
        s = Location(t.get("move", (0, 0, 0))) * s
    return s


def allowed(a, b):
    hit = lambda p, q: any(o in (q["name"], q["group"]) for o in p.get("ok_with", {}))
    return hit(a, b) or hit(b, a)


def main(folder, game):
    spec = json.loads((folder / "layout.json").read_text())
    facts = {}
    for f in (game / "facts").glob("*.jsonl"):
        facts |= {r["id"]: r["value"] for r in map(json.loads, filter(str.strip, f.read_text().splitlines())) if "id" in r}
    limits = json.loads((game / "limits.json").read_text())
    bad, names = [], [p["name"] for p in spec["parts"]]
    bad += [f"two parts named {n}" for n in {n for n in names if names.count(n) > 1}]
    movers = {m for p in spec["parts"] for m in ([p["moves"]] if isinstance(p.get("moves"), str) else p.get("moves", []))}
    bad += [f"no basis for {p['name']}" for p in spec["parts"] if p.get("basis") not in ("sourced", "computed", "assumed")]
    if "start" not in spec["poses"]:
        bad.append("no pose named start")
    clashes = {}
    out = folder / "layout"
    out.mkdir(exist_ok=True)
    for name, pose in spec["poses"].items():
        bad += [f"{name}: moves unknown group {m}" for m in set(pose.get("moves", {})) - movers]
        shown = [p for p in spec["parts"] if p["name"] not in pose.get("hide", []) and p["group"] not in pose.get("hide", [])]
        solids = [(p, placed(p, pose)) for p in shown]
        boxes = {p["name"]: s.bounding_box() for p, s in solids}
        robot = [boxes[p["name"]] for p in shown if p["group"] not in ("ball", "field")]
        size = [max(getattr(b.max, a) for b in robot) - min(getattr(b.min, a) for b in robot) for a in "XYZ"]
        cap = [facts.get(i, i) for i in limits["start_in" if name == "start" else "max_in"]]
        print(f"{name}: {size[0]:.2f} long, {size[1]:.2f} wide, {size[2]:.2f} high; limit {cap}")
        if any(a > b + 1e-6 for a, b in zip(sorted(size[:2]) + [size[2]], sorted(cap[:2]) + [cap[2]])):
            bad.append(f"{name}: too big, {[round(v, 2) for v in size]} in {cap}")
        for p, _ in solids:
            if p["group"] != "field" and boxes[p["name"]].min.Z < -0.02:
                bad.append(f"{name}: {p['name']} is {-boxes[p['name']].min.Z:.2f} below the floor")
        for (p, a), (q, b) in combinations(solids, 2):
            u, v = boxes[p["name"]], boxes[q["name"]]
            if p["group"] == q["group"] == "field" or allowed(p, q) or any(
                    getattr(u.max, i) <= getattr(v.min, i) or getattr(v.max, i) <= getattr(u.min, i) for i in "XYZ"):
                continue
            both = a & b
            vol = sum(s.volume for s in both.solids()) if both else 0
            if vol > SLIVER:
                clashes.setdefault((p["name"], q["name"]), {})[name] = round(vol, 2)
        kids = []
        for p in shown:
            s = placed(in_mm(p), {"moves": {k: in_mm(t) for k, t in pose.get("moves", {}).items()}})
            s.label = p["name"]
            s.color = Color(p.get("color", "#999999"))
            kids.append(s)
        export_step(Compound(label=f"{spec['concept']} {name}", children=kids), str(out / f"{name}.step"))
    bad += [f"{a} overlaps {b} by up to {max(v.values())} cu in: " + ("every pose" if len(v) == len(spec["poses"]) else ", ".join(v))
            for (a, b), v in clashes.items()]
    (folder / "clashes.json").write_text(json.dumps([{"parts": k, "poses": v} for k, v in clashes.items()], indent=1) + "\n")
    n = sum(p["basis"] == "assumed" for p in spec["parts"] if "basis" in p)
    print(f"{len(names)} parts, {n} with assumed sizes")
    print("\n".join(bad) or "0 problems")
    return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(Path(sys.argv[1]).resolve(), Path(sys.argv[2])))
