"""Expansion extents of the arm for flower-claim v2.5: height at PLACE with the elbow on its stop, length at SCOOP and
forward reach with the elbow over-travelled. Run: python3 analysis/excess.py"""
import importlib.util, json, math, sys
from pathlib import Path
F = Path(__file__).resolve().parent.parent
ROOT = F.parents[4]
sys.path.insert(0, str(F / "analysis"))
spec = importlib.util.spec_from_file_location("lc", ROOT / "scripts" / "layout.py")
lc = importlib.util.module_from_spec(spec); spec.loader.exec_module(lc)
import poses as P
data = json.loads((F / "layout.json").read_text()); parts = data["parts"]
S, E0, W0 = P.S, P.joints("start")["E"], P.joints("start")["W"]
a0, b0 = P.joints("start")["alpha"], P.joints("start")["beta"]

def pose_from_alpha_bend(alpha, bend):
    """Shoulder at alpha, elbow at relative bend (beta - alpha), wrist placed by IK, head kept level."""
    beta = alpha + bend
    E = (S[0] + P.L1 * math.cos(math.radians(alpha)), S[1] + P.L1 * math.sin(math.radians(alpha)))
    W = (E[0] + P.L2 * math.cos(math.radians(beta)), E[1] + P.L2 * math.sin(math.radians(beta)))
    d_sh = alpha - a0; d_el = (beta - b0) - d_sh; d_wr = -(beta - b0)
    r = P.layout_rot({"shoulder": d_sh, "elbow": d_el, "wrist": d_wr})
    return {"moves": {"shoulder": {"rot": [0, round(r["shoulder"], 4), 0], "about": [0, 0, S[1]]},
                      "elbow": {"rot": [0, round(r["elbow"], 4), 0], "about": [E0[0], 0, E0[1]]},
                      "wrist": {"rot": [0, round(r["wrist"], 4), 0], "about": [W0[0], 0, W0[1]]}}}, E, W

def extents(pose):
    boxes = []
    for p in parts:
        if p["group"] in ("ball", "field"): continue
        s = lc.placed(lc.in_mm(p), {"moves": {k: lc.in_mm(t) for k, t in pose["moves"].items()}})
        boxes.append(s.bounding_box())
    xs = [(b.min.X / 25.4, b.max.X / 25.4) for b in boxes]; zs = [(b.min.Z / 25.4, b.max.Z / 25.4) for b in boxes]
    return round(max(x[1] for x in xs) - min(x[0] for x in xs), 2), round(max(z[1] for z in zs), 2), round(min(x[0] for x in xs), 2), round(max(x[1] for x in xs), 2)

jP = P.joints("place"); bendP = jP["beta"] - jP["alpha"]
print("PLACE bend", round(bendP, 2))
pl, _, Wp = pose_from_alpha_bend(jP["alpha"], bendP)
print("PLACE (length, top, xmin, xmax):", extents(pl))
# PLACE excess: shoulder driven back to the height peak with the elbow held at the PLACE stop
peak_alpha = 90 + (-bendP) / 2 * 0 + 0
best = None
for a10 in range(900, 1400, 2):
    a = a10 / 10
    pose, E, W = pose_from_alpha_bend(a, bendP)
    if best is None or W[1] > best[0]: best = (W[1], a, extents(pose))
print("PLACE excess, elbow at stop, highest wrist: wrist z %.2f at shoulder %.1f; (length, top, xmin, xmax) %s" % (best[0], best[1], best[2]))
# SCOOP: elbow over-travel past the SCOOP pose (shoulder on its stop)
aS = P.joints("scoop")["alpha"]; bS = P.joints("scoop")["beta"] - aS
for dz in (0.0, 0.5, 2.0, 10.0):
    pose, E, W = pose_from_alpha_bend(aS, bS - dz)
    print("SCOOP over-travel %4.1f deg: wrist (%.2f, %.2f), (length, top, xmin, xmax) %s" % (dz, W[0], W[1], extents(pose)))
print("forward excess: shoulder below DROP (77.07) with the elbow at the PLACE stop")
for a in (77.07, 72, 68, 64, 60):
    pose, E, W = pose_from_alpha_bend(a, bendP)
    print("  shoulder %5.2f: wrist (%.2f, %.2f), (length, top, xmin, xmax) %s" % (a, W[0], W[1], extents(pose)))
print("forward at DROP with the elbow folded (DROP pose):", extents(pose_from_alpha_bend(P.joints("drop")["alpha"], P.joints("drop")["beta"]-P.joints("drop")["alpha"])[0]))
