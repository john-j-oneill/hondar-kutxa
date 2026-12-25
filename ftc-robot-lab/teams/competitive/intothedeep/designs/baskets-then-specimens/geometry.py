#!/usr/bin/env python3
"""Geometry, move-by-move clearance and load checks. Inches. u = forward of the chassis rear face, x = right of the
centre line, z = up from the tiles. Part sizes are assumed unless marked S (sourced)."""
import math, itertools

LEN, WIDE = 15.0, 17.0
P = -1.5                       # plane of the carriage pads and rear bumpers (what touches walls and pipes)
LINE = 4.0                     # u of the lift slides' centre line (vertical)
DEPTH = 1.2                    # half fore-aft depth of a 4-stage stack (reviewer scaled 60 mm from goBILDA drawing)
SLIDE, TRAVEL = 384/25.4, 976/25.4        # S 3210-0003-0004
BASE = 2.3                     # bottom of the lift slides
ZMIN, ZMAX = 4.5, 42.5         # arm pivot height, retracted and full
HOOKZ = 12.5                   # hook pocket (top of last stage) above the arm pivot
PU, AL, CL = LINE+1.5, 6.0, 2.0 # arm pivot u; pivot to wrist axis; wrist axis to grip point

def wrist(zc, th):             # arm angle th: 0 level to the rear, 90 up, 180 level forward, 225 down-forward
    return PU - AL*math.cos(math.radians(th)), zc + AL*math.sin(math.radians(th))
def grip(zc, th, cl=0):        # claw angle cl, held by the wrist: 0 points to the rear (level), 90 points straight down
    u, z = wrist(zc, th); return u - CL*math.cos(math.radians(cl)), z - CL*math.sin(math.radians(cl))
def th_for(u): return math.degrees(math.acos((PU-CL-u)/AL))

# ---------- the poses ----------
TRAY_TH = 225; TRAY_U, TRAY_Z = grip(0, TRAY_TH, 90); TRAY_ZC = 1.5 - TRAY_Z; TRAY_Z = 1.5
DOWN = {'above','tray','lifted'}   # poses with the claw pointing down; in all others it points to the rear
CLIP = 1.5                     # assumed: pipe centre to grip point, along the CLIP (no CLIP drawing)
WALL_TH = th_for(P-0.5+CLIP)
CH_TH = th_for(P-0.52+CLIP)
HB_TH = th_for(-0.8); LB_ZC = 29.5
X = lambda u: -0.8 - u         # basket frame: distance along the corner diagonal from opening centre, + toward corner
PARK = 14.5                    # intake pivot u while the arm uses the tray
IZ = 6.5                       # intake pitch axis height; grip 5.75 below it, so it reaches a SAMPLE on the tiles (centre z 0.75)
CH_DZ = AL*math.sin(math.radians(CH_TH))
POSE = dict(start=(ZMIN,90,TRAY_U), ready=(14,90,PARK), above=(14,TRAY_TH,PARK), tray=(TRAY_ZC,TRAY_TH,PARK),
            lifted=(14,TRAY_TH,PARK), carry=(14,90,PARK), rise=(ZMAX,90,TRAY_U), basket=(ZMAX,HB_TH,TRAY_U),
            lrise=(LB_ZC,90,TRAY_U), lowb=(LB_ZC,th_for(-0.8),TRAY_U), wready=(7,90,TRAY_U), wall=(7,WALL_TH,TRAY_U), unhook=(10,WALL_TH,TRAY_U),
            ch_in=(26.5-CH_DZ,CH_TH,TRAY_U), ch_set=(24.3-CH_DZ,CH_TH,TRAY_U), climb=(25,90,TRAY_U), hung=(17,90,TRAY_U),
            t_up=(9.5,90,TRAY_U), touch=(7.5,90,TRAY_U))

# ---------- layout: boxes (x0,x1, u0,u1, z0,z1) ----------
FIXED = {
 "battery":          (-2.25,2.25, .2,3.8, .6,1.6),
 "hand-over tray":   (-1.3,1.3, 7.9,11.5, .55,.75),
 "drive motor RL":   (-7,-2.4, 1.0,2.75, 1.0,2.75), "drive motor RR": (2.4,7, 1.0,2.75, 1.0,2.75),
 "drive motor FL":   (-7,-2.4, 9.6,11.35, 4.0,5.75), "drive motor FR": (2.4,7, 9.6,11.35, 4.0,5.75),
 "Control Hub":      (-5.5,-1.45, 8.0,13.6, .9,2.1), "Expansion Hub": (-5.5,-1.45, 8.0,13.6, 2.3,3.5),
 "intake slide":     (2.6,4.2, 3.5,14.8, 1.6,3.95),
 "intake motor":     (-2.1,2.45, 5.3,7.05, .8,2.55),
 "lift gears":       (-.85,.85, 3.13,4.87, 3.75,7.2),
 "power switch":     (-8.5,-7.4, 11.5,13, 4.2,5.4),
 "cross shaft":      (-6.9,6.9, 3.8,4.2, 4.4,4.8),
 "lift motor L":     (-5.45,-.9, 3.12,4.88, 5.45,7.2), "lift motor R": (.9,5.45, 3.12,4.88, 5.45,7.2),
 "lift slide L":     (-7,-5.5, LINE-DEPTH,LINE+DEPTH, BASE,BASE+SLIDE), "lift slide R": (5.5,7, LINE-DEPTH,LINE+DEPTH, BASE,BASE+SLIDE),
 "wheel RL": (-8.5,-7.03, 0,3.8, 0,3.8), "wheel RR": (7.03,8.5, 0,3.8, 0,3.8),
 "wheel FL": (-8.5,-7.03, 11.2,15, 0,3.8), "wheel FR": (7.03,8.5, 11.2,15, 0,3.8),
 "sign L": (-8.5,-8.3, 4.5,11, 5.5,8), "sign R": (8.3,8.5, 4.5,11, 5.5,8),
 "bumper L": (-8.5,-7, P,0, 2.5,4), "bumper R": (7,8.5, P,0, 2.5,4)}

def moving(zc, th, iu, cl, held):
    gu, gz = grip(zc, th, cl); wu, wz = wrist(zc, th); c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
    top = zc + HOOKZ + 0.1
    m = {"crossbar":  [(x/2, PU, zc) for x in range(-11,12)],
         "arm":       [(x, PU - d*c, zc + d*s) for d in (1,2,3,4,5,6) for x in (-.8,0,.8)],
         "claw":      [(x, wu+(gu-wu)*f, wz+(gz-wz)*f+dz) for x in (-1.3,0,1.3) for f in (0,.5,1) for dz in (-.4,0,.4)],
         "arm motor": [(x, PU+.4+du, zc+2+dz) for x in (-5.4,-3,-.9) for du in (-.85,0,.85) for dz in (-.85,0,.85)],
         "pads":      [(x, P+du, zc+z) for x in (-6.2,6.2) for du in (0,1,2) for z in (2,4.5,7)],
         "hooks":     [(x, u, top-.6) for x in (-6,6) for u in (-2.45,-1.75,0,1,2)],
         "upper slides": [(x, LINE+du, z/2) for x in (-6.25,6.25) for du in (-DEPTH,0,DEPTH) for z in range(int(BASE*2), int(top*2)+1)]}
    # intake claw stowed and moving over the chassis: pitched 60 deg down and forward, 5.75 from its pitch axis (tip z 1.5)
    intake = [(x, iu+2.875*f+du, IZ-4.98*f+dz) for x in (-1,0,1) for f in (0,.25,.5,.75,1) for du in (-.3,0,.3) for dz in (-.3,0,.3)]
    intake += [(x, iu+du, IZ) for x in (1.5,2,3) for du in (-.5,.5)]
    if held:                                        # SAMPLE: upright when the claw points to the rear, flat when it points down
        hu, hz = (.75, 1.75) if cl < 45 else (1.75, .75)
        m["sample"] = [(x, gu+du, gz+dz) for x in (-.75,0,.75) for du in (-hu,0,hu) for dz in (-hz,0,hz)]
    return m, intake

def inbox(p, b, gap=0.05):
    return all(b[2*i]-gap < p[i] < b[2*i+1]+gap for i in range(3))

def field(where, x, u, z):
    """True if a robot point hits the field in this task."""
    if where == "basket":                           # corner walls and the high / low BASKET shells
        if z < 14 and u < P: return "wall"
        if abs(x) > 10+u and z < 14: return "corner wall"
        if abs(x) <= 4.8:
            for lip, bot in ((43,38),(25.75,20.75)):
                for a, b in (((1.76,lip),(0.76,bot)), ((-3.36,lip+2),(-2.36,bot)), ((0.76,bot),(-2.36,bot))):
                    t = max(0,min(1,((u-a[0])*(b[0]-a[0])+(z-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2)))
                    if math.dist((u,z),(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]))) < .2: return "basket"
    if where == "wall" and u < P-0.01 and z < 14: return "wall"
    if where == "chamber":
        for zp in (25.48, 12.48):
            if math.dist((u,z),(P-0.52,zp)) < .5: return "chamber pipe"
    if where == "rung" and math.dist((u,z),(-1.75,19.5)) < .5: return "low rung"
    if where == "hrung" and math.dist((u,z),(-1.75,35.5)) < .5: return "high rung"
    return None

def sweep(a, b, where=None, held=False, n=60):
    bad = {}
    (z0,t0,i0),(z1,t1,i1) = POSE[a], POSE[b]
    for k in range(n+1):
        f = k/n; zc, th, iu = z0+(z1-z0)*f, t0+(t1-t0)*f, i0+(i1-i0)*f
        cl = (90 if a in DOWN else 0)*(1-f) + (90 if b in DOWN else 0)*f
        m, intake = moving(zc, th, iu, cl, held)
        for name, pts in m.items():
            for p in pts:
                for bn, box in FIXED.items():
                    if name == "upper slides" and bn.startswith(("lift","cross","bumper")): continue
                    if name == "crossbar" and bn.startswith("lift slide"): continue
                    if name == "sample" and bn == "hand-over tray": continue          # it rests on the tray
                    if inbox(p, box): bad.setdefault((name,bn), round(f,2))
                if name in ("arm","claw","arm motor","crossbar","sample") and any(math.dist(p,q) < .45 for q in intake):
                    bad.setdefault((name,"intake claw"), round(f,2))
                hit = field(where, p[0], p[1], p[2])
                if hit and not (hit == "chamber pipe" and name == "pads") and not (hit == "low rung" and name == "hooks"): bad.setdefault((name,hit), round(f,2))
    print("  %-7s -> %-7s %s" % (a, b, "clear" if not bad else "HITS " + "; ".join("%s / %s at %.2f" % (*k, v) for k, v in bad.items())))
    return len(bad)

print("POSES (arm pivot height, arm angle) -> grip (u, z)")
for k,(zc,th,iu) in POSE.items(): print("  %-7s zc %5.1f th %5.1f claw %-4s grip (%5.1f, %5.1f)  intake u %.1f" % (k,zc,th,"down" if k in DOWN else "rear",*grip(zc,th,90 if k in DOWN else 0),iu))

print("\nMOVES, sampled along the whole path against the layout boxes, the intake claw and the field")
n  = sweep("start","ready") + sweep("ready","above") + sweep("above","tray") + sweep("tray","lifted") + sweep("lifted","carry")
n += sweep("carry","rise","basket") + sweep("rise","basket","basket") + sweep("basket","rise","basket") + sweep("rise","carry","basket")
n += sweep("carry","lrise","basket") + sweep("lrise","lowb","basket") + sweep("lowb","lrise","basket")
n += sweep("carry","wready") + sweep("wready","wall","wall") + sweep("wall","unhook","wall") + sweep("unhook","ch_in") + sweep("ch_in","ch_set","chamber")
n += sweep("carry","t_up") + sweep("t_up","touch","rung") + sweep("carry","climb") + sweep("climb","hung")
# intake: tray to full reach (claw up over the barrier)
for a,b in ((TRAY_U,PARK),(PARK,28.5)):
    hits = set()
    for k in range(41):
        _, intake = moving(POSE["above"][0], 90, a+(b-a)*k/40, 0, False)
        hits |= {bn for p in intake for bn,box in FIXED.items() if not bn.startswith("intake") and inbox(p,box)}
    print("  intake %.1f -> %.1f  %s" % (a, b, "clear" if not hits else "HITS %s" % hits)); n += len(hits)
print("  layout boxes against each other:", [ (a,b) for a,b in itertools.combinations(FIXED,2)
      if all(FIXED[a][2*i] < FIXED[b][2*i+1]-.01 and FIXED[b][2*i] < FIXED[a][2*i+1]-.01 for i in range(3))
      and not (a.startswith("cross") and b.startswith(("lift slide","lift gears")))] or "no overlaps")
print("  total problems:", n)

# the intake's hand-over: claw pitched 60 deg down and forward, 5.75 from its pitch axis, releases into the tray
IDROP = TRAY_U - 5.75*math.cos(math.radians(60)); drop = set()
for k in range(61):
    iu = IDROP + (PARK-IDROP)*k/60
    for f in (0,.25,.5,.75,1):
        p = (0, iu+5.75*.5*f, IZ-5.75*.866*f)
        drop |= {bn for x in (-1,1) for bn,b in FIXED.items() if not bn.startswith("intake") and inbox((x,p[1],p[2]),b)}
    drop |= {"arm" for pts in moving(14,90,iu,0,False)[0].values() for p in pts if math.dist(p,(0,iu,IZ)) < 1.2}
print("  intake tray drop: pivot u %.1f, grip z %.2f (tray floor 0.75), then out to %.1f: %s" % (IDROP, IZ-5.75*.866, PARK, "clear" if not drop else "HITS %s" % drop))

print("\nSAME MOVES WITH A SAMPLE IN THE CLAW")
h  = sweep("tray","lifted",held=True) + sweep("lifted","carry",held=True) + sweep("carry","rise","basket",True) + sweep("rise","basket","basket",True)
h += sweep("carry","lrise","basket",True) + sweep("lrise","lowb","basket",True) + sweep("start","ready",held=True)
print("  problems with a SAMPLE:", h)

def drive_in(pose, where):
    zc, th, iu = POSE[pose]; bad = set()
    m, _ = moving(zc, th, iu, 0, where == "basket")
    for k in range(0,81):
        d = k/10                                   # how far short of the final place
        for name, pts in m.items():
            for x,u,z in pts:
                hit = field(where, x, u+d, z)
                if hit and name != "pads": bad.add((name, hit, d))
    print("  back in to %-7s from 8 in: %s" % (pose, "clear" if not bad else "HITS %s" % sorted(bad)[:4]))
print("\nDRIVING IN with the mechanism already set")
for pose, where in (("rise","basket"), ("basket","basket"), ("lowb","basket"), ("wall","wall"), ("ch_in","chamber"), ("t_up","rung"), ("climb","hrung")): drive_in(pose, where)

print("\nSIZE  start: u -2.45 to %.0f = %.1f long, %.0f wide, %.1f high (limit 18); full reach u -2.45 to 33.8 = 36.2 of 42; top of lift %.1f"
      % (LEN, LEN+2.35, WIDE, BASE+SLIDE, BASE+SLIDE+ZMAX-ZMIN))
print("LIFT  travel %.1f of %.1f in (S)" % (ZMAX-ZMIN, TRAVEL))
u,z = grip(ZMAX, HB_TH)
print("HIGH BASKET  arm %.0f deg, grip x %.2f z %.1f; SAMPLE held upright spans z %.1f to %.1f (lips 43 and about 45)" % (HB_TH, X(u), z, z-1.75, z+1.75))
print("  fore-aft room: opening 5.12 in horizontally; upright SAMPLE 1.5 -> +/-%.1f in; lying along u 3.5 -> +/-%.1f in" % ((5.12-1.5)/2, (5.12-3.5)/2))
print("  wall check at the top: hooks x %.1f, corner half-width there %.1f, so %.1f in inside; lift slides' rear face u %.1f, never behind the wall plane u %.1f"
      % (6.0, 10-2.45, 10-2.45-6.125, LINE-DEPTH, P))
print("LOW BASKET  grip z %.1f (lips 25.75 and about 27.75)" % grip(LB_ZC, th_for(-.8))[1])
print("WALL PICKUP  arm %.0f deg, grip u %.2f (wall face u %.1f), grip z = pivot + %.1f; pivot %.1f to 9.5 gives grip z %.1f to %.1f"
      % (WALL_TH, grip(0,WALL_TH)[0], P, grip(0,WALL_TH)[1], ZMIN, ZMIN+grip(0,WALL_TH)[1], 9.5+grip(0,WALL_TH)[1]))
print("HIGH CHAMBER  arm %.0f deg, grip u %.2f, pipe centre u %.2f; grip z %.1f coming in, %.1f set (stroke %.1f); pads span z %.0f to %.0f on the pipe at 25.5"
      % (CH_TH, grip(0,CH_TH)[0], P-0.52, 26.5, 24.3, 2.2, POSE["ch_in"][0]+2, POSE["ch_in"][0]+7))
print("REACH  intake claw to u 28.5, %.1f in past the front face; slide travel used %.1f of %.1f (S 3210-0004-0004)" % (28.5-LEN, 28.5-TRAY_U, 696/25.4))

# ---------- masses (assumed) ----------
# (kg, u, z) retracted; "lift" = share of the carriage travel each moves
M = [("drive motors and wheels",2.6,7.0,2.5,0), ("battery",.57,2,1.1,0), ("hubs",.45,10.8,2.2,0), ("lift motors, shaft, ratchet",1.2,2.5,4.5,0),
     ("lift slides, fixed part",1.0,2.5,9,0), ("lift moving stages",2.1,2.5,10,.66), ("carriage, crossbar, pads",.6,3.5,6,1), ("arm, motor, wrist, claw",.9,4.5,8,1),
     ("hooks",.2,0,17,1), ("intake slide and motor",1.7,9,3,0), ("intake claw",.3,9.5,5,0), ("frame, panels, wiring",2.4,7.5,3,0)]
def com(zc):
    m = sum(a[1] for a in M); d = zc-ZMIN
    return m, sum(a[1]*a[2] for a in M)/m, sum(a[1]*(a[3]+a[4]*d) for a in M)/m
MASS_KG = com(ZMIN)[0]; MASS = MASS_KG*9.81
print("\nMASS %.1f kg (assumed parts)" % MASS_KG)
for zc in (ZMIN, ZMAX):
    _,cu,cz = com(zc)
    print("  pivot %.1f: centre of mass u %.1f z %.1f; rear wheel contact u 1.9, front 13.1; tips backward above %.2f g, forward above %.2f g"
          % (zc, cu, cz, (cu-1.9)/cz, (13.1-cu)/cz))

# ---------- the hang: LEVEL 2 on the HIGH RUNG ----------
# pitch a > 0 is front down; world is measured from the hook's contact on the rung (z 36)
RUNG = (0.0,-16.5); RR = .5; ZSTOP = 29.5-HOOKZ
body = [(0,0),(LEN,0),(LEN,17),(LINE-DEPTH,17),(P,4),(P,2.5)]
def world(p,h,a):
    du,dz = p[0]-h[0], p[1]-h[1]; return du*math.cos(a)+dz*math.sin(a), -du*math.sin(a)+dz*math.cos(a)
def local(w,h,a): return h[0]+w[0]*math.cos(a)-w[1]*math.sin(a), h[1]+w[0]*math.sin(a)+w[1]*math.cos(a)
def closest(q,a0,a1):
    t = max(0,min(1,((q[0]-a0[0])*(a1[0]-a0[0])+(q[1]-a0[1])*(a1[1]-a0[1]))/((a1[0]-a0[0])**2+(a1[1]-a0[1])**2)))
    return (a0[0]+t*(a1[0]-a0[0]), a0[1]+t*(a1[1]-a0[1]))
def nearest(h,a):
    q = local(RUNG,h,a); edges = list(zip(body, body[1:]+body[:1]))
    inside = all((e[0]-s[0])*(q[1]-s[1])-(e[1]-s[1])*(q[0]-s[0]) > 0 for s,e in edges)
    parts = [(closest(q,s,e),RR) for s,e in edges] + [(closest(q,(LINE,BASE),(LINE,h[1])),RR+DEPTH)]
    c,r = min(parts, key=lambda p: math.dist(q,p[0])-p[1])
    return q, c, (-9 if inside else math.dist(q,c)-r)
def low_point(h,a): return 36 + min(world(c,h,a)[1] for c in body)
def climb(uc, zcm, mass, show=False, hook_u=-1.75):
    a = 0.0; z = 37.5; STEP = math.radians(.25); peak = push = 0
    while z >= ZSTOP+HOOKZ-1e-9:
        h = (hook_u, z); a0 = math.atan2(uc-h[0], z-zcm)
        if nearest(h,a)[2] < 0:
            d = next(k*s*STEP for k in range(1,720) for s in (-1,1) if nearest(h,a+k*s*STEP)[2] >= 0)
            assert abs(d) < math.radians(8), "jam at hook height %.1f" % z
            a += d
        while abs(a0-a) > STEP:
            t = a + math.copysign(STEP, a0-a)
            if nearest(h,t)[2] < 0 or (low_point(h,t) < 0 and low_point(h,t) < low_point(h,a)): break
            a = t
        low = low_point(h,a); q,c,gap = nearest(h,a); R = 0; F = (0,-mass)
        if gap < .15:
            w0,w1 = world(q,h,a), world(c,h,a); d = math.dist(w0,w1); nx,ny = (w1[0]-w0[0])/d, (w1[1]-w0[1])/d
            xc = world((uc,zcm),h,a)[0]
            if abs(nx) > .1 and xc*nx > 0: R = mass*xc/(16.5*nx); F = (R*nx, R*ny-mass)
        b = world((LINE,BASE),h,a); mom = abs((-b[0])*F[1]-(-b[1])*F[0])*.0254
        if low > .2: peak = max(peak,mom); push = max(push,R)
        if show and min(abs(z-v) for v in (37.5,35.5,33.5,31.5,29.5)) < .02:
            print("  %6.1f %6.0f %9.1f  %s" % (z, math.degrees(a), low, "on the tiles" if low <= .2 else "rung push %.0f N, slide-base bending %.0f Nm (both)" % (R,mom)))
        z = round(z-.05,2)
    return low, math.degrees(a), peak, push
_,cu,cz = com(17)
print("\nHANG  hooks on the top of the lift; hook height 37.5 -> 29.5 (arm pivot %.0f -> %.0f); centre of mass from the mass list u %.1f z %.1f" % (37.5-HOOKZ, ZSTOP, cu, cz))
print("  hook z  pitch  lowest z")
climb(cu,cz,MASS,True)
for uc,zz,m,hu in ((cu-1.5,cz-2,MASS,-1.75), (cu+1.5,cz+2,MASS,-1.75), (cu,cz,MASS*1.15,-1.75), (cu,cz,MASS,-1.35), (cu,cz,MASS,-2.15)):
    low,a,peak,push = climb(uc,zz,m,hook_u=hu)
    print("  com u %.1f z %.1f, %.1f kg, hook u %.1f: ends %.1f in up, pitch %.0f, rung push to %.0f N, bending to %.0f Nm" % (uc,zz,m/9.81,hu,low,a,push,peak))
for rung in (13.4,14.4,15.4):
    print("  RUNG at y %.1f: rear face y %.1f (zone edge 13.75), rear bumpers y %.1f at z 2.5 to 4, barrier top z 2" % (rung, rung+1.75, rung+.25))
print("AUTO LEVEL 1: hooks rest on the LOW RUNG top (z 20): arm pivot %.1f; rear face y 16.15, outside the zone" % (20-HOOKZ))

# ---------- loads ----------
# HD Hex 0.105 Nm, 6000 rpm, 8.5 A stall (S). 5:1 cartridge = 68/13. efficiency 0.8 assumed
stall = .105*(68/13)**2*.8; r = .120/(2*math.pi); need = MASS/2*r; v = (6000/(68/13)**2)*(1-need/stall)*.12/60
print("\nLIFT  hang %.2f Nm per motor of %.2f (%.0f%%, about %.1f A, no friction); 8 in in %.1f s; pawl force at 30 mm %.0f N" % (need, stall, 100*need/stall, .4+8.1*need/stall, 8*.0254/v, MASS*r/.030))
arm = .105*(68/13)**2*4*.85*.8; lever = (PU-grip(0,CH_TH)[0])*.0254
print("ARM   5:1 + 5:1 then 10:40 chain: %.1f Nm stall; holds %.0f N at the CLIP (lever %.0f mm); gravity load %.2f Nm" % (arm, arm/lever, lever*1000, 9.81*(.25*.17+.15*.09)))
print("      slide bending from a %.0f N CLIP push: %.1f Nm (both), against the lift axis" % (arm/lever, arm/lever*(LINE-grip(0,CH_TH)[0])*.0254))
