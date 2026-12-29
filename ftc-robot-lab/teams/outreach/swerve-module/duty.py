#!/usr/bin/env python3
"""Duty model for one swerve module of four (job swerve-module, team outreach). No design is assumed.
Prints a table and writes duty.json next to this file.  Tags: S = sourced, C = computed, A = assumed."""
import json, math, itertools, pathlib

G0 = 9.81
I = {  # name: (low, mid, high, tag, where / why); "low/high" are low and high VALUES, not best/worst
 "mass":      (8, 10, 12, "S/A", "brief-12 says about 10 kg; the spread is assumed"),
 "n_load":    (1/4, 1/3, 1/2, "A", "share of weight on one wheel: even; uneven; two diagonal wheels carry all"),
 "mu":        (0.6, 0.9, 1.1, "A", "TPU tread on foam tile; not measured"),
 "mu_side":   (0.6, 0.9, 1.1, "A", "same tread, sideways"),
 "wheel_d":   (60, 65, 70, "A", "printed wheel, mm; S4+S9 with motor and plug inside the square, see duty_check.md problem 2"),
 "eta":       (0.70, 0.80, 0.85, "A", "drive train efficiency, motor to wheel"),
 "T_m":       (0.105, 0.105, 0.105, "S", "motor_specs.csv REV-41-1600 stall Nm"),
 "I_m":       (8.5, 8.5, 8.5, "S", "motor_specs.csv stall A"),
 "rpm_m":     (6000, 6000, 6000, "S", "motor_specs.csv free rpm"),
 "I_free":    (0.2, 0.4, 0.7, "A", "motor no-load current, not in parts list"),
 "load_spd":  (0.80, 0.80, 0.80, "A", "speed on tiles / free speed (gaps.md gap 7 takes 0.80)"),
 "srv_A":     (1.2, 1.5, 2.5, "S", "allowed_parts MG995 stall A"),
 "srv_play":  (0.5, 1.5, 3.0, "A", "MG995 own gear play at its spline, deg, total; NOT in any source; measure"),
 "gear_bl":   (0.10, 0.20, 0.40, "A", "tangential play of one printed mesh, mm"),
 "eta_s":     (0.75, 0.85, 0.92, "A", "steering train efficiency"),
 "a_acc":     (1, 2, 3, "A", "drive acceleration, m/s2"),
 "eta_k":     (0.95, 0.85, 0.80, "A", "gear/belt efficiency after the steering axis (losses raise the reaction torque)"),
 "patch_w":   (8, 15, 22, "A", "contact patch width, mm"),
 "patch_l":   (5, 10, 15, "A", "contact patch length, mm"),
 "T_drag_s":  (0.02, 0.05, 0.12, "A", "bearing/seal/seat drag on the steering axis, Nm"),
 "J_s":       (2e-4, 5e-4, 1.5e-3, "A", "inertia of everything that steers, kg m2"),
 "delay":     (0.02, 0.04, 0.07, "A", "loop + PWM + servo dead time, s"),
 "loop":      (0.01, 0.02, 0.04, "A", "control loop period, s"),
 "creep_rpm": (3, 8, 15, "A", "slowest steady speed a CR servo holds (deadband); measure"),
 "v_hit":     (1.5, 2.0, 2.0, "S", "D2 target top speed, brief-13 full speed"),
 "stop_d":    (20, 10, 5, "A", "stopping distance in a crash, mm (low column is the soft case)"),
 "drop_h":    (25, 50, 100, "A", "drop or hop onto one wheel, mm"),
 "drop_d":    (8, 4, 2, "A", "give of tread+wheel+structure in that drop, mm (low column is soft)"),
 "kick_F":    (50, 100, 200, "A", "sideways kick/snag on the wheel, N"),
 "kick_x":    (10, 25, 40, "A", "distance of that force from the steering axis, mm"),
 "mod_mass":  (0.7, 1.0, 1.4, "A", "mass of one module, kg (motor+3 cartridges alone is 0.44, sourced)"),
 "duty_drv":  (0.25, 0.50, 0.75, "A", "fraction of the event the robot is moving"),
 "v_avg":     (0.6, 1.0, 1.5, "A", "mean speed while moving, m/s (kids at full stick)"),
 "start_s":   (8, 4, 2, "A", "seconds of driving per stop-start (low column = rarest)"),
 "steer_s":   (6, 3, 1.5, "A", "seconds of driving per 90 deg steer (low column = rarest)"),
 "events":    (4, 8, 16, "A", "events per season"),
 "crr":       (0.03, 0.06, 0.10, "A", "rolling resistance, TPU on foam"),
 "T_drag_w":  (0.03, 0.08, 0.20, "A", "drive train drag at the wheel, Nm"),
 "P_elec":    (4, 7, 10, "A", "hubs, sensors, face servos, W"),
}
v = lambda k, i: I[k][i]
L, M, H = 0, 1, 2
rows = []
def add(what, lo, mid, hi, unit, frm):
    r = lambda x: None if x is None else float(f"{x:.3g}")
    rows.append({"what": what, "low": r(lo), "mid": r(mid), "high": r(hi), "unit": unit, "from": frm})
def tri(what, f, unit, frm):
    add(what, f(0), f(1), f(2), unit, frm)

# ---------- loads ----------
N = lambda i: v("mass", i) * G0 * v("n_load", i)
F_tr = lambda i: v("mu", i) * N(i)
r_w = lambda i: v("wheel_d", i) / 2000
tri("vertical load on one wheel, driving", N, "N", ["brief-12"])
tri("grip limit of one wheel (drive or side force at the contact)", F_tr, "N", ["D2","D7","brief-12"])
tri("wheel torque at grip limit", lambda i: F_tr(i) * r_w(i), "Nm", ["D2","D10"])
def reff(w, l, n=60):  # mean distance from centre over a uniformly loaded rectangle
    s = 0
    for a in range(n):
        for b in range(n):
            s += math.hypot(((a+.5)/n-.5)*w, ((b+.5)/n-.5)*l)
    return s / n / n
T_scrub = lambda i: v("mu", i) * N(i) * reff(v("patch_w", i), v("patch_l", i)) / 1000
T_steer = lambda i: T_scrub(i) + v("T_drag_s", i)
tri("scrub torque to steer a standing wheel", T_scrub, "Nm", ["D1","D12"])
tri("steady steering torque at the wheel axis (scrub + drag)", T_steer, "Nm", ["D1","D12","D13"])
tri("torque to spin up the steered mass to 90 rpm in 50 ms", lambda i: v("J_s", i)*9.42/0.05, "Nm", ["D12"])
tri("extra steering torque per mm the contact point is off the steering axis, at grip limit", lambda i: F_tr(i)/1000, "Nm/mm", ["D1"])
# The coach's knock loads (gaps.md, "Decided by the coach"). They are average forces; a springy stop peaks near twice.
add("knock at the robot's corner, horizontal (design steady / - / springy peak)", 2000, None, 4000, "N", ["S9","brief-13"])
add("knock up through one wheel (design steady / - / springy peak)", 660, None, 1320, "N", ["S9","brief-13","D11"])
tri("module's own inertia on its mounting, steady (frame takes the blow)", lambda i: v("mod_mass", i)*v("v_hit", i)**2/(2*v("stop_d", i)/1000), "N", ["brief-13","A2"])
tri("kick or snag: torque about the steering axis", lambda i: v("kick_F", i)*v("kick_x", i)/1000, "Nm", ["brief-13","D5","D11"])

# ---------- drive motor ----------
carts = [84/29, 76/21, 68/13]  # one of each per kit: no repeats
ratios = sorted(round(math.prod(c), 2) for k in range(4) for c in itertools.combinations(carts, k))
def G_speed(vt, D, ls): return math.pi*D/1000*v("rpm_m", 1)/60*ls/vt
WHEELS = (50, 60, 65, 70)
for D in WHEELS:
    add(f"overall gearing, {D} mm wheel (2.0 / 1.75 / 1.5 m/s on tiles at 80 % of free)",
        *[G_speed(s, D, v("load_spd",1)) for s in (2.0, 1.75, 1.5)], ":1", ["D2","B9","S9"])
    add(f"overall gearing, {D} mm wheel, D2 read as free speed (2.0 / 1.75 / 1.5 m/s)",
        G_speed(2.0, D, 1), G_speed(1.75, D, 1), G_speed(1.5, D, 1), ":1", ["D2","B9","S9"])
G_slip = lambda i: F_tr(i)*r_w(i)/(v("T_m", i)*[0.85,0.80,0.70][i])
tri("overall gearing needed to spin the wheel against full grip (at stall)", G_slip, ":1", ["D2"])
G_acc = lambda i: (v("mass", i)*v("a_acc", i)/4 + v("crr", i)*N(i))*r_w(i)/(0.5*v("T_m", i)*v("eta", i))
tri("overall gearing to accelerate at 1/2/3 m/s2 using half of stall torque", G_acc, ":1", ["D2","brief-13"])
F4 = lambda i: v("mu", i)*v("mass", i)*G0/4  # four motors pushing: each wheel carries a quarter
def motor_A(G, i): return v("I_free", i) + v("I_m", i)*min(1, F4(i)*r_w(i)/(G*v("eta", i))/v("T_m", i))
for G in (8.39, 10.48):
    add(f"battery current, 4 motors pushing at grip limit (or stalled), overall {G}:1", *[4*motor_A(G, i) for i in range(3)], "A", ["D2","F2"])
tri("gearing above which 4 motors pushing at grip stay under 20 A (battery fuse)",
    lambda i: F4(i)*r_w(i)/(v("eta", i)*v("T_m", i)*(20/4-v("I_free", i))/v("I_m", i)), ":1", ["D2","F2"])

# ---------- steering servo.  n = wheel turns per servo turn (>1 is a step-up); k = drive reduction after the steering axis ----------
SERVOS = [  # name, no-load rpm, stall Nm, at 6 V.  D3: MG995 continuous is built and judged; REV-41-3334 is the only alternative
 ("MG995 62 rpm", 62, 0.98),   # S: allowed_parts MG995, 6 V low end (10 kg-cm)
 ("MG995 77 rpm", 77, 1.08),   # S: allowed_parts MG995, 6 V high end (speed 77; 11 kg-cm middle listing)
 ("REV 41-3334", 71.4, 1.324)] # S: motor_specs.csv REV-41-3334
STEPS = (1.0, 2.0)  # coach: any step-up from 1:1 to 1:2 (wheel up to twice as fast as the servo)
# drive torque at the wheel (mid load, 65 mm wheel)
T_WHEEL = {"cruise": v("crr",1)*v("mass",1)*G0/4*r_w(1) + v("T_drag_w",1),
           "accelerate": (v("crr",1)*v("mass",1)/4*G0 + v("mass",1)*v("a_acc",1)/4)*r_w(1) + v("T_drag_w",1),
           "push at grip": F_tr(1)*r_w(1)}
def t90(n, rpm, Ts, T_axis):
    """s to travel 88 deg (stop on entering the 2 deg window). T_axis: net torque opposing at the steering axis (<0: drive helps).
    None = no: stalled (over 10 s) or the drive overruns the servo."""
    if T_axis < 0 and -T_axis*n >= Ts: return None
    w = rpm*6*n*(1 - n*max(0, T_axis)/v("eta_s",1)/Ts)
    if w <= 0 or 88/w > 10: return None
    return v("delay",1) + 88/w
def best_n(rpm, Ts, T_axis, limit=0.3):
    for c in range(30, 401):
        t = t90(c/100, rpm, Ts, T_axis)
        if t is not None and t <= limit: return c/100
    return None
react = lambda Tw, k: Tw/(k*v("eta_k",1))  # torque at the steering axis
for st, Tw in T_WHEEL.items():
    add(f"wheel torque, {st}", None, Tw, None, "Nm", ["D2","D13"])
    for k in (1, 2, 3, 4):
        add(f"drive torque on steering axis incl. losses, {st}, k={k}", None, react(Tw,k), None, "Nm", ["D1","D12","D13"])
for name, rpm, Ts in SERVOS:
    add(f"{name}: 90 deg time, no drive torque, step-up 1.0 / 1.31 / 2.0", *[t90(n, rpm, Ts, T_steer(1)) for n in (1.0,1.31,2.0)], "s", ["D12","D3"])
    add(f"{name}: smallest step-up for 0.3 s, no drive torque (low / mid / worst friction)",
        *[best_n(rpm, Ts, T_steer(i)) for i in range(3)], "wheel/servo", ["D12"])
    add(f"{name}: 90 deg time, worst friction, no drive torque, step-up 1.0 / - / 2.0", t90(1.0, rpm, Ts, T_steer(2)), None, t90(2.0, rpm, Ts, T_steer(2)), "s", ["D12"])
    for st, Tw in T_WHEEL.items():
        for n in STEPS:
            for k in (1, 2, 3, 4):
                add(f"{name}: 90 deg time, {st}, k={k}, step-up {n} (drive helps / none / opposes)",
                    *[t90(n, rpm, Ts, T_steer(1)+s*react(Tw,k)) for s in (-1,0,1)], "s", ["D12","D13"])
        add(f"{name}: smallest k to hold against {st} torque at stall, step-up 1.0 / - / 2.0",
            Tw/(v("eta_k",1)*Ts), None, 2*Tw/(v("eta_k",1)*Ts), ":1", ["D13"])
        def kmin(n):
            for c in range(20, 4001):
                t = t90(n, rpm, Ts, T_steer(1)+react(Tw, c/100))
                if t is not None and t <= 0.3: return c/100
        add(f"{name}: smallest k for 90 deg in 0.3 s opposing {st} torque, step-up 1.0 / - / 2.0", kmin(1.0), None, kmin(2.0), ":1", ["D12"])
add("MG995 on a hub's 5 V (52 rpm, 0.95 Nm): 90 deg at 1:1, no drive torque", None, t90(1.0, 52, 0.95, T_steer(1)), None, "s", ["D12","D3"])
for n in STEPS:
    tri(f"kick torque seen at the servo, step-up {n}", lambda i: v("kick_F", i)*v("kick_x", i)/1000*n, "Nm", ["brief-13","D5"])
add("servo mechanical power, R502 (MG995 62 rpm / REV / MG995 77 rpm)",
    *[0.25*T*r*math.pi/30 for r,T in ((62,0.98),(71.4,1.324),(77,1.08))], "W", ["R1","D3"])
add("servo stall current, limit 4 A (MG995 low / REV / MG995 high)", 1.2, 2.1, 2.5, "A", ["R1","D3"])

# ---------- error budget (deg at the wheel) ----------
mesh_at = lambda bl, r: math.degrees(bl / r)
mesh = lambda i: mesh_at(v("gear_bl", i), 22)
tri("play of one printed mesh (0.1 / 0.2 / 0.4 mm) on a 22 mm pitch radius", mesh, "deg", ["D5"])
# D5 (coach): 2 deg covers the play the design adds; servo play x step-up is reported beside it, not gated
add("meshes of 0.2 mm on 22 mm radius that fit in 2 deg of added play", None, math.floor(2/mesh_at(0.2, 22)), None, "meshes", ["D5"])
for n in STEPS:
    add(f"servo's own play at the wheel, step-up {n} (reported)", *[v("srv_play", i)*n for i in range(3)], "deg", ["D5"])
    add(f"total wheel play, step-up {n}: servo x ratio + one mesh (reported)", *[v("srv_play", i)*n + mesh(i) for i in range(3)], "deg", ["D5"])
    add(f"gear centre distance, 22 mm wheel-side radius, step-up {n}", None, 22*(1+n), None, "mm", ["S4"])

sensor = {  # D4: reading error
 "AS5600 non-linearity, magnet centred": (0.5, 1.0, 1.5),
 "magnet off-centre / tilt": (0.2, 0.5, 2.0),
 "analog or PWM read noise at the hub": (0.1, 0.3, 0.8),
 "zero calibration": (0.2, 0.3, 0.8),
 "play or runout between sensor and wheel": (0.0, 0.3, 1.0),
}
for k, t in sensor.items():
    add("D4 part: " + k, *t, "deg", ["D4","D11"])
add("D4 reading error, straight sum", *[sum(t[i] for t in sensor.values()) for i in range(3)], "deg", ["D4"])
add("D4 reading error, root-sum-square", *[math.sqrt(sum(t[i]**2 for t in sensor.values())) for i in range(3)], "deg", ["D4"])
# D13: command stops on entering the +/-2 deg window, so up to 4 deg of overshoot still ends inside it
for n in STEPS:
    tri(f"overshoot after entering the window (creep speed x (loop+delay)), step-up {n}", lambda i: v("creep_rpm", i)*6*n*(v("loop", i)+v("delay", i)), "deg", ["D13"])
    add(f"fastest allowed servo creep speed, step-up {n} (loop+delay 30 / 60 / 110 ms)",
        *[4/(6*n*(v("loop", i)+v("delay", i))) for i in range(3)], "rpm at servo", ["D13"])
add("magnet offset allowed: D11 says about 1 mm, AS5600 sheet (allowed_parts) 0.25 mm", 0.25, None, 1.0, "mm", ["D11","D4"])
add("true wheel direction error: D4 (RSS) + 2 deg control window + half the play, step-up 1.0",
    *[math.sqrt(sum(t[i]**2 for t in sensor.values())) + 2 + (v("srv_play", i)+mesh(i))/2 for i in range(3)], "deg", ["D4","D5","D13"])

# ---------- shaft and bearings ----------
Z = 13.0  # mm3, weakest bending modulus of a 5 mm A/F hex (computed: I=37.6 mm4, c=2.89)
SY = (205, 310, 415)  # A: SUS303 0.2 % yield, annealed to cold drawn. Seen only in web search summaries, datasheets not opened; REV's temper not stated
add("stainless 5 hex bending moment at yield", *[Z*s/1000 for s in SY], "Nm", ["D10","B9"])
for F, nm in ((660, "660 N steady"), (1320, "1320 N peak")):
    add(f"longest span, centred wheel load {nm} (M=F*span/4)", *[4*Z*s/F for s in SY], "mm", ["D10","brief-13"])
add("608 static safety, ONE bearing takes it (C0 1.37 kN): 1320 N peak / - / 660 N", 1370/1320, None, 1370/660, "x", ["B2","J4"])

# ---------- belts (B4), frame joint (F1), wiring (E3) ----------
def centre(L, z1, z2):
    d1, d2 = z1*2/math.pi, z2*2/math.pi
    b = L - math.pi*(d1+d2)/2
    return (b + math.sqrt(b*b - 2*(d2-d1)**2))/4
for z2 in (20, 30, 40, 60):
    add(f"belt centre distance, 20T:{z2}T (160 mm / - / 200 mm belt)", centre(160,20,z2), None, centre(200,20,z2), "mm", ["B4","S4"])
tri("side load at the contact on the module joint, driving", F_tr, "N", ["F1"])
tri("moment at the module joint from that side load (joint 70 / 90 / 120 mm above floor)", lambda i: F_tr(i)*[0.07,0.09,0.12][i], "Nm", ["F1"])
tri("joint stiffness so the wheel axis tilts under 1 deg (limit assumed)", lambda i: F_tr(i)*[0.07,0.09,0.12][i]/math.radians(1), "Nm/rad", ["F1"])
add("wire bend radius to plan for (assumed)", 6, 10, 15, "mm", ["E3","A8"])

# ---------- a day and a season ----------
hours = 4.0
dist = lambda i: v("v_avg", i)*hours*3600*v("duty_drv", i)
tri("driving time per event", lambda i: hours*v("duty_drv", i), "h", ["brief-11"])
tri("distance per event", lambda i: dist(i)/1000, "km", ["brief-11","brief-13"])
turns = lambda i: dist(i)/(math.pi*v("wheel_d", [2,1,0][i])/1000)
tri("wheel turns per event (70 / 65 / 60 mm wheel)", turns, "rev", ["brief-11"])
tri("motor turns per event, overall 10.5:1", lambda i: turns(i)*10.48, "rev", ["brief-11"])
starts = lambda i: hours*3600*v("duty_drv", i)/v("start_s", i)
steers = lambda i: hours*3600*v("duty_drv", i)/v("steer_s", i)
tri("stop-start cycles per event", starts, "count", ["brief-11","brief-13"])
tri("90 deg steering moves per event", steers, "count", ["brief-11","D1"])
tri("driving hours per season", lambda i: hours*v("duty_drv", i)*v("events", i), "h", ["brief-11"])
tri("wheel turns per season", lambda i: turns(i)*v("events", i), "rev", ["brief-11"])
tri("steering moves per season", lambda i: steers(i)*v("events", i), "count", ["brief-11"])
def P_robot(i, G=10.48):
    F = v("crr", i)*v("mass", i)*G0/4 + v("T_drag_w", i)/r_w(1)
    A = v("I_free", i) + v("I_m", i)*F*r_w(1)/(G*v("eta", [2,1,0][i])*v("T_m", i))
    roll = 4*12*A*min(1, v("v_avg", i)/1.75)  # PWM: supply power scales with the speed fraction
    accel = v("mass", i)*v("v_avg", i)**2/v("start_s", i)  # kinetic energy + equal loss in the winding
    servo = 4*5*[0.17,0.3,0.4][i]*min(1, 0.3/v("steer_s", i))
    return roll + accel + servo
tri("mean robot power while moving, without electronics", P_robot, "W", ["brief-13","brief-12"])
E = lambda i: hours*(v("duty_drv", i)*P_robot(i) + v("P_elec", i))
tri("energy per 4 h event", E, "Wh", ["brief-11","A3"])
tri("batteries used per event (36 Wh nominal, 85 / 75 / 60 % usable)", lambda i: E(i)/(36*[0.85,0.75,0.60][i]), "count", ["brief-11","A3","F2"])

# ---------- envelope: motor upright beside the wheel, axis on the square's diagonal (S9) ----------
# 38 across flats hexagon, pushed into the inner corner of the 100 mm square, 2 mm clear of the sweep circle; best clock angle
def seg_dist(px, py, ax, ay, bx, by):
    t = max(0, min(1, ((px-ax)*(bx-ax)+(py-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2)))
    return math.hypot(ax+t*(bx-ax)-px, ay+t*(by-ay)-py)
def motor_fits(R, off):
    for a in range(0, 120):
        pts = [(19/math.cos(math.pi/6)*math.cos(math.radians(a/2+60*j)), 19/math.cos(math.pi/6)*math.sin(math.radians(a/2+60*j))) for j in range(6)]
        cx, cy = 100-max(x for x,_ in pts), 100-max(y for _,y in pts)
        P = [(cx+x, cy+y) for x,y in pts]
        if min(seg_dist(R+off, R+off, *P[j], *P[(j+1)%6]) for j in range(6)) >= R+2: return True
    return False
def D_max(w, off):
    lo, hi = 10.0, 60.0
    for _ in range(30):
        m = (lo+hi)/2
        lo, hi = (m, hi) if motor_fits(m, off) else (lo, m)
    return math.sqrt((2*lo)**2 - w*w)
for w in (20, 25):
    add(f"largest wheel, {w} mm wide, motor upright beside it (axis at R / - / R+3 from both edges)",
        D_max(w,0), None, D_max(w,3), "mm", ["S4","S9","S2"])
add("upright motor height incl. boss, 15 mm plug and 10 mm floor gap, 0 / 2 / 3 cartridges", 121, 141, 151, "mm", ["S8","S4"])

out = pathlib.Path(__file__).with_name("duty.json")
out.write_text(json.dumps(rows, indent=1) + "\n")
for r in rows:
    f = lambda x: "-" if x is None else f"{x:g}"
    print(f"{r['what'][:100]:100} {f(r['low']):>9} {f(r['mid']):>9} {f(r['high']):>9} {r['unit']}")
print("\nRatios one kit can make (one cartridge of each):", ratios)
