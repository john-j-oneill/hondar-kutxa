"""Hand sums for the frame. python3 strength.py

The ledges, lugs, arms and knocks are not hand sums any more: a finite element model of the side part gives them
(reviews/structures.md for the method; cad.md for the final figures). A hand sum cannot: the lugs do not share a load
evenly, ledge 0 gets at most about 100 N from its lugs, ledge 1's lug notch has next to no wall (count nothing on it),
and the corner joints give. Left here: screws, key, battery catch, stiffness and the knock speed.

PETG 50 MPa along layers, 30 across, 18 between layers in shear: all assumed. Margin = strength / stress; aim 1.3."""
import math

import frame as F

ALONG, ACROSS, SHEAR = 50.0, 30.0, 18.0
E, G_ = 2000.0, 700.0            # MPa, printed PETG: assumed
INSERT_PULLOUT = 1170.0          # allowed_parts.csv: second-hand figure for an M3 insert in PETG
PRELOAD = 500.0                  # assumed, as in the module's sums
MASS = 10.0                      # kg, the robot (brief)
ROWS = []


def row(name, margin, note=""):
    ROWS.append((name, margin, note))


# ---------------------------------------------------------------- flange 0's screw (the FEM's worst)
for load, case in ((435, "660 N up"), (414, "250 N side"), (848, "both at once, not a required case")):
    row(f"ledge 0 insert pull-out, {case} ({load} N)", INSERT_PULLOUT / load, "second-hand 1170 N")
    row(f"ledge 0 joint stays closed, {case}", PRELOAD / load, "assumed 500 N preload")

# ---------------------------------------------------------------- the H key, at the FEM's largest pull
PULL_KEY, depth = 370.0, 12.0
row("H key waist in tension", ALONG / (PULL_KEY / (F.KEY_W * depth)), "370 N")
overhang = (F.KEY_E - F.KEY_W) / 2
row("H key shoulders, bearing", ALONG / (PULL_KEY / (2 * overhang * depth)), "both shoulders")
row("H key end blocks, shear off", SHEAR / (PULL_KEY / 2 / (F.KEY_F * depth)), "")

# ---------------------------------------------------------------- battery catch
L = F.BAT_Z[1] + 0.3 - F.FINGER_ROOT
W_, t = F.FINGER_X[1] - F.FINGER_X[0], F.FINGER_T
I = W_ * t ** 3 / 12
e = F.HOOK / 2 + 0.25 + t / 2                                 # the pack pushes off the finger's centre line
pull_back = 3 * E * I / L ** 3 * (F.HOOK + 0.3)
force_off = F.HOOK * 2 * E * I / (e * L ** 2)
strain = 3 * E * t * (F.HOOK + 0.3) / (2 * L ** 2)
row("battery finger, pulled back by hand (across layers)", ACROSS / strain, f"{pull_back:.1f} N at the tip")

# ---------------------------------------------------------------- the side wall as a box (skins of 3 lines)
T, H, s = F.T_WALL, F.ZW - F.Z0, 1.2
Am, per = (T - s) * (H - s), 2 * ((T - s) + (H - s))
J = 4 * Am ** 2 * s / per
Iw = (T * H ** 3 - (T - 2 * s) * (H - 2 * s) ** 3) / 12
span = F.W - 2 * F.F0
P, Lw = 25.0, F.W - 76.0                                      # 10 kg on three wheels
beams = 4 * P * Lw ** 3 / 8 * (1 / (2 * G_ * J) + 1 / (6 * E * Iw))
JOINTS = 8.0                                                  # reviews/structures.md: the corner joints' own give

# ---------------------------------------------------------------- the knock: what speed, not what force
# FEM: the frame gives 2.5 mm at 2,000 N on a corner (diagonal), and its lowest margin there is 0.67.
GIVE_2000, MARGIN = 2.5, 0.67
F_OK = 2000 * MARGIN                                          # N at which the weakest place reaches its strength
k = 2000 / GIVE_2000                                          # N/mm
v_bare = F_OK / math.sqrt(k * 1000 * MASS)                    # 1/2 m v^2 = F^2 / 2k


def speed(crush, eta):
    """With a pad that crushes `crush` mm at efficiency eta (1 = flat plateau, 0.5 = a plain spring) before the frame."""
    energy = F_OK * F_OK / (2 * k * 1000) + eta * F_OK * crush / 1000
    return math.sqrt(2 * energy / MASS)


if __name__ == "__main__":
    for name, m, note in ROWS:
        print(f"{'  LOW ' if m < 1.3 else '      '}{m:6.2f}  {name}" + (f"  [{note}]" if note else ""))
    print(f"\nbattery: {force_off:.0f} N forces the catch ({force_off / (0.567 * 9.81):.0f} g bump, upside down)")
    print(f"one wheel off the floor: that wheel stands about {beams + JOINTS:.0f} mm up before the frame takes the weight")
    print(f"corner knock, {MASS:.0f} kg head on: weakest place at strength at {F_OK:.0f} N, reached at {v_bare:.2f} m/s")
    print(f"  with 8 mm of soft TPU pad (spring-like): {speed(8, 0.5):.1f} m/s; 8 mm of ideal crush: {speed(8, 0.8):.1f} m/s")
    print(f"  crush needed for 2.0 m/s with a spring-like pad: {(0.5 * MASS * 4 - F_OK ** 2 / (2 * k * 1000)) / (0.5 * F_OK) * 1000:.0f} mm (16 allowed)")
