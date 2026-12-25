#!/usr/bin/env python3
"""Geometry checks. Robot axes: u = inches forward of the rear face, z = up from the floor. All inputs are assumed unless noted."""
import math
T = math.tan(math.radians(13))          # lift lean, top toward the rear
def line(z): return 1.0 + (37.5 - z) * T   # u of the slide centre line at height z
D, L, S = 4.5, 7.0, 2.0                 # arm pivot forward of slide line; pivot to grip point; hooks behind slide line
LEN, TOP, BASE = 16.0, 17.0, 2.0
SLIDE, TRAVEL = 384/25.4, 976/25.4      # sourced, goBILDA 3210-0003-0004
ZMIN, MOUNT = 9.0, 7.0                  # lowest carriage height; carriage height up the top stage

def pose(zc, th):                       # arm angle: 0 = level to the rear, 90 = up, 210 = down-forward
    up = line(zc) + D
    return up - L*math.cos(math.radians(th)), zc + L*math.sin(math.radians(th)), up

print("lift lean 13 deg; carriage", ZMIN, "to 41 =", 41-ZMIN, "in of", round(TRAVEL,1), "travel")
print("retracted slide: base u %.1f, top u %.1f z %.1f" % (line(BASE), line(BASE+SLIDE*math.cos(math.radians(13))), BASE+SLIDE*math.cos(math.radians(13))))
print("top of slides at zc=41: %.1f" % (41-MOUNT+SLIDE))
u,z,up = pose(9, 120); print("start: grip (%.1f, %.1f)" % (u,z))
u,z,up = pose(14, 210); print("hand-over: pivot (%.1f, 14), grip (%.1f, %.1f); intake pivot z 5.5 + 4.75 = 10.25" % (up,u,z))

# high basket: robot rear corners on both walls. x = along the corner diagonal from opening centre, + toward corner
X = lambda u: 0.7 - u                   # rear edge is 8.5 in from the corner, opening centre 9.2 (picture-read)
up = line(41)+D; th = math.degrees(math.acos((up-0.7)/L)); u,z,_ = pose(41, th)
print("high basket: arm %.0f deg, grip x %.2f z %.1f (lips 43 / 45); crossbar x %.2f (field lip -2.56)" % (th, X(u), z, X(up)))
for zc in (25.75, 31, 38, 41): print("   crossbar x at zc %.2f: %.1f" % (zc, X(line(zc)+D)))
up = line(31)+D; th = math.degrees(math.acos((up-0.7)/L)); u,z,_ = pose(31, th)
print("low basket: zc 31, arm %.0f deg, grip x %.2f z %.1f (lips 25.75 / 27.75)" % (th, X(u), z))
print("slides half-spacing 6.25, outer 7.0; corner half-width at the slides (zc 41): %.1f" % (9.2 - X(line(41))))

u,z,up = pose(25.5, 0); clip = u - 3.0
print("high chamber: zc 25.5 arm level, grip u %.1f, clip u %.1f; rear face to pipe edge %.1f; slide rear face to pipe %.1f"
      % (u, clip, -clip-0.52, line(25.5)-0.75-(clip+0.52)))
print("intake: hand-over pivot u %.1f; extended 13 -> u %.1f; past barrier face %.1f in; length used %.1f of 42" % (pose(14,210)[0], 29.5, 29.5-LEN, 30.5))

# climb. Pitch a > 0 is front down. World = relative to hook contact on the high rung (z 36).
RUNG = (0.0, -16.5); RR = 0.5           # low rung centre from the hook; rung radius
def world(p, h, a):
    du, dz = p[0]-h[0], p[1]-h[1]
    return du*math.cos(a)+dz*math.sin(a), -du*math.sin(a)+dz*math.cos(a)
def local(w, h, a):
    return h[0]+w[0]*math.cos(a)-w[1]*math.sin(a), h[1]+w[0]*math.sin(a)+w[1]*math.cos(a)
def clash(h, a):
    u, z = local(RUNG, h, a)
    def seg(p0, p1):
        t = max(0, min(1, ((u-p0[0])*(p1[0]-p0[0])+(z-p0[1])*(p1[1]-p0[1]))/((p1[0]-p0[0])**2+(p1[1]-p0[1])**2)))
        return math.dist((u,z), (p0[0]+t*(p1[0]-p0[0]), p0[1]+t*(p1[1]-p0[1])))
    edges = list(zip(corners, corners[1:]+corners[:1]))
    if all((q[0]-p[0])*(z-p[1])-(q[1]-p[1])*(u-p[0]) > 0 for p,q in edges): return True
    if min(seg(p,q) for p,q in edges) < RR: return True
    zc = h[1]                           # the slide stages between their base and the carriage, 0.75 in half depth
    if zc > BASE:
        return seg((line(BASE), BASE), (line(zc), zc)) < RR+0.75
    return False
corners = [(0,0),(LEN,0),(LEN,TOP),(4,TOP),(0,7)]   # nothing is built above the line (0,7)-(4,17)
MASS = 12.5*9.81
def low_point(h, a): return 36 + min(world(c,h,a)[1] for c in corners)
def closest(p, a0, a1):
    t = max(0, min(1, ((p[0]-a0[0])*(a1[0]-a0[0])+(p[1]-a0[1])*(a1[1]-a0[1]))/((a1[0]-a0[0])**2+(a1[1]-a0[1])**2)))
    return (a0[0]+t*(a1[0]-a0[0]), a0[1]+t*(a1[1]-a0[1]))
def loads(h, a, uc, zc_):
    """Low rung push R (N) and bending at the slide base (Nm, both slides). No friction, no swing."""
    q = local(RUNG, h, a)
    parts = [(closest(q,p0,p1), RR) for p0,p1 in zip(corners, corners[1:]+corners[:1])]
    parts.append((closest(q,(line(BASE),BASE),(line(h[1]),h[1])), RR+0.75))
    c, r = min(parts, key=lambda x: math.dist(q,x[0])-x[1])
    R, F = 0.0, (0.0, -MASS)
    if math.dist(q,c)-r < 0.15:
        w0, w1 = world(q,h,a), world(c,h,a); d = math.dist(w0,w1); n = ((w1[0]-w0[0])/d, (w1[1]-w0[1])/d)
        xc = world((uc,zc_),h,a)[0]
        if abs(n[0]) > 0.1 and xc*n[0] > 0:
            R = MASS*xc/(16.5*n[0]); F = (R*n[0], R*n[1]-MASS)   # force the hook puts on the slides
    b = world((line(BASE),BASE),h,a)
    return R, abs((-b[0])*F[1] - (-b[1])*F[0])*0.0254
STEP = math.radians(0.25)
ZSTOP = 29.0                            # carriage height where the climb stops
def climb(uc, zc_, show=False, rung=(0.0,-16.5)):
    global RUNG
    RUNG = rung
    a, z, peak, R_max, off = 0.0, 37.5, 0, 0, None
    while z >= ZSTOP-1e-9:
        h = (line(z)-S, z); a0 = math.atan2(uc-h[0], z-zc_)
        if clash(h,a):
            d = next(k*s*STEP for k in range(1,720) for s in (-1,1) if not clash(h,a+k*s*STEP))
            assert abs(d) < math.radians(6), "jam at zc %.1f" % z
            a += d
        while abs(a0-a) > STEP:
            n = a + math.copysign(STEP, a0-a)
            if clash(h,n) or (low_point(h,n) < 0 and low_point(h,n) < low_point(h,a)): break
            a = n
        low = low_point(h,a)
        R, M = loads(h,a,uc,zc_)
        if low > 0.2: peak = max(peak,M); R_max = max(R_max,R)
        if show and min(abs(z-v) for v in (37.5,35,33,31,29)) < 0.02:
            print("%5.1f %6.1f %5.0f %9.1f " % (z, h[0], math.degrees(a), low) + ("%10.0f %12.0f" % (R, M) if low > 0.2 else "  (still on the tiles)"))
        z = round(z-0.05, 2)
    return low, math.degrees(a), peak, R_max

print("\nLEVEL 2 on the HIGH RUNG (robot may touch it from the tiles: score-47 limits LEVEL 3 only)")
print(" zc  hook_u pitch  lowest_z  rung_push_N  slide_moment_Nm")
climb(8,6,True)
for uc,zc_ in ((7,5),(8,6),(10,7)):
    low,a,M,R = climb(uc,zc_)
    print("centre of mass u %2.0f z %.0f: ends %.1f in off the tiles, pitch %.0f, peak rung push %.0f N, peak slide bending %.0f Nm (pair)" % (uc,zc_,low,a,R,M))
h_end = (line(ZSTOP)-S, ZSTOP)
print("rear face from field centre line: y %.1f (rung 14.4 + 1.0); SUBMERSIBLE ZONE edge 13.75, barrier outer 14.75" % (14.4 - (line(37.5)-S)))
print("pull: %.1f in of carriage travel" % (37.5-ZSTOP))

# motor. HD Hex 0.105 Nm, 6000 rpm, 8.5 A stall (sourced); ratio (68/13)^2; efficiency 0.8 assumed
ratio = (68/13)**2; stall = 0.105*ratio*0.8; r = 0.120/(2*math.pi)
need = MASS/2*r; v = (6000/ratio)*(1-need/stall)*0.12/60
print("climb: %.0f N, %.2f Nm per motor of %.2f Nm (%.0f%%), about %.1f A each, friction not included; %.1f s"
      % (MASS, need, stall, 100*need/stall, 0.4+8.1*need/stall, (37.5-ZSTOP)*0.0254/v))
print("ratchet tooth force at 30 mm radius: %.0f N" % (MASS*r/0.030))

# AUTO LEVEL 1: front first, chassis against the barrier, arm level forward, claw resting on the LOW RUNG
zc = 20.5; tip = line(zc)+D+L; jaw = tip+0.5
print("\nAUTO touch: claw z %.1f, reaches u %.2f (%.2f past the front face)" % (zc, jaw, jaw-LEN))
for y in (13.4, 14.4, 15.4):
    centre = LEN + (14.75 - y)          # rung centre, front face on the barrier
    print("  rung at y %.1f: rung spans u %.2f to %.2f -> %s; chassis inner face y 14.75 (outside the zone)" % (y, centre-0.5, centre+0.5, "touches" if jaw >= centre-0.5 else "MISSES"))

# arm. servo 13.5 kg-cm at 6 V (sourced), about 5/6 of that at the hub's 5 V (assumed)
M = 9.81*(0.22*0.16+0.08*0.09); print("arm moment %.2f Nm of %.2f Nm from two servos" % (M, 2*13.5*0.0981*5/6))
