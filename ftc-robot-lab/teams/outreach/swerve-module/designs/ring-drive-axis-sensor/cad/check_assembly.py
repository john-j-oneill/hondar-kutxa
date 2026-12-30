"""Builds the module with its real solids, in the design's step order, and checks access.

    python3 check_assembly.py            (some minutes)

Each step's parts move in along their path, in 2 mm steps, past what is already there; then every screw gets its
driver, every insert its iron, every nut its spanner and every plug a hand. Last: the pod turned every 5 degrees,
and the whole module lowered into the frame ledges. Belts and cables are flexible and are not swept."""
import fnmatch, math, sys
from build123d import Location, Plane, Pos, Solid, Box, Cylinder

import model as M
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


def step(what, keys, way, present, screws=()):
    g = pick(*keys)
    if way:
        sweep(what, g, present, way)
    present += g
    for s in screws:
        driver(what, s, present)
    print("  " + what, flush=True)


def assembly():
    fork, deck, motor, bridge = [], [], [], []
    for i, h in [("axle", "pod fork"), ("clamp", "neck clutch pulley 30T"), ("jack pulley", "jack pulley 40T"), ("motor pulley", "motor pulley 40T"),
                 ("bridge a", "fixed deck"), ("bridge b", "fixed deck"), ("sensor board", "sensor bridge")] + [(f"frame {k}", f"frame ledge {k}") for k in range(4)]:
        iron(i, h, M.INSERT_DIR[i])
    step("fork on the bench with its insert", ["pod fork", "insert axle"], None, fork)
    step("core up into the neck", ["shaft neck core 45"], [(0, 0, -60)], fork)
    step("608 A from above", ["608 bearing side A"], [(0, 0, 30)], fork)
    step("608 B in below, then up", ["608 bearing side B"], [(0, 0, -9), (0, 30, -9)], fork)
    step("wheel, tyre, bearings, sleeves up between the arms", ["wheel hub with crown", "TPU tyre", "608 bearing wheel *", "* wheel sleeve"], [(0, 0, -75)], fork)
    step("axle from the right", ["shaft wheel axle 40.7"], [(0, 60, 0)], fork)
    step("axle set screw from below", ["screw M3 x 6 axle"], [(0, 0, -15)], fork, ["axle"])
    step("crown pinion from the right", ["crown pinion"], [(0, 30, 0)], fork)
    step("side shaft from above", ["shaft side 27"], [(0, 0, 50)], fork)
    step("pod pinion from above", ["pod pinion"], [(0, 0, 50)], fork)
    step("ring with its 6003 from above", ["ring gear", "6003 bearing ring"], [(0, 0, 70)], fork)
    step("spacer 1.2", ["spacer 1.2"], [(0, 0, 70)], fork)

    step("deck on the bench with its inserts", ["fixed deck", "insert bridge *"], None, deck)
    step("lower neck 6003 from below", ["6003 bearing neck lower"], [(0, 0, -40)], deck)
    step("spacer 10 from above", ["spacer 10"], [(0, 0, 40)], deck)
    step("upper neck 6003 from above", ["6003 bearing neck upper"], [(0, 0, 40)], deck)
    step("jack 608 lower from below", ["608 bearing jack lower"], [(0, 0, -30)], deck)
    step("jack 608 upper from above", ["608 bearing jack upper"], [(0, 0, 30)], deck)
    step("jack gear up into the lower 608", ["jack gear 19T"], [(0, 0, -50)], deck)
    step("jack shaft down into the gear", ["shaft jack 68.5"], [(0, 0, 80)], deck)
    step("jack pulley from above", ["jack pulley 40T", "insert jack pulley"], [(0, 0, 40)], deck)
    step("jack pulley set screw", ["screw M3 x 6 jack pulley"], [(-15, 0, 0)], deck, ["jack pulley"])
    sweep("deck unit down onto the neck and ring", deck, fork, [(0, 0, 100)])
    have = fork + deck
    step("clutch pulley from above", ["neck clutch pulley 30T", "insert clamp"], [(0, 0, 40)], have)
    step("clamp screw through the groove", ["screw M3 x 16 clamp"], [(15, 0, 0)], have, ["clamp"])
    step("magnet", ["magnet 6 x 2.5"], [(0, 0, 20)], have)

    step("motor on the bench", ["HD Hex with 4:1 cartridge", "motor set screw"], None, motor)
    step("motor shaft into the boss", ["shaft motor 19"], [(0, 0, 30)], motor)
    d = (math.cos(math.radians(M.SET_DEG)), math.sin(math.radians(M.SET_DEG)), 0)
    if hit := reach_clear((MOTOR[0] + 8.6 * d[0], MOTOR[1] + 8.6 * d[1], FACE + 1.7), d, motor, ("motor set screw",), 1.0, 40):   # 1.5 key
        PROBLEMS.append(f"motor set screw key blocked by {hit}")
    sweep("motor up under the plate", motor, have, [(0, 0, -135)])
    have += motor
    step("motor screws", ["screw M3 x 8 motor *"], [(0, 0, 20)], have, ["motor 0", "motor 1"])
    step("motor pulley", ["motor pulley 40T", "insert motor pulley"], [(0, 0, 40)], have)
    step("motor pulley set screw", ["screw M3 x 6 motor pulley"], [(-15, 0, 0)], have, ["motor pulley"])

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

    step("bridge and its insert", ["sensor bridge", "insert sensor board"], None, bridge)
    step("AS5600 onto the pins", ["AS5600 board"], [(0, 0, -30)], bridge)
    step("board screw", ["screw M3 x 6 sensor board"], [(0, 0, -15)], bridge, ["sensor board"])
    sweep("bridge down onto the deck", bridge, have, [(0, 0, 45)], 1.0)
    have += bridge
    step("bridge screws", ["screw M3 x 30 bridge *"], [(0, 0, 40)], have, ["bridge a", "bridge b"])
    step("cables and plugs", ["plug *", "cable *"], None, have)

    for n in ("plug motor power", "plug motor encoder"):
        b = BB[n]
        hand = block((b.min.X - 2, b.max.X + 2), (b.min.Y - 2, b.max.Y + 2), (b.min.Z - 40, b.min.Z - 0.1))
        if hit := [q for q in have if not q.startswith(("cable", "plug")) and clash(hand.bounding_box(), BB[q]) and vol(hand, S[q]) > 1]:
            PROBLEMS.append(f"no room for a hand on {n}: {hit}")

    # the clutch is set on the finished module: turn the wheel until the key reaches the screw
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
    assembly()
    turning()
    print("\n".join("PROBLEM " + p for p in PROBLEMS) or "assembly: 0 problems")
    sys.exit(bool(PROBLEMS))
