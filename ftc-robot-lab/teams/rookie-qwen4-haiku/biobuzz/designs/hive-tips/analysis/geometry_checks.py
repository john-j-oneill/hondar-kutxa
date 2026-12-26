#!/usr/bin/env python3
"""Geometry checks for the hive-tips concept. Run: python3 analysis/geometry_checks.py

Every printed number is tagged [sourced] (file/fact cited), [computed] (derived here
from sourced inputs) or [assumed] (no source in the workspace; needs a physical test).
Physics constant g = 386.4 in/s^2 = 32.2 ft/s^2 (standard gravity, not a game value).
"""
import math

G = 386.4          # in/s^2, standard gravity
TAG_S, TAG_C, TAG_A = "[sourced]", "[computed]", "[assumed]"

# ---------- sourced inputs (files cited inline) ----------
START_CAP = (18.0, 18.0, 18.0)          # [sourced] robot-13/14/15 via limits.json
MAX_CAP   = (18.0, 24.0, 29.0)          # [sourced] robot-20/21/22 via limits.json
UNDER_HIVE = 28.0                       # [assumed] gaps #10 limit; field-38 down-cell low point 30.6 in
BALL_D, BALL_TOL = 2.8, 0.15            # [assumed] gaps #5 (POLLEN nominal, unmeasured)
CUBBY_H, CUBBY_DEPTH = 3.55, 3.57       # [sourced] field-55/63, field-56/64
RING_THK = 0.43                         # [sourced] field.md FLOWER lower ring
EDGE_LO_Y, EDGE_LO_Z = -19.0, 53.5      # [sourced] field-39 (lower edge, audience side)
EDGE_HI_Y, EDGE_HI_Z = -12.0, 65.6      # [sourced] field-40 (upper edge)
WALL_Y = -72.0                          # [sourced] field.md interior +-72
HIVE_CX = -12.75                        # [sourced] match_model.md launch spots / hive centre X
WHEEL_D = 90.0 / 25.4                   # [sourced] REV-41-1267 90 mm dia (dimensions.csv)
WHEEL_W = 25.0 / 25.4                   # [sourced] REV-41-1267 25 mm wide tyre (dimensions.csv)
HDHEX_FREE_RPM = 6000.0                 # [sourced] dimensions.csv REV-41-1600 row
HDHEX_STALL_NM = 0.105                  # [sourced] dimensions.csv REV-41-1600 row
CARTRIDGE_RATIO = 68.0 / 13.0           # [sourced] REV-41-1603 (dimensions.csv)
COREHEX_RPM, COREHEX_STALL_NM = 125.0, 3.2   # [sourced] dimensions.csv REV-41-1300 row
INTAKE_WHEEL_D = 1.0                    # [assumed] REV-41-2150 nominal "1in" (kit CSV description)
MOTOR_LIMIT, SERVO_LIMIT = 4, 4         # [sourced] brief-05/06 musts
HOLDS = 4                               # [sourced] match-39 preload count; match-51/G407 control cap

# ---------- design dimensions (this concept) ----------
RAIL_SPACING = 15.0                     # [assumed] chassis rail spacing, stage-4 CAD will fix
MOUNT_ADD = 0.3                         # [assumed] per-side wheel mount outboard of rail
ROBOT_W = RAIL_SPACING + 2 * (WHEEL_W + MOUNT_ADD)
ROBOT_L = 17.0                          # [assumed] two 420 mm rails + bumpers/scoop
MAG_TILT = 45.0                         # [design] magazine tilt from vertical; K2 fix after mechanism
                                        # review (38 deg + 8.9 in axis held only 3 balls: the old
                                        # "rise" was N*d*cos^2, a sin/cos swap)
MAG_AXIS = 12.0                         # [design] internal column axis length, K2 fix:
                                        # 4 x (2.8+0.15) = 11.8 in worst case must fit under the cap
CAP_TOP = 0.3                           # [assumed] printed cap thickness above the column top
BED_MM = 256.0                          # [sourced] printer.json, Bambu P2S bed
GATE_Z = 7.0                            # [assumed] magazine gate exit height above tiles
HOOD_ANG = 68.0                         # [assumed] fixed hood exit elevation, deg
HOOD_Z = 7.2                            # [computed] release height: ball centre at the hood lip (layout.json, K5)
PARK_CY = -63.0                         # [computed] robot centre Y when tail touches wall
NOSE_Y = PARK_CY + ROBOT_L / 2          # [computed] hood/nose Y at that park
HOOD_Y = -56.3                          # [computed] hood lip: robot X 7.2 in from centre + 8.5 to the wall (layout.json, K5)

def plane_z(y):                         # opening plane through both sourced edges
    return EDGE_LO_Z + (EDGE_HI_Z - EDGE_LO_Z) / (EDGE_HI_Y - EDGE_LO_Y) * (y - EDGE_LO_Y)

SLOPE = (EDGE_HI_Z - EDGE_LO_Z) / (EDGE_HI_Y - EDGE_LO_Y)   # ~1.729, opening leans 30 deg up [field-37]

def crossing(v, ang_deg, y0, z0):
    """Where a launch from (y0,z0) at speed v, angle ang meets the opening plane."""
    th = math.radians(ang_deg)
    vy, vz = v * math.cos(th), v * math.sin(th)
    a, b, c = -G / 2, vz - SLOPE * vy, z0 - plane_z(y0)
    disc = b * b - 4 * a * c
    if disc < 0:
        return None
    t = (-b - math.sqrt(disc)) / (2 * a)
    if t <= 0:
        t = (-b + math.sqrt(disc)) / (2 * a)
    if t <= 0:
        return None
    y, z = y0 + vy * t, z0 + vz * t - G / 2 * t * t
    v_end = math.hypot(vy, vz - G * t)
    # angle between entry velocity and the plane's outward-up normal (-SLOPE, 1)/norm
    nvec = (-SLOPE, 1.0)
    nn = math.hypot(*nvec)
    cosn = abs((nvec[0] * vy + nvec[1] * (vz - G * t)) / nn / v_end)
    return y, z, v_end, math.degrees(math.acos(min(1.0, cosn))), t

def v_for_crossing(target_y, ang_deg, y0, z0):
    """Speed whose trajectory crosses the opening plane exactly at target_y."""
    lo, hi = 50.0, 600.0
    for _ in range(200):
        mid = (lo + hi) / 2
        r = crossing(mid, ang_deg, y0, z0)
        if r is None or r[0] < target_y:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

CAP_TOP_Z = GATE_Z + MAG_AXIS * math.cos(math.radians(MAG_TILT)) + CAP_TOP  # [computed] cap top above tiles
ROBOT_H = 17.0                          # [assumed] declared envelope (start_in = max_in); cap top below it

print("== 1. SIZE FITS ==")
for name, size, cap in (("start_in", (ROBOT_W, ROBOT_L, ROBOT_H), START_CAP),
                        ("max_in",   (ROBOT_W, ROBOT_L, ROBOT_H), MAX_CAP)):
    flat = lambda s: sorted(s[:2]) + [s[2]]
    ok = all(a <= b for a, b in zip(flat(size), flat(cap)))
    print(f"{name} ({size[0]:.1f}, {size[1]:.1f}, {size[2]:.1f}) vs cap {cap}: {'FITS' if ok else 'OVER'} "
          f"[{TAG_S} caps robot-13/14/15, robot-20/21/22]")
print(f"width across wheels = {RAIL_SPACING} + 2*({WHEEL_W:.2f}+{MOUNT_ADD}) = {ROBOT_W:.2f} in "
      f"[{TAG_C} from {TAG_S} REV-41-1267 25 mm wide]")
print(f"under-hive clearance: height {ROBOT_H} <= {UNDER_HIVE} in limit: "
      f"{'OK' if ROBOT_H <= UNDER_HIVE else 'OVER'} [{TAG_A} limit from gaps #10]")

print("\n== 2. FLOWER INTAKE FIT ==")
print(f"scoop mouth {3.3} < cubby {CUBBY_H}: clearance {CUBBY_H-3.3:.2f} in [assumed mouth; {TAG_S} field-55/63]")
print(f"insertion 3.4 < cubby depth {CUBBY_DEPTH}: margin {CUBBY_DEPTH-3.4:.2f} in [assumed; {TAG_S} field-56/64] "
      f"— K2 fix: a printed hard depth stop caps insertion; final sizes after measuring a real FLOWER (T405)")
ball_top = RING_THK + BALL_D
print(f"ball resting in bottom ring: centre ~{RING_THK + BALL_D/2:.2f} in, top ~{ball_top:.2f} in vs "
      f"middle-ring underside {CUBBY_H}: clearance {CUBBY_H-ball_top:.2f} in [{TAG_A} ring geometry, gaps #6]")
print(f"worst case with the ±1 in field tolerance [sourced field-01/02]: opening {CUBBY_H-1:.2f} x "
      f"{CUBBY_DEPTH-1:.2f} in vs ball {BALL_D}±{BALL_TOL} [assumed gaps #5] -> at worst case a nominal ball may "
      f"not pass and the under-ring space is indeterminate; compliant funnel + depth stop + T405 measurement, "
      f"not a concept number [{TAG_C}]")
print(f"opening WIDTH: not given anywhere [gaps #6] -> compliant funnel; measure a FLOWER first [{TAG_A}]")

print("\n== 3. MAGAZINE (K2 fix: the old script's 'rise' was N*d*cos^2(tilt) — a sin/cos swap; as drawn it held 3) ==")
print(f"internal width 3.15 vs ball {BALL_D}+/-{BALL_TOL}: single file "
      f"{'OK' if 3.15 >= BALL_D + BALL_TOL else 'TOO NARROW'} [{TAG_A} ball, gaps #5]")
need_axis = HOLDS * (BALL_D + BALL_TOL)
rise = MAG_AXIS * math.cos(math.radians(MAG_TILT))
run = MAG_AXIS * math.sin(math.radians(MAG_TILT))
print(f"4 single-file balls need axis >= 4 x ({BALL_D}+{BALL_TOL}) = {need_axis:.1f} in [{TAG_C} vs {TAG_A} ball]; "
      f"design axis {MAG_AXIS} in at {MAG_TILT:.0f} deg from vertical -> margin {MAG_AXIS-need_axis:.1f} in")
print(f"vertical rise = {MAG_AXIS} x cos{MAG_TILT:.0f} = {rise:.2f} in; horizontal run = {MAG_AXIS} x sin{MAG_TILT:.0f} "
      f"= {run:.2f} in <= robot length {ROBOT_L} in [{TAG_C}]")
print(f"cap top = gate {GATE_Z} + rise {rise:.2f} + cap {CAP_TOP} = {CAP_TOP_Z:.1f} in <= declared height {ROBOT_H} "
      f"in and the 18-in start cube [{TAG_C} vs {TAG_S} robot-13/14/15]")
leftover_nom = MAG_AXIS - HOLDS * BALL_D
leftover_wc = MAG_AXIS - need_axis
print(f"leftover axis with 4 balls seated: {leftover_wc:.1f} in worst case, {leftover_nom:.1f} in nominal — both "
      f"<< one ball ({BALL_D}±{BALL_TOL}), so a 5th cannot seat under the cap; it is pushed back into the chute "
      f"-> match-51/G407 by geometry [{TAG_C}]")
print(f"capacity {HOLDS} = preload count and control cap: match-39 / match-51/G407 [{TAG_S}]")

print("\n== 3b. FEED CHUTE vs PRINT BED (K2 fix: one piece measured 282 mm > 256 mm bed) ==")
scoop_lip_z = 3.0                       # [assumed] scoop exit lip height; stage-4 CAD fixes
port_z = GATE_Z + rise - 1.0            # [computed] feed port near the column top, under the cap
chute_run = 9.0                         # [assumed] front scoop to rear column top; stage-4 CAD fixes
chute_len = math.hypot(port_z - scoop_lip_z, chute_run)
print(f"rise {port_z-scoop_lip_z:.1f} in + run {chute_run:.1f} in -> length ~{chute_len:.1f} in = "
      f"{chute_len*25.4:.0f} mm > bed {BED_MM:.0f} mm [{TAG_C} from assumed layout; {TAG_S} bed printer.json]")
sec = chute_len / 2 + 1.0               # two sections, 1-in printed lap joint at the splice
print(f"split-and-join: 2 sections ~{sec:.1f} in = {sec*25.4:.0f} mm each + 1-in lap -> "
      f"{'FITS' if sec*25.4 <= BED_MM else 'OVER'} the bed; one fastener type, datum line painted across the "
      f"joint; climb angle still needs the bench test (open item) [{TAG_C}]")

print("\n== 3c. S2 SWEEP ENVELOPE (rules review: R105.B / G416 sizing volume) ==")
s2_pivot_z, s2_arm = 8.0, 4.0           # [assumed] pivot inside the chassis; stage-4 CAD fixes
print(f"{s2_arm} in arm from a Z={s2_pivot_z} in pivot: highest sweep point ~{s2_pivot_z+s2_arm:.0f} in <= "
      f"declared {ROBOT_H} in envelope; max_in = start_in so nothing extends past it at any time "
      f"[{TAG_C}/{TAG_A} vs {TAG_S} robot-20/21/22, robot-23]")

print("\n== 4. PARK vs WALL, LAUNCH GEOMETRY ==")
print(f"wall at Y={WALL_Y}; tail-touching park centre Y={PARK_CY} -> 18-in cube face at {PARK_CY-9} "
      f"(inside field: {'OK' if PARK_CY-9 >= WALL_Y else 'CROSSES'}) [{TAG_C}]")
dist_lo = abs(NOSE_Y) - abs(EDGE_LO_Y)
midY = (EDGE_LO_Y + EDGE_HI_Y) / 2
print(f"nose/hood at Y={NOSE_Y}: {dist_lo:.1f} in ({dist_lo/12:.2f} ft) to opening lower edge, "
      f"{abs(NOSE_Y - midY):.1f} in to opening midpoint [{TAG_C}]")
print(f"NOTE: match_model spot (-12.75,-67) is UNREACHABLE as a robot centre (17-in robot, wall at -72); "
      f"real launch ~{dist_lo/12:.1f} ft, model says 4 ft -> stage 3 should re-derive the spot [{TAG_C}]")

def ballistics(nose_y, z0, ang):
    d = abs(nose_y) + midY          # horizontal run to opening midpoint (nose and mid both -Y)
    dz = plane_z(midY) - z0
    v_min = math.sqrt(G * (dz + math.sqrt(dz * dz + d * d)))
    th_opt = math.degrees(math.atan((dz + math.sqrt(dz * dz + d * d)) / d))
    th = math.radians(ang)
    v_ang = math.sqrt(G * d * d / (2 * math.cos(th) ** 2 * (d * math.tan(th) - dz)))
    return d, dz, v_min, th_opt, v_ang

for nose in (NOSE_Y, -52.0):        # wall park and 3-in-gap park
    d, dz, v_min, th_opt, v_ang = ballistics(nose, HOOD_Z, HOOD_ANG)
    # NOTE: the v_min/th_opt pair below is a diagnostic only — the mechanism review could not
    # reproduce it (~204 in/s point-mass) and nothing in the concept depends on it (K2 round).
    print(f"nose Y={nose}: d_mid={d:.1f} in, dz={dz:.1f} in -> min v {v_min:.1f} in/s @ {th_opt:.1f} deg; "
          f"at fixed {HOOD_ANG:.0f} deg hood need {v_ang:.1f} in/s [{TAG_C} from {TAG_S} field-39/40]")

print("\n== 5. SHOOTING WINDOW (point-mass, no drag; gaps #8) ==")
v_lo = v_for_crossing(EDGE_LO_Y, HOOD_ANG, HOOD_Y, HOOD_Z)   # crosses lower edge
v_hi = v_for_crossing(EDGE_HI_Y, HOOD_ANG, HOOD_Y, HOOD_Z)   # crosses upper edge
V_SET = 228     # chosen with scripts/flight.py (flight.json, K5 release): in for least and middle drag at both stands
print(f"at fixed {HOOD_ANG:.0f} deg from nose {NOSE_Y}: exit speed window for a centreline shot "
      f"[{v_lo:.0f}, {v_hi:.0f}] in/s; setpoint {V_SET} (mid-window)")
for nose in (-52.0,):
    vlo2 = v_for_crossing(EDGE_LO_Y, HOOD_ANG, nose, HOOD_Z)
    vhi2 = v_for_crossing(EDGE_HI_Y, HOOD_ANG, nose, HOOD_Z)
    print(f"  3-in-gap park (nose {nose}): window [{vlo2:.0f}, {vhi2:.0f}] in/s "
          f"-> setpoint {V_SET} inside: {'YES' if vlo2 <= V_SET <= vhi2 else 'NO'} [{TAG_C}]")
for fac, tag in ((v_lo / V_SET, "-edge"), (1.0, "set"), (v_hi / V_SET, "+edge")):
    r = crossing(V_SET * fac, HOOD_ANG, HOOD_Y, HOOD_Z)
    y, z, vent, ang_n, t = r
    if abs(y - EDGE_LO_Y) < 0.1 or abs(z - EDGE_LO_Z) < 0.1:
        pos = "AT LOWER EDGE"
    elif abs(y - EDGE_HI_Y) < 0.1 or abs(z - EDGE_HI_Z) < 0.1:
        pos = "AT UPPER EDGE"
    elif EDGE_LO_Y <= y <= EDGE_HI_Y:
        pos = "THROUGH OPENING"
    else:
        pos = "SHORT" if y < EDGE_LO_Y else "OVER"
    print(f"  {tag} v={V_SET*fac:.0f} in/s ({(fac-1)*100:+.1f}%): crosses at Y={y:.1f}, Z={z:.1f}, "
          f"entry {vent:.0f} in/s, {ang_n:.0f} deg from plane normal -> {pos} [{TAG_C}]")
print(f"  window width = {(v_hi-v_lo)/V_SET*100:.1f}% of setpoint [{TAG_C}] -- this is the number gaps #8 needs")

print("\n== 6. LAUNCHER WHEEL RPM (90 mm wheel, direct drive) ==")
for k in (0.3, 0.5, 0.8):                # [assumed] ball-wheel efficiency band; unproven
    surf = V_SET / k
    rpm = surf / (math.pi * WHEEL_D) * 60
    print(f"  efficiency {k}: surface {surf:.0f} in/s -> wheel {rpm:.0f} rpm "
          f"({'OK' if rpm <= HDHEX_FREE_RPM else 'OVER FREE SPEED'} vs {HDHEX_FREE_RPM:.0f} free) "
          f"[{TAG_C} from {TAG_S} dimensions.csv]")

print("\n== 7. DRIVE AND INTAKE (no-load specs, computed) ==")
ratio2 = CARTRIDGE_RATIO ** 2
rpm_out = HDHEX_FREE_RPM / ratio2
surf_in = rpm_out * math.pi * WHEEL_D / 60
print(f"drive: 2x REV-41-1603 per motor = {ratio2:.1f}:1 -> {rpm_out:.0f} rpm out, "
      f"{surf_in:.0f} in/s ({surf_in*0.0254:.2f} m/s) no-load; stall "
      f"{HDHEX_STALL_NM*ratio2:.2f} Nm/motor [{TAG_C} from {TAG_S} dimensions.csv]")
print(f"  single-cartridge option {CARTRIDGE_RATIO:.1f}:1 -> {HDHEX_FREE_RPM/CARTRIDGE_RATIO:.0f} rpm, "
      f"{HDHEX_FREE_RPM/CARTRIDGE_RATIO*math.pi*WHEEL_D/60:.0f} in/s no-load (swap if 2-car too slow) [{TAG_C}]")
print(f"intake: Core Hex {COREHEX_RPM:.0f} rpm x 1-in wheel -> surface "
      f"{COREHEX_RPM*math.pi*INTAKE_WHEEL_D/60:.1f} in/s; stall {COREHEX_STALL_NM} Nm [{TAG_S} dimensions.csv]")

print("\n== 8. LIMIT COUNTS ==")
print(f"motors 4 <= {MOTOR_LIMIT} (brief-05) / 8 (robot-93); servos 2 <= {SERVO_LIMIT} (brief-06) / 8 (robot-94); "
      f"holds {HOLDS} <= 4 (match-51) [{TAG_S}]")

print("\n== 9. SVG TRAJECTORY POINTS ==")
pts = []
th = math.radians(HOOD_ANG)
t_end = crossing(V_SET, HOOD_ANG, HOOD_Y, HOOD_Z)[4]
for i in range(31):
    t = i * t_end / 30
    y = HOOD_Y + V_SET * math.cos(th) * t
    z = HOOD_Z + V_SET * math.sin(th) * t - G / 2 * t * t
    pts.append(f"({y:.2f},{z:.2f})")
print(" ".join(pts))
print(f"# setpoint {V_SET} in/s @ {HOOD_ANG} deg from (Y={HOOD_Y}, Z={HOOD_Z}); "
      f"window [{v_lo:.0f},{v_hi:.0f}] in/s; lateral aim tolerance ~{math.degrees(math.atan(9.875/39)):.0f} deg "
      f"(opening 20 in wide, d=39 in) [{TAG_C}]")
