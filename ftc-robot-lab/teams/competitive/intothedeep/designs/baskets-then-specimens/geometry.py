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
STEP = math.radians(0.25)
for uc, zc_ in ((8,6),(7,5),(10,7)):
    print("\nclimb, centre of mass u %.0f z %.0f (carriage lowered in 0.05 in steps, pose followed continuously)" % (uc, zc_))
    print(" zc  hook_u  pitch  free  lowest_z  slide_moment_Nm  jumped")
    a, z, worst, jumps, marks = 0.0, 37.5, 0, 0, [37.5,35,32,29,26,23,20,17,14,11,9]
    while z >= 8.99:
        h = (line(z)-S, z); a0 = math.atan2(uc-h[0], z-zc_); jumped = ""
        if clash(h,a):                  # the rung pushes the chassis: smallest turn that clears it
            d = next(k*s*STEP for k in range(1,720) for s in (-1,1) if not clash(h,a+k*s*STEP))
            a += d
            if abs(d) > math.radians(5): jumps += 1; jumped = "JAM %.0f deg" % math.degrees(d)
        while abs(a0-a) > STEP:         # swing toward hanging free until the rung or floor stops it
            n = a + math.copysign(STEP, a0-a)
            if clash(h,n) or (low_point(h,n) < 0 and low_point(h,n) < low_point(h,a)): break
            a = n
        low = low_point(h,a)
        M = MASS*abs(math.sin(a-math.radians(13)))*(z-BASE)*0.0254
        if low > 0: worst = max(worst, M)
        if (marks and z <= marks[0]+1e-9) or jumped:
            if marks and z <= marks[0]+1e-9: marks.pop(0)
            print("%5.1f %6.1f %6.0f %5.0f %8.1f %8.0f   %s" % (z, h[0], math.degrees(a), math.degrees(a0), low, M, jumped))
        z = round(z-0.05, 2)
    print("final lowest point %.1f (needs > 20); worst slide-base moment off floor %.0f Nm for the pair; jams %d" % (low, worst, jumps))
h = (line(9)-S, 9)
print("\nfarthest point of the chassis box below or beside the final hook: %.1f -> lowest possible %.1f at any pitch"
      % (max(math.dist(h,c) for c in corners[:2]), 36-max(math.dist(h,c) for c in corners[:2])))
print("slide line at low-rung height (z 19.5): u %.1f, rung at u %.1f" % (line(19.5), line(37.5)-S))

# lift force. HD Hex 0.105 Nm, 6000 rpm, 8.5 A stall (sourced); ratio (68/13)^2; efficiency 0.8 assumed
ratio = (68/13)**2; stall = 0.105*ratio*0.8; r = 0.120/(2*math.pi)
need = MASS/2*r
print("\nclimb: %.0f N, %.2f Nm per motor of %.2f Nm (%.0f%%), about %.1f A each; drive %.2f m/s -> 28.5 in in %.1f s"
      % (MASS, need, stall, 100*need/stall, 0.4+8.1*need/stall, (6000/ratio)*(1-need/stall)*0.12/60, 28.5*0.0254/((6000/ratio)*(1-need/stall)*0.12/60)))
print("ratchet tooth force at 30 mm radius: %.0f N" % (MASS*r/0.030))
# arm. servo 13.5 kg-cm at 6 V (sourced), about 5/6 of that at the hub's 5 V (assumed)
M = 9.81*(0.22*0.16+0.08*0.09); print("arm moment %.2f Nm of %.2f Nm from two servos" % (M, 2*13.5*0.0981*5/6))
