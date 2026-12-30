#!/usr/bin/env python3
"""Work out one swerve module design's figures the same way for every design, and check them against the musts.

    python3 games/swerve-module/check_design.py teams/<TEAM>/swerve-module/designs/<design>
    python3 games/swerve-module/check_design.py --test

Reads design.json, writes figures.json. Exits 1 on a problem. Needs build123d.
All in mm and degrees. The origin is on the floor at the robot's outer corner; x and y point into the robot, z up.

{"layout": "name",
 "wheel": {"d": 60, "width": 25},
 "axis": [35, 35],                      steering axis from the two outside edges
 "cartridges": [5.23],                  UltraPlanetary cartridges, motor first
 "drive": [                             every stage after the gearbox, in order
   {"what": "belt", "ratio": 1, "side": "before"},          ratio 2 = half speed, twice the torque
   {"what": "bevel gears", "ratio": 2, "side": "after"}],   after = after drive has crossed the steering axis
 "steer": [                             every moving contact from servo to wheel fork, in order
   {"what": "spur gears", "ratio": 1, "radius": 22, "play": 0.2}],
                                        ratio = driven turns per driver turn (2 = twice as fast)
                                        radius = pitch radius of the driven part; play = backlash in mm, 0.2 or more
 "sensor": {"wheel_turns": 1, "centring": 0.25, "stages": []},
                                        wheel_turns = wheel turns per turn of the sensed part; stages as in "steer"
 "belts": [{"length": 160, "teeth": [20, 40], "centre": 50}],
 "parts": [ ... solids ... ],
 "pieces": [{"what": "fork", "kind": "printed", "qty": 1, "grams": 40},
            {"what": "drive bearing", "kind": "bought", "part": "608-2RS", "qty": 2}],
 "steps": ["press the bearing into the plate", ...]}

Each solid: name, group, shape, at (its centre), and rot and ok_with if needed.
  box: size [x, y, z]    cyl: d, len, axis    tube: as cyl plus hole    hex: flats, len, axis
  group: motor, servo, sensor, magnet, wheel, bearing, shaft, gear, belt, printed, plug, fastener
  "steers": true for everything that turns with the wheel. Draw it with the wheel pointing along x.
  ok_with: {"other part or group": "why they may overlap"}, for real joints only.
kind is printed, bought, fastener or insert. part is its line in allowed_parts.csv.
"""
import csv, json, math, sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from build123d import Location, RegularPolygon, Rotation, extrude
from layout import allowed, solid as basic, turn

TRUE = {3: 84 / 29, 4: 76 / 21, 5: 68 / 13}
AX = {"x": Rotation(0, 90, 0), "y": Rotation(90, 0, 0), "z": Rotation(0, 0, 0)}


def solid(p):
    if p["shape"] != "hex":
        return basic(p)
    s = extrude(RegularPolygon(p["flats"] / 2, 6, major_radius=False), p["len"] / 2, both=True)
    return Location(p["at"]) * turn(p.get("rot", (0, 0, 0))) * AX[p.get("axis", "z")] * s


def product(xs):
    return math.prod(xs) if xs else 1


def play(stages):
    """Play at the last driven part, in degrees: each contact's own, times what follows it."""
    return sum(math.degrees(max(s["play"], 0.2) / s["radius"]) * product([t["ratio"] for t in stages[i + 1:]])
               for i, s in enumerate(stages))


def belt_centre(length, a, b):
    """Centre distance for a 2 mm pitch belt round a and b teeth."""
    ra, rb = a / math.pi, b / math.pi
    lo, hi = abs(ra - rb) + 0.01, length
    for _ in range(60):
        c = (lo + hi) / 2
        g = math.asin((rb - ra) / c)
        if 2 * c * math.cos(g) + math.pi * (ra + rb) + 2 * g * (rb - ra) < length:
            lo = c
        else:
            hi = c
    return lo


def reach(p, s, axis):
    """How far a steered part gets from the steering axis."""
    if p["shape"] in ("cyl", "tube") and p.get("axis", "z") == "z" and not any(p.get("rot", (0, 0, 0))):
        return math.dist(p["at"][:2], axis) + p["d"] / 2
    b = s.bounding_box()
    return max(math.dist((x, y), axis) for x in (b.min.X, b.max.X) for y in (b.min.Y, b.max.Y))


def check(c, listed=None):
    bad, warn, f = [], [], {}
    w, ax = c["wheel"], c["axis"]
    r = w["d"] / 2000

    # drive: speed on tiles, and how hard drive torque twists the steering
    cart = [min(TRUE.values(), key=lambda t: abs(t - x)) for x in c["cartridges"]]
    bad += [f"{x} is not an UltraPlanetary cartridge" for x, t in zip(c["cartridges"], cart) if abs(x - t) > 0.4]
    if len(set(cart)) < len(cart):
        warn.append("uses two cartridges of one kind; the kit has one of each")
    bad += [f"drive stage {s['what']}: side must be before or after" for s in c["drive"] if s["side"] not in ("before", "after")]
    f["gearing"] = product(cart) * product([s["ratio"] for s in c["drive"]])
    f["k"] = k = product([s["ratio"] for s in c["drive"] if s["side"] == "after"])
    f["speed_mps"] = v = 6000 * 0.8 / f["gearing"] / 60 * math.pi * 2 * r
    if not 1.35 <= v <= 2.2:
        bad.append(f"D2: {v:.2f} m/s on tiles, wanted 1.35 to 2.2")

    # steering: ratio, time, play, reading
    f["n"] = n = product([s["ratio"] for s in c["steer"]])
    if not 0.99 <= n <= 2.01:
        bad.append(f"steering ratio 1:{n:.2f}, allowed 1:1 to 1:2")

    def t90(torque):
        left = 1 - n * torque / 0.833
        return 0.04 + 88 / (372 * n * left) if left > 0 else None
    f["t90_idle_s"], f["t90_driving_s"] = t90(0.19), t90(0.19 + (6.47 * r + 0.08) / (0.85 * k))
    if not f["t90_idle_s"] or f["t90_idle_s"] > 0.36:
        bad.append(f"D12: 90 degrees with the drive idle takes {f['t90_idle_s']}, wanted 0.36 s or less")
    f["holds_full_push"] = k >= 1.15 * n
    f["design_play_deg"] = d = play(c["steer"])
    if d > 2:
        bad.append(f"D5: the design adds {d:.2f} degrees of play, allowed 2")
    s = c["sensor"]
    m, sp = s["wheel_turns"], play(s["stages"])
    f["reading_deg"] = read = math.sqrt(m * m * (1 + (0.5 if s["centring"] <= 0.25 else 2) ** 2 + 0.18) + sp * sp)
    if read > 2:
        bad.append(f"D4: reading error {read:.2f} degrees, allowed 2")
    if abs(m - round(m)) > 1e-6 and abs(1 / m - round(1 / m)) > 1e-6 or m > 1:
        bad.append(f"D4: the sensed part turns once per {m} wheel turns, so one reading fits more than one wheel angle")
    if abs(m - 1) > 1e-6 and m < 1:
        bad.append(f"D4: the sensed part turns {1 / m:.2f} times per wheel turn, so a reading fits more than one wheel angle")
    f["pointing_error_deg"] = read + (d + 1.5 * n) / 2
    for b in c["belts"]:
        want = belt_centre(b["length"], *b["teeth"])
        if b["length"] not in (160, 200):
            bad.append(f"B4: a {b['length']} mm belt; allowed 160 or 200")
        if abs(b["centre"] - want) > 1.5:
            bad.append(f"B4: {b['length']} belt on {b['teeth']} teeth wants centres of {want:.1f}, not {b['centre']}")

    # the solids
    P = c["parts"]
    names = [p["name"] for p in P]
    bad += [f"two parts named {x}" for x in {x for x in names if names.count(x) > 1}]
    groups = [p["group"] for p in P]
    bad += [f"no {g} among the solids" for g in ("motor", "servo", "sensor", "magnet", "wheel", "bearing", "shaft", "printed") if g not in groups]
    if groups.count("plug") < 3:
        bad.append("needs a plug solid for the motor, the servo lead and the sensor (15 straight out)")
    for p in P:
        if p["group"] == "motor" and (p["shape"] != "hex" or p["len"] < 90 + 10 * len(cart) or p["flats"] < 38):
            bad.append(f"motor must be a hex, 38 across flats and {90 + 10 * len(cart)} long")
        if p["group"] == "servo" and (p["shape"] != "box" or any(a < b for a, b in zip(sorted(p["size"]), (19, 38, 40)))):
            bad.append("servo box is smaller than an MG995 (20 x 40 x 43 or so)")
        if p["group"] == "wheel" and (p["shape"] not in ("cyl", "tube") or p["d"] != w["d"] or p["len"] != w["width"] or abs(p["at"][2] - w["d"] / 2) > 0.1
                                      or math.dist(p["at"][:2], ax) > 1 or not p.get("steers")):
            bad.append("D1, D2: the wheel solid must match the wheel, stand on the floor, sit on the steering axis and steer")
    S = [(p, solid(p)) for p in P]
    box = {p["name"]: s.bounding_box() for p, s in S}
    lo, hi = [], []
    for p, s in S:
        b = box[p["name"]]
        if p.get("steers"):
            R = reach(p, s, ax)
            lo += [ax[0] - R, ax[1] - R]
            hi += [ax[0] + R, ax[1] + R]
        else:
            lo += [b.min.X, b.min.Y]
            hi += [b.max.X, b.max.Y]
    f["outside_corner_mm"] = max(0, -min(lo))
    f["square_mm"] = max(hi)
    if min(lo) < -0.05:
        bad.append(f"S4: something sticks {-min(lo):.1f} outside the robot's edges")
    if max(hi) > 100.05:
        bad.append(f"S4: needs a {max(hi):.1f} mm square, allowed 100")
    sweep = math.hypot(w["d"], w["width"]) / 2
    f["wheel_sweep_r_mm"], f["wheel_edge_gap_mm"] = sweep, min(ax) - sweep
    if abs(ax[0] - ax[1]) > 0.5:
        bad.append(f"S9: steering axis is {ax[0]} and {ax[1]} from the edges")
    # the wheel has to be the thing in the outer corner
    f["height_mm"] = max(b.max.Z for b in box.values())
    if f["height_mm"] > 155:
        warn.append(f"S8: {f['height_mm']:.0f} high, wanted about 150")
    f["floor_gap_mm"] = min((box[p["name"]].min.Z for p, _ in S if p["group"] != "wheel"), default=0)
    if f["floor_gap_mm"] < 9.95:
        bad.append(f"S6: {f['floor_gap_mm']:.1f} above the floor, wanted 10")

    # clashes with the module turned every 3 degrees
    hits, near = {}, (99, "")
    def ring(p):
        """Nearest and farthest a part's box gets to the steering axis."""
        b = box[p["name"]]
        d = [max(l - x, 0, x - h) for l, x, h in ((b.min.X, ax[0], b.max.X), (b.min.Y, ax[1], b.max.Y))]
        return math.hypot(*d), max(math.dist((x, y), ax) for x in (b.min.X, b.max.X) for y in (b.min.Y, b.max.Y))
    rings = [ring(p) for p in P]
    fixed = [s.bounding_box() for _, s in S]
    pairs = []
    for i, j in combinations(range(len(S)), 2):
        p, q, u, v = P[i], P[j], fixed[i], fixed[j]
        same = bool(p.get("steers")) == bool(q.get("steers"))
        far = max(u.min.Z - v.max.Z, v.min.Z - u.max.Z)
        if not same:
            far = max(far, rings[i][0] - rings[j][1], rings[j][0] - rings[i][1])
        if far <= (0 if same else 2) and not allowed(p, q):
            pairs.append((i, j, same))
    turning = {k for i, j, same in pairs if not same for k in (i, j) if P[k].get("steers")}
    for deg in range(0, 360, 3):
        T = Location((*ax, 0)) * Rotation(0, 0, deg) * Location((-ax[0], -ax[1], 0))
        now = {k: T * S[k][1] for k in turning} if deg else {}
        bb = {k: s.bounding_box() for k, s in now.items()}
        for i, j, same in pairs:
            if same and deg:
                continue
            p, q = P[i], P[j]
            a, b = now.get(i, S[i][1]), now.get(j, S[j][1])
            u, v = bb.get(i, fixed[i]), bb.get(j, fixed[j])
            gap = max(max(getattr(u.min, e) - getattr(v.max, e), getattr(v.min, e) - getattr(u.max, e)) for e in "XYZ")
            if gap > (0 if same or deg % 15 else 2):  # the closest gap is only measured every 15 degrees
                continue
            both = a & b
            vol = sum(x.volume for x in both.solids()) if both else 0
            if vol > 5:
                key = (p["name"], q["name"])
                if vol > hits.get(key, (0, 0))[0]:
                    hits[key] = (vol, deg)
            elif not same and deg % 15 == 0 and gap < near[0]:  # the boxes' gap is never more than the real one
                near = min(near, (a.distance_to(b), f"{p['name']} and {q['name']} at {deg}"))
    bad += [f"{a} overlaps {b} by {v:.0f} cubic mm" + (f", worst with the wheel at {g}" if g else "") for (a, b), (v, g) in hits.items()]
    f["closest_moving_gap_mm"] = near[0]
    if near[0] < 1:
        warn.append(f"only {near[0]:.2f} mm between {near[1]} degrees")

    # counts
    pc = c["pieces"]
    f["printed_pieces"] = sum(x["qty"] for x in pc if x["kind"] == "printed")
    f["bought_pieces"] = sum(x["qty"] for x in pc if x["kind"] != "printed")
    f["bought_lines"] = len({x.get("part") for x in pc if x["kind"] != "printed"})
    f["filament_g"] = sum(x["qty"] * x["grams"] for x in pc if x["kind"] == "printed")
    f["steps"] = len(c["steps"])
    if f["steps"] < f["printed_pieces"] + f["bought_pieces"]:
        bad.append(f"{f['steps']} build steps for {f['printed_pieces'] + f['bought_pieces']} pieces: list one step for each part placed, screw driven, insert set, cut and solder job")
    if listed is not None:
        for x in pc:
            if x["kind"] != "printed" and x.get("part") not in listed:
                (warn if x.get("reason") else bad).append(f"{x['what']}: {x.get('part')} is not in allowed_parts.csv")
    return bad, warn, f


def example():
    """A bare arrangement that only has to pass the arithmetic, not a design."""
    return {"layout": "test", "wheel": {"d": 60, "width": 25}, "axis": [33, 33], "cartridges": [5.23],
            "drive": [{"what": "a", "ratio": 2, "side": "after"}], "steer": [{"what": "b", "ratio": 1, "radius": 22, "play": 0.2}],
            "sensor": {"wheel_turns": 1, "centring": 0.25, "stages": []}, "belts": [{"length": 160, "teeth": [20, 40], "centre": 49.6}],
            "parts": [{"name": "wheel", "group": "wheel", "shape": "cyl", "d": 60, "len": 25, "axis": "y", "at": [33, 33, 30], "steers": True},
                      {"name": "motor", "group": "motor", "shape": "hex", "flats": 38, "len": 100, "at": [78, 78, 80]},
                      {"name": "servo", "group": "servo", "shape": "box", "size": [40, 20, 43], "at": [30, 30, 100]}]
                     + [{"name": g, "group": g, "shape": "box", "size": [4, 4, 4], "at": [10 + 8 * i, 5, 140]}
                        for i, g in enumerate(("sensor", "magnet", "bearing", "shaft", "printed"))]
                     + [{"name": f"plug {i}", "group": "plug", "shape": "box", "size": [5, 5, 15], "at": [10 + 9 * i, 20, 140]} for i in range(3)],
            "pieces": [{"what": "x", "kind": "printed", "qty": 1, "grams": 5}], "steps": ["place x"]}


def test():
    import copy
    ok = True

    def case(name, change, want):
        nonlocal ok
        c = copy.deepcopy(example())
        change(c)
        bad, _, f = check(c)
        good = (not bad) if want is None else any(want in b for b in bad)
        ok &= good
        print("ok  " if good else "FAIL", name, "" if good else bad)
        return f
    f = case("example passes", lambda c: None, None)
    # by hand: 5.2308 x 2 = 10.46; 6000 x 0.8 / 10.46 / 60 x pi x 0.06 = 1.441; T = 0.19 + 0.2741 / 1.7 = 0.3512, t = 0.04 + 88 / (372 x 0.5784) = 0.449
    for key, want in (("speed_mps", 1.441), ("t90_driving_s", 0.449), ("t90_idle_s", 0.346), ("design_play_deg", 0.521), ("reading_deg", 1.196), ("wheel_sweep_r_mm", 32.5)):
        good = abs(f[key] - want) < 0.002
        ok &= good
        print("ok  " if good else "FAIL", key, round(f[key], 3), "by hand", want)
    case("too slow", lambda c: c["drive"][0].update(ratio=4), "D2")
    case("steering too fast", lambda c: c["steer"][0].update(ratio=2.5), "steering ratio")
    case("sloppy", lambda c: c["steer"][0].update(play=1), "D5")
    case("sensor geared up", lambda c: c["sensor"].update(wheel_turns=0.5), "one wheel angle")
    case("sensor geared down", lambda c: c["sensor"].update(wheel_turns=2), "D4")
    case("axis off the diagonal", lambda c: c.update(axis=[33, 36]), "S9")
    case("wheel over the edge", lambda c: (c.update(axis=[30, 30]), c["parts"][0].update(at=[30, 30, 30])), "outside")
    case("motor too far in", lambda c: c["parts"][1].update(at=[85, 78, 80]), "S4")
    case("motor in the wheel's way only when turned", lambda c: c["parts"][1].update(at=[78, 40, 66], len=100), "overlaps")
    case("corner that clips only between 15 degree steps", lambda c: (c["parts"].append({"name": "arm", "group": "printed", "shape": "box", "size": [40, 2, 4], "at": [33, 33, 65], "steers": True}),
         c["parts"].append({"name": "post", "group": "printed", "shape": "box", "size": [2, 2, 4], "at": [33 + 19 * math.cos(math.radians(22)), 33 + 19 * math.sin(math.radians(22)), 65]})), "arm overlaps post")
    case("belt that doesn't fit", lambda c: c["belts"][0].update(centre=55), "B4")
    case("low part", lambda c: c["parts"][1].update(at=[78, 78, 55]), "S6")
    case("lost steps", lambda c: c.update(steps=[]), "build steps")
    return not ok


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        sys.exit(test())
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = Path(sys.argv[1]).resolve()
    listed = {r["part"] for r in csv.DictReader(open(folder.parents[1] / "allowed_parts.csv"))}
    bad, warn, f = check(json.loads((folder / "design.json").read_text()), listed)
    f = {k: round(v, 3) if isinstance(v, float) else v for k, v in f.items()}
    (folder / "figures.json").write_text(json.dumps({"figures": f, "problems": bad, "warnings": warn}, indent=1) + "\n")
    print("\n".join(f"{k}: {v}" for k, v in f.items()))
    print("\n".join("warning: " + x for x in warn))
    print("\n".join(bad) or "0 problems")
    sys.exit(bool(bad))
