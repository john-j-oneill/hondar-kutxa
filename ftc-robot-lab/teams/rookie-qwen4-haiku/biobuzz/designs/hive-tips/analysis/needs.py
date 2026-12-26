#!/usr/bin/env python3
"""What each motor and servo of hive-tips must deliver at its mechanism. Run: python3 analysis/needs.py

Each line gives the speed the job needs at the mechanism (needs_rpm) and the most torque it sees at
its worst load (needs_nm), both after the gearing in concept.json (ratio). Tags: [sourced] file cited,
[computed] from sourced inputs here, [assumed] no source in the workspace, needs a test.
"""
import math

PI = math.pi
G = 9.81                                    # m/s2, standard gravity (not a game value)
IN = 0.0254

# ---- sourced inputs ----
CART = 68.0 / 13.0                          # [sourced] REV-41-1603 5:1 cartridge, 68/13 (dimensions.csv)
WHEEL_D_IN = 90.0 / 25.4                    # [sourced] REV-41-1267 90 mm grip wheel (dimensions.csv)
WHEEL_R = 0.045                             # [sourced] same, m
WHEEL_MASS = 0.088                          # [sourced] REV-41-1267 mass_g 88 (dimensions.csv)
HDHEX_RPM = 6000.0                          # [sourced] REV-41-1600 free speed, motor_specs.csv
COREHEX_RPM_OUT = 125.0                     # [sourced] REV-41-1300 output, motor_specs.csv

# ---- shared job values (from concept.md and flight_shared.json) ----
BALL_KG_HEAVY = 0.060                       # [assumed] flight_shared POLLEN high 30 g; NECTAR high 60 g is the larger piece; worst ball used
BALL_D_IN = 2.8                             # [assumed] POLLEN nominal (gaps #5)
SETPOINT_IN_S = 228.0                       # [computed] launch setpoint from flight.py with layout release (hood lip X 7.2, Z 7.2): in for least and middle drag at both stands
WORST_EFF = 0.3                             # [assumed] ball-to-wheel efficiency, worst case (geometry_checks.py §6)

# ---- drive ----
LEG_FT, LEG_S = 12.0, 5.0                   # [assumed] longest 3-12 ft leg done in 5 s (concept unproven #8, drive_s 5-10 s)
ROBOT_KG = 9.0                              # [assumed] no weight limit (robot-19); printed 2.2 kg + kit parts, mass not in workspace
MU = 1.0                                    # [assumed] grip-wheel friction on the tile floor, worst case
DRIVE_RATIO = CART ** 2                     # [computed] two cartridges per motor, 27.36:1

# ---- launcher ----
SPINUP_S = 1.5                              # [assumed] time to reach setpoint from rest (1.0 s needs more torque than the motor has at speed)
RECOVER_S = 0.36                            # [assumed] time to regain setpoint between balls (mechanism review: 0.36 s at the heavy ball)
WHEEL_I = 0.5 * WHEEL_MASS * WHEEL_R ** 2   # [computed] solid disc, sourced mass; hub is off centre, so a little low

# ---- intake ----
CHUTE_IN_S = 4.0                            # [assumed] surface speed that carries a ball up the chute
PULL_N = 10.0                               # [assumed] worst pull-out force from a FLOWER cubby (gaps #6 unknown)

# ---- servos ----
GATE_TRAVEL_IN, GATE_S = 3.6, 0.3           # [assumed] S1 blade slide out of the column outlet (3.15 in outlet + clearance), time for one pulse
GATE_CRANK_IN = 2.55                        # [computed] crank radius giving 3.6 in of travel at 90 deg (2 r sin 45 deg)
COLUMN_BALLS = 4                            # [sourced] match-51 hold limit
GATE_MU = 0.5                               # [assumed] sliding friction of the blade under the balls
GATE_GEOM = 2.0                             # [assumed] margin for unknown geometry


def rpm_of(surface_in_s, dia_in):
    return surface_in_s / (PI * dia_in) * 60


def main():
    out = {}
    # drive: wheel speed, and traction-limited torque per side at the wheel
    v_leg = LEG_FT * 12 / LEG_S
    out["drive"] = dict(rpm=rpm_of(v_leg, WHEEL_D_IN),
                        nm=ROBOT_KG * G * MU / 2 * WHEEL_R, ratio=round(DRIVE_RATIO, 2))
    # launcher: top speed for the worst efficiency, and torque to spin up or to recover after the heaviest ball
    w_top = rpm_of(SETPOINT_IN_S / WORST_EFF, WHEEL_D_IN) * 2 * PI / 60
    ke = 0.5 * BALL_KG_HEAVY * (SETPOINT_IN_S * IN) ** 2
    w2 = w_top ** 2 - 2 * ke / WHEEL_I
    dw = w_top - math.sqrt(w2)
    spin = WHEEL_I * w_top / SPINUP_S
    recover = WHEEL_I * dw / RECOVER_S
    out["launcher"] = dict(rpm=rpm_of(SETPOINT_IN_S / WORST_EFF, WHEEL_D_IN), nm=max(spin, recover), ratio=1,
                           detail=f"spin-up {spin:.3f} Nm, recovery {recover:.4f} Nm, speed drop {dw / w_top:.1%}")
    # intake: wheel speed, and the worst pull-out force at the 1-in wheel
    out["intake"] = dict(rpm=rpm_of(CHUTE_IN_S, 1.0), nm=PULL_N * 0.5 * IN, ratio=1)
    # S1 gate: crank swing for the slide travel, and the normal load of a full column on the blade
    swing = 2 * math.asin(GATE_TRAVEL_IN / (2 * GATE_CRANK_IN))       # chord: crank angle giving the travel
    normal = COLUMN_BALLS * BALL_KG_HEAVY * G * math.sin(math.radians(45))
    out["gate"] = dict(rpm=math.degrees(swing) / GATE_S / 6, nm=normal * GATE_MU * GATE_CRANK_IN * IN * GATE_GEOM, ratio=1,
                       detail=f"swing {math.degrees(swing):.0f} deg, normal {normal:.2f} N")
    # torque the launcher motor still has at the speed it must run (linear motor curve, 12 V, stall 0.105 N m)
    rpm_top = out['launcher']['rpm']
    avail = 0.105 * (1 - rpm_top / HDHEX_RPM)
    print(f'launcher torque left at {rpm_top:.0f} rpm: {avail:.3f} N m (needs {out["launcher"]["nm"]:.3f})')
    for k, v in out.items():
        print(f"{k:9s} needs {v['rpm']:7.1f} rpm, {v['nm']:.3f} N m, ratio {v['ratio']}" + (f"  ({v['detail']})" if 'detail' in v else ""))
    return out


if __name__ == "__main__":
    main()
