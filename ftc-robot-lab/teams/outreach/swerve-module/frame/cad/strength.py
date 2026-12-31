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
# FEM, 2,000 N diagonal on a corner: the frame gives 2.5 mm, its lowest margin is 0.67, and the module's lug 2
# gets 1,373 N. That lug holds 710 N (module's strength.py, 18 MPa shear assumed, 150 N of friction): it goes first.
GIVE_2000, MARGIN = 2.5, 0.67
F_FRAME = 2000 * MARGIN                                       # N on the corner at which the frame reaches strength
F_LUG = 2000 * 710.0 / 1373.0                                 # the same for the module's lug
F_OK = min(F_FRAME, F_LUG)
k = 2000 / GIVE_2000                                          # N/mm, frame and lugs
# The bumper's corner, crush mm: force N. ASSUMED, no source gives it. Put the squash coupon's readings here
# (kg on the scale x 9.81), in three guesses:
SOFT = [(0, 0), (4, 40), (8, 100), (11, 220), (12, 400)]
MID = [(0, 0), (4, 80), (8, 220), (11, 500), (13, 1100)]
STIFF = [(0, 0), (4, 250), (8, 600), (11, 1300)]


def crush_energy(curve, force):
    """J taken by the pad up to `force` N, straight lines between the readings."""
    e = 0.0
    for (x0, f0), (x1, f1) in zip(curve, curve[1:]):
        if f1 >= force:
            x = x0 + (x1 - x0) * (force - f0) / (f1 - f0)
            return e + (f0 + force) / 2 * (x - x0) / 1000
        e += (f0 + f1) / 2 * (x1 - x0) / 1000
    return e                                                  # the readings stop below `force`: count no further


def speed(force, stiffness, pad=0.0):
    """m/s head on into a hard wall at which the weakest place reaches its strength: frame energy + pad's, J."""
    return math.sqrt(2 * (force * force / (2 * stiffness * 1000) + pad) / MASS)


# flat side into a flat wall. ASSUMED: the two near corners take up to a third of the force each, against their
# weakest straight-in load (lug, 1,332 N of 2,000 N in y); the whole side gives at 3,000 N/mm; a 400 mm face of
# bumper is at that force by 8 to 12 mm, rising gently (30 to 50 % of force x crush).
F_SIDE = 3 * 2000 * 710.0 / 1332.0
K_SIDE = 3000.0
SIDE_PAD = (0.3 * F_SIDE * 0.008, 0.5 * F_SIDE * 0.012)      # J, low and high
# the side wall itself, as a beam between the end plates (skins only): for comparison
Z_WALL = (103 * 12 ** 3 - 99.8 * 8.8 ** 3) / 12 / 6           # mm3
F_WALL = ALONG * Z_WALL / 12.5                                # N, half the force spread over the middle 200 mm


if __name__ == "__main__":
    for name, m, note in ROWS:
        print(f"{'  LOW ' if m < 1.3 else '      '}{m:6.2f}  {name}" + (f"  [{note}]" if note else ""))
    print(f"\nbattery: {force_off:.0f} N forces the catch ({force_off / (0.567 * 9.81):.0f} g bump, upside down)")
    print(f"one wheel off the floor: that wheel stands about {beams + JOINTS:.0f} mm up before the frame takes the weight")
    print(f"corner first: limit {F_OK:.0f} N (lug {F_LUG:.0f}, frame {F_FRAME:.0f}); no bumper {speed(F_OK, k):.2f} m/s")
    for name, c in (("soft", SOFT), ("middle", MID), ("stiff", STIFF)):
        e = crush_energy(c, F_OK)
        print(f"  bumper {name:6s}: {e:.1f} J in the pad, {speed(F_OK, k, e):.2f} m/s")
    print(f"flat side: limit about {F_SIDE:.0f} N at the two corners (the wall alone {F_WALL:.0f} N); no bumper "
          f"{speed(F_SIDE, K_SIDE):.2f} m/s, with bumper {speed(F_SIDE, K_SIDE, SIDE_PAD[0]):.1f} to {speed(F_SIDE, K_SIDE, SIDE_PAD[1]):.1f} m/s")
