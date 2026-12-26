#!/usr/bin/env python3
"""Work out what each motor and servo of flower-claim must give at its mechanism, and write it into concept.json.

    python3 analysis/needs.py   (run from the concept folder, or with its path as the first argument)

Inputs: sourced numbers from inventory/motor_specs.csv (read by check_concept.py, not here), the masses and
joint torques from analysis/geometry_output.txt (computed by geometry_check.py), and the assumptions below.
Speed = what the job needs at the mechanism. Torque = the most it needs at the mechanism with its worst load.
Printed-gear efficiency is folded into the torque need, because check_concept.py does not model it.
"""
import json, math, sys
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]
folder = Path(args[0]) if args else Path(__file__).resolve().parent.parent
G = 9.81
MOVE_S = 2.0            # assumed: a full-range driver move takes 2 s
EFF = 0.9               # assumed: efficiency of one printed 30T/60T stage (concept.md, Elbow)

def rpm_from_rad_s(w):
    return w * 60 / (2 * math.pi)

def up(x, step):
    return math.ceil(x / step) * step

rows = {}

# Drive: traction at the front axle, PLACE worst cargo (6.03 kg total, CoM +3.80 in, front axle +6.0, rear -6.5, robot frame)
mass, com, front, rear = 6.03, 3.80, 6.0, -6.5
mu = 0.8                                  # assumed: rubber wheel on the field tile, worst case
share_front = (com - rear) / (front - rear)
f_total = mu * mass * G * share_front     # N, both driven wheels
wheel_r = 90 / 2 / 1000                   # m, REV-41-1354 90 mm
wheel_in = 90 / 25.4
top_in_s = 12.0                           # assumed: rookie top speed for a driven move
rows["drive"] = dict(
    needs_rpm=up(top_in_s / (math.pi * wheel_in) * 60, 1),
    needs_nm=up(f_total / 2 * wheel_r, 0.01),
    notes=f"front share {share_front:.3f}, traction {f_total:.1f} N at mu {mu}, top {top_in_s} in/s assumed")

# Shoulder: raw worst static moment 5.76 N m (geometry_output, cargo 1.0 kg), two printed 2:1 stages -> 4:1
shoulder_raw = 5.76
stages = 2
rows["shoulder"] = dict(
    needs_rpm=up(180 / 360 / MOVE_S * 60, 0.1),
    needs_nm=up(shoulder_raw / EFF ** stages, 0.01),
    notes=f"raw {shoulder_raw} N m / eff {EFF}^{stages}; 180 deg in {MOVE_S} s assumed")

# Elbow: raw 5.64 N m (PLACE worst cargo), one printed 2:1 stage
elbow_raw = 5.64
rows["elbow"] = dict(
    needs_rpm=up(180 / 360 / MOVE_S * 60, 0.1),
    needs_nm=up(elbow_raw / EFF, 0.01),
    notes=f"raw {elbow_raw} N m / eff {EFF}; 180 deg in {MOVE_S} s assumed")

# Wrist (REV-41-3334, ratio 1): static 0.10 N m with cargo, x2 assumed for dynamic loads
rows["wrist"] = dict(
    needs_rpm=up(180 / 360 / MOVE_S * 60, 0.1),
    needs_nm=up(0.10 * 2, 0.01),
    notes="static 0.10 N m x2 dynamic assumed; 180 deg in 2 s assumed")

# Trap panels: two NECTAR on closed panels (2 x 60 g max), friction mu 0.3, pinion radius 0.5 in (assumed)
pinion_m = 1.0 * 0.0254                   # assumed: 1.0 in pinion/crank radius on both servo outputs
force = 0.3 * 2 * 0.060 * G
travel_rad = 1.95 / 1.0                   # one leaf, 1.95 in, over a 1.0 in pinion
rows["trap"] = dict(
    needs_rpm=up(rpm_from_rad_s(travel_rad / MOVE_S), 0.1),
    needs_nm=up(force * pinion_m * 2, 0.001),
    notes=f"friction {force:.2f} N, pinion 1.0 in, x2 safety; 1.95 in leaf travel in {MOVE_S} s")

# Blade: 4.04 in push on a 1.0 in radius (assumed), 1.0 N assumed force on the ball and floor
blade_rad = 4.04 / 1.0                   # 4.04 in over a 1.0 in radius = 231 deg of servo travel (assumed 270 deg range)
rows["blade"] = dict(
    needs_rpm=up(rpm_from_rad_s(blade_rad / MOVE_S), 0.1),
    needs_nm=up(1.0 * pinion_m, 0.001),
    notes=f"1.0 N assumed push, pinion 1.0 in; 4.04 in in {MOVE_S} s")

for k, v in rows.items():
    print(f"{k:9s} needs {v['needs_rpm']:>6g} rpm  {v['needs_nm']:>6g} N m   {v['notes']}")

if "--write" in sys.argv:
    path = folder / "concept.json"
    c = json.loads(path.read_text())
    ratios = {"drive": 1, "shoulder": 4, "elbow": 2, "wrist": 1, "trap": 1, "blade": 1}
    spec = {"drive": "REV-41-1300", "shoulder": "REV-41-1300", "elbow": "REV-41-1300",
            "wrist": "REV-41-3334", "trap": "REV-41-3334", "blade": "REV-41-3334"}
    first = {"drive": "drive", "shoulder": "shoulder", "elbow": "elbow", "wrist": "wrist", "twin-panel": "trap", "blade": "blade"}
    for m in c["motors"] + c["servos"]:
        key = next(v for k, v in first.items() if m["job"].lower().startswith(k))
        m["spec"], m["ratio"] = spec[key], ratios[key]
        m["needs_rpm"], m["needs_nm"] = rows[key]["needs_rpm"], rows[key]["needs_nm"]
    for m in c["motors"] + c["servos"]:
        m["needs_nm"] = round(m["needs_nm"], 3)
    c["airborne"] = True
    path.write_text(json.dumps(c, indent=1) + "\n")
    print("wrote", path)
