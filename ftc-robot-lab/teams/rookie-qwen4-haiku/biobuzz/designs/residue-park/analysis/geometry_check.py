#!/usr/bin/env python3
"""Geometry checks for the residue-park concept (rookie / biobuzz). REV 2.

Rev 2 answers mechanism review finding 3 (elevation-carriage geometry undefined) and
driving/rules asks. The carriage (magazine + flywheel module + gate + cap) is ONE rigid
body on one servo; its travel range is the computed fixed-speed recovery window; the
channel tilt follows from rigid-body geometry; the muzzle is moved forward to clear the
robot's own front-face plane; every pose-dependent claim is checked by sweeping the
carriage over its whole range about a searched pivot.

Module layout (fixed in rev 2, was undefined in rev 1): the twin 90 mm traction wheels
sit SIDE BY SIDE along X (axles along a-hat = (0, sin(theta_D), -cos(theta_D)), i.e. the
whole module tilted so the exit direction e-hat = (0, cos theta_D, sin theta_D) lies in
the Y-Z plane); the two 60 T gears mesh in the middle of the axles. Side view therefore
shows ONE wheel circle centred on the nip; the rim gap (CENTRES - 2R) is across X.

Every input is marked [S] sourced (fact id or file), [C] computed here, or [A] assumed.
Run:  python3 geometry_check.py   (from any directory)

Nothing here claims speeds or success rates; outputs are design numbers and
fit/clearance checks only. Match points come from the match model, not this.
"""
import math

G = 386.4          # [A] in/s^2, standard gravity (32.2 ft/s^2)
IN_PER_FT = 12.0

# ---------------------------------------------------------------- robot [A]
START_IN = (13.0, 15.0, 17.5)      # [A] designed envelope w x l x h, in (rev2: cap over magazine)
MAX_IN   = START_IN                # [A] nothing deploys outside the box
CUBE = (18.0, 18.0, 18.0)          # [S] robot-13/14/15
VOL  = (18.0, 24.0, 29.0)          # [S] robot-20/21/22 (short, long, vertical)
UNDER_HIVE_RULE = 28.0             # [A] gaps #10 keep-under limit (assumed)
ENV_X, ENV_Y, ENV_Z = 6.5, 7.5, 17.5   # [A] half-width, half-length, height of the envelope
MARGIN_REQ = 0.20                  # [A] containment margin required at every pose (sweep check)
WANDER_MAX = 0.60                  # [A] max muzzle travel over the sweep (aim band is +/-2 in, gaps #9)

BALL_D      = 2.8                  # [S] gaps #5 nominal POLLEN diameter
BALL_TOL    = 0.15                 # [S] gaps #5 allowed diameter variation
R_NOM       = BALL_D / 2                       # [C]
R_WORST     = (BALL_D + BALL_TOL) / 2          # [C] worst-case ball radius
CHANNEL_W   = 3.1                  # [A] magazine width (X) = ball + 0.3 clearance
CHAN_H      = 3.1                  # [A] magazine cross-section height in the Y-Z plane
N_BALLS     = 4                    # [S] match-51 hold cap; score-10/11 pre-loads
CHAN_LEN    = N_BALLS * BALL_D + 1.2   # [C] internal channel length for 4 balls = 12.4
CHAN_AXIS   = CHAN_LEN + 0.4       # [A] axis length nip -> cap dome (stack length + dome)
THETA_D     = 70.0                 # [A] design launch angle (shoot preset)
ALPHA_D     = 58.0                 # [A] channel tilt from horizontal AT THE DESIGN POSE
# Rigid-carriage relation (derived, NOT assumed): exit direction and the up-and-back channel
# axis are both fixed in the body. A CCW rotation by beta raises theta to theta+beta while
# the up-back magazine tips FLATTER by the same beta: alpha(theta) = ALPHA_D + (THETA_D - theta).
def chan_tilt(theta):              # [C] calibrated so tilt = ALPHA_D at THETA_D
    return ALPHA_D + (THETA_D - theta)

MUZZLE_Z    = 5.2                  # [A] nip height above tiles; rev2 5.0 -> 5.2 so the
                                   #     wheel+guard envelope clears the deck by 0.2 in [C]
MUZZLE_FWD  = 4.0                  # [A] nip forward of robot centre; rev2 moved +3.0 -> +4.0
                                   #     (containment limit 4.7 derived in section 5) so the
                                   #     ball crosses the front-face plane well above any structure
CAP_CROWN   = 17.0                 # [A] cap crown height at the design pose (captive flip lid);
                                   #     rev2 16.9 -> 17.0: clears the channel ceiling corner (16.88 [C])
                                   #     by ~0.1 in instead of 0.02; envelope-top margin 0.5 [C]
THROAT_W, THROAT_H = 3.4, 3.4      # [A] exit throat, measured across X and in the Y-Z plane
                                   #     perpendicular to the exit axis; rev1 had 3.4 x 2.4,
                                   #     too short for a worst-case ball (finding 3)
GUARD       = 0.2                  # [A] guard shroud standoff around the wheels (R202.I mitigation)
DECK_Z      = 3.0                  # [A] deck top height; nothing else stands forward of the module
CENTRES     = 4.0                  # [A] flywheel axle centre distance (gear pair, day-one measure)
WHEEL_R     = 90.0 / 2 / 25.4      # [S] REV-41-1354 90 mm Traction Wheel -> r = 1.772 in [C]
WHEEL_T     = 0.8                  # [A] wheel thickness; day-one measure fixes the X corridor
RIM_GAP     = CENTRES - 2 * WHEEL_R    # [C] 0.456 in < min ball 2.65 [S gaps #5]: double feed blocked
W_BACK      = math.sqrt((WHEEL_R + 2.8 / 2) ** 2 - (CENTRES / 2) ** 2)   # [C] 2.46 in: wheel centre behind the nip
WHEEL_C     = (MUZZLE_FWD - W_BACK * math.cos(math.radians(THETA_D)), MUZZLE_Z - W_BACK * math.sin(math.radians(THETA_D)))  # [C] (3.16, 2.89)
MOD_Y0, MOD_Y1, MOD_Z0, MOD_Z1 = -0.1, 5.2, 0.85, 5.0   # [C/A] module box: wheels + guard + motors, Y-Z
MODULE_HALF = 2.6                  # [A] (old square half-extent, kept for reference only) of the wheel+guard+motor
                                   #     envelope around the nip in the Y-Z plane (side view);
                                   #     covers disk 1.97 and a Core Hex body extending along its
                                   #     axle in either direction; CAD (stage 4/5) refines

# ---------------------------------------------------------------- field [S]
MOUTH_Z_LO, MOUTH_Z_HI = 53.5, 65.6    # [S] field-39/40 (up CELL opening edges)
MOUTH_W = 20.0                          # [S] field-42
MOUTH_SLANT = 14.0                      # [S] field-43 "14 to the peak" along the lean
MOUTH_Y_BOTTOM = -19.0                  # [S] ~19 in from Y=0, -Y side (match_model.md launch-spot logic)
MOUTH_TILT = 30.0                       # [S] field-37; mouth faces outward and 30 deg up (field.md state table)
HIVE_CX = -12.75                        # [S] red hive centre X (field.md, field-41)
FRAME_X, FRAME_Y = 24.73, 19.48         # [S] hive frame bbox (field.md)
ZONE = dict(x0=-72.0, x1=-61.0, y0=24.5, y1=47.5)   # [S] field-15/16 red LOADING ZONE
FLOWERS = [(-24.0, 69.0), (69.0, 24.0), (24.0, -69.0), (-69.0, -24.0)]  # [S] field.md approx +/-2 in
WALL_Y = -72.0                          # [S] field-03/04 inside face of the -Y wall
SEAM_X = (-48.0, -24.0, 0.0, 24.0, 48.0)   # [S] field.md: TILE seams at these X (and Y)
# match_model.md gives the launch spot as (-12.75, -67), ~4 ft beyond the opening edge.
# With our 15 in length facing the hive, a centre at Y=-67 would put the rear 2.5 in through
# the -Y wall. We launch from centre Y=-64, rear skid 0.5 in off the wall. [A] adjustment, noted.
LAUNCH_SPOT = (HIVE_CX, -64.0)          # [A] robot centre at launch; match_model spot -67 adjusted for wall
START_EXAMPLE = (-30.0, -63.0)          # [A] example wall start: 18 in cube centre, rear face on wall Y=-72

PERIODS = dict(auto=30.0, teleop=120.0)            # [S] score-02/04 via action_values.json
SHARED = dict(leave_s=(8, 5, 3), align_s=(10, 6, 3), score_s=(16, 10, 6),
              park_s=(20, 14, 8), hold_s=(10, 5, 2))   # [S] action_values.json (low, mid, high)


def mouth_plane():
    """Return (normal, point) of the mouth plane and in-plane basis vectors."""
    t = math.radians(MOUTH_TILT)
    n = (0.0, -math.cos(t), math.sin(t))     # outward (-Y) and up: field.md "faces outward and 30 degrees up"
    pb = (0.0, MOUTH_Y_BOTTOM, MOUTH_Z_LO)   # lower edge point (y, z); plane runs along X at hive centre
    es = (0.0, math.sin(t), math.cos(t))     # up-slope in-plane unit: (dY, dZ) per 14 in of slant
    return n, pb, es


def mouth_crossing(y0, z0, theta_deg, v):
    """First forward crossing of the ball centre path with the mouth plane."""
    n, pb, _ = mouth_plane()
    th = math.radians(theta_deg)
    vy, vz = v * math.cos(th), v * math.sin(th)
    a = -0.5 * G * n[2]
    b = n[1] * vy + n[2] * vz
    c = n[1] * (y0 - pb[1]) + n[2] * (z0 - pb[2])
    if abs(a) < 1e-12:
        return None
    disc = b * b - 4 * a * c
    if disc < 0:
        return None
    ts = sorted([(-b + math.sqrt(disc)) / (2 * a), (-b - math.sqrt(disc)) / (2 * a)])
    for t in ts:
        if t <= 0:
            continue
        y, z = y0 + vy * t, z0 + vz * t - 0.5 * G * t * t
        vz_t = vz - G * t
        descent = math.degrees(math.atan2(-vz_t, vy))
        return y, z, descent, t
    return None


def in_mouth_patch(y, z, ball_r):
    """Is (y,z) inside the mouth rectangle shrunk by ball radius? Returns margins."""
    _, pb, es = mouth_plane()
    s = (y - pb[1]) * es[1] + (z - pb[2]) * es[2]
    x_off = 0.0                                # shot is in the hive-centre plane X = HIVE_CX
    margin_s_lo, margin_s_hi = s - ball_r, MOUTH_SLANT - ball_r - s
    margin_x = MOUTH_W / 2 - ball_r - abs(x_off)
    ok = margin_s_lo >= 0 and margin_s_hi >= 0 and margin_x >= 0
    return ok, (margin_s_lo, margin_s_hi, margin_x), s


def v_required(y0, z0, yt, zt, theta_deg):
    th = math.radians(theta_deg)
    d, dz = yt - y0, zt - z0
    den = 2 * math.cos(th) ** 2 * (d * math.tan(th) - dz)
    if den <= 0:
        return None
    return math.sqrt(G * d * d / den)


# ------------------------------------------------------- carriage geometry [A]/[C]
def carriage_points():
    """Critical points of the rigid carriage in the DESIGN pose, robot-local (Y fwd, Z up).

    Magazine: the channel prism corners (cross-section CHAN_H high, axis from the nip N up
    and back at ALPHA_D) plus the cap crown point. Module: a conservative square box around
    the nip covering wheels + guard + motor envelope in side view. The sweep check rotates
    every point about the pivot and tests the envelope (robot-23: physical containment at
    every pose)."""
    N = (MUZZLE_FWD, MUZZLE_Z)
    a = math.radians(ALPHA_D)
    u = (-math.cos(a), math.sin(a))        # up-and-back along the channel axis
    n = (math.sin(a), math.cos(a))         # perpendicular, up-and-forward
    hh = CHAN_H / 2
    s_top = (N[0] + CHAN_AXIS * u[0], N[1] + CHAN_AXIS * u[1])
    mag = [(N[0] + hh * n[0], N[1] + hh * n[1]),        # mouth-end ceiling corner
           (N[0] - hh * n[0], N[1] - hh * n[1]),        # mouth-end floor corner
           (s_top[0] + hh * n[0], s_top[1] + hh * n[1]),   # top ceiling corner
           (s_top[0] - hh * n[0], s_top[1] - hh * n[1]),   # top floor corner
           (s_top[0] - 0.7, CAP_CROWN)]                  # cap crown point
    # rev 4: the wheels are centred 2.46 in BEHIND the nip (the ball rests tangent to both on top),
    # and the motors sit behind the wheels; the module box covers both (Y-Z rectangle)
    mod = [(MOD_Y0, MOD_Z0), (MOD_Y1, MOD_Z0), (MOD_Y1, MOD_Z1), (MOD_Y0, MOD_Z1)]
    return mag, mod, s_top


def rot(q, p, beta_deg):
    """Rotate point q about pivot p by beta (CCW positive in the Y-Z plane, Y as 'x')."""
    b = math.radians(beta_deg)
    dy, dz = q[0] - p[0], q[1] - p[1]
    return (p[0] + dy * math.cos(b) - dz * math.sin(b),
            p[1] + dy * math.sin(b) + dz * math.cos(b))


def sweep_margins(pivot, thetas):
    """Worst containment margins and muzzle wander over a list of launch angles."""
    mag, mod, _ = carriage_points()
    pts = mag + mod
    my = mz = 1e9          # min Y / Z margins
    wander = 0.0
    n0 = (MUZZLE_FWD, MUZZLE_Z)
    for th in thetas:
        beta = th - THETA_D                      # [C] CCW rotation raising the launch angle
        for q in pts:
            r = rot(q, pivot, beta)
            my = min(my, ENV_Y + r[0], ENV_Y - r[0])       # distance to rear / front face
            mz = min(mz, r[1] - 0.0, ENV_Z - r[1])         # tiles and envelope top
        n = rot(n0, pivot, beta)
        wander = max(wander, math.hypot(n[0] - n0[0], n[1] - n0[1]))
    return my, mz, wander


def find_pivot(thetas):
    """Grid-search the pivot that maximises the worst envelope margin subject to [A] targets."""
    best = None
    py = -4.5
    while py <= 2.0 + 1e-9:
        pz = 2.5
        while pz <= 9.5 + 1e-9:
            my, mz, wand = sweep_margins((py, pz), thetas)
            ok = my >= MARGIN_REQ and mz >= MARGIN_REQ and wand <= WANDER_MAX
            score = min(my, mz)
            if ok and (best is None or score > best[0]):
                best = (score, (py, pz), my, mz, wand)
            pz += 0.25
        py += 0.25
    return best


def main():
    print("=== 1. SIZING FIT ===")
    fits = lambda s, c: all(a <= b for a, b in zip(sorted(s[:2]) + [s[2]], sorted(c[:2]) + [c[2]]))
    print(f"start_in {START_IN} vs cube {CUBE}: {'FITS' if fits(START_IN, CUBE) else 'OVER'} "
          f"(height margin {CUBE[2] - START_IN[2]:.1f} in)")
    print(f"max_in   {MAX_IN} vs volume {VOL}: {'FITS' if fits(MAX_IN, VOL) else 'OVER'} (nothing deploys; max = start)")
    print(f"height {START_IN[2]} in < under-hive keep-under {UNDER_HIVE_RULE} in [gaps #10]: "
          f"{'OK - robot never drives under the hive' if START_IN[2] <= UNDER_HIVE_RULE else 'OVER'}")

    print("\n=== 2. ENVELOPE INTERNALS (magazine, cap, worst-case balls) ===")
    N = (MUZZLE_FWD, MUZZLE_Z)
    a = math.radians(ALPHA_D)
    u = (-math.cos(a), math.sin(a))
    n = (math.sin(a), math.cos(a))
    hh = CHAN_H / 2
    s_top = (N[0] + CHAN_AXIS * u[0], N[1] + CHAN_AXIS * u[1])
    ceil_top = s_top[1] + hh * n[1]                    # [C] highest channel corner at the cap
    rise = CHAN_LEN * math.sin(a)
    run = CHAN_LEN * math.cos(a)
    stack_worst = N_BALLS * (BALL_D + BALL_TOL)
    print(f"channel internal {CHAN_LEN:.1f} in (4 x {BALL_D} + 1.2), cross-section {CHAN_H} x {CHANNEL_W} [A], "
          f"axis {CHAN_AXIS:.1f} in at {ALPHA_D} deg design tilt")
    print(f"rise {rise:.1f} in, run {run:.1f} in [C]; axis top Z = {s_top[1]:.2f}; channel ceiling corner "
          f"Z = {ceil_top:.2f}; cap crown {CAP_CROWN} [A] clears it by {CAP_CROWN - ceil_top:.2f} in [C] "
          f"(cap profile is a CAD item, stage 4/5)")
    print(f"worst-case 4-ball stack = {stack_worst:.2f} in <= internal {CHAN_LEN:.1f} in: "
          f"{'FITS INSIDE, slack ' + format(CHAN_LEN - stack_worst, '.1f') + ' in' if stack_worst <= CHAN_LEN else 'OVERFLOWS'} [C]")
    print("-> with the captive cap closed nothing protrudes (robot-17 protrusion not needed); "
          "a ball landing on the convex cap rolls off (slopes >= 50 deg [A]) - G407 stuck-on-top risk closed")
    print(f"cap crown vs envelope top {ENV_Z}: margin {ENV_Z - CAP_CROWN:.1f} in at design pose; "
          f"worst-pose crown checked in section 4")
    print(f"channel run {run + 0.4 * math.cos(a):.1f} in vs robot length {START_IN[1]} in: "
          f"{'OK' if run < START_IN[1] else 'OVER'} (magazine rises back over the deck from the nip)")
    # floor relief near the mouth so the printed floor clears the wheel+guard envelope
    dN = abs((N[0] - (N[0] - hh * n[0])) * u[1] - (N[1] - (N[1] - hh * n[1])) * u[0])  # [C] N to floor line
    guard_r = WHEEL_R + GUARD
    if dN < guard_r:
        half_chord = math.sqrt(guard_r ** 2 - dN ** 2)
        print(f"wheel+guard circle (r {guard_r:.2f}) crosses the channel floor line by {guard_r - dN:.2f} in "
              f"-> printed floor starts {math.ceil((half_chord + 0.2) * 10) / 10:.1f} in up-axis from the mouth "
              f"[C]; that relief IS the feed/nip zone where the bottom ball sits during a shot; "
              f"walled length still holds a worst-case 3-ball stack ({3 * (BALL_D + BALL_TOL):.2f} in) with slack, "
              f"4th ball at the nip = 4 total = match-51 cap [C]")

    print("\n=== 3. TRAJECTORY TO THE UP-CELL MOUTH (no drag; [A] gaps #5/#8 ball unknown) ===")
    y0 = LAUNCH_SPOT[1] + MUZZLE_FWD     # muzzle y [C]
    z0 = MUZZLE_Z
    _, pb, es = mouth_plane()
    s_mid = MOUTH_SLANT / 2
    yt = pb[1] + es[1] * s_mid
    zt = pb[2] + es[2] * s_mid
    d_h = yt - y0
    print(f"muzzle (Y={y0:.1f}, Z={z0:.1f}) -> mouth centre (Y={yt:.1f}, Z={zt:.1f}); "
          f"horizontal {d_h:.1f} in, rise {zt - z0:.1f} in [C]")
    print(f"{'theta':>6} {'v_req in/s':>10} {'v_req ft/s':>10}")
    best = (None, 1e9)
    for th in range(56, 75, 2):
        v = v_required(y0, z0, yt, zt, th)
        if v:
            print(f"{th:>6} {v:>10.1f} {v / IN_PER_FT:>10.2f}")
            if v < best[1]:
                best = (th, v)
    th_c, v_c = best
    v_d = v_required(y0, z0, yt, zt, THETA_D) or v_c      # design speed at the 70 deg preset
    print(f"cheapest angle theta* = {th_c} deg at v = {v_c:.1f} in/s; design preset {THETA_D} deg "
          f"needs v = {v_d:.1f} in/s = {v_d / IN_PER_FT:.2f} ft/s [C, REQUIREMENT not a claim]")

    r_worst = R_WORST
    print(f"\ncrossing of the tilted mouth plane (ball r={r_worst:.2f} in worst case):")
    cases = [("design", THETA_D, v_d, 0.0),
             ("-3 deg, v retuned", THETA_D - 3, v_required(y0, z0, yt, zt, THETA_D - 3) or v_d, 0.0),
             ("+3 deg, v retuned", THETA_D + 3, v_required(y0, z0, yt, zt, THETA_D + 3) or v_d, 0.0),
             ("v -5%", THETA_D, v_d * 0.95, 0.0), ("v +5%", THETA_D, v_d * 1.05, 0.0),
             ("aim -2 in", THETA_D, v_d, -2.0), ("aim +2 in", THETA_D, v_d, 2.0)]
    for name, th, v, dy in cases:
        yy = y0 + dy
        cross = mouth_crossing(yy, z0, th, v)
        if not cross:
            print(f"  {name:>9}: never crosses the plane")
            continue
        y, z, desc, t = cross
        ok, marg, s = in_mouth_patch(y, z, r_worst)
        apex = z0 + (v * math.sin(math.radians(th))) ** 2 / (2 * G)
        print(f"  {name:>9}: crosses at Y={y:.1f} Z={z:.1f} (slant s={s:.1f} of 14), descent {desc:.0f} deg, "
              f"apex Z={apex:.1f}; margins s_lo/s_hi/x = {marg[0]:.1f}/{marg[1]:.1f}/{marg[2]:.1f} in -> "
              f"{'INSIDE' if ok else 'OUTSIDE'}")

    # fixed-speed recovery window: the mechanical travel range must cover it (driver trim)
    win = (None, None)
    th = 55.0
    while th <= 85.0:
        cross = mouth_crossing(y0, z0, th, v_d)
        inside = False
        if cross:
            ok, _, _ = in_mouth_patch(cross[0], cross[1], R_NOM)
            inside = ok
        if inside:
            if win[0] is None:
                win = (th, th)
            else:
                win = (win[0], th)
        th += 0.25
    win_lo = math.floor(win[0] * 2) / 2      # [A] round outward to 0.5 deg for the presets
    win_hi = math.ceil(win[1] * 2) / 2
    lo = hi = None
    for eps in [x * 0.5 for x in range(-20, 21)]:
        cross = mouth_crossing(y0, z0, THETA_D, v_d * (1 + eps / 100))
        if not cross:
            continue
        ok, _, s = in_mouth_patch(cross[0], cross[1], R_NOM)
        if ok:
            lo = eps if lo is None else lo
            hi = eps
    print(f"\nfixed-speed trim window at v = design {THETA_D} deg: ball inside for v in "
          f"[{100 + (lo or 0):.1f}%, {100 + (hi or 0):.1f}%] -> band +/-{min(abs(lo or 0), abs(hi or 0)):.1f}% [C]")
    print(f"elevation recovery window at fixed design v: theta {win_lo}..{win_hi} deg "
          f"(rounded outward for presets) -> THIS is the mechanical travel range [C/A]")
    sweep_thetas = [x * 0.5 for x in range(int(win_lo * 2), int(win_hi * 2) + 1)]

    # rim-speed requirement for the flywheel pair (a requirement, NOT a claim of performance)
    rpm = v_d / (2 * math.pi * WHEEL_R) * 60.0     # [C] no-slip: rim surface speed >= ball speed
    print(f"\nrim-speed requirement at design point (NOT a claim): ball must leave at ~{v_d:.0f} in/s; "
          f"with {2 * WHEEL_R:.2f} in wheels that is ~{rpm:.0f} rim RPM no-slip [C].")
    print("  Feasibility with the REV-41-1600 + 3:1 cartridge is UNPROVEN (speed under load not measured); "
          "bench test = risk #1.")

    print("\n=== 4. CARRIAGE SWEEP: containment at every pose (robot-23) + channel tilt ===")
    alphas = [chan_tilt(t) for t in (win_lo, win_hi)]
    a_min, a_max = min(alphas), max(alphas)
    print(f"rigid carriage: channel tilt alpha(theta) = {ALPHA_D} + ({THETA_D} - theta) [C]; "
          f"over travel {win_lo}..{win_hi} deg -> alpha {a_max:.1f}..{a_min:.1f} deg")
    print(f"  min tilt {a_min:.1f} deg vs 45 deg feed requirement: margin {a_min - 45:.1f} deg "
          f"[C] - gravity feed cannot stall at any preset (rev1 finding closed)")
    best = find_pivot(sweep_thetas)
    if best is None:
        print("  NO PIVOT satisfies the containment/wander targets - redesign needed")
        return
    score, pivot, my, mz, wand = best
    print(f"pivot searched on a 0.25 in grid; chosen P = (Y {pivot[0]:.2f}, Z {pivot[1]:.2f}) local [A/C]")
    print(f"worst margins over the whole sweep: to side faces {my:.2f} in, to tiles/envelope top {mz:.2f} in "
          f"(required >= {MARGIN_REQ} [A]); muzzle wander {wand:.2f} in (target <= {WANDER_MAX} [A]) [C]")
    print("  magazine+cap and module boxes stay inside 13 x 15 x 17.5 at EVERY pose; "
          "envelope is physical (no software limits needed, robot-23)")

    print("\n=== 5. BALL EXIT: muzzle placement, front-face clearance, throat, double feed ===")
    print("rev1 finding: muzzle 0.3 in from the front-face plane near envelope top, no sized throat.")
    print("rev2: the muzzle CANNOT pass the front face (robot-23 physical containment); what must clear")
    print("      is the ball PATH. Module layout fixed: wheels side by side along X, module tilted so the")
    print("      exit is theta_D in the Y-Z plane; side view shows one wheel circle at the nip.")
    reach = MOD_Y1 - MUZZLE_FWD                           # [C] module box front face past the nip
    limit = ENV_Y - MARGIN_REQ - reach
    print(f"module box front face at local Y = {MOD_Y1:.1f} (containment limit for the nip "
          f"{limit:.1f}); chosen MUZZLE_FWD = {MUZZLE_FWD} [A] -> margin to front face "
          f"{ENV_Y - MOD_Y1:.1f} in at design")
    front_plane = ENV_Y - MUZZLE_FWD       # horizontal run from muzzle to the front face plane [C]
    mod_top = MOD_Z1                       # highest point of the module envelope [C]
    for th in (win_lo, THETA_D, win_hi):
        t_f = front_plane / (v_d * math.cos(math.radians(th)))
        z_c = MUZZLE_Z + v_d * math.sin(math.radians(th)) * t_f - 0.5 * G * t_f * t_f
        print(f"  theta {th:4.1f}: ball centre crosses the front-face plane (local Y {ENV_Y}) at "
              f"Z = {z_c:.1f} in; nothing stands forward of the module above the deck ({DECK_Z} in [A]); "
              f"module top {mod_top:.1f} -> ball clears it by {z_c - R_WORST - mod_top:.1f} in [C]")
    # exit throat vs the magazine mouth corner and the ball corridor
    e = (math.cos(math.radians(THETA_D)), math.sin(math.radians(THETA_D)))   # exit dir (Y,Z)
    corner = (N[0] + hh * n[0], N[1] + hh * n[1])                            # mouth ceiling corner
    rel = (corner[0] - N[0], corner[1] - N[1])
    perp = abs(rel[0] * e[1] - rel[1] * e[0])
    print(f"exit throat {THROAT_W} x {THROAT_H} [A] measured across X and in the Y-Z plane perpendicular "
          f"to the exit axis: worst-case ball side clearance {(THROAT_H - (BALL_D + BALL_TOL)) / 2:.2f} in "
          f"per side [C] (rev1's 2.4 height was too short - finding closed)")
    print(f"mouth ceiling corner sits {perp:.2f} in from the exit axis < throat half-height {THROAT_H / 2:.1f} "
          f"-> that corner is cut back to form the throat [C]; remaining mouth structure clears the "
          f"worst-case ball corridor (r {R_WORST:.2f} + 0.15) by construction")
    corr = CENTRES - WHEEL_T
    print(f"double feed: rim gap across X = {RIM_GAP:.3f} in < min ball {BALL_D - BALL_TOL:.2f} in "
          f"[S gaps #5] -> geometrically blocked; wheel inner-face corridor >= {corr:.1f} in vs worst-case "
          f"ball {BALL_D + BALL_TOL:.2f} -> {((corr - (BALL_D + BALL_TOL)) / 2):.2f} in per side [C, A thickness]; "
          "channel one ball wide; the gate meters single balls")
    wbot = WHEEL_C[1] - (WHEEL_R + GUARD)
    print(f"wheel centre Z {WHEEL_C[1]:.2f} (behind the nip by {W_BACK:.2f} in, [C]); wheel+guard bottom Z {wbot:.2f} "
          f"is BELOW deck top {DECK_Z}: the deck is opened around the wheels (a well, Y {WHEEL_C[0] - 1.97:.2f} to "
          f"{WHEEL_C[0] + 1.97:.2f}, lateral clear of the side panels) [C]")

    print("\n=== 6. ALIGNMENT REFERENCES VISIBLE AT THE EVENT (driving review obj. 2) ===")
    y_wall = WALL_Y + START_IN[1] / 2
    print(f"Y reference: back the robot onto the -Y wall inner face (Y = {WALL_Y} [S field-03/04]); "
          f"centre lands at Y = {y_wall:.1f}, i.e. {abs(y_wall - LAUNCH_SPOT[1]):.1f} in behind the design spot [C]")
    x_seam = (SEAM_X[1] + SEAM_X[2]) / 2
    print(f"X reference: midpoint of the tile seams X = {SEAM_X[1]:.0f} and X = {SEAM_X[2]:.0f} [S field.md] "
          f"= X {x_seam:.1f}; hive centreline X = {HIVE_CX} [S field-41]; offset {abs(x_seam - HIVE_CX):.2f} in [C]")
    lat = MOUTH_W / 2 - R_NOM
    print(f"lateral mouth margin at the hive-centre plane: +/-{lat:.1f} in [C] -> a {abs(x_seam - HIVE_CX):.2f} in "
          "seam offset is absorbed; gym floor marks are practice-only (tags move with the hive, gaps #11)")

    print("\n=== 7. PARK ROUTE: launch spot -> red LOADING ZONE ===")
    zx = (ZONE["x0"] + ZONE["x1"]) / 2
    zy = (ZONE["y0"] + ZONE["y1"]) / 2
    dist = math.hypot(zx - LAUNCH_SPOT[0], zy - LAUNCH_SPOT[1])
    print(f"launch {LAUNCH_SPOT} -> zone centre ({zx:.1f},{zy:.1f}): {dist:.1f} in = {dist / IN_PER_FT:.1f} ft [C] "
          f"(match_model.md table: 9.7 ft)")
    min_frame, min_flower, at = 1e9, 1e9, None
    n = int(dist)
    for i in range(n + 1):
        x = LAUNCH_SPOT[0] + (zx - LAUNCH_SPOT[0]) * i / n
        y = LAUNCH_SPOT[1] + (zy - LAUNCH_SPOT[1]) * i / n
        dx = max(abs(x) - FRAME_X, 0.0)
        dy = max(abs(y) - FRAME_Y, 0.0)
        gap = math.hypot(dx, dy) if (dx or dy) else -1.0
        if gap < min_frame:
            min_frame, at = gap, (round(x, 1), round(y, 1))
        for fx, fy in FLOWERS:
            min_flower = min(min_flower, math.hypot(x - fx, y - fy))
    print(f"min clearance to hive frame bbox along the line: {min_frame:.1f} in at {at} [C] "
          f"(leg shapes unmodelled, gaps #10)")
    print(f"min distance to any FLOWER centre along the line: {min_flower:.1f} in [C] (flowers +/-2 in, gaps #9)")
    sx, sy = START_EXAMPLE
    print(f"example start ({sx},{sy}) touching -Y wall [A]: to audience flower "
          f"{math.hypot(sx - 24, sy + 69):.1f} in, to zone box >= {abs(sx - ZONE['x1']):.1f} in in X "
          f"[C] -> not in zone (match-37), no flower contact (match-36); to launch spot "
          f"{math.hypot(sx - LAUNCH_SPOT[0], sy - LAUNCH_SPOT[1]):.1f} in [C]")

    print("\n=== 8. TIME FIT AGAINST SHARED VALUES (action_values.json; no points claimed) ===")
    auto_use = SHARED["leave_s"][0]
    teleop_use = sum(SHARED[k][0] for k in ("align_s", "score_s", "park_s", "hold_s"))
    print(f"AUTO {PERIODS['auto']:.0f} s: leave (low) {auto_use} s -> slack {PERIODS['auto'] - auto_use:.0f} s [C]")
    print(f"TELEOP {PERIODS['teleop']:.0f} s: align+score+park+hold (all low) = {teleop_use} s "
          f"-> slack {PERIODS['teleop'] - teleop_use:.0f} s [C]")
    print("collect_s and return_s are NOT used: no FLOWER trips, pre-loads only (strategy residue-park)")

    print("\n=== 9. PRINT BED FIT (Bambu P2S, 256 x 256 x 256 mm) [S printer.json] ===")
    half = (CHAN_LEN / 2 + 0.6) * 25.4   # magazine printed as two halves
    print(f"magazine half ~{half:.0f} mm long x {CHANNEL_W * 25.4 + 12:.0f} mm wide: "
          f"{'FITS' if half <= 256 else 'OVER'} (split in two, lip joint + 2 thumb screws)")
    print("cap/flip cover, guard shroud halves and sign plates designed <= 200 mm in any dimension [A]; "
          "verify at CAD (stage 4/5)")


if __name__ == "__main__":
    main()