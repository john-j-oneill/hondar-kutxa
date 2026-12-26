#!/usr/bin/env python3
"""Join a robot's modules into one CAD model and check it. Format: pipeline/robot-format.md.

    python3 scripts/robot.py teams/<TEAM>/<GAME>/designs/<concept>/robot [--fast] [--only TEXT]

Runs scripts/cad.py's checks between modules, then writes size, mass, balance and parts list.
Exits 1 on a problem. Run scripts/cad.py on each module first: overlaps inside one aren't repeated here.
"""
import csv, json, re, sys
from fnmatch import fnmatch
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
MM = 25.4
STEEL = 7.85     # g/cm3, for bought parts with no known mass
depth = 0
CUT_HERE = []     # what other modules cut from or add to the module now being checked, by its own part names


def read(folder, name, spec):
    """One module's CAD, or None if it isn't written yet."""
    import cad
    f = (folder / spec["path"]).resolve()
    if not (f / "model.py").exists():
        print(f"no CAD yet for {name}", file=sys.stderr)
        return None
    return cad.load(f / "model.py")


def dropped(p, spec):
    return p.get("stand_in") or any(fnmatch(p["name"], d) for d in spec.get("drop", []))


def change(solid, name, edits):
    """Apply the cuts and adds that modules ask for on another module's part."""
    done = False
    for how, part, tool, _ in edits:
        if part == name:
            solid = solid - tool if how == "cut" else solid + tool
            done = True
    if done and len(solid.solids()) == 1:
        solid = solid.solids()[0]
    return solid, done


def edits_of(m):
    return [("add", *e) for e in getattr(m, "ADDS", [])] + [("cut", *e) for e in getattr(m, "CUTS", [])]


def neighbours(file, *names, cuts=(), adds=()):
    """Other modules' parts as stand-ins, for use in robot/<module>/cad/model.py. They are left out of the whole robot."""
    global depth
    if depth:
        return []
    folder = Path(file).resolve().parents[2]
    spec, out = json.loads((folder / "robot.json").read_text()), []
    depth += 1
    try:
        for n in names:
            m = read(folder, n, spec["modules"][n])
            if not m:
                continue
            mine = next((k for k, s in spec["modules"].items() if (folder / s["path"]).resolve() == Path(file).resolve().parent), None)
            CUT_HERE.extend((how, part.split(": ", 1)[1], tool, why) for how, part, tool, why in edits_of(m) if part.startswith(f"{mine}: "))
            rest = m.POSES[spec["modules"][n]["rest"]]
            for p in m.PARTS:
                if p["kind"] in ("ball", "field") or dropped(p, spec["modules"][n]) or spec["modules"][n]["rest"] not in p.get("poses", m.POSES):
                    continue
                s = rest[p["moves"]] * p["solid"] if p.get("moves") in rest else p["solid"]
                s, _ = change(s, f"{n}: {p['name']}", [("add", *e) for e in adds] + [("cut", *e) for e in cuts])
                out.append({"name": f"{n}: {p['name']}", "kind": "field", "solid": s, "stand_in": True})
    finally:
        depth -= 1
    return out


def build(folder):
    """PARTS, POSES, OK of the whole robot, and problems found while joining."""
    global depth
    spec = json.loads((folder / "robot.json").read_text())
    depth += 1
    try:
        mods = {n: read(folder, n, s) for n, s in spec["modules"].items()}
    finally:
        depth -= 1
    mods = {n: m for n, m in mods.items() if m}
    edits = [e for m in mods.values() for e in edits_of(m)]
    parts, oks, bad = [], [tuple(o) for o in spec.get("ok", [])], []
    poses = {k: {} for k in spec["poses"]}
    for n, m in mods.items():
        use = {k: v.get(n, spec["modules"][n]["rest"]) for k, v in spec["poses"].items()}
        bad += [f"pose {k}: {n} has no pose {u}" for k, u in use.items() if u not in m.POSES]
        if bad:
            continue
        for k, u in use.items():
            poses[k] |= {f"{n}: {g}": loc for g, loc in m.POSES[u].items()}
        far = lambda x: any(x.startswith(f"{o}: ") for o in mods)
        ball = [p["name"] for p in m.PARTS if p["kind"] == "ball"]
        for a, b, why in getattr(m, "OK", []):
            if (far(a) or far(b)) and any(fnmatch(x, y) for x in ball for y in (a, b)):
                continue   # a stand-in doesn't move, so a module may excuse a ball that meets one; the robot may not
            oks.append((a if far(a) else f"{n}: {a}", b if far(b) else f"{n}: {b}", why))
        for p in m.PARTS:
            if dropped(p, spec["modules"][n]):
                continue
            q = p | {"name": f"{n}: {p['name']}", "module": n}
            if p.get("moves"):
                q["moves"] = f"{n}: {p['moves']}"
            if "poses" in p:
                q["poses"] = [k for k, u in use.items() if u in p["poses"]]
                if not q["poses"]:
                    if p["kind"] == "printed":
                        bad.append(f"{q['name']}: shown in no robot pose; add one, or list it in the module's drop")
                    continue
            q["solid"], q["changed"] = change(p["solid"], q["name"], edits)
            parts.append(q)
    names = {p["name"] for p in parts}
    bad += [f"{how} for {part}, which is no part of the robot" for how, part, _, _ in edits if part not in names]
    used = {p["moves"] for p in parts if p.get("moves")}
    return parts, {k: {g: l for g, l in v.items() if g in used} for k, v in poses.items()}, oks, bad


def starts(text, number):
    """True if a part's text starts with this part number, so 'REV-41-1347 (in the REV-41-1600 box)' is not a 1600."""
    return re.match(rf"{re.escape(number)}(?![\w-])", text)


def limits(folder):
    game = LAB / "games" / folder.parents[2].name
    facts = {r["id"]: r.get("value") for f in (game / "facts").glob("*.jsonl")
             for r in map(json.loads, filter(str.strip, f.read_text().splitlines())) if "id" in r}
    lim = json.loads((game / "limits.json").read_text())
    return {k: [facts.get(i, i) for i in lim[k]] for k in ("start_in", "max_in")}


def figures(folder, m):
    import cad
    spec, bad = json.loads((folder / "robot.json").read_text()), []
    own = [p for p in m.PARTS if p["kind"] in ("printed", "bought")]
    report = json.loads(max((folder / "cad").glob("report*.json"), key=lambda f: f.stat().st_mtime).read_text())   # the run just done, full or --fast

    # size in every pose
    lim, sizes = limits(folder), {}
    for name, pose in m.POSES.items():
        b = [cad.place(p, pose).bounding_box() for p in own if name in p.get("poses", m.POSES)]
        lo, hi = ([f(getattr(getattr(x, e), i) for x in b) for i in "XYZ"] for f, e in ((min, "min"), (max, "max")))
        s = [(h - l) / MM for l, h in zip(lo, hi)]
        sizes[name] = [round(v, 2) for v in s]
        kind = "start_in" if name in spec["start"] else "max_in"
        if any(a > c for a, c in zip(sorted(s[:2]) + s[2:], sorted(lim[kind][:2]) + lim[kind][2:])):
            bad.append(f"{name}: {sizes[name]} in is over the {lim[kind]} in limit")

    # mass, balance and parts at the first pose: a stretched band is drawn once per pose
    one = next(iter(m.POSES))
    own = [p for p in own if one in p.get("poses", m.POSES)]
    known = {}
    for r in csv.DictReader((LAB / "inventory/dimensions.csv").open()):
        if r["mass_g"]:
            known.setdefault(r["part_number"], float(r["mass_g"]))
    printed = {r["name"]: r.get("grams") for r in report["printed"]}
    total, at, guessed, first = 0.0, [0.0] * 3, [], next(iter(m.POSES.values()))
    for p in own:
        if p["kind"] == "printed":
            g = printed.get(p["name"]) or p["solid"].volume / 1000 * 0.6   # 0.6: rough, only with --fast
        elif p.get("mass_g"):
            g = p["mass_g"]
        else:
            g = next((v for k, v in known.items() if starts(p["part"], k)), None)
            if g is None:
                g = p["solid"].volume / 1000 * STEEL
                guessed.append((round(g), p["name"]))
        c = cad.place(p, first).bounding_box().center() if p["kind"] == "bought" else cad.place(p, first).center()
        total += g
        at = [a + g * v for a, v in zip(at, (c.X, c.Y, c.Z))]
    at = [round(a / total, 1) for a in at]
    wheels = [p["solid"].bounding_box() for p in own if any(fnmatch(p["name"], w) for w in spec["wheels"])]
    tip = {}
    if wheels:
        x, y = [b.center().X for b in wheels], [b.center().Y for b in wheels]
        for k, d in (("front", max(y) - at[1]), ("back", at[1] - min(y)), ("right", max(x) - at[0]), ("left", at[0] - min(x))):
            tip[k] = round(d / at[2], 2)
            if d <= 0:
                bad.append(f"balance: the mass sits {-d:.0f} mm outside the wheels, {k}")
    else:
        bad.append("no part matches the wheels list")

    # parts list
    prices = {r["part_number"]: r for r in csv.DictReader((folder.parents[2] / "prices.csv").open())}
    rows = {}
    for p in own:
        if p["kind"] == "bought":
            r = rows.setdefault(p["part"], {"part": p["part"], "pieces": 0, "stock": 0.0})
            r["pieces"] += 1
            r["stock"] += p.get("uses", 1)
    unpriced = []
    for r in rows.values():
        k = next((k for k in prices if starts(r["part"], re.sub(r"-PK[0-9]+$", "", k))), None)
        r["price"], r["pack"] = (prices[k]["unit_price_usd"], float(prices[k]["pack_qty"] or 1)) if k else ("", 1)
        r["listing"] = k or ""
    packs = {}
    for r in rows.values():
        if r["price"]:
            packs[r["listing"]] = packs.get(r["listing"], 0) + r["stock"] / r["pack"]
        else:
            unpriced.append(r["part"])
    have = folder.parents[3] / "parts.csv"             # what the team owns is not bought
    for r in csv.DictReader(have.open()) if have.exists() else []:
        k = r["part_number"]
        if k in packs:
            packs[k] = max(0, packs[k] - float(r["qty"] or 0) / float(prices[k]["pack_qty"] or 1))
    buy = {k: -int(-round(v, 6) // 1) for k, v in packs.items()}
    apart = {k for k in buy if any(re.match(x, k) for x in spec.get("apart", []))}
    cost, other = (sum(float(prices[k]["unit_price_usd"]) * n for k, n in buy.items() if (k in apart) == w) for w in (False, True))
    grams = {}
    for r in report["printed"]:
        grams[r["material"]] = grams.get(r["material"], 0) + (r.get("grams") or 0) * r["qty"]
    fil = {}
    for mat, g in grams.items():
        k = next((k for k in prices if re.fullmatch(rf"fil(ament)?-{mat}", k, re.I)), None)
        fil[mat] = {"grams": round(g), "usd": round(g / 1000 * float(prices[k]["unit_price_usd"]), 2) if k else None}
    with (folder / "bom.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["part", "pieces", "listing", "price_usd", "pack_qty", "packs_to_buy"])
        for r in sorted(rows.values(), key=lambda r: r["part"]):
            w.writerow([r["part"], r["pieces"], r["listing"], r["price"], r["pack"] if r["price"] else "", buy.get(r["listing"], "")])

    motors = {k: sum(r["pieces"] for r in rows.values() if re.match(v, r["part"])) for k, v in spec.get("count", {}).items()}
    out = {"size_in": sizes, "limits_in": lim, "mass_kg": round(total / 1000, 2), "centre_of_mass_mm": at, "tips_at_g": tip,
           "mass_guessed_from_steel": sorted(guessed, reverse=True)[:12], "count": motors,
           "parts_usd": round(cost, 2), "outside_budget_usd": round(other, 2), "unpriced": unpriced, "filament": fil, "problems": bad}
    (folder / "figures.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k not in ("size_in", "problems")}, indent=1))
    print("largest", max(sizes.values()), "in")
    print("\n".join("PROBLEM " + b for b in bad) or "figures: 0 problems")
    return bool(bad)


if __name__ == "__main__":
    import types
    import cad
    import robot   # the same copy that module files import from
    a = sys.argv[1:]
    only = a.pop(a.index("--only") + 1) if "--only" in a else None
    rest = [x for x in a if not x.startswith("--")]
    if len(rest) != 1:
        sys.exit(__doc__)
    folder = Path(rest[0]).resolve()
    m = types.SimpleNamespace(ROBOT=True)
    m.PARTS, m.POSES, m.OK, bad = robot.build(folder)
    if bad:
        sys.exit("\n".join("PROBLEM " + b for b in bad))
    (folder / "cad").mkdir(exist_ok=True)
    wrong = cad.main(folder, "--fast" in a, only, False, m)
    if not only:
        wrong = figures(folder, m) or wrong
    sys.exit(wrong)
