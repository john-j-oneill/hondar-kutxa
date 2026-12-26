#!/usr/bin/env python3
"""Arm kinematics for flower-claim, v2.3: wrist targets per pose, elbow and shoulder from two-link IK.

    python3 analysis/poses.py          prints the table and the static moments and stability margins

The head is level in every pose (the wrist servo holds it), so each pose is set by the wrist position
alone. Robot frame, inches: x forward, z up. Shoulder pivot S = (0, 7.25); links L1 = L2 = 11.5.
Angles are degrees, counter-clockwise from +x (up when x is forward). Each link's "absolute" angle is
its direction in the x-z plane. The elbow branch is the one that keeps the elbow where the pose needs it.
"""
import math

S = (0.0, 7.25)
L1 = L2 = 11.5
Y_ARM = 4.5            # the two arm sides straddle the head (head half-width 4.2 + clearance)
W_START = (0.4, 7.65)  # STOW wrist; head underside 4.07 clears the deck top 4.0 (v2.5: unchanged)
REAR_AXLE = -7.0       # rear passive axle, moved back from -6.0 so SCOOP does not tip (v2.3)
FRONT_AXLE = 6.0

# name: (wrist x, wrist z, elbow branch, note)
POSES = {
    "start": (0.4, 7.65, None, "STOW: head nested on the deck, arm folded back over the rear"),
    "drop": (6.5, 7.65, None, "DROP: head over the deck front edge, floor 4.45 above tiles; D falls from it"),
    "half": (7.0, 9.5, None, "HALF: head lifting off the drop, elbow over the shoulder (keeps the elbow moment at 3.4 N m, not 5.8)"),
    "scoop": (-10.2, 3.65, None, "SCOOP: head folded back, level, floor 0.45 above tiles"),
    "place": (8.0, 25.8, None, "PLACE: aperture over the bore (x 10.0), head plate underside 22.22 (floor 22.62; v2.4: 27.0 / 23.80)"),
    "score": (8.0, 25.8, None, "SCORE: as PLACE, trap open"),
}


def ik(wx, wz, branch):
    """Elbow for a wrist position. branch +1 or -1 picks one of the two circle intersections."""
    dx, dz = wx - S[0], wz - S[1]
    d = math.hypot(dx, dz)
    if d > L1 + L2 or d < 1e-9:
        raise ValueError(f"wrist {wx, wz} out of reach ({d:.2f})")
    h = math.sqrt(max(L1 * L1 - (d / 2) ** 2, 0))
    ux, uz = dx / d, dz / d
    mx, mz = S[0] + dx / 2, S[1] + dz / 2
    ex, ez = mx - branch * h * uz, mz + branch * h * ux
    return (ex, ez)


def angles(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def joints(name):
    wx, wz, br, note = POSES[name]
    if br is None:   # the elbow above the deck (z >= 4.5) and at the lower height of the two, for STOW
        opts = [ik(wx, wz, b) for b in (+1, -1)]
        opts = [e for e in opts if e[1] >= 4.5] or opts
        E = min(opts, key=lambda e: e[1]) if name == "start" else max(opts, key=lambda e: e[1])
    else:
        E = ik(wx, wz, br)
    W = (wx, wz)
    return dict(S=S, E=E, W=W, alpha=angles(S, E), beta=angles(E, W), note=note)


def deltas(name):
    """Layout rotations for a pose, from the start pose: each group turns about its own pivot."""
    j, j0 = joints(name), joints("start")
    d_sh = j["alpha"] - j0["alpha"]                       # shoulder group, about S
    d_el = (j["beta"] - j0["beta"]) - d_sh                # elbow group, about the start elbow
    d_wr = -(j["beta"] - j0["beta"])                      # wrist group, keeps the head level
    return dict(shoulder=d_sh, elbow=d_el, wrist=d_wr)


def layout_rot(d):
    """The layout turns a part by rot_y = -(angle), because a positive y turn tips the front end down."""
    return {k: -v for k, v in d.items()}


def masses():
    """Masses and their lever positions (inches) for the static moments. Chassis, head and links are from
    concept.md (sourced where the part is in the BOM, assumed otherwise); cargo is the case mass in the
    head. Cargo sits in the lane: N1 ahead of the wrist by 1.83, N2 behind it by 1.92."""
    return dict(chassis=2.30, head=1.70, upper_arm=0.40, forearm=0.35, elbow=0.28, wrist_servo=0.062)


# case mass carried in the lane, per pose (kg): the two NECTARs (0.0 / 0.6 / 1.0 kg cases) are captured
# at SCOOP and stay in the lane until the score; the preload D is light enough to ignore
# Design case: two NECTARs at the top of the team's assumed mass range (60 g each, flight_shared.json).
# The 1.0 kg stress case of v2.2 is kept in needs.py as a sensitivity, because no ball is that heavy.
CARGO = {"start": 0.0, "drop": 0.0, "half": 0.12, "scoop": 0.12, "place": 0.12, "score": 0.06}


def moments(name, cargo_kg=None):  # cargo_kg overrides CARGO
    """Static moments (N m) about the shoulder and the elbow, the centre of mass and the tipping margins."""
    if cargo_kg is None:
        cargo_kg = CARGO[name]
    j = joints(name)
    m = masses()
    G = 9.81 * 0.0254                       # kg x inch -> N m per (kg in)
    wx, wz = j["W"]
    ex, ez = j["E"]
    parts = [  # (mass kg, x, z), in this order
        (m["chassis"], 0.0, 2.0),                       # 0 chassis, on the wheels
        (m["head"], wx - 0.21, wz - 1.6),               # 1 head
        (m["upper_arm"], (S[0] + ex) / 2, (S[1] + ez) / 2),   # 2
        (m["forearm"], (ex + wx) / 2, (ez + wz) / 2),   # 3
        (m["elbow"], ex, ez),                           # 4 elbow motor
        (m["wrist_servo"], wx, wz),                     # 5
        (cargo_kg / 2, wx + 1.83, wz - 1.38),           # 6 N1 in the lane
        (cargo_kg / 2, wx - 1.92, wz - 1.38),           # 7 N2 behind it
    ]
    mass = sum(p[0] for p in parts)
    xcom = sum(p[0] * p[1] for p in parts) / mass
    sh = sum(p[0] * (p[1] - S[0]) for i, p in enumerate(parts) if i) * G       # all but the chassis
    distal = [parts[i] for i in (1, 3, 5, 6, 7)]                                # beyond the elbow
    el = sum(p[0] * (p[1] - ex) for p in distal) * G
    wr = sum(p[0] * (p[1] - wx) for p in (parts[1], parts[5], parts[6], parts[7])) * G   # beyond the wrist
    return dict(mass=mass, xcom=xcom, shoulder_nm=sh, elbow_nm=el, wrist_nm=wr,
                margin_front=FRONT_AXLE - xcom, margin_rear=xcom - REAR_AXLE, cargo=cargo_kg)


if __name__ == "__main__":
    for n in POSES:
        j = joints(n)
        d = deltas(n)
        m = moments(n)
        print(f"{n:6s} W=({j['W'][0]:6.2f},{j['W'][1]:5.2f}) E=({j['E'][0]:6.2f},{j['E'][1]:6.2f}) "
              f"alpha={j['alpha']:7.2f} beta={j['beta']:7.2f} "
              f"d_sh={d['shoulder']:7.2f} d_el={d['elbow']:7.2f} d_wr={d['wrist']:7.2f} | "
              f"shoulder {m['shoulder_nm']:6.2f} N m, elbow {m['elbow_nm']:6.2f} N m, "
              f"com x {m['xcom']:6.2f} margins {m['margin_front']:5.2f}/{m['margin_rear']:5.2f} cargo {m['cargo']}")
        print(f"       {j['note']}")


def joints_from(wx, wz):
    """Joints for any wrist target, with the elbow branch rule of joints() for non-STOW poses (v2.5, for sweeps)."""
    opts = [ik(wx, wz, b) for b in (+1, -1)]
    E = max(opts, key=lambda e: e[1])
    return dict(S=S, E=E, W=(wx, wz), alpha=angles(S, E), beta=angles(E, (wx, wz)))
