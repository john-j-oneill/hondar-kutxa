#!/usr/bin/env python3
"""Needs of every motor and servo in residue-park (rev 3).

Each job gets the speed it needs and the most torque its worst load needs, both at the
mechanism (after the gearing), and the check against what its part gives at that gearing.
Run:  python3 analysis/needs.py      (from any directory; prints the table and the numbers
that go into concept.json)

Every input is marked [S] sourced (file or fact id), [C] computed here, or [A] assumed (why).
Vendor figures for the REV-41-1600 gearbox (UltraPlanetary + HD Hex) are NOT in motor_specs.csv
except for the bare motor; the cartridge ratios come from inventory files, and the losses in
the gearboxes are not in the workspace, so every torque here is an upper bound.
"""
import csv, math
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "inventory/motor_specs.csv").exists())
G = 9.81                      # m/s2 [A] standard gravity
IN = 0.0254                   # m per inch
LB_FT = 0.3048                # m per foot


def spec(part):
    with open(ROOT / "inventory/motor_specs.csv", newline="") as f:
        return {r["part_number"]: r for r in csv.DictReader(f)}[part]


HD = spec("REV-41-1600")       # [S] bare HD Hex: 6000 rpm, 0.105 N m at 12 V, no cartridges fitted
SRV = spec("REV-41-3334")      # [S] Smart Robot Servo V2 at 6 V: 71.4 rpm, 1.324 N m
HD_FREE, HD_STALL = float(HD["free_rpm"]), float(HD["stall_nm"])
SRV_FREE, SRV_STALL = float(SRV["free_rpm"]), float(SRV["stall_nm"])
HUB_V, SERVO_V = 5.0, 6.0      # [S] robot-91: REV hubs give servos 5 V; the spec is at 6 V
SERVO_AT_HUB = (HUB_V / SERVO_V)   # [A] stall torque scales with voltage (linear, not measured)

# ---------------------------------------------------------------- gearing choices
CART_3 = 84 / 29               # [S] 3:1 cartridge, exact ratio (inventory/placeholders.md; one per kit)
CART_5 = 68 / 13               # [S] 5:1 cartridge, ratio 68/13 (inventory/dimensions.csv, REV-41-1603)
RATIO_DRIVE = CART_3 * CART_5  # [C] two cartridges in each drive motor: 15.15 : 1
RATIO_LAUNCH = CART_3          # [C] one cartridge: 2.90 : 1 (68/13 alone gives 1147 rpm, too slow)
# rev 4: each flywheel has its own motor (no gear mesh: a 60T pair at 4.0 in centres cannot mesh, and
# two gears in a chain give the same sense of rotation); two launcher motors, opposite directions.
RATIO_ELEV = 3.0               # [A] 15 T pinion on the servo spline -> 45 T gear on the pivot (kit gears)
RATIO_GATE = 1.0               # [C] pawl direct on the servo spline

# ---------------------------------------------------------------- drive (skid steer, one motor per side)
WHEEL_D_IN = 90 / 25.4         # [S] 90 mm Grip Wheel (REV-41-1267, inventory/kits row 5)
WHEEL_R = WHEEL_D_IN / 2 * IN  # [C] m
TARGET_FPS = 4.0               # [A] cruise speed the drive needs (no speed figure in the workspace)
MASS = 6.0                     # [A] robot mass, worst case: itemised estimate ~4.0 kg, plus margin (no weight limit, robot-19)
MU = 0.8                       # [A] grip wheel on the field floor (not measured; day-one test)
drive_rpm = TARGET_FPS * LB_FT / (2 * math.pi * WHEEL_R) * 60            # [C]
drive_nm = MU * MASS * G / 2 * WHEEL_R                                   # [C] traction push, both drive motors share it
drive_free = HD_FREE / RATIO_DRIVE
drive_stall = HD_STALL * RATIO_DRIVE
drive_push_rpm = HD_FREE / RATIO_DRIVE * (1 - drive_nm / drive_stall)    # [C] speed where a full push just runs out of torque
drive_torque_at_cruise = drive_stall * (1 - drive_rpm / drive_free)      # [C] torque left at the cruise speed

# ---------------------------------------------------------------- launcher (flywheels, one motor)
BALL_MASS_KG = 0.030           # [S] flight_shared.json pollen mass, high end (assumed range 8-30 g)
V_MUZZLE_IN_S = 236.0          # [C] flight.py (mid drag): the 70 deg window is 226 to 246 in/s; 219.5 (no drag) misses it
TRACTION_R_IN = 90 / 2 / 25.4  # [S] 90 mm Traction Wheel, r 1.772 in
RIM_RPM = V_MUZZLE_IN_S / (2 * math.pi * TRACTION_R_IN) * 60             # [C] no-slip rim speed
WHEEL_MASS = 0.10              # [A] one 90 mm traction wheel, rim plus hub (no weight in the workspace)
RING_MASS = 0.04               # [A] printed rim ring on each wheel's front face (rev 5; PETG, ~40 g)
WHEEL_MASS_TOTAL = WHEEL_MASS + RING_MASS
WHEEL_J = 0.5 * WHEEL_MASS_TOTAL * (TRACTION_R_IN * IN) ** 2 * 1.2        # [C] disk with its ring, +20 % hub and boss
ROTOR_J = 2e-6                 # [A] HD Hex rotor inertia (not in the workspace)
I_FLY = WHEEL_J + ROTOR_J * RATIO_LAUNCH ** 2                             # [C] one wheel plus its rotor, at the flywheel
# (rev 4: one wheel per motor; the ball's energy is shared between the two wheels)
SPIN_T = 0.5                   # [A] spin-up dwell from rest to full speed
RECOVER_T = 0.5                # [A] time allowed to win back the speed a ball takes
w_fly = RIM_RPM * 2 * math.pi / 60
tau_spin = I_FLY * w_fly / SPIN_T                                          # [C]
E_ball = 0.5 * BALL_MASS_KG * (V_MUZZLE_IN_S * IN) ** 2 / 2                # [C] J taken from one wheel (half the ball)
dw = E_ball / (I_FLY * w_fly)                                             # [C] speed lost per ball, one wheel
tau_recover = I_FLY * dw / RECOVER_T                                      # [C]
launch_nm = tau_spin + tau_recover
launch_free = HD_FREE / RATIO_LAUNCH
launch_stall = HD_STALL * RATIO_LAUNCH
launch_torque_at_rim = launch_stall * (1 - RIM_RPM / launch_free)         # [C] torque at the target speed
launch_share_of_free = RIM_RPM / launch_free                              # [C]

# ---------------------------------------------------------------- elevation carriage (one servo)
# Local frame, Y forward (toward the hive), Z up, inches. Design pose: nip N, channel tilt 58 deg,
# preset 70 deg. Pivot P from geometry_check.py (grid search for containment).
N = (4.0, 5.2)
P = (-0.75, 4.5)     # rev 4: pivot moved to the containment-searched point (geometry_check.py)
ALPHA = math.radians(58.0)
U = (-math.cos(ALPHA), math.sin(ALPHA))               # up-and-back along the channel
S_TOP = (N[0] + 11.15 * U[0], N[1] + 11.15 * U[1])     # [C] cap centre at the top of the walled channel (s = 11.0)
CHAN_LEN = 12.4                                       # [C] internal length for 4 balls (concept text, one value)
MAG_C = (N[0] + 6.0 * U[0], N[1] + 6.0 * U[1])        # [C] walled magazine centre: s = 1.0 to 11.0 (relief below)
BALL_C = (N[0] + 4.2 * U[0], N[1] + 4.2 * U[1])       # [C] four balls, s = 0 .. 8.4, centroid 4.2
# rev 4: wheel centres are 2.46 in BEHIND the nip along the exit (ball tangent to both wheels):
# W = N - sqrt((R_wheel + R_ball)^2 - (CENTRES/2)^2) * e, e = (cos 70, sin 70)
W_BACK = math.sqrt((TRACTION_R_IN + 2.8 / 2) ** 2 - (4.0 / 2) ** 2)     # [C] 2.46 in
W = (N[0] - W_BACK * math.cos(math.radians(70)), N[1] - W_BACK * math.sin(math.radians(70)))  # [C] (3.16, 2.89)
BEAR = (0.8, 3.75)       # [S: layout.json] flywheel motor body centre, back-up side along the axle, 1 cartridge
# (name, mass kg, position (Y, Z) at the design pose)
CARRIAGE = [
    ("flywheel motor left, UltraPlanetary + HD Hex, 1 cartridge [A 0.35 kg]", 0.35, BEAR),
    ("flywheel motor right, same", 0.35, BEAR),
    ("traction wheel left [A 0.10 kg]", 0.10, W),
    ("flywheel rim ring left [A 0.04 kg]", RING_MASS, W),
    ("traction wheel right [A 0.10 kg]", 0.10, W),
    ("flywheel rim ring right [A 0.04 kg]", RING_MASS, W),
    ("flywheel guard shroud, 2 x 55 g [printed list]", 0.110, W),
    ("flywheel hubs, 2 x 25 g [printed list]", 0.050, W),
    ("carriage and servo mount, 2 x 90 g [printed list]", 0.180, (0.9, 5.2)),
    ("magazine halves, 2 x 67 g [printed list]", 0.134, MAG_C),
    ("four pre-loaded balls, 4 x 30 g worst [flight_shared high]", 4 * BALL_MASS_KG, BALL_C),
    ("captive flip cap, 75 g [printed list]", 0.075, (S_TOP[0], S_TOP[1])),
    ("gate pawl and arm, 2 x 25 g [printed list]", 0.050, N),
    ("gate servo REV-41-3334 [A 0.10 kg]", 0.10, (0.9, 4.4)),
    ("carriage web and pivot gear 45T [A 0.05 kg]", 0.05, (-0.55, 4.5)),
]
SWEEP = [70.0 + d for d in (-5.5, -2.75, 0.0, 2.75, 5.5)]             # presets 64.5 .. 75.5 deg [geometry_check]


def rot(q, p, beta_deg):
    b = math.radians(beta_deg)
    dy, dz = q[0] - p[0], q[1] - p[1]
    return (p[0] + dy * math.cos(b) - dz * math.sin(b), p[1] + dy * math.sin(b) + dz * math.cos(b))


def gravity_torque(beta):
    """Net torque of the carriage about the pivot, N m (sum of m g times the horizontal lever)."""
    t = 0.0
    for _, m, q in CARRIAGE:
        r = rot(q, P, beta)
        t += m * G * (r[0] - P[0]) * IN
    return t


elev_mass = sum(m for _, m, _ in CARRIAGE)
elev_nm = max(abs(gravity_torque(th - 70.0)) for th in SWEEP)            # [C] worst over the 11 degree window
elev_rpm = 2.0                                                            # [A] 11 deg in about 1 s
elev_free = SRV_FREE / RATIO_ELEV
elev_stall = SRV_STALL * RATIO_ELEV
elev_stall_hub = elev_stall * SERVO_AT_HUB

# ---------------------------------------------------------------- gate (one servo, direct)
GATE_RPM = 50.0                                                           # [A] pawl turns 30 deg in 0.1 s
PAWL_ARM_IN = 1.5                                                         # [A] pawl pivot to ball contact
steep = math.radians(63.5)                                                # steepest channel the carriage reaches
gate_nm = 4 * BALL_MASS_KG * G * math.sin(steep) * PAWL_ARM_IN * IN       # [C] column of 4 balls pushing the pawl
gate_free = SRV_FREE / RATIO_GATE
gate_stall = SRV_STALL * RATIO_GATE


def line(name, need_rpm, free, need_nm, stall, extra=""):
    share_rpm, share_nm = need_rpm / free, need_nm / stall
    print(f"{name}\n  speed  : needs {need_rpm:.0f} rpm, gives at most {free:.0f} rpm (share {share_rpm:.2f})"
          f"\n  torque : needs {need_nm:.3f} N m, gives at most {stall:.3f} N m (share {share_nm:.2f})"
          + (f"\n  {extra}" if extra else ""))


def main():
    print("=== drive (skid steer): 2 x REV-41-1600, two cartridges each, ratio %.3f ===" % RATIO_DRIVE)
    line("drive, each side", drive_rpm, drive_free, drive_nm, drive_stall,
         f"[C] cruise {TARGET_FPS:.0f} ft/s = {drive_rpm:.0f} rpm leaves {drive_torque_at_cruise:.2f} N m; "
         f"a full traction push ({drive_nm:.2f} N m, mu {MU}, mass {MASS} kg) slows the wheel to {drive_push_rpm:.0f} rpm")
    print("\n=== launcher: REV-41-1600, one 3:1 cartridge, ratio %.3f, direct to the flywheel ===" % RATIO_LAUNCH)
    line("launcher", RIM_RPM, launch_free, launch_nm, launch_stall,
         f"[C] flywheel inertia {I_FLY:.2e} kg m2; spin-up {tau_spin:.3f} N m, ball recovery {tau_recover:.4f} N m; "
         f"torque left at {RIM_RPM:.0f} rpm: {launch_torque_at_rim:.3f} N m; target uses {launch_share_of_free:.0%} of free speed")
    print("\n=== elevation: REV-41-3334, ratio %.1f, turns the whole carriage about P ===" % RATIO_ELEV)
    line("elevation, at 6 V (spec)", elev_rpm, elev_free, elev_nm, elev_stall,
         f"[C] carriage mass {elev_mass:.2f} kg; worst gravity torque over 64.5..75.5 deg = {elev_nm:.3f} N m")
    print(f"elevation, at the hub's 5 V servo rail [robot-91, linear scaling A]: stall {elev_stall_hub:.2f} N m, "
          f"share {elev_nm / elev_stall_hub:.2f}")
    print("\n=== gate: REV-41-3334, direct ===")
    line("gate", GATE_RPM, gate_free, gate_nm, gate_stall, f"[C] column of 4 balls at the steepest tilt: {gate_nm:.3f} N m")
    print("\nratios and counts: drive 2 x 2 cartridges (84/29 and 68/13), launcher 2 x 1 cartridge (84/29); "
          "4 x 84/29 needed (starter kit gives 3: buy one more kit), 2 x 68/13 (3 given)")


if __name__ == "__main__":
    main()
