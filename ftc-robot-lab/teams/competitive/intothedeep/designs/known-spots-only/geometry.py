#!/usr/bin/env python3
"""Side-view geometry and statics. u: inches forward from the chassis rear face; z: up. All inputs assumed unless noted."""
from math import sin, cos, radians as r, degrees, atan2, hypot, asin
P = (6.0, 6.5)                 # tower tilt axis
S_H, B = 6.0, 3.5              # slide-hook: distance up the tower at e=0, offset behind the tower axis
S_A, F = 4.5, 1.5              # arm pivot: up the tower at e=0, offset in front
L = 13.0                       # arm pivot to claw centre
C = (-1.0, 11.0)               # chassis hook seat
LEN = 14.0                     # chassis length
WR = 1.48                      # sourced: 75 mm wheel radius
TRAVEL = 27.4                  # sourced: 696 mm, 3210-0004-0004
RET = 11.34                    # sourced: 288 mm retracted
LOW, HIGH = 20.0, 36.0         # rung tops (field-34, 35)

def axis(b): return (-sin(r(b)), cos(r(b))), (-cos(r(b)), -sin(r(b)))
def tower(b, s, off):          # point s up the tower, off behind it
    a, n = axis(b); return (P[0]+s*a[0]+off*n[0], P[1]+s*a[1]+off*n[1])
def H(b, e): return tower(b, S_H+e, B)
def A(b, e): return tower(b, S_A+e, -F)
def claw(b, e, th): a = A(b, e); return (a[0]+L*cos(r(th)), a[1]+L*sin(r(th)))

def cg(b, e, th):
    a = A(b, e); arm = (a[0]+0.55*L*cos(r(th)), a[1]+0.55*L*sin(r(th)))
    parts = [(3.8, (7.0, 2.8)), (1.0, (2.0, 4.0)),           # chassis+drive; battery+hubs
             (0.9, (3.0, 4.5)), (0.5, (1.0, 8.0)),           # lift motors+spool; hook posts+tilt motor
             (2.5, tower(b, 5.6+0.45*e, 0)),                 # two slides (1.22 kg each, sourced)
             (0.45, a), (0.45, arm)]                         # carriage+arm motor; arm+claw
    m = sum(x for x, _ in parts)
    return m, (sum(x*p[0] for x, p in parts)/m, sum(x*p[1] for x, p in parts)/m)

def rot(v, t):                 # pitch nose-down by t
    return (v[0]*cos(t)+v[1]*sin(t), -v[0]*sin(t)+v[1]*cos(t))
def hang(sup, g): return atan2(g[0]-sup[0], -(g[1]-sup[1]))
def world(p, sup, t, rung): v = rot((p[0]-sup[0], p[1]-sup[1]), t); return (v[0], rung+v[1])
def body(b, e, th):            # outline points that could be lowest
    pts = [(0,0.6),(LEN,1.0),(LEN,4),(0,4),(C[0],C[1]),tower(b,0,1),tower(b,0,-1)]
    c = claw(b,e,th); pts += [(c[0],c[1]-1), (c[0]+0.8,c[1])]
    pts += [tower(b, RET+e, 0.6), tower(b, RET+e, -0.6)]
    return pts
def lowest(b,e,th,sup,t,rung):
    low = min(world(p,sup,t,rung)[1] for p in body(b,e,th))
    wheels = min(world(w,sup,t,rung)[1]-WR for w in ((WR,WR),(LEN-WR,WR)))
    return min(low, wheels)
def to_robot(w, sup, t, rung): # world point -> robot frame
    v = rot((w[0], w[1]-rung), -t); return (sup[0]+v[0], sup[1]+v[1])

print("== start box and reach (tower upright unless said)")
for name,b,e,th in [("start, arm on floor",0,0,-50),("floor pickup",0,0,-50),("obs-zone drop",0,0,-35),
                    ("wall pickup",0,0,10),("chamber above",0,10,50),("chamber snapped",0,6,50),("high basket",0,26.5,50),("low basket",0,8,50)]:
    c = claw(b,e,th); print(f"{name:18s} e={e:4.1f} arm={th:+4d}  claw u={c[0]:5.2f} z={c[1]:5.2f}")
a = tower(0,RET,0); h = H(0,0)
print(f"start: length {C[0]:.1f}..{claw(0,0,-50)[0]+0.5:.1f} = {claw(0,0,-50)[0]+0.5-C[0]:.1f} in; height {max(a[1],C[1]+1):.1f} in; slide hook u={h[0]:.1f} z={h[1]:.1f}")
print(f"travel margin at high basket: {TRAVEL-26.5:.1f} in")
th=50; c=claw(0,26.5,th); a=A(0,26.5); near_u=c[0]-2.75
print(f"high basket: arm height at near rim (u={near_u:.1f}) = {a[1]+(near_u-a[0])*sin(r(th))/cos(r(th)):.1f} in, lip 43.0, arm half depth 0.6")

print("== arm torque and snap force")
tq = 3.2*4                     # Nm: Core Hex stall (sourced) x 40/10 sprockets
g = 0.30*9.81*L*0.0254 + 0.15*9.81*L*0.0254/2
print(f"arm stall at pivot {tq:.1f} Nm; gravity load level {g:.2f} Nm = {100*g/tq:.0f}%")
print(f"downward force the arm can hold at 50 deg: {(tq-g*cos(r(50)))/(L*cos(r(50))*0.0254):.0f} N")

m,_ = cg(0,0,0); W = m*9.81
print(f"== lift: robot mass {m:.1f} kg (assumed), weight {W:.0f} N")
per = 0.105*5.23*5.23; rp = 0.120/(2*3.14159265)   # sourced: stall, ratio, 120 mm per pulley turn
print(f"two HD Hex at 27.4:1: stall pull {2*per/rp:.0f} N; static weight is {100*W/(2*per/rp):.0f}% of stall")

def pose(label, sup_name, b, e, th, rung):
    m, g = cg(b,e,th); sup = H(b,e) if sup_name=="slide" else C
    t = hang(sup,g)
    low = lowest(b,e,th,sup,t,rung)
    cw = world(C,sup,t,rung); hw = world(H(b,e),sup,t,rung)
    print(f"{label:34s} on {sup_name:7s} b={b:+3.0f} e={e:4.1f} pitch={degrees(t):4.1f}  lowest={low:5.1f}  C=({cw[0]:+.1f},{cw[1]-rung:+.1f})  H=({hw[0]:+.1f},{hw[1]-rung:+.1f})")
    return sup, t, low

ARM = 95                       # arm folded up and back for the climb
# find tilt and extension where slide hook passes the chassis hook
best = min(((hypot(H(b/10,e/20)[0]-C[0], H(b/10,e/20)[1]-C[1]), b/10, e/20) for b in range(0,400,2) for e in range(0,200)))
bx, ex = best[1], best[2]
print(f"== climb. slide hook meets chassis hook at tilt {bx:.1f}, e={ex:.1f} (gap {best[0]:.2f})")
e1 = 13.0
h1 = H(bx,e1)
print(f"1a on tiles, hooks raised: hook z={h1[1]:.1f} (low rung top {LOW}), rear face {-h1[0]:.1f} in out from the rung")
pose("1b lifted on low rung", "slide", bx, 0, ARM, LOW)
pose("1c lowered until chassis hooks seat", "slide", bx, ex, ARM, LOW)
sup, t2, _ = pose("2a hanging on chassis hooks", "chassis", bx, ex, ARM, LOW)
# steer tower so the hook arrives at the high rung
for target_dz in (HIGH-LOW+1.5, HIGH-LOW):
    sols=[]
    for b in [x/2 for x in range(-20,141)]:
        for e in [x/10 for x in range(0,275)]:
            _,g = cg(b,e,ARM); t = hang(C,g); w = world(H(b,e),C,t,LOW)
            sols.append((hypot(w[0], w[1]-LOW-target_dz), b, e))
    _, b2, e2 = min(sols)
    _,g = cg(b2,e2,ARM); t = hang(C,g)
    # clearance from low rung (robot frame) to tower axis
    lr = to_robot((0,LOW), C, t, LOW); a,n = axis(b2); clear = abs((lr[0]-P[0])*n[0]+(lr[1]-P[1])*n[1])
    pose(f"2b hook {target_dz:.1f} above low rung", "chassis", b2, e2, ARM, LOW)
    print(f"    low rung to tower centre line {clear:.2f} in (needs 1.1)")
print("== final lift on high rung: tilt, extension, pitch, lowest point, low rung in robot frame")
for e,b in [(e2,b2),(9,10),(6,0),(3,-10),(1,-15),(0,-20)]:
    sup,t,low = pose(f"3 retract", "slide", b, e, ARM, HIGH)
    lr = to_robot((0,LOW), sup, t, HIGH); print(f"    low rung at u={lr[0]:+.1f} z={lr[1]:+.1f}")
print("== end state options")
for b in (-20,-10,0):
    pose(f"end, tilt held at {b}", "slide", b, 0, ARM, HIGH)
m,g = cg(-20,0,ARM); sup=H(-20,0); t=hang(sup,g)
ch = (6.0*3.8+2.0*1.0+3.0*0.9+1.0*0.5)/6.2, (3.0*3.8+4.0+4.5*0.9+8*0.5)/6.2
tw = world(P,sup,t,HIGH); cw = world(ch,sup,t,HIGH)
print(f"tilt motor load at end: {6.2*9.81*abs(cw[0]-tw[0])*0.0254:.1f} Nm of {tq:.1f} stall")

print("== sensitivity: chassis-hook hang height off the tiles and end height if the CG is off")
base = cg
for du,dz in ((0,0),(1,0),(-1,0),(0,1),(0,-1)):
    def shifted(b,e,th,du=du,dz=dz):
        m,g = base(b,e,th); return m,(g[0]+du,g[1]+dz)
    cg = shifted
    m,g = cg(bx,ex,ARM); t=hang(C,g); a = lowest(bx,ex,ARM,C,t,LOW)
    m,g = cg(-20,0,ARM); sup=H(-20,0); t=hang(sup,g); z = lowest(-20,0,ARM,sup,t,HIGH)
    print(f"CG shift u{du:+d} z{dz:+d}: on chassis hooks {a:.1f} in off tiles (must be >0); end lowest {z:.1f} in (must be >20)")

cg = base
print("== tilt-motor torque over the climb (chassis masses when hanging on the tower hooks, tower masses otherwise)")
def tilt(b,e,th,sup_pt,rung,t):
    a=A(b,e)
    tw=[(2.5,tower(b,5.6+0.45*e,0)),(0.45,a),(0.45,(a[0]+0.55*L*cos(r(th)),a[1]+0.55*L*sin(r(th))))]
    ch=[(3.8,(7,2.8)),(1.0,(2,4)),(0.9,(3,4.5)),(0.5,(1,8))]
    use = ch if sup_pt=="slide" else tw
    return abs(sum(m*9.81*(world(p,(0,0),t,0)[0]-world(P,(0,0),t,0)[0])*0.0254 for m,p in use))
worst=[]
for name,sup,b,e in [("1a","floor",bx,13),("1b","slide",bx,0),("1c","slide",bx,ex),("2a","chassis",bx,ex),("2b","chassis",b2,e2),("3 start","slide",b2,e2),("3 mid","slide",10,9),("end","slide",-20,0)]:
    th = ARM
    m,g=cg(b,e,th); t = 0 if sup=="floor" else hang(H(b,e) if sup=="slide" else C,g)
    v=tilt(b,e,th,sup,0,t); worst.append(v); print(f"  {name:8s} {v:4.1f} Nm")
print(f"worst {max(worst):.1f} of {tq:.1f} Nm stall = {100*max(worst)/tq:.0f}%")

print("== end state if the tilt drive back-drives freely (chassis mass settles under the tilt axis)")
chg=(5.1,3.7)
def err(b):
    m,g=cg(b,0,ARM); sup=H(b,0); t=hang(sup,g); return abs(world(chg,sup,t,HIGH)[0]-world(P,sup,t,HIGH)[0])
bf=min((x/2 for x in range(-120,121)),key=err)
m,g=cg(bf,0,ARM); sup=H(bf,0); t=hang(sup,g)
print(f"free tilt settles at b={bf:+.0f}, pitch {degrees(t):.0f}, lowest {lowest(bf,0,ARM,sup,t,HIGH):.1f} in")
