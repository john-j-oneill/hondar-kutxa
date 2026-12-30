"""Hand sums on sections cut from the solids themselves. MPa, N, mm.

    python3 strength.py

Strengths (assumed, as the structures review): PETG 50 along the layers, 30 across; shear 0.6 of those; 5 hex yield
205 to 415. Loads: 250 N sideways at the floor under the steering axis, any direction; 660 N up (1320 peak for the
axle); the review's frame-screw tensions; 0.98 Nm at the wheel at motor stall. A margin is strength over stress.
These are beam sums, not finite elements: where the review's FEM found a peak above its own hand sum (1.5 on the fork
deck) the factor is applied here as `peak`. Nothing is measured."""
import math

from build123d import Location, Plane, Rot, Solid, Vector

import model as M
import printed as P
from layout import *

S = {p["name"]: p["solid"] for p in M.PARTS}
UP = {}                                   # the world axis (0, 1, 2) each printed part is built along
for _n, _b, _rot, *_ in M.PRINTED:
    _v = [Vector(*e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    _z = [(Location((0, 0, 0), _rot) * Location(tuple(v))).position.Z for v in _v]
    UP[_n] = max(range(3), key=lambda i: abs(_z[i]))
ALONG, ACROSS = 50.0, 30.0
AX3 = "xyz"
ROWS = []
T = 0.02                                  # the slice's thickness


def cut(solid, axis, at, window):
    """The section of `solid` in the plane axis = at, inside the window {axis: (lo, hi)} of the other two."""
    lim = [(-500.0, 500.0)] * 3
    lim[axis] = (at - T / 2, at + T / 2)
    for a, w in window.items():
        lim[a] = w
    s = solid & block(*lim)
    solids = [x for x in s.solids() if x.volume > T * 0.3]
    assert solids, f"nothing at {AX3[axis]} = {at}"
    V = sum(x.volume for x in solids)
    G = sum((Vector(x.center()) * x.volume for x in solids), Vector()) * (1 / V)
    u, v = [a for a in range(3) if a != axis]
    Iuu = Ivv = Iuv = 0.0
    pts = []
    for x in solids:
        c, I = x.center(), x.matrix_of_inertia                       # about its own centre
        du, dv, dn = tuple(c)[u] - tuple(G)[u], tuple(c)[v] - tuple(G)[v], x.volume
        second = [(I[0][0] + I[1][1] + I[2][2]) / 2 - I[i][i] for i in range(3)]     # integral of coordinate i squared
        Iuu += (second[u] + dn * du * du) / T
        Ivv += (second[v] + dn * dv * dv) / T
        Iuv += (-I[u][v] + dn * du * dv) / T
        verts, _ = x.tessellate(0.05)
        pts += [(tuple(q)[u] - tuple(G)[u], tuple(q)[v] - tuple(G)[v]) for q in verts]
    return dict(A=V / T, G=G, I=(Iuu, Ivv, Iuv), pts=pts, u=u, v=v)


def stress(sec, axis, out, loads):
    """loads: [(force vector, point)] on the piece beyond the section, whose outward normal is out * axis.
    Returns the largest normal stress, the shear (direct and torsion), and the combined figure."""
    G = sec["G"]
    F = sum((Vector(*f) for f, _ in loads), Vector())
    Mo = sum(((Vector(*p) - G).cross(Vector(*f)) for f, p in loads), Vector())
    n = [0.0, 0.0, 0.0]
    n[axis] = float(out)
    n = Vector(*n)
    s = n.cross(Mo)                        # integral of stress times position
    u, v = sec["u"], sec["v"]
    Iuu, Ivv, Iuv = sec["I"]
    det = Iuu * Ivv - Iuv ** 2
    su, sv = tuple(s)[u], tuple(s)[v]
    a, b = (su * Ivv - sv * Iuv) / det, (sv * Iuu - su * Iuv) / det
    N = F.dot(n)
    sig = max(abs(N / sec["A"] + a * p + b * q) for p, q in sec["pts"])
    wu = max(p for p, _ in sec["pts"]) - min(p for p, _ in sec["pts"])
    wv = max(q for _, q in sec["pts"]) - min(q for _, q in sec["pts"])
    wide, thin = max(wu, wv), min(wu, wv)
    tau = 1.5 * math.hypot(tuple(F)[u], tuple(F)[v]) / sec["A"] + 3 * abs(Mo.dot(n)) / (wide * thin ** 2)
    return sig, tau, math.hypot(sig, math.sqrt(3) * tau)


def row(name, sec_area, load, sig, part, axis, peak=1.0, note=""):
    across = UP[part] == axis if part else False
    allow = ACROSS if across else ALONG
    way = ("across layers" if across else "along layers") if part else "steel"
    s = sig * peak
    ROWS.append((name, allow / s))
    print(f"{name:46s} A {sec_area:6.1f}  {load:26s} {s:6.1f} MPa  {way:13s} of {allow:3.0f}  margin {allow / s:5.2f} {note}")


# ---------------------------------------------------------------- the fork
def arm_loads(side, F):
    """The forces the wheel puts on one arm (side +1 right, -1 left) from a force F at the floor under the axis."""
    face = FK_FACE_R if side > 0 else FK_FACE_L
    yb = [HUB_Y0 + 3.5, HUB_Y1 - 3.5]                     # wheel bearings' middles
    ya = (FK_FACE_L - 1.5, FK_FACE_R + 1.5)               # where the axle bears in the arms
    share = ((0 - ya[0]) if side > 0 else (ya[1] - 0)) / (ya[1] - ya[0])
    here = (AX, AX + ya[1 if side > 0 else 0], Z0)
    out = []
    Fx, Fy, Fz = F
    if Fx:
        out.append(((Fx * share, 0, 0), here))
    if Fy:
        if Fy * side > 0:                                  # the wheel is pushed against this arm
            out.append(((0, Fy, 0), (AX, AX + face, Z0)))
        out.append(((0, 0, side * abs(Fy) * Z0 / (ya[1] - ya[0])), here))     # the couple of a force at the floor
        out.append(((0, 0, -side * abs(Fy) * Z0 / (ya[1] - ya[0])), here))
    if Fz:
        out.append(((0, 0, Fz * share), here))
    return out


def fork_cases():
    for k in range(8):
        a = math.radians(45 * k)
        yield f"250 N at {45 * k:3d} deg", (250 * math.cos(a), 250 * math.sin(a), 0)
    yield "660 N up", (0, 0, 660)


def worst(sec, axis, out, side):
    best = (0, "")
    for label, F in fork_cases():
        loads = arm_loads(side, F)
        couples = [loads]
        if F[1]:                                           # the couple's two signs, one at a time
            z = [i for i, (f, _) in enumerate(loads) if f[2]]
            couples = [[l for i, l in enumerate(loads) if i != j] for j in z[:2]]
        for c in couples:
            got = stress(sec, axis, out, c)[2] if c else 0
            if got > best[0]:
                best = (got, label)
    return best


def fork():
    f = S["pod fork"]
    print("\nPod fork (printed on its -x side: layers normal to x). peak 1.5: the review's FEM over its hand sum.")
    for side, name in ((1, "right"), (-1, "left")):
        for y in (9.5, 11.5, 13.5, 16.0):
            sec = cut(f, 1, AX + side * y, {0: (0, 100), 2: (50, 71)})
            sig, case = worst(sec, 1, side, side)
            row(f"deck, {name} of the neck, at y {side * y:+.1f}", sec["A"], case, sig, "pod fork", 1, 1.5)
        sec = cut(f, 2, 56.0, {1: (AX, 100) if side > 0 else (0, AX)})
        sig, case = worst(sec, 2, -1, side)
        row(f"{name} arm below the deck, z 56", sec["A"], case, sig, "pod fork", 2, 1.5)
    # the web over the axle: a short beam across the bore, carrying the right arm's share
    probe = cut(f, 0, AX, {1: (AX + FK_FACE_R + 0.5, AX + FK_FACE_R + 0.7), 2: (31, 45)})
    h = probe["A"] / 0.2
    b = AXLE_Y[1] - FK_FACE_R
    Zw = b * h * h / 6
    for label, load in (("660 N up", 660 * (0 - (FK_FACE_L - 1.5)) / (FK_FACE_R - FK_FACE_L + 3)),
                        ("250 N sideways (couple)", 250 * Z0 / (FK_FACE_R - FK_FACE_L + 3))):
        row(f"web over the axle, {h:.1f} high x {b:.1f}", b * h, label, load * 7.0 / 8 / Zw, "pod fork", 0)


def neck():
    f = S["pod fork"]
    print("\nNeck (lying, as test piece 1; the steel core yields and holds its plastic moment, 205 yield: 3.9 Nm)")
    for z in (68.5, 84.4):
        sec = cut(f, 2, z, {0: (AX - 12, AX + 12), 1: (AX - 12, AX + 12)})
        M_ = 250 * z - 3900
        sig = max(stress(sec, 2, -1, [((250 * math.cos(a), 250 * math.sin(a), 0), (AX, AX, 0))])[0]
                  for a in (math.radians(45 * k) for k in range(8))) * M_ / (250 * z)
        row(f"neck at z {z}", sec["A"], f"250 N side, {250 * z / 1000:.1f} Nm", sig, "pod fork", 2,
            note="(test 1 assumed passed)")


# ---------------------------------------------------------------- the frame
def columns():
    d = S["fixed deck"]
    print("\nFlange columns (deck printed top down: layers normal to z, the column stress is across them)")
    tension = [364, 421, 411, 377]                 # reviews/structures-2.md FEM, worst of 660 up and 250 sideways
    win = {0: [("column", {0: (49, 64.05), 1: (-1, 10.7)})],
           1: [("main column alone", {0: (72, 91.75), 1: (52.9, 66)}), ("second column alone", {0: (95.9, 101), 1: (40, 56)}),
               ("both, sharing", {0: (72, 101), 1: (40, 66)})],
           2: [("column", {0: (-1, 10.2), 1: (79, 91.9)})],
           3: [("column", {0: (43.8, 54.2), 1: (79, 91.9)})]}
    for i, parts in win.items():
        x, y = FLANGE_SCREWS[i]
        for name, w in parts:
            zs = (104, 112) if i else (110, 116)
            got = []
            for z in zs:
                if name == "both, sharing":
                    w2 = dict(w)
                sec = cut(d, 2, z, w)
                got.append((stress(sec, 2, 1, [((0, 0, -tension[i]), (x, y, 126))])[0], sec["A"], z))
            sig, A, z = max(got)
            if name == "second column alone":
                print(f"{'flange 1 second column':46s} not needed: with it cut through, the FEM's tensions move 2 N and the "
                      "main column 3 MPa (reviews/structures-2.md)")
                continue
            row(f"flange {i} {name}, z {z}", A, f"{tension[i]} N at its screw", sig, "fixed deck", 2)
    print("Ribs, web and corners: the FEM of reviews/structures-2.md (not sections; not re-run here). p90 or section MPa.")
    for name, sig, allow, way in (("web's end at the neck housing, in plane", 42, ALONG, "along layers"),
                                  ("web's end at the neck housing, across", 16, ACROSS, "across layers"),
                                  ("web stub and column 1's root", 18, ACROSS, "across layers"),
                                  ("web under column 1, x 72, in plane", 22, ALONG, "along layers"),
                                  ("flange 3 rib, sections, in plane", 28, ALONG, "along layers"),
                                  ("flange 3 rib's joint to the column (a point)", 46, ALONG, "along layers")):
        ROWS.append((name, allow / sig))
        print(f"{name:46s} {'':8s}  {'FEM':26s} {sig:6.1f} MPa  {way:13s} of {allow:3.0f}  margin {allow / sig:5.2f}")


def lugs():
    d = S["fixed deck"]
    print("\nLugs: shear across the layers' planes (18 MPa), with 150 N of friction, against 460 N a flange (review)")
    for i, rects in enumerate(LUGS):
        A = 0.0
        for x0, x1, y0, y1 in rects:
            s = d & block((x0, x1), (y0, y1), (116.5, 116.52))
            A += sum(v.volume for v in s.solids()) / 0.02 if s else 0
        need = 460
        cap = 150 + A * 18
        ROWS.append((f"lug {i}", cap / need))
        print(f"flange {i} lug{'':36s} A {A:6.1f}  {need} N side{'':17s} holds {cap:4.0f} N{'':20s} margin {cap / need:5.2f}")


# ---------------------------------------------------------------- the axle and the crown
def axle():
    a = S["shaft wheel axle 41.2"]
    sec = cut(a, 1, AX, {0: (AX - 5, AX + 5), 2: (Z0 - 5, Z0 + 5)})
    Iu, Iv, _ = sec["I"]
    Zs = min(Iu, Iv) / (max(abs(q) for _, q in sec["pts"]))
    ya, yb = (FK_FACE_L - 1.5, FK_FACE_R + 1.5), (HUB_Y0 + 3.5, HUB_Y1 - 3.5)
    print(f"\nWheel axle (steel), Z {Zs:.1f} mm3")
    for F in (660, 1320):
        at = [F * yb[1] / (yb[1] - yb[0]), -F * yb[0] / (yb[1] - yb[0])]           # loads at the two bearings
        RL = sum(P_ * (ya[1] - y) for P_, y in zip(at, yb)) / (ya[1] - ya[0])
        m = max(RL * (yb[0] - ya[0]), (F - RL) * (ya[1] - yb[1]))
        s = m / Zs
        ROWS.append((f"axle {F}", 205 / s))
        print(f"axle at {F} N up{'':31s} M {m / 1000:4.2f} Nm  {s:6.0f} MPa   margin {205 / s:4.2f} at 205 yield, {415 / s:4.2f} at 415")


def crown():
    c = P.CROWN
    teeth = P.crown()
    c.sections(E)
    root = max(float(h[0]) for h in c.H_fine) + 0.1
    s = teeth & block((0, 100), (AX + root, AX + root + T), (0, 100))
    one_tooth = max((x for x in s.solids() if x.center().Z > Z0 + 14 and abs(x.center().X - AX) < 3), key=lambda x: x.volume)
    I = one_tooth.matrix_of_inertia
    cen = one_tooth.center()
    second = [(I[0][0] + I[1][1] + I[2][2]) / 2 - I[i][i] for i in range(3)]
    A = one_tooth.volume / T
    Ixx = second[0] / T                                        # bending along the tooth's tangent (x, for the top tooth)
    half = one_tooth.bounding_box().size.X / 2
    lever = c.tip_h - root
    force = 980 / CROWN_RHO[0]
    print("\nCrown tooth (stall, all on one tooth at its tip and inner radius; wheel hub layers normal to y)")
    row(f"crown tooth root, {2 * half:.1f} thick, {lever:.1f} tall", A, f"{force:.0f} N at the tip", force * lever * half / Ixx,
        "wheel hub with crown", 1)
    Ft = 980 * CP_T / CROWN_T / R_POD
    face = P.PP_TOP - 67.5
    print("\nPod pinion (face cut to keep clear of the ring)")
    row(f"pod pinion tooth (Lewis, Y 0.30), {face:.1f} face", face * MOD * 2, f"{Ft:.0f} N", Ft / (face * MOD * 0.30), "pod pinion", 0)


def walls():
    """The thinnest plastic beside each insert: the widest ring round its hole that is still whole (within 0.5 %)."""
    hosts = {"axle": "pod fork", "clamp": "neck clutch pulley 30T", "jack pulley": "jack pulley 40T", "motor pulley": "motor pulley 40T",
             "bridge a": "fixed deck", "bridge b": "fixed deck", **{f"frame {i}": f"frame ledge {i}" for i in range(4)}}
    print("\nPlastic beside each insert (from 0.6 in, past the lead-in, over its 5.7)")
    for name, host in hosts.items():
        mouth, d = Vector(*M.INSERT_MOUTH[name]), Vector(*M.INSERT_DIR[name])
        z0 = 2.5 if name == "clamp" else 0.6              # the clamp's insert is test piece 2's own: its face is curved
        def whole(w):
            p = Plane(origin=mouth + d * z0, z_dir=d)
            ring = (Solid.make_cylinder(INSERT_D / 2 + w, INSERT_L - 0.1 - z0, p)
                    - Solid.make_cylinder(INSERT_D / 2 + 0.02, INSERT_L - 0.1 - z0, p))
            got = ring & S[host]
            return sum(x.volume for x in got.solids()) > 0.995 * ring.volume if got else False
        lo, hi = 0.0, 2.0
        for _ in range(7):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if whole(mid) else (lo, mid)
        print(f"  insert {name:14s} {lo:4.2f}{'+' if lo > 1.95 else ''} mm" + ("" if lo >= 1.19 else "   under 1.2")
              + ("   (from 2.5 in: nearer the mouth the pulley's curved face leaves less, as tested)" if name == "clamp" else ""))


if __name__ == "__main__":
    walls()
    fork()
    neck()
    columns()
    lugs()
    axle()
    crown()
    low = sorted(ROWS, key=lambda r: r[1])[:6]
    print("\nlowest margins: " + "; ".join(f"{n} {m:.2f}" for n, m in low))
