#!/usr/bin/env python3
"""Check and export one mechanism's CAD. Format: pipeline/cad-format.md.

    python3 scripts/cad.py teams/<TEAM>/<GAME>/designs/<concept> [--fast] [--only TEXT] [--steps]

--fast skips slicing, and writes report_fast.json instead of report.json. --only checks overlaps for parts whose name has TEXT, and exports nothing.
--steps writes a STEP file for every pose, not just the first.
Exits 1 on a problem. Needs build123d, trimesh and, without --fast, prusa-slicer.
"""
import base64, functools, importlib.util, json, math, multiprocessing, os, re, shutil, subprocess, sys, tempfile
from array import array
from concurrent.futures import ThreadPoolExecutor
from fnmatch import fnmatch
from itertools import combinations
from pathlib import Path

import numpy as np
import trimesh
from build123d import Color, Compound, GeomType, Location, Rotation, Solid, Vector, export_brep, export_step, export_stl, import_brep

SLIVER = 0.5   # mm3 of overlap to ignore
CLOSE = 0.5    # mm; report gaps smaller than this between parts that move against each other
STEEP = 30     # degrees from level; flatter undersides than this need support
DENSITY = {"PLA": 1.24, "PETG": 1.27, "TPU": 1.22}
TEMP = {"PLA": 220, "PETG": 250, "TPU": 230}


def load(path):
    sys.path.insert(0, str(path.parent))
    s = importlib.util.spec_from_file_location("model", path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def place(p, pose):
    loc = pose.get(p.get("moves"))
    return loc * p["solid"] if loc else p["solid"]


def apart(a, b, gap=0.0):
    return any(getattr(a.max, i) + gap <= getattr(b.min, i) or getattr(b.max, i) + gap <= getattr(a.min, i) for i in "XYZ")


def loose_inserts(parts):
    """Bought parts named "insert ..." with plastic round less than 60% of their side: 36 points, 0.3 mm outside it."""
    own = lambda p: p["name"].split(": ")[-1]
    solid = [(p["solid"], p["solid"].bounding_box()) for p in parts if p["kind"] in ("printed", "field")]
    bad = []
    for p in parts:
        if p["kind"] != "bought" or not own(p).startswith("insert "):
            continue
        side = max(p["solid"].faces().filter_by(GeomType.CYLINDER), key=lambda f: f.radius)
        ax, b = side.axis_of_rotation, p["solid"].bounding_box()
        near = [s for s, c in solid if not apart(b, c, -1)]
        mid, d = b.center(), ax.direction
        mid = ax.position + d * (mid - ax.position).dot(d)
        u = d.cross(Vector(1, 0, 0) if abs(d.X) < 0.9 else Vector(0, 1, 0)).normalized()
        w, long = d.cross(u), side.area / (2 * math.pi * side.radius)
        pts = [mid + d * (h * long) + (u * math.cos(a) + w * math.sin(a)) * (side.radius + 0.3)
               for h in (-0.3, 0, 0.3) for a in (k * math.pi / 6 for k in range(12))]
        got = sum(any(s.is_inside(q) for s in near) for q in pts) / len(pts)
        if got < 0.6:
            bad.append(f"{p['name']}: plastic round only {got:.0%} of it")
    return bad


def wrong_screws(parts):
    """Screws named "... M3 x 12 ..." whose drawn shank isn't that long."""
    bad = []
    for p in parts:
        own = p["name"].split(": ")[-1]
        size = re.search(r"\bM(\d+(?:\.\d+)?) ?x ?(\d+(?:\.\d+)?)\b", own)
        if p["kind"] != "bought" or not size or not re.search("screw|bolt", own, re.I) or re.match("(insert|(m[0-9.]+ )?(lock ?)?nut|washer)", own, re.I):
            continue
        shank = [f for f in p["solid"].faces().filter_by(GeomType.CYLINDER) if abs(f.radius * 2 - float(size[1])) < 0.3]
        if not shank:
            continue
        d = shank[0].axis_of_rotation.direction
        ends = [e.position_at(t).dot(d) for f in shank for e in f.edges() for t in (0, 0.5)]
        long = max(ends) - min(ends)
        if abs(long - float(size[2])) > 1.5:
            bad.append(f"{p['name']}: drawn {long:.0f} mm long")
    return bad


def empty_bearings(shown):
    """Bearings with nothing through the middle."""
    solids = [(p["name"], s, s.bounding_box()) for p, s in shown if p["kind"] != "ball"]
    bad = []
    for p, s in shown:
        if p["kind"] != "bought" or not re.search("bearing", p["name"].split(": ")[-1], re.I):
            continue
        b = s.bounding_box()
        if not any(n != p["name"] and not apart(b, c) and t.is_inside(b.center()) for n, t, c in solids):
            bad.append(f"{p['name']}: no shaft or screw through it")
    return bad


def floating(shown):
    """Parts nothing holds: groups that touch each other (within CLOSE) but not the biggest group. Neighbours count as holders."""
    ps = [(p["name"], p["kind"], s, s.bounding_box()) for p, s in shown if p["kind"] != "ball"]
    top = list(range(len(ps)))

    def root(i):
        while top[i] != i:
            i = top[i]
        return i
    for i, j in combinations(range(len(ps)), 2):
        a, b = root(i), root(j)
        if a != b and not apart(ps[i][3], ps[j][3], CLOSE) and ps[i][2].distance_to(ps[j][2]) <= CLOSE:
            top[b] = a
    groups = {}
    for i, (name, kind, _, _) in enumerate(ps):
        groups.setdefault(root(i), []).append((name, kind))
    main = max(groups.values(), key=len, default=[])
    return [[n for n, k in g if k != "field"] for g in groups.values() if g is not main and any(k != "field" for _, k in g)]


def gap_between(a, b):
    """The gap between two solids that don't overlap, or CLOSE if it's bigger. Same answer as a.distance_to(b), but a pair of
    gears takes seconds instead of most of a minute: only faces whose boxes come within CLOSE are measured, nearest first."""
    fa, fb = a.faces(), b.faces()
    box = lambda f: (*tuple((q := f.bounding_box()).min), *tuple(q.max))
    A, B = np.array([box(f) for f in fa]), np.array([box(f) for f in fb])
    apart_by = np.maximum(0, np.maximum(A[:, None, :3] - B[None, :, 3:], B[None, :, :3] - A[:, None, 3:]))
    d = np.sqrt((apart_by ** 2).sum(2))
    best = CLOSE
    for i, j in sorted(zip(*np.nonzero(d < CLOSE)), key=lambda k: d[k]):
        if d[i, j] >= best or best < 1e-6:
            break
        best = min(best, fa[i].distance_to(fb[j]))
    return best


def compare(a, b, gap):
    """How much two solids overlap, in mm3, and if they don't (and gap is wanted) how far apart they are."""
    both = a & b
    vol = sum(s.volume for s in both.solids()) if both else 0
    return vol, gap_between(a, b) if gap and vol <= SLIVER else None


@functools.lru_cache(60)
def from_file(path):
    return import_brep(path)


def compare_files(job):
    return compare(from_file(job[0]), from_file(job[1]), job[2])


def compare_all(pairs):
    """Every comparison in pairs, over up to 4 processes. The solids go by file: the CAD kernel hangs in a forked process.
    Workers restart now and then, since the kernel doesn't give memory back."""
    n = min(os.cpu_count() or 1, 4)
    if n < 2 or len(pairs) < 100:
        return [compare(*p) for p in pairs]
    with tempfile.TemporaryDirectory() as t:
        files = {}
        for s in (s for p in pairs for s in p[:2]):
            if id(s) not in files:
                files[id(s)] = f"{t}/{len(files)}.brep"
                export_brep(s, files[id(s)])
        jobs = [(files[id(a)], files[id(b)], gap) for a, b, gap in pairs]
        with multiprocessing.get_context("spawn").Pool(n, maxtasksperchild=200) as pool:
            return pool.map(compare_files, jobs, chunksize=1)


def matrix(loc):
    t = loc.wrapped.Transformation()
    return [round(t.Value(r, c), 6) for r in (1, 2, 3) for c in (1, 2, 3, 4)]


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def pack(kind, values):
    return base64.b64encode(array(kind, values).tobytes()).decode()


def overhang(stl):
    """Area, in mm2, of undersides flatter than STEEP that don't sit on the bed."""
    m = trimesh.load(stl)
    down = m.face_normals[:, 2] < -math.cos(math.radians(STEEP))
    off = m.triangles[:, :, 2].min(axis=1) > 0.3
    return float(m.area_faces[down & off].sum()), bool(m.is_watertight)


def slice_one(job):
    p, stl, support = job
    with tempfile.TemporaryDirectory() as t:
        out = Path(t) / "x.gcode"
        cmd = ["prusa-slicer", "--export-gcode", "--gcode-flavor", "marlin2", "--output", out, "--nozzle-diameter", "0.4", "--layer-height", "0.2",
               "--bed-shape", "0x0,400x0,400x400,0x400", "--max-print-height", "400", "--center", "200,200",
               "--perimeters", p.get("walls", 3), "--fill-density", f"{p.get('infill', 20)}%", "--fill-pattern", "rectilinear" if p.get("infill", 20) >= 100 else "grid",
               "--filament-density", DENSITY[p["material"]], "--temperature", TEMP[p["material"]],
               "--perimeter-speed", "120", "--infill-speed", "150", "--external-perimeter-speed", "80",
               "--solid-infill-speed", "120", "--top-solid-infill-speed", "80", "--small-perimeter-speed", "40", "--bridge-speed", "40",
               "--gap-fill-speed", "60", "--travel-speed", "250",
               *(x for a in ("x", "y", "extruding", "travel") for x in (f"--machine-max-acceleration-{a}", "5000")), "--machine-max-acceleration-e", "5000", "--support-material-speed", "100", "--support-material-interface-speed", "60",
               "--max-volumetric-speed", "4" if p["material"] == "TPU" else "15"]
        r = subprocess.run([str(c) for c in cmd + (["--support-material"] if support else []) + [stl]], capture_output=True, text=True)
        if not out.exists():
            return {"error": (r.stdout + r.stderr).strip()[-200:]}
        g = out.read_text()
    grams = float(re.search(r"filament used \[g\] = ([\d.]+)", g)[1])
    d, h, m = (int(x[1]) if (x := re.search(rf"estimated printing time \(normal mode\) = .*?(\d+){u}", g)) else 0 for u in "dhm")
    return {"grams": round(grams, 1), "minutes": d * 1440 + h * 60 + m}


def main(folder, fast=False, only=None, steps=False, m=None):
    cad = folder / "cad"
    m = m or load(cad / "model.py")
    parts, poses, oks = m.PARTS, m.POSES, getattr(m, "OK", [])
    bed = json.loads(next(d / "printer.json" for d in folder.parents if (d / "printer.json").exists()).read_text())
    bad, notes, names = [], [], [p["name"] for p in parts]
    bad += [f"two parts named {n}" for n in sorted({n for n in names if names.count(n) > 1})]
    groups = {p["moves"] for p in parts if p.get("moves")}
    bad += [f"pose {k} moves unknown group {g}" for k, v in poses.items() for g in set(v) - groups]
    used = set()
    for p in parts:
        s = p["solid"]
        if len(s.solids()) != 1 or not s.is_valid or s.volume <= 0:
            bad.append(f"{p['name']}: must be one valid solid, has {len(s.solids())}")
        if p["kind"] == "printed" and p.get("material") not in DENSITY:
            bad.append(f"{p['name']}: material must be one of {', '.join(DENSITY)}")
        if p["kind"] == "bought" and (not p.get("part") or p.get("basis") not in ("sourced", "computed", "assumed")):
            bad.append(f"{p['name']}: needs part and basis")
    if bad:
        print("\n".join(bad))
        return True

    def allowed(a, b):
        for i, (x, y, _) in enumerate(oks):
            if fnmatch(a, x) and fnmatch(b, y) or fnmatch(a, y) and fnmatch(b, x):
                used.add(i)
                return True

    boxes = {}   # (part, its place) -> bounding box
    excused = {}   # OK entry -> (biggest overlap it lets through, the pair, the pose)
    pairs = []   # (one solid, the other, whether the gap matters)
    hits, near, places, seen = {}, {}, [], {}   # seen: pair -> {both parts' positions: its number in pairs, or None}
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import robot                    # other modules' holes count here, though this module's print files leave them out
    cut = [p if p.get("stand_in") else p | {"solid": robot.change(p["solid"], p["name"], robot.CUT_HERE)[0]} for p in parts]
    for name, pose in poses.items():
        shown = [(p, place(p, pose)) for p in cut if name in p.get("poses", poses)]
        box = {}
        for p, s in shown:
            k = (p["name"], tuple(matrix(pose[p["moves"]])) if p.get("moves") in pose else None)
            box[p["name"]] = boxes[k] = boxes.get(k) or s.bounding_box()
        for (p, a), (q, b) in combinations(shown, 2):
            if p.get("module") and p.get("module") == q.get("module") and not p.get("changed") and not q.get("changed"):
                continue   # checked in the module's own run
            pair = (p["name"], q["name"])
            if only and not any(only in n for n in pair) or p["kind"] == q["kind"] == "field":
                continue
            moving = p.get("moves") != q.get("moves")
            # Only how q sits against p matters: two parts that move together keep the overlap they had.
            at = [pose.get(x.get("moves"), Location()) for x in (p, q)]
            where = tuple(round(v, 4) + 0.0 for v in matrix(at[0].inverse() * at[1])) if moving else None
            old = seen.setdefault(pair, {})
            if where not in old:
                old[where] = None
                if not apart(box[pair[0]], box[pair[1]], CLOSE):
                    ok = allowed(*pair)
                    if not ok or moving and not fast:
                        old[where] = len(pairs)
                        pairs.append((a, b, not ok and moving and "ball" not in (p["kind"], q["kind"])))
            if old[where] is not None:
                soft = (p.get("soft") or q.get("soft")) and "ball" in (p["kind"], q["kind"])
                places.append((pair, name, old[where], bool(soft)))
    found = compare_all(pairs)
    for pair, name, i, soft in places:
        vol, gap = found[i]
        if allowed(*pair):
            if vol > 50:
                k = next(k for k, (x, y, _) in enumerate(oks) if fnmatch(pair[0], x) and fnmatch(pair[1], y) or fnmatch(pair[1], x) and fnmatch(pair[0], y))
                excused[k] = max(excused.get(k, (0,)), (round(vol), pair, name))
        elif vol > SLIVER:
            hits.setdefault(pair, {"soft": soft, "poses": {}})["poses"][name] = round(vol, 1)
        elif gap is not None and gap < CLOSE:
            near[pair] = min(near.get(pair, 9), round(gap, 2))
    for (a, b), v in hits.items():
        line = f"{a} overlaps {b} by up to {max(v['poses'].values())} mm3: {', '.join(v['poses'])}"
        (notes if v["soft"] else bad).append(("squeeze: " if v["soft"] else "") + line)
    notes += [f"close: {a} to {b}, {d} mm" for (a, b), d in near.items()]
    notes += [f"an OK entry excuses {v} mm3 between parts that move apart: {a} / {b}, {q}" for v, (a, b), q in excused.values()]
    if only:
        print("\n".join(bad + notes) or "0 problems")
        return bool(bad)
    if not getattr(m, "ROBOT", False):
        notes += [f"OK entry never used: {o[0]} / {o[1]}" for i, o in enumerate(oks) if i not in used]

    for d in ("step", "print"):
        shutil.rmtree(cad / d, ignore_errors=True)
        (cad / d).mkdir()
    for name, pose in list(poses.items())[:None if steps else 1]:
        kids = []
        for p in parts:
            if name in p.get("poses", poses):
                s = Location() * place(p, pose)
                s.label = p["name"]
                s.color = Color("#7f9fb8" if p["kind"] == "printed" else "#f0c419" if p["kind"] == "ball" else "#9aa39e")
                kids.append(s)
        export_step(Compound(label=f"{folder.name} {name}", children=kids), str(cad / "step" / f"{slug(name)}.step"))

    bad += loose_inserts(parts)
    if not getattr(m, "ROBOT", False):
        first = next(iter(poses))
        bad += wrong_screws(parts) + empty_bearings([(p, place(p, poses[first])) for p in cut if first in p.get("poses", poses)])
        if sum(p["kind"] == "printed" for p in parts) > 1 and not any(p["kind"] == "bought" and re.search("screw|bolt", p["name"], re.I) for p in parts):
            bad.append("no screws or bolts in the model")
        bad += [f"nothing holds: {', '.join(g)}" for g in floating([(p, place(p, poses[first])) for p in cut if first in p.get("poses", poses)])]
    report, jobs = [], []
    for p in (p for p in parts if p["kind"] == "printed"):
        s = Rotation(*p.get("up", (0, 0, 0))) * p["solid"]
        b = s.bounding_box()
        s = Location((-b.center().X, -b.center().Y, -b.min.Z)) * s
        stl = cad / "print" / f"{slug(p['name'])}.stl"
        export_stl(s, str(stl), tolerance=0.05, angular_tolerance=0.2)
        size = [round(v, 1) for v in (b.size.X, b.size.Y, b.size.Z)]
        if any(v > w for v, w in zip(sorted(size[:2]) + size[2:], sorted(bed["bed_mm"][:2]) + bed["bed_mm"][2:])):
            bad.append(f"{p['name']}: {size} mm doesn't fit the {bed['name']}")
        area, tight = overhang(stl)
        if not tight:
            bad.append(f"{p['name']}: mesh has holes")
        report.append({"name": p["name"], "material": p["material"], "qty": p.get("qty", 1), "size_mm": size,
                       "overhang_mm2": round(area), "file": stl.name})
        jobs.append((p, stl, area > 100))
        if area > 100:
            notes.append(f"supports: {p['name']} has {area:.0f} mm2 of flat underside in the air")
    if not fast:
        with ThreadPoolExecutor(4) as pool:
            for r, got in zip(report, pool.map(slice_one, jobs)):
                r.update(got)
                if "error" in got:
                    bad.append(f"{r['name']}: slicing failed: {got['error']}")

    view = []
    for p in parts:
        v, t = p["solid"].tessellate(0.15, 0.35)
        view.append({"name": p["name"], "kind": p["kind"], "soft": bool(p.get("soft")), "color": p.get("color"), "moves": p.get("moves"), "poses": p.get("poses"),
                     "note": p.get("part") or p.get("material", ""),
                     "v": pack("f", [round(c, 2) for q in v for c in (q.X, q.Y, q.Z)]), "i": pack("I", [i for f in t for i in f])})
    (cad / "view.json").write_text(json.dumps({"parts": view, "poses": {k: {g: matrix(l) for g, l in v.items()} for k, v in poses.items()},
                                               "hits": [{"parts": k, "poses": list(v["poses"])} for k, v in hits.items() if not v["soft"]]}))
    done = [r for r in report if "grams" in r]
    total = {"printed_parts": sum(r["qty"] for r in report), "grams": round(sum(r["grams"] * r["qty"] for r in done)),
             "hours": round(sum(r["minutes"] * r["qty"] for r in done) / 60, 1)} if not fast else {}
    keep = cad / ("report_fast.json" if fast else "report.json")   # a quick run has no weights, so it leaves the full report alone
    keep.write_text(json.dumps({"printer": bed["name"], "total": total, "problems": bad, "notes": notes, "printed": report,
        "bought": [{k: p.get(k) for k in ("name", "part", "basis")} for p in parts if p["kind"] == "bought"]}, indent=1) + "\n")
    print(f"{len(parts)} parts, {len(poses)} poses", total or "(not sliced)")
    print("\n".join(notes))
    print("\n".join("PROBLEM " + b for b in bad) or "0 problems")
    return bool(bad)


if __name__ == "__main__":
    a = sys.argv[1:]
    only = a.pop(a.index("--only") + 1) if "--only" in a else None
    rest = [x for x in a if not x.startswith("--")]
    if len(rest) != 1:
        sys.exit(__doc__)
    sys.exit(main(Path(rest[0]).resolve(), "--fast" in a, only, "--steps" in a))
