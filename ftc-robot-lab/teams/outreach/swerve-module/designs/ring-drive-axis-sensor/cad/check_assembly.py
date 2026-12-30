"""Builds the module with its real solids, in the design's step order, and checks access.

    python3 check_assembly.py            (some minutes)

Each step's parts move in along their path, in 2 mm steps, past what is already there; then every screw gets its
driver, every insert its iron, every nut its spanner and every plug a hand. Last: the pod turned every 5 degrees,
and the whole module lowered into the frame ledges. Belts and cables are flexible and are not swept."""
import fnmatch, math, multiprocessing, sys

import numpy as np
from scipy.spatial import cKDTree
from build123d import Location, Plane, Pos, Solid, Box, Cylinder

import model as M
import printed as PR
from layout import *

P = {p["name"]: p for p in M.PARTS}
S = {n: p["solid"] for n, p in P.items()}
BB = {n: s.bounding_box() for n, s in S.items()}
PROBLEMS = []


def pick(*keys):
    out = []
    for k in keys:
        hit = [n for n in P if fnmatch.fnmatchcase(n, k)]
        assert hit, k
        out += [n for n in hit if n not in out]
    return out


def allowed(a, b):
    return any(fnmatch.fnmatchcase(a, x) and fnmatch.fnmatchcase(b, y) or fnmatch.fnmatchcase(a, y) and fnmatch.fnmatchcase(b, x) for x, y, _ in M.OK)


def vol(a, b):
    both = a & b
    return sum(x.volume for x in both.solids()) if both else 0


def clash(b1, b2, v=(0, 0, 0)):
    return all(getattr(b1.min, a) + v[i] < getattr(b2.max, a) and getattr(b2.min, a) < getattr(b1.max, a) + v[i] for i, a in enumerate("XYZ"))


def sweep(what, group, present, way, step=2.0):
    """way: offsets the group comes from, last = farthest."""
    pts = [(0, 0, 0)] + way
    path = []
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.dist(a, b) / step))
        path += [tuple(a[i] + (b[i] - a[i]) * k / n for i in range(3)) for k in range(n)]
    path += [pts[-1]]
    seen = set()
    for v in path:
        for n in group:
            moved = None
            for q in present:
                if (n, q) in seen or not clash(BB[n], BB[q], v) or allowed(n, q):
                    continue
                moved = moved or Location(v) * S[n]
                x = vol(moved, S[q])
                if x > 1.0:
                    seen.add((n, q))
                    PROBLEMS.append(f"{what}: {n} hits {q} ({x:.0f} mm3 at offset {tuple(round(c, 1) for c in v)})")


def reach_clear(start, d, present, skip=(), dia=3.0, length=60.0, gap=0.05):
    """A straight tool from `start` outwards along d: the parts it hits."""
    n = math.dist(d, (0, 0, 0))
    d = tuple(c / n for c in d)
    tool = Solid.make_cylinder(dia / 2, length, Plane(origin=tuple(s + gap * c for s, c in zip(start, d)), z_dir=d))
    bb = tool.bounding_box()
    return [q for q in present if q not in skip and clash(bb, BB[q]) and vol(tool, S[q]) > 1.0]


def driver(what, name, present, dia=3.0):
    seat, length, d = M.SCREWS[name]
    back = tuple(-c for c in d)
    head = tuple(s + 3.0 * c for s, c in zip(seat, back))
    if hit := reach_clear(head, back, present, (f"screw M3 x {length} {name}",), dia):
        PROBLEMS.append(f"{what}: the driver for screw {name} is blocked by {hit[:4]}")


def iron(name, host, d):
    """The soldering iron at an insert, on the bare printed part: tip 4.5 for 10 mm, then 9."""
    seat = M.INSERT_MOUTH[name]
    back = tuple(-c for c in d)
    hit = reach_clear(seat, back, [host], (), 4.5, 10.0, 0.0) + reach_clear(tuple(s + 10 * c for s, c in zip(seat, back)), back, [host], (), 9.0, 60.0)
    if hit:
        PROBLEMS.append(f"the iron can't reach insert {name} in {host}")


def turned_driver(name, xy, present):
    """A pulley's set screw: its shaft turns, so find the angles from which a key gets to it."""
    seat, length, _ = M.SCREWS[name]
    skip = (f"screw M3 x {length} {name}", f"insert {name}", f"{name} 40T")
    free = []
    for a in range(0, 360, 15):
        r = math.radians(a)
        d = (-math.cos(r), -math.sin(r), 0)
        out = math.dist(seat[:2], xy) + 3.0
        if not reach_clear((xy[0] + out * d[0], xy[1] + out * d[1], seat[2]), d, present, skip):
            free.append(a)
    print(f"    {name} set screw: a key reaches with the screw turned to {free} deg from -x")
    if not free:
        PROBLEMS.append(f"no key reaches the {name} set screw")


def step(what, keys, way, present, screws=()):
    g = pick(*keys)
    if way:
        sweep(what, g, present, way)
    present += g
    for s in screws:
        driver(what, s, present)
    print("  " + what, flush=True)


def flexed(name, cut):
    """A snap part with its fingers bent out of the way, for its way in."""
    real, box = S[name], BB[name]
    S[name] = (real - cut).solids()[0]
    return lambda: (S.__setitem__(name, real), BB.__setitem__(name, box))


def jaws(have):
    """Where the test piece's torque jaws can set the clutch: arm directions with 15 degrees of swing, the key on the screw."""
    tools = [PR.move_axis(T.torque_jaw(True)), PR.move_axis(T.torque_jaw(False))] + [PR.move_axis(x) for x in T.arm_screws()]
    seat = M.SCREWS["clamp"][0]
    tools.append(Solid.make_cylinder(1.5, 60, Plane(origin=(seat[0] + 3.05, seat[1], seat[2]), z_dir=(1, 0, 0))))
    skip = {"neck clutch pulley 30T", "insert clamp", "screw M3 x 16 clamp"}
    free = set()
    for a in range(0, 360, 15):
        turn = M.turn((*A, 0), "z", a)
        hit = False
        for t in tools:
            u = turn * t
            bb = u.bounding_box()
            hit = hit or any(vol(u, S[q]) > 1 for q in have if q not in skip and clash(bb, BB[q]))
        if not hit:
            free.add(a)
    return [a for a in sorted(free) if (a + 15) % 360 in free]


def assembly():
    fork, deck, motor, bridge = [], [], [], []
    for i, h in [("axle", "pod fork"), ("clamp", "neck clutch pulley 30T"), ("jack pulley", "jack pulley 40T"), ("motor pulley", "motor pulley 40T"),
                 ("bridge a", "fixed deck"), ("bridge b", "fixed deck")] + [(f"frame {k}", f"frame ledge {k}") for k in range(4)]:
        iron(i, h, M.INSERT_DIR[i])
    step("fork on the bench with its insert", ["pod fork", "insert axle"], None, fork)
    step("core up into the neck", ["shaft neck core 45"], [(0, 0, -60)], fork)
    step("608 A from above", ["608 bearing side A"], [(0, 0, 30)], fork)
    step("608 B in below, then up", ["608 bearing side B"], [(0, 0, -9), (0, 30, -9)], fork)
    step("wheel, tyre, bearings, sleeves up between the arms", ["wheel hub with crown", "TPU tyre", "608 bearing wheel *", "* wheel sleeve"], [(0, 0, -75)], fork)
    step("axle from the right", ["shaft wheel axle 41.2"], [(0, 60, 0)], fork)
    step("screw across the bore behind the axle, from below", ["screw M3 x 12 axle"], [(0, 0, -20)], fork, ["axle"])
    step("crown pinion from the right", ["crown pinion"], [(0, 30, 0)], fork)
    step("side shaft from above", ["shaft side 27"], [(0, 0, 50)], fork)
    step("pod pinion from above", ["pod pinion"], [(0, 0, 50)], fork)
    step("ring with its 6003 from above", ["ring gear", "6003 bearing ring"], [(0, 0, 70)], fork)
    step("spacer 1.2", ["spacer 1.2"], [(0, 0, 70)], fork)

    step("deck on the bench with its inserts", ["fixed deck", "insert bridge *"], None, deck)
    step("lower neck 6003 from below", ["6003 bearing neck lower"], [(0, 0, -40)], deck)
    step("spacer 10 from above", ["spacer 10"], [(0, 0, 40)], deck)
    step("upper neck 6003 from above", ["6003 bearing neck upper"], [(0, 0, 40)], deck)
    step("jack 608 lower from above, down to the lip", ["608 bearing jack lower"], [(0, 0, 50)], deck)
    step("jack spacer from above", ["jack spacer"], [(0, 0, 45)], deck)
    step("jack 608 upper from above", ["608 bearing jack upper"], [(0, 0, 30)], deck)
    done = flexed("jack gear 19T", tube(8, 3.95, 96.05, 99, JACK))
    step("jack gear up through the lower 608, fingers snap over it", ["jack gear 19T"], [(0, 0, -50)], deck)
    done()
    step("jack shaft down into the gear (locks the fingers)", ["shaft jack 68.5"], [(0, 0, 80)], deck)
    step("jack pulley from above", ["jack pulley 40T", "insert jack pulley"], [(0, 0, 40)], deck)
    step("jack pulley set screw", ["screw M3 x 8 jack pulley"], [(-15, 0, 0)], deck)
    turned_driver("jack pulley", JACK, deck)
    sweep("deck unit down onto the neck and ring", deck, fork, [(0, 0, 100)])
    have = fork + deck
    step("clutch pulley from above", ["neck clutch pulley 30T", "insert clamp"], [(0, 0, 40)], have)
    step("clamp screw through the groove", ["screw M3 x 16 clamp"], [(15, 0, 0)], have, ["clamp"])
    step("magnet", ["magnet 6 x 2.5"], [(0, 0, 20)], have)
    at = jaws(have)
    print(f"  clutch set now, with the torque jaws (no motor, servo or belts yet): the arm has a 15 degree swing starting at {at} deg from +x")
    if not at:
        PROBLEMS.append("the torque jaws have no free place to set the clutch")

    step("motor on the bench", ["HD Hex with 4:1 cartridge", "motor set screw"], None, motor)
    step("motor shaft into the boss", ["shaft motor 19"], [(0, 0, 30)], motor)
    d = (math.cos(math.radians(M.SET_DEG)), math.sin(math.radians(M.SET_DEG)), 0)
    if hit := reach_clear((MOTOR[0] + 8.6 * d[0], MOTOR[1] + 8.6 * d[1], FACE + 1.7), d, motor, ("motor set screw",), 1.0, 40):   # 1.5 key
        PROBLEMS.append(f"motor set screw key blocked by {hit}")
    sweep("motor up under the plate", motor, have, [(0, 0, -135)])
    have += motor
    step("motor screws", ["screw M3 x 8 motor [01]"], [(0, 0, 20)], have, ["motor 0", "motor 1"])
    step("motor pulley", ["motor pulley 40T", "insert motor pulley"], [(0, 0, 40)], have)
    step("motor pulley set screw", ["screw M3 x 8 motor pulley"], [(-15, 0, 0)], have)
    turned_driver("motor pulley", MOTOR, have)

    horn = ["servo pulley 36T", "servo horn and spline"]
    for n in [f"horn screw {i}" for i in range(4)]:
        sweep("horn screws into the pulley", [n], horn, [(0, 0, 25)])
    for i, (x, y) in enumerate(M.HORN_SCREWS):
        if hit := reach_clear((x, y, HORN + 11), (0, 0, 1), horn + [f"horn screw {k}" for k in range(4)], (f"horn screw {i}",), 4.0):
            PROBLEMS.append(f"horn screw {i} driver blocked by {hit}")
    step("servo down into the deck", ["MG995 servo"], [(0, 0, 75)], have)
    for i, (x, y) in enumerate(SERVO_HOLES):
        step(f"servo screw {i}, washer, nylock", [f"washer servo {i}"], [(0, 0, 20)], have)
        step(f"servo screw {i}", [f"screw M3 x 16 servo {i}"], [(0, 0, 25)], have, [f"servo {i}"])
        step(f"nylock {i}", [f"nylock servo {i}"], [(0, 0, -12)], have)
        clear = [a for a in range(0, 360, 15)
                 if not reach_clear((x + 3.3 * math.cos(math.radians(a)), y + 3.3 * math.sin(math.radians(a)), TAB - 10.5),
                                    (math.cos(math.radians(a)), math.sin(math.radians(a)), 0), have, (f"nylock servo {i}", f"screw M3 x 16 servo {i}"), 3.6, 50)]
        print(f"    nylock {i}: a spanner reaches from {clear} deg")
        if not clear:
            PROBLEMS.append(f"no spanner reaches nylock {i}")
    step("horn and pulley onto the spline", horn + ["horn screw *"], [(0, 0, 30)], have)
    step("horn centre screw", ["horn centre screw"], [(0, 0, 30)], have)
    if hit := reach_clear((SERVO[0], SERVO[1], HORN + 3), (0, 0, 1), have, ("horn centre screw",), 4.0):
        PROBLEMS.append(f"horn centre screw driver blocked by {hit}")
    have += ["GT2 200 belt", "GT2 160 belt"]
    for s in ["motor 0", "motor 1", "servo 0", "servo 1"]:
        driver("tension with both belts on", s, have)

    step("bridge on the bench", ["sensor bridge"], None, bridge)
    xi = PR.FINGER_X[0]
    done = flexed("sensor bridge", block((AX - xi - 0.01, AX - xi + 0.6), (AX - 4, AX + 4), (PCB[0] - 1.2, PCB[0])) +
                  block((AX + xi - 0.6, AX + xi + 0.01), (AX - 4, AX + 4), (PCB[0] - 1.2, PCB[0])))
    step("AS5600 up onto the pins, fingers snap under it", ["AS5600 board"], [(0, 0, -30)], bridge)
    done()
    sweep("bridge down onto the deck", bridge, have, [(0, 0, 45)], 1.0)
    have += bridge
    step("bridge screws", ["screw M3 x 30 bridge *"], [(0, 0, 40)], have, ["bridge a", "bridge b"])
    step("cables and plugs", ["plug *", "cable *"], None, have)

    for n in ("plug motor power", "plug motor encoder"):
        b = BB[n]
        hand = block((b.min.X - 2, b.max.X + 2), (b.min.Y - 2, b.max.Y + 2), (b.min.Z - 40, b.min.Z - 0.1))
        if hit := [q for q in have if not q.startswith(("cable", "plug")) and clash(hand.bounding_box(), BB[q]) and vol(hand, S[q]) > 1]:
            PROBLEMS.append(f"no room for a hand on {n}: {hit}")

    # the clutch can be re-tightened on the finished module: turn the wheel until the key reaches the screw
    pod = pick("pod fork", "neck clutch pulley 30T", "insert clamp", "screw M3 x 16 clamp")
    seat, _, _ = M.SCREWS["clamp"]
    open_at = []
    for deg in range(0, 360, 15):
        turn = M.turn((*A, 0), "z", deg)
        tool = turn * Solid.make_cylinder(1.5, 60, Plane(origin=(seat[0] + 3.05, seat[1], seat[2]), z_dir=(1, 0, 0)))
        bb = tool.bounding_box()
        if not any(vol(tool, S[q]) > 1 for q in have if q not in pod and P[q].get("moves") not in ("pod", "wheel", "side") and clash(bb, BB[q])):
            open_at.append(deg)
    print(f"  clamp screw can be set with the wheel turned to {open_at} deg")
    if not open_at:
        PROBLEMS.append("no wheel angle lets a key reach the clamp screw once built")

    ledges = pick("frame ledge *")
    module = [n for n in have if n not in ledges and not n.startswith("cable sensor")]
    sweep("module down into the frame", module + ["cable sensor"], ledges, [(0, 0, 120)])
    have += ledges
    step("frame screws", ["insert frame *", "screw M3 x 12 frame *"], None, have, [f"frame {i}" for i in range(4)])

    missing = sorted(set(P) - set(have) - {n for n in P if n.endswith((" short", " long"))})
    if missing:
        PROBLEMS.append(f"never placed: {missing}")


def held():
    """What must not move: push each a little and it has to meet something."""
    def stops(names, way, what, by=0.6):
        for sign, word in ((1, "up" if way == 2 else "+"), (-1, "down" if way == 2 else "-")):
            v = tuple(sign * by if i == way else 0 for i in range(3))
            hit = [(n, q) for n in names for q in P if q not in names and not q.startswith(("frame ledge", "GT2"))
                   and clash(BB[n], BB[q], v) and vol(Location(v) * S[n], S[q]) > 0.02]
            print(f"  {what} {word}: stopped by {sorted({q for _, q in hit})}")
            if not hit:
                PROBLEMS.append(f"{what} can move {word}")
    stops(["jack gear 19T"], 2, "jack gear")
    stops(["608 bearing jack lower"], 2, "lower jack bearing")
    stops(["jack spacer"], 2, "jack spacer")
    stops(["608 bearing jack upper"], 2, "upper jack bearing")
    stops(["shaft jack 68.5", "jack gear 19T", "jack pulley 40T", "screw M3 x 8 jack pulley", "insert jack pulley"], 2, "whole jackshaft")
    stops(["shaft wheel axle 41.2"], 1, "axle along its length", 0.8)
    for n, shaft, pulley in (("jack pulley", "shaft jack 68.5", "jack pulley 40T"), ("motor pulley", "shaft motor 19", "motor pulley 40T")):
        # half a millimetre past where it is drawn (on the nominal flat): the tip is past the flat, the head still clear
        deeper = Location((0.5, 0, 0)) * S[f"screw M3 x 8 {n}"]
        tip, head = vol(deeper, S[shaft]), vol(deeper, S[pulley])
        floor = vol(Location((1.2, 0, 0)) * S[f"screw M3 x 8 {n}"], S[pulley])
        print(f"  set screw {n}: at 0.5 past the flat it cuts {tip:.2f} mm3 into the shaft's place, its head meets {head:.2f} mm3; "
              f"the head would seat only {1.0 if floor > 0.01 else 0:.1f} past")
        if not (tip > 0.2 and head < 0.01):
            PROBLEMS.append(f"set screw {n} does not reach 0.5 past the flat before its head seats")
    screw, axle = BB["screw M3 x 12 axle"], BB["shaft wheel axle 41.2"]
    past = screw.max.Z - axle.max.Z
    print(f"  axle's cross screw: tip {past:.2f} past the bore's far flat")
    if past < 0.5:
        PROBLEMS.append("the axle's cross screw does not cross the bore")


def tyre_change():
    """The screw out, the axle pushed out to the right with a 2.5 key through the left arm, the wheel down: pod in place."""
    pod = [n for n, p in P.items() if p.get("moves") in ("pod", "wheel", "side")]
    wheel = ["wheel hub with crown", "TPU tyre", "608 bearing wheel left", "608 bearing wheel right", "left wheel sleeve", "right wheel sleeve"]
    still = [n for n, p in P.items() if not p.get("moves") in ("pod", "wheel", "side") and p["kind"] != "field"
             and not n.endswith((" short", " long"))]
    good = []
    for deg in range(0, 360, 45):
        t = M.turn((*A, 0), "z", deg)
        now = {n: t * S[n] for n in pod}
        def free(n, v, others):
            m = Location(v) * now[n]
            b = m.bounding_box()
            return not any(clash(b, o.bounding_box()) and vol(m, o) > 1 for o in others)
        others = [now[n] for n in pod if n not in ("shaft wheel axle 41.2", "screw M3 x 12 axle", "insert axle") + tuple(wheel)] + [S[n] for n in still]
        r = math.radians(deg)
        way = lambda d: (-d * math.sin(r), d * math.cos(r), 0)
        ok = all(free("shaft wheel axle 41.2", way(d), others + [now[w] for w in wheel]) for d in range(3, 46, 3))
        key = t * Solid.make_cylinder(1.45, 40, Plane(origin=(AX, AX - 25.1, Z0), z_dir=(0, -1, 0)))
        ok = ok and not any(clash(key.bounding_box(), o.bounding_box()) and vol(key, o) > 1 for o in others)
        ok = ok and all(free(w, (0, 0, -d), others) for w in wheel for d in range(3, 70, 4))
        if ok:
            good.append(deg)
    print(f"  tyre change with the pod in place: works with the wheel turned to {good} deg")
    if not good:
        PROBLEMS.append("the axle can't come out with the pod in place")


# intended contacts between things that move against each other: fits, meshes, belts, faces that carry
CONTACT = [("ring gear", "pod pinion"), ("ring gear", "jack gear 19T"), ("crown pinion", "wheel hub with crown"),
           ("GT2*", "*pulley*"), ("6003*", "pod fork"), ("6003 bearing neck upper", "neck clutch pulley 30T"),
           ("6003 bearing ring", "spacer*"), ("6003 bearing neck*", "spacer*"), ("spacer*", "pod fork"),
           ("neck clutch pulley 30T", "pod fork"), ("screw M3 x 16 clamp", "pod fork"), ("insert clamp", "pod fork"),
           ("608 bearing side*", "pod pinion"), ("608 bearing side*", "crown pinion"), ("608 bearing side*", "shaft side 27"),
           ("608 bearing wheel*", "* wheel sleeve"), ("608 bearing jack*", "jack gear 19T"), ("608 bearing jack*", "jack pulley 40T"),
           ("* wheel sleeve", "pod fork"), ("shaft motor 19", "HD Hex*"), ("motor set screw", "HD Hex*"),
           ("shaft motor 19", "motor set screw"), ("servo horn and spline", "MG995 servo"),
           ("crown pinion", "pod fork")]                         # the pinion rides on the fork's boss: its thrust face


def cloud(n, step=0.35):
    """Points no more than about `step` apart all over a part's surface."""
    pts = []
    for so in S[n].solids():
        v, tris = so.tessellate(0.03, 0.2)
        v = np.array([tuple(q) for q in v])
        for t in tris:
            a, b, c = v[list(t)]
            k = max(1, int(math.ceil(max(np.linalg.norm(a - b), np.linalg.norm(b - c), np.linalg.norm(c - a)) / step)))
            g = np.array([(i, j) for i in range(k + 1) for j in range(k + 1 - i)], float) / k
            pts.append(a + g[:, :1] * (b - a) + g[:, 1:] * (c - a))
    return np.unique(np.round(np.concatenate(pts), 3), axis=0)


def moved(pts, loc):
    f = lambda q: np.array(tuple((loc * Location(tuple(float(x) for x in q))).position))
    o = f((0, 0, 0))
    R = np.column_stack([f(e) - o for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))])
    return pts @ R.T + o


def exact_gaps(pairs):
    """Run in its own process: the exact distance for each (part, part, place, place)."""
    out = []
    for a, b, la, lb in pairs:
        x = S[a] if la is None else Location(*la) * S[a]
        y = S[b] if lb is None else Location(*lb) * S[b]
        out.append(min(u.distance_to(w) for u in x.solids() for w in y.solids()))
    return out


def dropped_ring(tilts):
    """Run in its own process: the ring dropped 0.2 and tilted 0.6 degrees toward each of `tilts` x 45 degrees."""
    others = ["pod pinion", "pod fork", "fixed deck", "6003 bearing neck lower", "jack gear 19T"]
    upper = S["ring gear"] & block((0, 100), (0, 100), (72.4, 90))      # all but the 23T face, which the pinion meshes
    out = []
    for k in tilts:
        a = math.radians(45 * k)
        tilt = Location((AX, AX, Z_RING + 5)) * Location((0, 0, 0), (0.6 * math.cos(a), 0.6 * math.sin(a), 0)) * Location((-AX, -AX, -Z_RING - 5))
        got = {}
        for q in others:
            part = S["ring gear"] if q not in ("pod pinion", "jack gear 19T") else upper
            got[q] = min((Location((0, 0, -0.2)) * tilt * so).distance_to(S[q]) for so in part.solids())
        out.append(got)
    return out


def in_new_processes(f, items, size=4):
    """f over the items, a few at a time, each few in a fresh process that gives its memory back when it ends.
    Spawned, not forked: the CAD kernel hangs in a forked process."""
    chunks = [items[i:i + size] for i in range(0, len(items), size)]
    with multiprocessing.get_context("spawn").Pool(1, maxtasksperchild=1) as pool:
        return [x for out in pool.map(f, chunks, chunksize=1) for x in out]


def gaps():
    """Smallest gap between parts that move against each other, every 15 degrees of pod, both belt ends (on point
    clouds; anything under 0.75 is then measured exactly on the solids); then the ring dropped 0.2 onto its lip and
    tilted 0.6 degrees on its loose inner race."""
    names = [n for n, p in P.items() if p["kind"] != "field" and not n.endswith((" short", " long"))]
    def contact(a, b):
        return any(fnmatch.fnmatchcase(a, x) and fnmatch.fnmatchcase(b, y) or fnmatch.fnmatchcase(a, y) and fnmatch.fnmatchcase(b, x) for x, y in CONTACT)
    clouds, low = {}, {}
    for slide in (None, "short", "long"):
        T0 = M.pose(slide=slide)
        for deg in range(0, 360, 15):
            T1 = M.pose(theta=deg, slide=slide)
            here = {}                                              # moved clouds live for one pose only: memory
            def place(n):
                g = P[n].get("moves")
                loc = T1[g] if g in ("pod", "wheel", "side") else (T0[g] if g else None)
                key = (n, None if loc is None else (tuple(loc.position), tuple(loc.orientation)))
                if n not in here:
                    if n not in clouds:
                        clouds[n] = cloud(n)
                    q = clouds[n] if loc is None else moved(clouds[n], loc)
                    here[n] = (q, q.min(0), q.max(0))
                return key, here[n]
            turning_ = [n for n in names if P[n].get("moves") in ("pod", "wheel", "side")]
            other = [n for n in names if n not in turning_]
            pairs = [(a, b) for a in turning_ for b in other]
            if deg == 0:
                pairs += [(a, b) for i, a in enumerate(names) for b in names[i + 1:]
                          if P[a].get("moves") != P[b].get("moves") and not ({a, b} <= set(turning_ + other) and (a in turning_) != (b in turning_))]
            for a, b in pairs:
                if contact(a, b) or allowed(a, b):
                    continue
                if not {P[a].get("moves"), P[b].get("moves")} & {"pod", "wheel", "side", "ring", "jack", "mpul", "spul"}:
                    continue                                        # neither turns: mounted, not a moving gap
                (ka, A_), (kb, B_) = place(a), place(b)
                if (A_[1] > B_[2] + 0.75).any() or (B_[1] > A_[2] + 0.75).any() or (ka, kb) in low:
                    continue
                pa = A_[0][((A_[0] >= B_[1] - 0.75) & (A_[0] <= B_[2] + 0.75)).all(1)]
                pb = B_[0][((B_[0] >= A_[1] - 0.75) & (B_[0] <= A_[2] + 0.75)).all(1)]
                d = cKDTree(pb).query(pa, distance_upper_bound=0.75)[0].min() if len(pa) and len(pb) else 9.0
                low[(ka, kb)] = (d, a, b, f"pod {deg}" + (f", belts {slide}" if slide else ""), ka[1], kb[1])
        print(f"  gaps: belts {slide or 'nominal'} done", flush=True)
    clouds.clear()
    here.clear()
    first = {}
    for d, a, b, where, la, lb in sorted(low.values(), key=lambda v: v[0]):
        if d < 0.75:
            first.setdefault(tuple(sorted((a, b))), (a, b, la, lb, where))
    keys = list(first)
    found = in_new_processes(exact_gaps, [first[k][:4] for k in keys])
    worst = {}
    for key, d in zip(keys, found):
        worst[key] = (d, first[key][4])
        print(f"    gap {d:.2f}  {first[key][0]} / {first[key][1]}  ({first[key][4]})", flush=True)
    drop = {}
    for got in in_new_processes(dropped_ring, list(range(8))):
        for q, d in got.items():
            drop[q] = min(d, drop.get(q, 99))
    print("  ring dropped and tilted, closest: " + ", ".join(f"{q} {d:.2f}" for q, d in drop.items()))
    for q, d in drop.items():
        if d < (0.02 if q == "jack gear 19T" else 0.3):        # the jack gear is its own mesh
            PROBLEMS.append(f"dropped and tilted ring comes to {d:.2f} of {q}")
    for (a, b), (d, where) in sorted(worst.items(), key=lambda kv: kv[1][0]):
        if d < 0.495:
            PROBLEMS.append(f"moving gap {d:.2f} between {a} and {b} ({where})")


def turning():
    """The pod with its wheel, turned every 5 degrees, against everything that stands still (motor at both slides)."""
    moving = [n for n, p in P.items() if p.get("moves") in ("pod", "wheel", "side")]
    still = [n for n, p in P.items() if p.get("moves") in (None, "motor", "mpul", "servo", "spul")
             and not n.endswith((" short", " long")) and p["kind"] != "field" and not n.startswith("frame")]
    zmax = max(BB[n].max.Z for n in moving)
    still = [n for n in still if BB[n].min.Z < zmax]
    axis_box = block((AX - 40, AX + 40), (AX - 40, AX + 40), (0, zmax)).bounding_box()
    still = [n for n in still if clash(BB[n], axis_box)]
    worst = {}
    for deg in range(5, 360, 5):
        t = M.turn((*A, 0), "z", deg)
        for n in moving:
            m = t * S[n]
            b = m.bounding_box()
            for q in still:
                if (n, q) in worst or not clash(b, BB[q]) or allowed(n, q):
                    continue
                if vol(m, S[q]) > 0.5:
                    worst[(n, q)] = deg
    for (n, q), deg in worst.items():
        PROBLEMS.append(f"turning: {n} hits {q} with the pod at {deg}")
    # the closest the pod comes to the motor, at the nearer end of its slide
    motor = Location((*M.SLIDE["short"][0], 0)) * S["HD Hex with 4:1 cartridge"]
    near = min((M.turn((*A, 0), "z", d) * S["pod fork"]).distance_to(motor) for d in range(0, 360, 5))
    print(f"  pod turned every 5 degrees: {'clear' if not worst else 'CLASH'}; fork to motor at least {near:.2f} mm")


if __name__ == "__main__":
    which = sys.argv[1:] or ["assembly", "held", "turning", "tyre_change", "gaps"]
    for w in which:
        print(f"== {w}", flush=True)
        globals()[w]()
    print("\n".join("PROBLEM " + p for p in PROBLEMS) or "assembly: 0 problems")
    sys.exit(bool(PROBLEMS))
