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
 "wheel_d":   (60, 80, 95, "A", "printed wheel, mm; S4 limits sqrt(D^2+w^2) to 100"),
 "eta":       (0.70, 0.80, 0.85, "A", "drive train efficiency, motor to wheel"),
 "T_m":       (0.105, 0.105, 0.105, "S", "motor_specs.csv REV-41-1600 stall Nm"),
 "I_m":       (8.5, 8.5, 8.5, "S", "motor_specs.csv stall A"),
 "rpm_m":     (6000, 6000, 6000, "S", "motor_specs.csv free rpm"),
 "I_free":    (0.2, 0.4, 0.7, "A", "motor no-load current, not in parts list"),
 "load_spd":  (0.80, 0.87, 0.93, "A", "loaded top speed / free speed (battery sag, drag)"),
 "srv_rpm":   (50, 62, 100, "S", "allowed_parts MG995: 50 at 4.8 V, 62 at 6 V low end; 100 = coach's figure, high case only"),
 "srv_T":     (0.83, 1.18, 1.47, "S", "allowed_parts / motor_specs MG995 stall Nm"),
 "srv_A":     (1.2, 1.5, 2.5, "S", "allowed_parts MG995 stall A"),
 "srv_play":  (0.5, 1.5, 3.0, "A", "MG995 own gear play at its spline, deg, total; NOT in any source; measure"),
 "gear_bl":   (0.10, 0.20, 0.40, "A", "tangential play of one printed mesh, mm"),
 "gear_r":    (20, 30, 40, "A", "pitch radius of the last steering gear/pulley on the wheel side, mm"),
 "eta_s":     (0.75, 0.85, 0.92, "A", "steering train efficiency"),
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
tri("crash, one corner stops the whole robot (soft, mid, hard)", lambda i: v("mass", i)*v("v_hit", i)**2/(2*v("stop_d", i)/1000), "N", ["brief-12","brief-13","S2"])
tri("crash, module's own inertia on its mounting (frame takes the blow)", lambda i: v("mod_mass", i)*v("v_hit", i)**2/(2*v("stop_d", i)/1000), "N", ["brief-13","A2"])
F_drop = lambda i: v("mass", i)*G0*(v("drop_h", i)/v("drop_d", i)+1)*[0.5,0.5,1.0][i]
tri("drop/hop onto wheel(s): peak vertical force on one wheel (half the robot; high: all of it)", F_drop, "N", ["brief-13","brief-12"])
tri("kick or snag: torque about the steering axis", lambda i: v("kick_F", i)*v("kick_x", i)/1000, "Nm", ["brief-13","D5","D11"])

# ---------- drive motor ----------
carts = [84/29, 76/21, 68/13]
ratios = sorted({round(math.prod(c), 2) for k in range(4) for c in itertools.combinations_with_replacement(carts, k)})
def G_speed(vt, D, ls): return math.pi*D/1000*v("rpm_m", 1)/60*ls/vt
for D in (60, 80, 95):
    add(f"overall gearing for top speed, {D} mm wheel (2.0 m/s loaded 0.87 / 1.75 / 1.5 m/s free)",
        G_speed(2.0, D, 0.87), G_speed(1.75, D, 0.93), G_speed(1.5, D, 1.0), ":1", ["D2","B9"])
G_slip = lambda i: F_tr(i)*r_w(i)/(v("T_m", i)*[0.85,0.80,0.70][i])
tri("overall gearing needed to spin the wheel against full grip (at stall)", G_slip, ":1", ["D2"])
G_acc = lambda i: (v("mass", i)*[1,2,3][i]/4 + [0.03,0.06,0.10][i]*N(i))*r_w(i)/(0.5*v("T_m", i)*v("eta", i))
tri("overall gearing to accelerate at 1/2/3 m/s2 using half of stall torque", G_acc, ":1", ["D2","brief-13"])
def motor_A(G, i): return v("I_free", i) + v("I_m", i)*min(1, F_tr(i)*r_w(i)/(G*v("eta", i))/v("T_m", i))
for G in (10.5, 15.2, 18.9):
    add(f"battery current, 4 motors pushing at grip limit (or stalled), overall {G}:1", *[4*motor_A(G, i) for i in range(3)], "A", ["D2","F2"])
tri("gearing above which 4 motors pushing at grip stay under 20 A (battery fuse)",
    lambda i: F_tr(i)*r_w(i)/(v("eta", i)*v("T_m", i)*(20/4-v("I_free", i))/v("I_m", i)), ":1", ["D2","F2"])

# ---------- steering servo.  n = wheel turns per servo turn (n>1 is a step-up) ----------
def t90(n, i, servo_i):  # i picks the load case, servo_i the servo
    Ts = n*T_steer(i)/v("eta_s", 2-i)  # heavy load goes with poor efficiency
    w = v("srv_rpm", servo_i)*6*n*(1 - Ts/v("srv_T", servo_i))  # deg/s at wheel
    if w <= 0: return None
    return v("delay", i) + 90/w + 0.03  # 0.03 s: slow-down at the target (assumed)
for n in (1.0, 1.25, 1.5, 2.0):
    add(f"time for 90 deg, servo:wheel 1:{n} (slow servo 50 rpm / 62 rpm / coach 100 rpm; all mid load)",
        t90(n, 1, 0), t90(n, 1, 1), t90(n, 1, 2), "s", ["D12","D3"])
def n_min(si, li):
    for k in range(50, 401):
        t = t90(k/100, li, si)
        if t is not None and t <= 0.3: return k/100
    return None
add("smallest step-up that gives 90 deg in 0.3 s (servo 100 / 62 / 50 rpm, mid load)", n_min(2,1), n_min(1,1), n_min(0,1), "wheel/servo", ["D12"])
add("smallest step-up, worst load, servo 100 / 62 / 50 rpm", n_min(2,2), n_min(1,2), n_min(0,2), "wheel/servo", ["D12"])
add("largest step-up keeping servo under half stall (weak servo; low/mid/high load)",
    *[0.5*v("srv_T", 0)*v("eta_s", 2-i)/T_steer(i) for i in (2,1,0)], "wheel/servo", ["D12","D13"])
tri("kick torque as seen at the servo through a 1:1.5 step-up", lambda i: v("kick_F", i)*v("kick_x", i)/1000*1.5, "Nm", ["brief-13","D5"])
tri("servo electrical power stalled at 5 V", lambda i: 5*v("srv_A", i), "W", ["R1"])

# ---------- error budget (deg at the wheel) ----------
mesh = lambda i: math.degrees(v("gear_bl", i) / [40, 30, 20][i])  # small play on big radius ... big play on small
tri("play of one printed mesh at the wheel (0.1 mm on r40 / 0.2 on r30 / 0.4 on r20)", mesh, "deg", ["D5"])
for n in (1.0, 1.5, 2.0):
    add(f"total play, step-up {n}: servo play x n + one mesh", *[v("srv_play", i)*n + mesh(i) for i in range(3)], "deg", ["D5","D12"])
add("largest servo play allowed, one mid mesh, step-up 1.0 / 1.25 / 1.5, D5 read as 2 deg total",
    *[(2-mesh(1))/n for n in (1.0,1.25,1.5)], "deg at servo", ["D5","D12"])
add("largest step-up D5 allows (servo play 0.5 / 1.5 / 3 deg, one mid mesh)",
    *[(2-mesh(1))/v("srv_play", i) for i in range(3)], "wheel/servo", ["D5","D12"])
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
# control error: overshoot from one loop + delay at creep speed
ctl = lambda n, i: v("creep_rpm", i)*6*n*(v("loop", i)+v("delay", i))
tri("control error holding the angle (creep speed x (loop+delay)), step-up 1.0", lambda i: ctl(1.0, i), "deg", ["D13"])
tri("control error, step-up 1.5", lambda i: ctl(1.5, i), "deg", ["D13"])
add("fastest allowed servo creep speed for 2 deg, step-up 1.25 (loop+delay 30 / 60 / 110 ms)",
    *[2/(6*1.25*(v("loop", i)+v("delay", i))) for i in range(3)], "rpm at servo", ["D13"])
add("magnet offset allowed: D11 says about 1 mm, AS5600 sheet (allowed_parts) 0.25 mm", 0.25, None, 1.0, "mm", ["D11","D4"])
add("true wheel direction error if D4, D13 and D5/2 stack (RSS reading, step-up 1.25)",
    *[math.sqrt(sum(t[i]**2 for t in sensor.values())) + ctl(1.25, i) + (v("srv_play", i)*1.25+mesh(i))/2 for i in range(3)], "deg", ["D4","D5","D13"])

# ---------- shaft and bearings ----------
Z = 13.0  # mm3, weakest bending modulus of a 5 mm A/F hex (computed: I=37.6 mm4, c=2.89)
add("5 hex shaft bending moment at yield (assumed 150 / 250 / 350 MPa)", *[Z*s/1000 for s in (150,250,350)], "Nm", ["D10","B9"])
add("longest span with centred wheel load that survives the mid drop (M=F*span/4)", *[4*Z*s/F_drop(1) for s in (150,250,350)], "mm", ["D10","brief-13"])
tri("608 static safety if ONE bearing takes the drop (C0 1.37 kN, allowed_parts)", lambda i: 1370/F_drop(i), "x", ["B2","J4"])

# ---------- a day and a season ----------
hours = 4.0
dist = lambda i: v("v_avg", i)*hours*3600*v("duty_drv", i)
tri("driving time per event", lambda i: hours*v("duty_drv", i), "h", ["brief-11"])
tri("distance per event", lambda i: dist(i)/1000, "km", ["brief-11","brief-13"])
turns = lambda i: dist(i)/(math.pi*v("wheel_d", [2,1,0][i])/1000)
tri("wheel turns per event (95 / 80 / 60 mm wheel)", turns, "rev", ["brief-11"])
tri("motor turns per event, overall 15.2:1", lambda i: turns(i)*15.2, "rev", ["brief-11"])
starts = lambda i: hours*3600*v("duty_drv", i)/v("start_s", i)
steers = lambda i: hours*3600*v("duty_drv", i)/v("steer_s", i)
tri("stop-start cycles per event", starts, "count", ["brief-11","brief-13"])
tri("90 deg steering moves per event", steers, "count", ["brief-11","D1"])
tri("driving hours per season", lambda i: hours*v("duty_drv", i)*v("events", i), "h", ["brief-11"])
tri("wheel turns per season", lambda i: turns(i)*v("events", i), "rev", ["brief-11"])
tri("steering moves per season", lambda i: steers(i)*v("events", i), "count", ["brief-11"])
def P_robot(i, G=15.2):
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

# ---------- envelope ----------
add("largest wheel diameter inside a 100 mm sweep (tread 25 / 18 / 12 wide)", *[math.sqrt(100**2-w*w) for w in (25,18,12)], "mm", ["S4","S2"])
add("HD Hex + UltraPlanetary length incl. 6 boss, 0 / 1 / 3 cartridges", 96, 106, 126, "mm", ["S4","S8","B9"])

out = pathlib.Path(__file__).with_name("duty.json")
out.write_text(json.dumps(rows, indent=1) + "\n")
for r in rows:
    f = lambda x: "-" if x is None else f"{x:g}"
    print(f"{r['what'][:100]:100} {f(r['low']):>9} {f(r['mid']):>9} {f(r['high']):>9} {r['unit']}")
print("\nAvailable cartridge ratios (0 to 3, repeats need extra cartridges):", ratios)
print("\nOverall gearing needed outside the gearbox to hit 1.75 m/s free*0.93, by wheel and gearbox:")
for D in (60, 80, 95):
    need = G_speed(1.75, D, 0.93)
    print(f"  D={D}: need {need:.1f}:1 -> " + ", ".join(f"{g}x{need/g:.2f}" for g in (1, 2.9, 3.62, 5.23, 10.5, 15.2, 18.9)))
    for g in (10.5, 15.2, 18.9, 27.4):
        print(f"     overall {g}:1 -> {math.pi*D/1000*6000/60/g*0.87:.2f} m/s loaded; grip-limit A x4 (mid) {4*(0.4+8.5*min(1,F_tr(1)*D/2000/(g*0.8)/0.105)):.0f}")
