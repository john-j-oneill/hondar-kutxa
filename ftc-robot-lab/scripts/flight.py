#!/usr/bin/env python3
"""Work out where a game piece goes while it's in the air: thrown, launched, dropped or passed. Knows nothing about any game.

    python3 scripts/flight.py teams/<TEAM>/<GAME>/designs/<concept>/flight.json teams/<TEAM>/<GAME>/flight_shared.json
    python3 scripts/flight.py --test

Gravity, air drag and lift from spin, in small time steps. Drag is always tried at its least, middle and most.

flight_shared.json, the same for every concept. Each number is {"value"} or {"low", "mid", "high"}, with "status" and
"source" or "why", as in match_model.py:
{"pieces": {"ball": {"diameter_in": .., "mass_g": .., "drag": .., "lift": ..}},      drag coefficient; lift may be left out
 "targets": {"goal": {
   "opening": [[x, z], [x, z]],         its two edges seen from the side, inches; z is height, x grows away from the robot
   "width_in": [[0, 20], [1, 20]],      opening's width at each share of the way from the first edge to the second
   "obstacles": [[[x, z], [x, z]]],     lines the piece must not touch on the way (may be left out)
   "wall_x": -40, "nearest_x": 5,       the robot must stay between these (may be left out)
   "basis": "fact ids, or read off a picture"}},
 "errors": {"speed_pct": .., "angle_deg": .., "heading_deg": .., "distance_in": ..}}    typical (1 sigma); low is the bad case

flight.json, one per concept:
{"shots": [{"name": "..", "piece": "ball", "target": "goal", "height_in": 12, "angle_deg": 65, "speed_in_s": 220,
   "ahead_in": 3, "behind_in": 15,      how far the robot reaches past the release point, toward the target and away
   "stands": [{"name": "..", "x": -36}, {"name": "against the wall", "x": -40, "distance_in": 0.5}]}]}

x is the release point. angle_deg is above horizontal; -90 with speed 0 is a drop. A shot counts only if the whole piece passes
through the opening without touching an edge. Not covered: bouncing out, and whether the mechanism really gives that speed.
Exits 1 if the planned speed misses, or the robot doesn't fit where it stands.
"""
import json, math, sys
import numpy as np

G, AIR, DT, N = 386.09, 1.2, 0.001, 400      # in/s2, kg/m3, s, tries per hit rate
CASES = ("least", "middle", "most")


def level(p, c="mid"):
    return p["value"] if "value" in p else p[c]


def ends(p):
    v = [p["value"]] if "value" in p else [p["low"], p["mid"], p["high"]]
    return min(v), level(p), max(v)


def per_inch(piece, case):
    """Drag and lift: acceleration = this x speed squared."""
    (_, D, _), m, c = (ends(piece[k]) for k in ("diameter_in", "mass_g", "drag"))
    mass, cd = {"least": (m[2], c[0]), "middle": (m[1], c[1]), "most": (m[0], c[2])}[case]
    k = 0.5 * AIR * math.pi / 4 * (D * 0.0254) ** 2 / (mass / 1000) * 0.0254     # 1/m to 1/in
    return D / 2, k * cd, k * (level(piece["lift"]) if "lift" in piece else 0)


def near(px, pz, a, b):
    """Distance from points to a line piece."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    t = np.clip(((px - a[0]) * dx + (pz - a[1]) * dz) / ((dx * dx + dz * dz) or 1), 0, 1)
    return np.hypot(px - a[0] - t * dx, pz - a[1] - t * dz)


def fly(v, angle, x, z, r, drag, lift, target, heading=0.0):
    """Arrays in, arrays out: goes in cleanly, where across the opening (0 to 1), entry angle, highest point."""
    v, angle, x, heading = np.broadcast_arrays(*(np.atleast_1d(np.asarray(q, float)) for q in (v, angle, x, heading)))
    start, x, z = x, x.copy(), np.full(v.shape, float(z))
    vx, vz = v * np.cos(np.radians(angle)), v * np.sin(np.radians(angle))
    a, b = map(np.array, target["opening"])
    L = math.dist(a, b)
    n = np.array([b[1] - a[1], a[0] - b[0]]) / L         # square to the opening, turned to face the robot, or up
    if n[0] > 1e-9 or (abs(n[0]) <= 1e-9 and n[1] < 0):
        n = -n
    side = (x - a[0]) * n[0] + (z - a[1]) * n[1]
    where, entry = np.full(v.shape, np.nan), np.full(v.shape, np.nan)
    clean, live, top = np.ones(v.shape, bool), np.ones(v.shape, bool), z.copy()
    for _ in range(int(6 / DT)):
        def pull(vx, vz):
            s = np.hypot(vx, vz)
            return -drag * s * vx - lift * s * vz, -G - drag * s * vz + lift * s * vx
        ax, az = pull(vx, vz)
        mx, mz = vx + ax * DT / 2, vz + az * DT / 2      # midpoint step
        ax, az = pull(mx, mz)
        x0, z0 = x, z
        x, z = np.where(live, x + mx * DT, x), np.where(live, z + mz * DT, z)
        vx, vz = vx + ax * DT, vz + az * DT
        top = np.where(np.isnan(where), np.maximum(top, z), top)
        new = (x - a[0]) * n[0] + (z - a[1]) * n[1]
        through = live & np.isnan(where) & (side > 0) & (new <= 0)
        if through.any():
            f = side / np.where(side == new, 1, side - new)
            t = ((x0 + f * (x - x0) - a[0]) * (b[0] - a[0]) + (z0 + f * (z - z0) - a[1]) * (b[1] - a[1])) / L ** 2
            hit = through & (t > 0) & (t < 1)
            where, entry = np.where(hit, t, where), np.where(hit, np.degrees(np.arctan2(vz, vx)), entry)
        for e in (a, b):
            clean &= ~(live & (np.hypot(x - e[0], z - e[1]) < r))
        for p, q in target.get("obstacles", []):
            clean &= ~(live & np.isnan(where) & (near(x, z, p, q) < r))
        side = np.where(live, new, side)
        live = live & (z > 0) & ~(~np.isnan(where) & (new < -r))
        if not live.any():
            break
    inside = ~np.isnan(where)
    w = np.array(target["width_in"], float)
    at = np.where(inside, where, 0)
    off = np.abs((a[0] + at * (b[0] - a[0]) - start) * np.tan(np.radians(heading)))
    return inside & clean & (off + r <= np.interp(at, w[:, 0], w[:, 1]) / 2), where, entry, top


def main(path, shared):
    plan, S = json.load(open(path)), json.load(open(shared))
    for group in [*S["pieces"].values(), S["errors"]]:
        for k, p in group.items():
            if p.get("status") not in ("measured", "sourced", "assumed") or not p.get("why" if p["status"] == "assumed" else "source"):
                sys.exit(f"{k}: needs a status, and a source, or why it's assumed")
            if "value" not in p and not {"low", "mid", "high"} <= p.keys():
                sys.exit(f"{k}: needs value, or low, mid and high")
    rng = np.random.default_rng(1)
    zs, za, zh, zd = rng.standard_normal((4, N))
    speeds, bad = np.arange(20, 700, 2.0), []

    def rate(v, ang, shot, st, case, how, body, T):
        """Share of tries that go in, for each speed in v."""
        E = {k: level(p, how) for k, p in S["errors"].items()}
        spread = st.get("distance_in", E["distance_in"])
        v = np.atleast_1d(v)
        ok = fly(np.outer(v, 1 + E["speed_pct"] / 100 * zs).ravel(), np.tile(ang + E["angle_deg"] * za, len(v)),
                 np.tile(st["x"] + spread * zd, len(v)), shot["height_in"], *body, T, np.tile(E["heading_deg"] * zh, len(v)))[0]
        return ok.reshape(len(v), N).mean(1)

    def window(ang, shot, st, body, T):
        ok = fly(speeds, ang, st["x"], shot["height_in"], *body, T)[0]
        return speeds[ok]

    def best(ang, shot, st, case, how, body, T):
        if shot["speed_in_s"] == 0:      # a drop has no speed to tune
            return 0.0, rate(0, ang, shot, st, case, how, body, T)[0]
        w = window(ang, shot, st, body, T)
        if not len(w):
            return None, 0.0
        tries = np.unique(np.linspace(w[0], w[-1], 9))
        r = rate(tries, ang, shot, st, case, how, body, T)
        return tries[r.argmax()], r.max()

    for shot in plan["shots"]:
        T, piece = S["targets"][shot["target"]], S["pieces"][shot["piece"]]
        ang, v = shot["angle_deg"], shot["speed_in_s"]
        body = {c: per_inch(piece, c) for c in CASES}
        print(f"\n## {shot['name']}: {shot['piece']} into {shot['target']}, {v:g} in/s at {ang:g} degrees from {shot['height_in']:g} in up\n")
        print("| Stand | Drag | Speeds that go in | Planned speed | Crosses at (0 to 1) | Entry angle | Highest |\n|---|---|---|---|---|---|---|")
        for st in shot["stands"]:
            for c in CASES:
                w = window(ang, shot, st, body[c], T)
                ok, at, entry, top = (q[0] for q in fly(v, ang, st["x"], shot["height_in"], *body[c], T))
                miss = np.isnan(at)
                print(f"| {st['name']} | {c} | {f'{w[0]:.0f} to {w[-1]:.0f}' if len(w) else 'none'} | {'in' if ok else 'MISSES'} | "
                      + (f"- | - | {top:.0f} |" if miss else f"{at:.2f} | {entry:+.0f} | {top:.0f} |"))
                if not ok:
                    bad.append(f"{shot['name']}, {st['name']}: the planned speed misses with the {c} drag"
                               + ("" if len(w) else ", and so does every other speed"))
            lo, hi = st["x"] - shot["behind_in"], st["x"] + shot["ahead_in"]
            if "wall_x" in T and lo < T["wall_x"] - 1e-6:
                bad.append(f"{shot['name']}, {st['name']}: the robot is {T['wall_x'] - lo:.1f} in through the wall")
            if "nearest_x" in T and hi > T["nearest_x"] + 1e-6:
                bad.append(f"{shot['name']}, {st['name']}: the robot is {hi - T['nearest_x']:.1f} in too close to the target")
        print("\nHit rate for match_model.py, with the speed tuned to the real piece first (low: bad errors and the worst drag):\n"
              "\n| Stand | low | mid | high | Speed (mid) |\n|---|---|---|---|---|")
        for st in shot["stands"]:
            low = min(best(ang, shot, st, c, "low", body[c], T)[1] for c in CASES)
            vm, mid = best(ang, shot, st, "middle", "mid", body["middle"], T)
            high = max(best(ang, shot, st, c, "high", body[c], T)[1] for c in CASES)
            print(f"| {st['name']} | {low:.2f} | {mid:.2f} | {high:.2f} | {'-' if vm is None else f'{vm:.0f}'} |")
        if v > 0:
            print("\nOther angles, middle drag and errors, each at its best speed:\n\n| Angle | "
                  + " | ".join(st["name"] for st in shot["stands"]) + " |\n|---" + "|---" * len(shot["stands"]) + "|")
            for a in (ang - 10, ang - 5, ang, ang + 5, ang + 10):
                if -90 <= a <= 90:
                    cells = (best(a, shot, st, "middle", "mid", body["middle"], T) for st in shot["stands"])
                    print(f"| {a:g} | " + " | ".join("never" if s is None else f"{r:.2f} at {s:.0f}" for s, r in cells) + " |")
    print("\n" + ("\n".join("PROBLEM: " + b for b in bad) or "0 problems"))
    return bool(bad)


def test():
    """Against answers worked out by hand."""
    out = []

    def same(name, got, want, within):
        out.append(abs(got - want) <= within)
        print(f"{'ok   ' if out[-1] else 'FAIL '} {name}: {got:.3f}, should be {want:.3f}")
    wall = {"opening": [[0, 0.1], [0, 200]], "width_in": [[0, 100], [1, 100]]}
    v, a, d = 250, 60, 70
    t = d / (v * math.cos(math.radians(a)))
    z = 12 + v * math.sin(math.radians(a)) * t - G * t * t / 2
    ok, at, entry, top = fly(v, a, -d, 12, 1, 0, 0, wall)
    same("no drag: height at the target", 0.1 + at[0] * 199.9, z, 0.02)
    same("no drag: entry angle", entry[0], math.degrees(math.atan2(v * math.sin(math.radians(a)) - G * t, v * math.cos(math.radians(a)))), 0.3)
    same("no drag: highest point", top[0], 12 + (v * math.sin(math.radians(a))) ** 2 / 2 / G, 0.02)
    k, h = 0.004, 300                      # a drop with drag has an exact answer: v2 = G/k (1 - exp(-2kh))
    floor = {"opening": [[-5, 10], [5, 10]], "width_in": [[0, 10], [1, 10]]}
    ok, at, entry, _ = fly(0, -90, 0, 10 + h, 1, k, 0, floor)
    same("a drop lands in the middle", at[0], 0.5, 0.001)
    up = fly(v, 90, 0, 12, 1, k, 0, floor)[3][0]
    same("drag: how high it gets thrown straight up", up, 12 + math.log(1 + k * v * v / G) / 2 / k, 0.05)
    x = np.array([-d + 0.0])
    edge = {"opening": [[0, z + 0.5], [0, 200]], "width_in": [[0, 100], [1, 100]]}
    same("clips an edge it passes too close to", float(fly(v, a, x, 12, 2, 0, 0, edge)[0][0]), 0, 0)
    same("aimed wide, it misses", float(fly(v, a, x, 12, 1, 0, 0, wall, 40)[0][0]), 0, 0)
    return not all(out)


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        sys.exit(test())
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
