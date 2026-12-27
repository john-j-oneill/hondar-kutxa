#!/usr/bin/env python3
"""Can a launcher really give a game piece the speed and angle its flight.json asks for? Knows nothing about any game.

    python3 scripts/launch.py teams/<TEAM>/<GAME>/designs/<concept> teams/<TEAM>/<GAME>/flight_shared.json
    python3 scripts/launch.py --test

It works out the squeeze from where the parts are, so give real positions, not a squeeze. Needed for every shot in flight.json with a
speed above 0. launch.json, in the concept's folder, in inches: x to the right, y toward the target, z up from the floor.

{"launchers": [{"name": "..", "shots": ["names from flight.json"],
  "path": [[x, y, z], ..],            the piece's centre, from first touching a wheel to leaving the robot. The last two points give its direction
  "wheels": [{"name": "..", "centre": [x, y, z], "axis": [1, 0, 0], "diameter_in": 3.54, "width_in": 1, "rpm": -2400}],
  "backing": [{"name": "hood", "points": [[x, y, z], ..]}],     the face the piece touches, as points along it: every 5 degrees on a curve
  "friction": {..}, "press_n": {..}}]}      wheel on piece; and how hard each wheel presses on it, in newtons

friction and press_n are {"value"} or {"low", "mid", "high"}, with "status" and "source" or "why", as in flight_shared.json.
rpm is positive if the wheel turns the way your right hand's fingers curl with the thumb along axis: with axis [1, 0, 0], a negative rpm
moves the wheel's top toward the target. Leave backing as [] if wheels press from both sides.
A launcher with no wheels (a catapult, a spring) is {"name", "shots", "other": "what gives it that speed, with the sums"}: not checked here.

Not covered: spin-up between shots, bounce, heat, and whether the motor holds that rpm.
Exits 1 if nothing squeezes the piece, a wheel pushes it the wrong way, or it can't reach the speed, angle or height in flight.json.
"""
import json, math, sys
from pathlib import Path
import numpy as np

STEP = 0.02                 # inches between the places checked along the path
OPPOSITE = -0.85            # two contacts hold a piece if they are within about 30 degrees of facing each other
STRAY, ANGLE, HEIGHT = 25, 3, 0.25      # most the wheel's push may stray from the path, and flight.json from the launcher: degrees, degrees, inches
G, M = 386.09, 0.0254       # in/s2; metres in an inch


def level(p, c="mid"):
    return p["value"] if "value" in p else p[c]


def unit(v):
    return v / (np.linalg.norm(v) or 1)


def between(a, b):
    return math.degrees(math.acos(max(-1, min(1, float(np.dot(unit(a), unit(b)))))))


def walk(points):
    """Even steps along a line of points: each place and the direction of travel there."""
    out = []
    for a, b in zip(points, points[1:]):
        n = max(1, math.ceil(np.linalg.norm(b - a) / STEP))
        out += [(a + (b - a) * i / n, unit(b - a), np.linalg.norm(b - a) / n) for i in range(n)]
    return out + [(points[-1], out[-1][1], 0)]


def to_wheel(p, w):
    """Distance from p to the nearest place on the wheel's tread, the direction to it, and how the tread moves there."""
    axis, c = unit(np.array(w["axis"], float)), p - np.array(w["centre"], float)
    along = float(c @ axis)
    out, r, half = c - along * axis, w["diameter_in"] / 2, w["width_in"] / 2
    away = out - r * unit(out) + (along - max(-half, min(half, along))) * axis      # beside the wheel, its edge is nearest
    inside = np.linalg.norm(out) < r
    return np.linalg.norm(away) * (-1 if inside else 1), -unit(out) if inside else -unit(away), np.cross(axis, unit(out)) * w["rpm"] * 2 * math.pi / 60 * r


def to_backing(p, b):
    best = None
    pts = [np.array(q, float) for q in b["points"]]
    for a, c in zip(pts, pts[1:]):
        d = c - a
        q = a + d * min(1, max(0, float((p - a) @ d) / float(d @ d)))
        if best is None or np.linalg.norm(p - q) < best[0]:
            best = np.linalg.norm(p - q), unit(q - p), np.zeros(3)
    return best


def study(L, piece):
    """What each size of piece meets on its way, and the problems that don't depend on the shot."""
    bad, small, large = [], *(level(piece["diameter_in"], c) for c in ("low", "high"))
    steps = walk([np.array(p, float) for p in L["path"]])
    held = 0.0
    gaps, tops, stray, driven, last = [], [], 0, 1, None
    for p, way, ds in steps:
        wheels = [to_wheel(p, w) for w in L["wheels"]]
        others = [t for b in L["backing"] if (t := to_backing(p, b))]
        pairs = [(a[0] + b[0], a, b) for i, a in enumerate(wheels) for b in wheels[i + 1:] + others if a[1] @ b[1] < OPPOSITE]
        if not pairs or min(q[0] for q in pairs) >= small:
            continue
        gap, a, b = min(pairs, key=lambda q: q[0])
        held += ds
        gaps.append(gap)
        push = (a[2] + b[2]) / 2                # against something that stands still, the piece rolls at half the wheel's speed
        tops.append(float(push @ way))
        stray = max(stray, between(a[2], way), between(b[2], way) if b[2].any() else 0)
        driven, last = max(driven, len({id(t) for q in pairs if q[0] < small for t in q[1:] if t[2].any()})), way
    if not gaps:
        best = math.sqrt(2 * level(L["friction"], "high") * G * sum(ds for *_, ds in steps))
        bad.append(f"nothing squeezes the {small:g} in piece: no wheel has another wheel or a backing facing it, closer than the piece is wide. "
                   f"Lying on the wheel by its own weight the whole way, it would reach at most {best:.0f} in/s")
        return bad, None
    if min(gaps) < small / 2:
        bad.append(f"the gap is {min(gaps):.2f} in at its tightest, less than half the piece: it can't get through")
    if stray > STRAY:
        bad.append(f"the wheel's surface moves {stray:.0f} degrees away from where the piece is going (most allowed: {STRAY})")
    print(f"squeeze: {small - max(gaps):.2f} to {large - min(gaps):.2f} in (smallest piece at the widest place, largest at the tightest), over {held:.2f} in of travel")
    if last is not None and (turn := between(last, steps[-1][1])) > 5:
        print(f"after the wheel lets go it still has to turn {turn:.0f} degrees: something must guide it")
    return bad, (held, max(tops), driven)


def main(folder, shared):
    S, flight = json.loads(Path(shared).read_text()), json.loads((Path(folder) / "flight.json").read_text())
    shots = {s["name"]: s for s in flight["shots"] if s["speed_in_s"] > 0}
    if not shots:
        print("no shot has a speed, so there's no launcher to check\n0 problems")
        return 0
    try:
        plan = json.loads((Path(folder) / "launch.json").read_text())["launchers"]
    except (OSError, ValueError, KeyError) as e:
        sys.exit(f"launch.json: {e!r}")
    bad = [f"no launcher for the shot '{n}'" for n in shots if not any(n in L["shots"] for L in plan)]
    for L in plan:
        print(f"\n## {L['name']}\n")
        if "other" in L:
            print(f"**NOT CHECKED**, no wheels: {L['other']}")
            continue
        if gone := [k for k in ("path", "wheels", "backing", "friction", "press_n") if k not in L]:
            sys.exit(f"{L['name']}: no {', '.join(gone)}")
        if len(L["path"]) < 2 or not L["wheels"] or any(len(b["points"]) < 2 for b in L["backing"]):
            sys.exit(f"{L['name']}: needs a wheel, and at least two points in the path and in each backing")
        for k in ("friction", "press_n"):
            p = L[k]
            if p.get("status") not in ("measured", "sourced", "assumed") or not p.get("why" if p["status"] == "assumed" else "source"):
                sys.exit(f"{L['name']}: {k} needs a status, and a source, or why it's assumed")
        done = {}
        for n in L["shots"]:
            if n not in shots:
                bad.append(f"{L['name']}: flight.json has no shot with a speed called '{n}'")
                continue
            s, who = shots[n], f"{L['name']}, {n}"
            piece = S["pieces"][s["piece"]]
            if s["piece"] not in done:
                found, done[s["piece"]] = study(L, piece)
                bad += [f"{L['name']}: {b}" for b in found]
            a, b = (np.array(p, float) for p in L["path"][-2:])
            way = b - a
            angle = math.degrees(math.atan2(way[2], way[1])) if abs(way[1]) + abs(way[2]) > 1e-9 else 0
            print(f"{n}: leaves at {angle:.0f} degrees from {b[2]:.2f} in up; flight.json says {s['angle_deg']:g} from {s['height_in']:g}")
            if abs(angle - s["angle_deg"]) > ANGLE:
                bad.append(f"{who}: the path leaves at {angle:.0f} degrees, not {s['angle_deg']:g}")
            if abs(b[2] - s["height_in"]) > HEIGHT:
                bad.append(f"{who}: the path leaves {b[2]:.2f} in up, not {s['height_in']:g}")
            if not done[s["piece"]]:
                continue
            length, top, driven = done[s["piece"]]
            v, m = s["speed_in_s"], level(piece["mass_g"]) / 1000
            need = m * (v * M) ** 2 / 2 / (length * M) / level(L["friction"]) / driven
            grip = [math.sqrt(2 * driven * level(L["friction"], c) * level(L["press_n"], c) * length * M / m) / M for c in ("low", "mid", "high")]
            print(f"  wheel speed gives up to {top:.0f} in/s and grip {grip[0]:.0f} / {grip[1]:.0f} / {grip[2]:.0f} (low / mid / high); the shot needs {v:g}. "
                  f"That takes a press of about {need:.1f} N")
            if top < v * 0.99:
                bad.append(f"{who}: at this rpm the piece reaches at most {top:.0f} in/s, not {v:g}. Against a fixed backing it goes half as fast as the wheel's edge")
            if grip[1] < v:
                bad.append(f"{who}: the wheel slips: pressing with {level(L['press_n']):g} N gives {grip[1]:.0f} in/s, and {v:g} takes about {need:.1f} N")
            elif grip[0] < v:
                print("  **LITTLE TO SPARE**: with the low friction and press it slips")
    print("\n" + ("\n".join("PROBLEM: " + b for b in bad) or "0 problems"))
    return bool(bad)


def test():
    """Launchers with a known answer. The hooded one has the sizes of a finished design whose CAD measured 13.9 and 6.3 mm of squeeze."""
    import contextlib, copy, io, tempfile
    out = []
    mm = lambda *v: [q / 25.4 for q in v]
    at = lambda deg, r: mm(0, -40 + r * math.cos(math.radians(deg)), 277 + r * math.sin(math.radians(deg)))
    known = lambda v: {"value": v, "status": "assumed", "why": "test"}
    piece = {"diameter_in": {"low": 67.3 / 25.4, "mid": 71.1 / 25.4, "high": 74.9 / 25.4, "status": "assumed", "why": "test"}, "mass_g": known(25)}
    arc = [at(d, 75.5) for d in range(234, 161, -2)]          # clockwise seen from +x: round the back of the wheel and up
    hood = {"name": "hooded", "shots": ["s"], "path": arc, "friction": known(0.8), "press_n": known(60), "backing": [{"name": "hood", "points": [at(d, 106) for d in range(234, 161, -2)]}],
            "wheels": [{"name": "w", "centre": mm(0, -40, 277), "axis": [1, 0, 0], "diameter_in": 90 / 25.4, "width_in": 1, "rpm": -2600}]}
    end, before = np.array(arc[-1]), np.array(arc[-2])
    shot = {"name": "s", "piece": "p", "speed_in_s": 220, "height_in": end[2], "angle_deg": math.degrees(math.atan2(*(end - before)[[2, 1]]))}

    def case(name, L, want, shot=shot):
        with tempfile.TemporaryDirectory() as t, contextlib.redirect_stdout(io.StringIO()) as said:
            for f, d in (("flight", {"shots": [shot]}), ("launch", {"launchers": [L]}), ("shared", {"pieces": {"p": piece}})):
                (Path(t) / f"{f}.json").write_text(json.dumps(d))
            failed = main(t, Path(t) / "shared.json")
        text = said.getvalue()
        ok = want in text and bool(failed) == ("PROBLEM" in want)
        out.append(ok)
        print(f"{'ok   ' if ok else 'FAIL '} {name}" + ("" if ok else f": wanted '{want}'\n{text}"))

    def but(**change):
        L = copy.deepcopy(hood)
        for k, v in change.items():
            L["wheels"][0].update({k: v}) if k in L["wheels"][0] else L.update({k: v})
        return L

    case("wheel and hood: passes", hood, "0 problems")
    case("wheel and hood: squeeze is 6.3 to 13.9 mm", hood, "squeeze: 0.25 to 0.55 in")
    case("no hood", but(backing=[]), "PROBLEM: hooded: nothing squeezes")
    case("hood further away than the smallest piece", but(backing=[{"name": "hood", "points": [at(d, 113) for d in range(234, 161, -2)]}]), "PROBLEM: hooded: nothing squeezes")
    case("wheel turning backwards", but(rpm=2600), "PROBLEM: hooded: the wheel's surface moves 1")
    case("half the wheel's speed isn't enough", but(rpm=-1500), "PROBLEM: hooded, s: at this rpm")
    case("pressed too lightly", but(press_n=known(2)), "PROBLEM: hooded, s: the wheel slips")
    case("wrong angle", hood, "PROBLEM: hooded, s: the path leaves at", {**shot, "angle_deg": 50})
    case("wrong height", hood, "PROBLEM: hooded, s: the path leaves", {**shot, "height_in": 5})
    case("a shot nobody launches", but(shots=[]), "PROBLEM: no launcher for")
    case("a catapult isn't checked, and says so", {"name": "arm", "shots": ["s"], "other": "spring"}, "NOT CHECKED")
    flat = lambda gap: {"name": "pair", "shots": ["s"], "path": [[0, -2, 10], [0, 2, 10]], "backing": [], "friction": known(0.8), "press_n": known(100),
                        "wheels": [{"name": n, "centre": [k * (2 + gap / 2), 0, 10], "axis": [0, 0, 1], "diameter_in": 4, "width_in": 1, "rpm": -k * 1100} for n, k in (("left", -1), ("right", 1))]}
    level_shot = {**shot, "height_in": 10, "angle_deg": 0}
    good = flat(2.3)
    case("two wheels, one each side: passes", good, "0 problems", level_shot)
    tight = copy.deepcopy(good)
    for w in tight["wheels"]:
        w["centre"][0] = math.copysign(2.225, w["centre"][0])
    case("two wheels nearly touching", tight, "PROBLEM: pair: the gap is", level_shot)
    resting = copy.deepcopy(tight)
    resting["path"] = [[0, 2.6, 10], [0, 6, 10]]
    beside = copy.deepcopy(hood)
    beside["wheels"] = [{**hood["wheels"][0], "name": str(k), "centre": mm(k * 26.5, -40, 277)} for k in (-1, 1)]
    case("piece running between two wheels side by side, under a hood: passes", beside, "0 problems")
    case("piece resting against two wheels it can't pass", resting, "PROBLEM: pair: nothing squeezes", level_shot)
    return not all(out)


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        sys.exit(test())
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
