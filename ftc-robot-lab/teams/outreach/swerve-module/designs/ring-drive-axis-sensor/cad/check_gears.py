"""Turns each gear mesh through one full tooth in small steps.

    python3 check_gears.py

At every step: the teeth, as placed in the model, must not overlap; then the driven gear is turned each way until it
touches. The two angles are the mesh's real play; how much the touching angle wanders is the drive's unevenness, and
a jump in it would mean the teeth had lost contact. Spur meshes are worked in 2D on the model's own outlines, the
face gear on its own surface (the ruled height field the solid is built from) against the pinion's outline."""
import math, sys
import numpy as np
from matplotlib.path import Path as Poly

import gears
import printed as P
from layout import *

STEPS = 40


def rot(pts, deg, c):
    a = math.radians(deg)
    R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    return pts @ R.T + np.array(c)


def dense(o, step=0.08):
    out = []
    for p, q in zip(o, np.roll(o, -1, axis=0)):
        n = max(1, int(np.linalg.norm(q - p) / step))
        out += [p + (q - p) * k / n for k in range(n)]
    return np.array(out)


def overlap(a, b, ca, cb, reach):
    """Do the two outlines overlap? Each one's points, near the other gear, inside the other."""
    for pts, other, c in ((a, b, cb), (b, a, ca)):
        near = pts[np.linalg.norm(pts - np.array(c), axis=1) < reach[c]]
        if len(near) and Poly(other).contains_points(near).any():
            return True
    return False


def bisect(test, hi):
    if not test(hi):
        return hi
    lo = 0.0
    for _ in range(22):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if test(m) else (m, hi)
    return lo


def spur_mesh(name, z1, x1, thin1, ph1, c1, z2, x2, thin2, ph2, c2, want):
    g1 = dense(np.array(gears.outline(z1, MOD, x1, thin1, phase=ph1)))
    g2 = dense(np.array(gears.outline(z2, MOD, x2, thin2, phase=ph2)))
    reach = {c1: MOD * (z1 / 2 + 1 + x1) + 0.4, c2: MOD * (z2 / 2 + 1 + x2) + 0.4}
    r2 = MOD * z2 / 2
    fwd, back, bad = [], [], 0
    for k in range(STEPS + 1):
        d1 = 360 / z1 * k / STEPS
        a = rot(g1, d1, c1)
        hit = lambda extra: overlap(a, rot(g2, -d1 * z1 / z2 + extra, c2), c1, c2, reach)
        bad += hit(0.0)
        fwd.append(bisect(hit, 6.0))
        back.append(bisect(lambda e: hit(-e), 6.0))
    fwd, back = np.radians(fwd) * r2, np.radians(back) * r2
    play = fwd + back
    ok = not bad and play.min() > 0.02 and play.max() < want + 0.12
    print(f"{name}: overlaps {bad} of {STEPS + 1}; play at the pitch circle {play.min():.3f} to {play.max():.3f} mm "
          f"(named {want}); touching angle wanders {np.ptp(fwd):.3f} mm; {'ok' if ok else 'PROBLEM'}")
    return ok, float(play.mean())


def crown_mesh():
    c = P.CROWN
    rhos, secs = c.sections(E)
    # the surface as built: straight lines between the same-numbered points of neighbouring sections
    # (crown.solid's ruled faces), cut again at 121 radii; not the sections interpolated at one angle
    xyz = []
    for r, (T_, Y) in zip(rhos, secs):
        T_ = np.array(T_)
        xyz.append(np.stack([r * np.sin(T_), np.array(Y), r * np.cos(T_)], 1))
    fine_r = np.linspace(rhos[0], rhos[-1], 121)
    prof = []
    for r in fine_r:
        i = min(max(np.searchsorted(rhos, r) - 1, 0), len(rhos) - 2)
        f = (r - rhos[i]) / (rhos[i + 1] - rhos[i])
        q = xyz[i] * (1 - f) + xyz[i + 1] * f
        th = np.unwrap(np.arctan2(q[:, 0], q[:, 2]))
        th -= 2 * math.pi * math.floor((th[0] + 1e-9) / (2 * math.pi))
        prof.append((np.concatenate([th - 2 * math.pi, th, th + 2 * math.pi]), np.tile(q[:, 1], 3)))
    rhos = fine_r
    o = dense(np.array(gears.outline(CP_T, MOD, X_CP, 0.0, phase=P.CP_PHASE, deep=P.CP_DEEP)), 0.1)
    zs = np.linspace(43.0, 50.6, 77) - Z0             # pinion's face, from the axle
    u = np.repeat(o[None], len(zs), 0)

    def depth(phi, psi, shift=0.0):
        """Deepest the pinion's surface is inside the crown, along the axle."""
        a = math.radians(phi)
        x = math.cos(a) * o[:, 0] - math.sin(a) * o[:, 1]
        y = math.sin(a) * o[:, 0] + math.cos(a) * o[:, 1] + E
        X, Zz = np.broadcast_to(x, (len(zs), len(x))), np.broadcast_to(zs[:, None], (len(zs), len(x)))
        Y = np.broadcast_to(y, X.shape)
        rho = np.hypot(X, Zz)
        near = (rho >= rhos[0]) & (rho <= rhos[-1]) & (Y < c.tip_h + 1.0)
        if not near.any():
            return -1.0
        rn, th, yn = rho[near], np.mod(np.arctan2(X[near], Zz[near]) - math.radians(psi), 2 * math.pi), Y[near]
        H = np.stack([np.interp(th, T_, Yv) for T_, Yv in prof])
        i = np.clip(np.searchsorted(rhos, rn) - 1, 0, len(rhos) - 2)
        f = (rn - rhos[i]) / (rhos[i + 1] - rhos[i])
        n = np.arange(len(rn))
        h = H[i, n] * (1 - f) + H[i + 1, n] * f
        return float((h + shift - yn).max())

    def run(float_y):
        fwd, back, bad, worst = [], [], 0, -9
        for k in range(STEPS + 1):
            phi = 360 / CP_T * k / STEPS
            psi = phi * CP_T / CROWN_T
            hit = lambda extra: depth(phi, psi + extra, float_y) > 0.001
            d0 = depth(phi, psi, float_y)
            worst = max(worst, d0)
            bad += d0 > 0.001
            fwd.append(bisect(hit, 6.0))
            back.append(bisect(lambda e: hit(-e), 6.0))
        return np.radians(fwd) * R_CROWN, np.radians(back) * R_CROWN, bad, worst

    out = []
    near = far = FLOAT                            # the wheel's real float between the arms
    for float_y, label in ((0.0, "nominal"), (near, f"wheel floated {near:.2f} toward the pinion"), (-far, f"wheel floated {far:.2f} away")):
        fwd, back, bad, worst = run(float_y)
        play = fwd + back
        ok = not bad and play.min() > 0.02
        print(f"crown, {label}: overlaps {bad} of {STEPS + 1} (closest {-worst:.3f} mm); play {play.min():.3f} to {play.max():.3f} mm "
              f"(named {BL_CROWN}); touching angle wanders {np.ptp(fwd):.3f} mm; {'ok' if ok else 'PROBLEM'}")
        out.append((ok, float(play.mean())))
    _, _, bad, worst = run(FLOAT + 0.2)           # not counted: what a print 0.2 out toward the pinion does before shimming
    print(f"crown, 0.20 print error on top of the float, standard sleeves: overlaps {bad} of {STEPS + 1} (deepest {worst:.3f} mm): "
          f"fit the 1.3 (right) and 0.9 (left) sleeves, which take the wheel 0.2 back to the float case above")
    return all(o_[0] for o_ in out), out[0][1]


def contact_ratio(z1, x1, z2, x2):
    a0 = gears.ALPHA
    d = MOD * (z1 + z2) / 2
    ra = lambda z, x: MOD * (z / 2 + 1 + x)
    rb = lambda z: MOD * z / 2 * math.cos(a0)
    return (math.sqrt(ra(z1, x1) ** 2 - rb(z1) ** 2) + math.sqrt(ra(z2, x2) ** 2 - rb(z2) ** 2) - d * math.sin(a0)) / (math.pi * MOD * math.cos(a0))


if __name__ == "__main__":
    ok1, p_rp = spur_mesh("ring 23 / pod pinion 16", POD_T, X_POD, BL_RING_POD / 2, P.POD_PHASE, C,
                          RING_T, X_RING, BL_RING_POD / 2, P.RING23_PHASE, A, BL_RING_POD)
    ok2, p_jr = spur_mesh("jack 19 / ring 34", JACK_T, 0.0, BL_JACK_RING / 2, P.JACK_PHASE, JACK,
                          UP_T, 0.0, BL_JACK_RING / 2, P.RING34_PHASE, A, BL_JACK_RING)
    ok3, p_cr = crown_mesh()
    print(f"contact ratios: ring/pod {contact_ratio(RING_T, X_RING, POD_T, X_POD):.2f}, jack/ring {contact_ratio(JACK_T, 0, UP_T, 0):.2f}")
    # to the wheel: each mesh's play as an angle of its driven gear, times what follows it
    crown = math.degrees(p_cr / R_CROWN)
    podm = math.degrees(p_rp / R_POD) * CP_T / CROWN_T
    jackm = math.degrees(p_jr / R_UP) * (RING_T / POD_T) * CP_T / CROWN_T
    total = crown + podm + jackm
    print(f"drive play at the wheel (measured in the model): crown {crown:.2f} + ring/pod {podm:.2f} + jack/ring {jackm:.2f} "
          f"= {total:.2f} deg = {math.radians(total) * 30:.2f} mm at the tyre")
    steer = math.degrees(0.25 / (NECK_T * T.PITCH / (2 * math.pi)))
    print(f"steering: no gear in the path; belt play 0.25 mm (design, assumed) = {steer:.2f} deg of the wheel's heading")
    sys.exit(not (ok1 and ok2 and ok3))
