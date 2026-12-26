#!/usr/bin/env python3
"""What each motor and servo of flower-claim must give at its mechanism, from the poses in analysis/poses.py.

    python3 analysis/needs.py          prints the table
    python3 analysis/needs.py --write  also writes spec, ratio, needs_rpm and needs_nm into concept.json

Torque: the worst static moment over all poses, with the cargo each pose carries (poses.CARGO), at the
joint, divided by the efficiency of the printed gear stages between the motor and the joint (folded in,
because check_concept.py does not model efficiency). Speed: assumed, a full-range move in MOVE_S seconds.
Sensitivity: the 1.0 kg cargo case of v2.2 is printed at the end, not used.
"""
import json, math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import poses as P

folder = Path([a for a in sys.argv[1:] if not a.startswith("--")][0]) if [a for a in sys.argv[1:] if not a.startswith("--")] else HERE.parent
G = 9.81
MOVE_S = 2.0          # assumed: a full-range driver move takes 2 s
EFF = 0.9             # assumed: efficiency of one printed 30T:60T stage (concept.md)
WHEEL_IN = 90 / 25.4  # REV-41-1354
PINION_IN = 1.0       # assumed: servo output radius for the trap and blade (both are 1.0 in)


def up(x, step):
    return math.ceil(x / step) * step


names = list(P.POSES)
M = {n: P.moments(n) for n in names}
worst_sh = max(names, key=lambda n: abs(M[n]["shoulder_nm"]))
worst_el = max(names, key=lambda n: abs(M[n]["elbow_nm"]))
worst_wr = max(names, key=lambda n: abs(M[n]["wrist_nm"]))
sh_nm = abs(M[worst_sh]["shoulder_nm"])
el_nm = abs(M[worst_el]["elbow_nm"])
wr_nm = abs(M[worst_wr]["wrist_nm"])

# drive: front axle takes the most weight at the pose where the centre of mass is furthest forward
front = lambda n: (M[n]["xcom"] - P.REAR_AXLE) / (P.FRONT_AXLE - P.REAR_AXLE)
worst_dr = max(names, key=lambda n: front(n) * M[n]["mass"])
MU = 0.8              # assumed: rubber wheel on the field tile, the high end
f_total = MU * M[worst_dr]["mass"] * G * front(worst_dr)
wheel_r_m = (90 / 2) / 1000
drive_top = 12.0      # assumed: top speed a rookie driver uses for a driven move, in/s

rows = {}
rows["drive"] = dict(needs_rpm=up(drive_top / (math.pi * WHEEL_IN) * 60, 1),
                     needs_nm=up(f_total / 2 * wheel_r_m, 0.01),
                     note=f"front share {front(worst_dr):.2f} at {worst_dr}, mass {M[worst_dr]['mass']:.2f} kg, mu {MU}, top {drive_top} in/s assumed")
rows["shoulder"] = dict(needs_rpm=up(180 / 360 / MOVE_S * 60, 0.1),
                        needs_nm=up(sh_nm / EFF ** 2, 0.01),
                        note=f"worst {sh_nm:.2f} N m at {worst_sh} / {EFF}^2 (two stages)")
rows["elbow"] = dict(needs_rpm=up(180 / 360 / MOVE_S * 60, 0.1),
                     needs_nm=up(el_nm / EFF, 0.01),
                     note=f"worst {el_nm:.2f} N m at {worst_el} / {EFF} (one stage)")
rows["wrist"] = dict(needs_rpm=up(180 / 360 / MOVE_S * 60, 0.1),
                     needs_nm=up(wr_nm * 2, 0.01),
                     note=f"worst {wr_nm:.2f} N m at {worst_wr}, x2 dynamic assumed")
f_trap = 0.3 * 2 * 0.060 * G                      # friction on the two NECTARs, mu 0.3, 60 g each (assumed)
rows["trap"] = dict(needs_rpm=up(rpm := (1.95 / PINION_IN) / MOVE_S * 60 / (2 * math.pi), 0.1),
                    needs_nm=up(f_trap * PINION_IN * 0.0254 * 2, 0.001),
                    note=f"friction {f_trap:.2f} N, pinion {PINION_IN} in, x2 safety; 1.95 in leaf travel")
rows["blade"] = dict(needs_rpm=up((4.04 / PINION_IN) / MOVE_S * 60 / (2 * math.pi), 0.1),
                     needs_nm=up(1.0 * PINION_IN * 0.0254, 0.001),
                     note=f"1.0 N assumed push, pinion {PINION_IN} in; 4.04 in stroke")

for n in names:
    m = M[n]
    print(f"{n:6s} shoulder {m['shoulder_nm']:6.2f}  elbow {m['elbow_nm']:6.2f}  wrist {m['wrist_nm']:6.3f} N m  com {m['xcom']:6.2f}  "
          f"front/rear margin {m['margin_front']:5.2f}/{m['margin_rear']:5.2f}  cargo {m['cargo']} kg")
for k, v in rows.items():
    print(f"{k:9s} needs {v['needs_rpm']:>6g} rpm  {v['needs_nm']:>6g} N m   {v['note']}")
stress = P.moments(worst_el, 1.0)
print(f"sensitivity: with 1.0 kg of cargo (v2.2 stress case), elbow at {worst_el} would be {abs(stress['elbow_nm']):.2f} N m; "
      f"shoulder {abs(P.moments(worst_sh, 1.0)['shoulder_nm']):.2f} N m")

if "--write" in sys.argv:
    path = folder / "concept.json"
    c = json.loads(path.read_text())
    first = {"drive": "drive", "shoulder": "shoulder", "elbow": "elbow", "wrist": "wrist", "twin-panel": "trap", "blade": "blade"}
    ratios = {"drive": 1, "shoulder": 4, "elbow": 2, "wrist": 1, "trap": 1, "blade": 1}
    spec = {"drive": "REV-41-1300", "shoulder": "REV-41-1300", "elbow": "REV-41-1300",
            "wrist": "REV-41-3334", "trap": "REV-41-3334", "blade": "REV-41-3334"}
    for m in c["motors"] + c["servos"]:
        key = next(v for k, v in first.items() if m["job"].lower().startswith(k))
        m["spec"], m["ratio"] = spec[key], ratios[key]
        m["needs_rpm"], m["needs_nm"] = rows[key]["needs_rpm"], round(rows[key]["needs_nm"], 3)
    c["airborne"] = True
    path.write_text(json.dumps(c, indent=1) + "\n")
    print("wrote", path)
