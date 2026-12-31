"""Hand sums for the frame, on sections cut from the real side part. python3 strength.py

PETG 50 MPa along layers (stress in the x-y plane), 30 across (stress in z): both assumed. Every part prints as it
stands on the robot, so layers are level. Margin = strength / stress; aim 1.3. Loads: the module's (ledge screws
364 / 421 / 411 / 377 N, flanges held sideways up to 460 N), duty.md's knocks. Module-0 coordinates."""
import math

from build123d import Solid

import frame as F

ALONG, ACROSS = 50.0, 30.0
E, G_ = 2000.0, 700.0            # MPa, printed PETG: assumed
PULL = (364, 421, 411, 377)
SIDE = 460.0
INSERT_PULLOUT = 1170.0          # allowed_parts.csv: second-hand figure for an M3 insert in PETG
PRELOAD = 500.0                  # assumed, as in the module's sums
ROWS = []

FRAME = F.side() + (F.T(3) * F.side())      # both sides that meet at corner 0


def row(name, margin, note=""):
    ROWS.append((name, margin, note))


def section(axis, at, x=(-10, 130), y=(-10, 130), z=(0, 130)):
    """Cut the frame by the plane axis = at, inside the box. Returns area, centre, and for each of the two other axes
    the second moment about it and the farthest fibre: {axis: (I, c)} for bending in which stress varies along it."""
    lim = {"x": x, "y": y, "z": z, axis: (at - 0.01, at + 0.01)}
    cut = FRAME & F.block(lim["x"], lim["y"], lim["z"])
    other = [a for a in "xyz" if a != axis]
    i, j = ("xyz".index(a) for a in other)
    A = Su = Sv = Iu = Iv = 0.0
    pts_all = []
    for s in cut.solids():
        for f in s.faces():
            b = f.bounding_box()
            if abs(getattr(b.max, axis.upper()) - (at + 0.01)) > 1e-6 or abs(getattr(b.min, axis.upper()) - (at + 0.01)) > 1e-6:
                continue
            v, t = f.tessellate(0.05)
            for tri in t:
                p = [(tuple(v[k])[i], tuple(v[k])[j]) for k in tri]
                a = abs((p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[2][0] - p[0][0]) * (p[1][1] - p[0][1])) / 2
                cu, cv = sum(q[0] for q in p) / 3, sum(q[1] for q in p) / 3
                A += a
                Su += a * cu
                Sv += a * cv
                Iu += a / 12 * (sum(q[0] ** 2 for q in p) + 9 * cu ** 2)
                Iv += a / 12 * (sum(q[1] ** 2 for q in p) + 9 * cv ** 2)
                pts_all += p
    assert A > 0, (axis, at)
    cu, cv = Su / A, Sv / A
    I = {other[0]: (Iu - A * cu ** 2, max(abs(q[0] - cu) for q in pts_all)),
         other[1]: (Iv - A * cv ** 2, max(abs(q[1] - cv) for q in pts_all))}
    return A, {other[0]: cu, other[1]: cv}, I


def stress(M, I):
    return M * I[1] / I[0]


# ---------------------------------------------------------------- the screws and inserts
for i, p in enumerate(PULL):
    row(f"ledge {i} insert pull-out ({p} N)", INSERT_PULLOUT / p, "second-hand 1170 N")
row("ledge 1 joint stays closed (421 N on the screw)", PRELOAD / max(PULL), "assumed 500 N preload; the module's figure")

# ---------------------------------------------------------------- ledges pulled up by their screws
(x0, y0), _, _, _ = F.L.FLANGE_SCREWS
# ledge 0: cantilever from the x = 100 arm, bent in the x-z plane (stress along x, in the layers)
A, c, I = section("x", F.F0 - 0.1, y=(-1, 17), z=(10, 100))
row("ledge 0 hook at its root, screw 364 N up", ALONG / (stress(PULL[0] * (F.F0 - x0), I["z"]) + 0), f"section {A:.0f} mm2")
A, c, I = section("z", 92.0, x=(60, 70.9), y=(-1, 17))
ecc = abs(c["y"] - y0)
row("ledge 0 post above the hook, 364 N in tension", ACROSS / (PULL[0] / A + stress(PULL[0] * ecc, I["y"])), f"{A:.0f} mm2")
for i in (1, 2, 3):
    x, y = F.L.FLANGE_SCREWS[i]
    if i == 1:
        A, c, I = section("x", F.F0 - 0.1, y=(50, 70), z=(95, 119))
        arm_ = F.F0 - x
    else:
        A, c, I = section("y", F.F0 - 0.1, x=(x - 12, x + 12), z=(95, 119))
        arm_ = F.F0 - y
    s = stress(PULL[i] * arm_, I["z"]) + 1.5 * PULL[i] / A
    row(f"ledge {i} root on its arm, {PULL[i]} N up", ACROSS / s, f"{A:.0f} mm2")

# ---------------------------------------------------------------- ledges pushed sideways (lugs)
A, c, I = section("z", 87.5, x=(60, 70.9), y=(-1, 17))
h = 116.0 - 87.5
I0x, I0y = I["x"], I["y"]                     # stress varying along x (force in x), and along y (force in y)
for tag, J in (("x", I0x), ("y", I0y)):
    s = stress(SIDE * h, J) + 0
    row(f"ledge 0 post, the full 460 N along {tag}", ACROSS / s, "can it take the whole lug load alone")
# how much it really gets: it is soft, the other ledges are stubs on the arms. 0.2 mm: assumed misfit between notches
k0 = {t: 3 * E * J[0] / h ** 3 for t, J in (("x", I0x), ("y", I0y))}
for tag, J in (("x", I0x), ("y", I0y)):
    share = min(SIDE, k0[tag] * 0.2)
    row(f"ledge 0 post, its own share along {tag} ({share:.0f} N at 0.2 mm)", ACROSS / stress(share * h, J),
        f"{k0[tag]:.0f} N/mm")
for i in (1, 2, 3):
    x, y = F.L.FLANGE_SCREWS[i]
    if i == 1:     # out along x: force y bends it
        A, c, I = section("x", F.F0 - 0.1, y=(50, 70), z=(95, 119))
        M, J = SIDE * (F.F0 - x), I["y"]
    else:
        A, c, I = section("y", F.F0 - 0.1, x=(x - 12, x + 12), z=(95, 119))
        M, J = SIDE * (F.F0 - y), I["x"]
    row(f"ledge {i} root, 460 N sideways", ALONG / (stress(M, J) + 1.5 * SIDE / A), "in the layers")

# ---------------------------------------------------------------- 2,000 N on the robot's corner
# 45 degrees on the module's corner: 1,414 N along x and along y. Into the frame through the lugs, and the flanges
# bear on the arms' faces 0.3 away. The arm is a beam from the side wall to the other arm; its load ends up as
# squeeze along the walls.
L_ARM = F.F0 + F.BH / 2 - F.T_WALL / 2


def arm_beam(axis, d, load):
    """Bending in the arm's face direction, section cut at distance d from the robot's edge."""
    a = d - F.T_WALL / 2
    M = load * a * (L_ARM - a) / L_ARM
    if axis == "A":
        _, _, I = section("y", d, x=(99, 114), z=(0, 130))
        return M / (I["x"][0] / I["x"][1])
    _, _, I = section("x", d, y=(99, 114), z=(0, 130))
    return M / (I["y"][0] / I["y"][1])


row("x arm, one lug's 460 N at ledge 1", ALONG / arm_beam("A", 59.35, SIDE), "")
row("y arm, a lug's 460 N at ledge 3", ALONG / arm_beam("B", 49.0, SIDE), "")
row("x arm, all 1,414 N on flange 1 (lugs gone)", ALONG / arm_beam("A", 59.35, 1414), "the worst reading")
row("y arm, half of 1,414 N on flange 3 (lugs gone)", ALONG / arm_beam("B", 49.0, 707), "")
A, _, _ = section("x", 110.0, y=(-1, 13), z=(0, 130))
row("side wall squeezed by 1,414 N (infill not counted)", ALONG / (1414 / (2 * 1.6 * (103 + 12))), "")
row("lugs: 4 x 460 N against 1,414 N a way", 4 * SIDE / 1414, "")
row("x arm at 4,000 N peak, lugs sharing", ALONG / arm_beam("A", 59.35, 2 * SIDE), "lug load doubled")

# ---------------------------------------------------------------- the side wall as a box (skins of 4 lines, 1.6)
T, H, t = F.T_WALL, F.ZW - F.Z0, 1.6
Am, per = (T - t) * (H - t), 2 * ((T - t) + (H - t))
J = 4 * Am ** 2 * t / per
I = (T * H ** 3 - (T - 2 * t) * (H - 2 * t) ** 3) / 12
Z = I / (H / 2)
span = F.W - 2 * F.F0
row("side wall, 660 N up through one wheel (330 N a side)", ALONG / (330 * span / 2 / Z), "bending")
T_wheel = 25.0 * (F.W - 76) / 4
row("side wall in twist, one wheel off the floor", 0.5 * ACROSS / (T_wheel / (2 * Am * t)), "shear, 15 MPa allowed")

# F1: 30 N sideways at the floor under one wheel. The moment goes into the two sides at that corner as vertical forces.
M_side = 30.0 * 118.0
F_v = M_side / 89.0                              # ledge 0 (y 6) against ledges 2 and 3 (y 95)
sag = F_v * span ** 3 / (3 * E * I)
tilt_f1 = math.degrees(sag / 89.0)
# one wheel off the floor: a square of four side beams, corner loads +-P
P, Lw = 25.0, F.W - 76.0                         # 10 kg on three wheels; L = wheel spacing (pessimistic)
w = P * Lw ** 3 / 8 * (1 / (2 * G_ * J) + 1 / (6 * E * I))

# ---------------------------------------------------------------- corner key and battery catch
row("corner key waist in shear (12 deep), 200 N", 0.6 * ACROSS / (200 / (F.KEY_W0 * 12)), "load is assumed; the module ties the corner too")
pull = 0.567 * 9.81 * 10                         # 10 g bump
s = pull / (16 * 3) + pull * (F.HOOK + 1.5) / (16 * 3 ** 2 / 6)
row("battery catch, 10 g upward bump (assumed)", ACROSS / s, f"{pull:.0f} N")

if __name__ == "__main__":
    for name, m, note in ROWS:
        print(f"{'  LOW ' if m < 1.3 else '      '}{m:6.2f}  {name}" + (f"  [{note}]" if note else ""))
    print(f"\nside wall: J {J:.0f} mm4, I {I:.0f} mm4")
    print(f"F1, 30 N sideways at a wheel: steering axis tilts {tilt_f1:.2f} deg (limit 1; screws and seats not counted)")
    print(f"one wheel off the floor: the frame twists so that wheel stands {4 * w:.1f} mm up; axes tilt {math.degrees(2 * w / Lw):.2f} deg")
