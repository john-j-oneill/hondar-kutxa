#!/usr/bin/env python3
"""Side-view geometry, the whole of each move, and statics. u: inches forward of the chassis rear face; z: up.
Fixed vertical tower, arm, claw, LEVEL 2 hang. Inputs are assumed unless marked sourced."""
from math import sin, cos, tan, acos, atan2, radians as r, degrees, hypot, pi

LEN, W_HALF, WR = 13.0, 8.25, 1.48          # chassis length, half width; sourced wheel radius (75 mm)
TU = 3.5                                    # tower axis
PZ = 6.0                                    # slide pulley axis height (bottom of slides)
RET, TRAVEL = 11.34, 27.4                   # sourced: 288 mm retracted, 696 mm travel
AU, AZ, L = 5.0, 10.5, 15.0                 # arm pivot at lift 0, arm pivot to claw centre
HU, HZ = -0.5, 7.0                         # hang hook seat at lift 0
STUB_U, STUB_Z = 16.25, 1.75                 # wall stub tips
HOOK_REAR = -1.0
D = 0.94                                    # stub tips this far past the claw centre (from the BASKET corner)
TH = degrees(acos((STUB_U-D-AU)/L))         # the arm's two working angles are +TH and -TH
START, START_E = -44.0, 0.25                # arm angle and lift at the start

def claw(e, th): return (AU + L*cos(r(th)), AZ + e + L*sin(r(th)))
def pivot(e): return (AU, AZ + e)
def seg(p, a, b):
    dx, dz = b[0]-a[0], b[1]-a[1]
    t = max(0, min(1, ((p[0]-a[0])*dx + (p[1]-a[1])*dz)/((dx*dx+dz*dz) or 1)))
    return hypot(p[0]-a[0]-t*dx, p[1]-a[1]-t*dz)
def steps(a, b, n=60): return [a + (b-a)*i/n for i in range(n+1)]

PRESET = {n: (round(z - AZ - L*sin(r(sg*TH)), 1), sg*TH) for n, z, sg in
          (("FLOOR", 0.7, -1), ("WALL", 12.0, -1), ("CHAMBER", 31.0, 1), ("SNAPPED", 27.0, 1), ("BASKET", 47.5, 1))}
CU = claw(0, TH)[0]                         # claw distance, the same in every preset
ARM_HALF = 0.6

def presets():
    print("== presets (claw u is the same in all of them)")
    for n, (e, th) in PRESET.items():
        c = claw(e, th); print(f"  {n:8s} lift {e:4.1f}  arm {th:+5.1f}  claw u={c[0]:.2f} z={c[1]:.2f}")
    c = claw(START_E, START); tip = max(c[0]+0.75, STUB_U)
    print(f"start (lift {START_E}, arm {START}): claw u={c[0]:.1f} z={c[1]:.1f}; length {tip-HOOK_REAR:.2f}; width {2*W_HALF}; height {PZ+RET+START_E:.2f} (18 max)")
    print(f"furthest reach, arm level: claw tip u={AU+L+0.75:.1f}, length {AU+L+0.75-HOOK_REAR:.1f} (42 max): the arm cannot reach farther, no software limit needed")
    print(f"stub tips {STUB_U-CU:.2f} past the claw; travel margin at BASKET {TRAVEL-PRESET['BASKET'][0]:.1f}")

def moves():
    print("== whole moves: least clearance over each move, in (negative = hits)")
    e, th = PRESET["CHAMBER"]; c = claw(e, th)
    arm = min(seg((CU+x, top-0.525), pivot(e), c) - 0.525 - ARM_HALF for x in steps(10, 0, 200) for top in (26.0, 13.0) if x > 1.5 or top < 20)
    print(f"  CHAMBER drive in from 10 short: arm to pipes {arm:.2f}; clip bottom above HIGH pipe {c[1]-0.75-2.5-26:.2f}")
    print(f"  snap: claw {c[1]:.1f} down to {claw(*PRESET['SNAPPED'])[1]:.1f} (lift can go on down); arm to LOW pipe then {seg((CU,12.48), pivot(PRESET['SNAPPED'][0]), claw(*PRESET['SNAPPED']))-0.525-ARM_HALF:.2f}")
    near = CU - 2.75; e, th = PRESET["BASKET"]; c = claw(e, th)
    rim = min(seg((near+x, 43.0), pivot(e), c) - ARM_HALF for x in steps(10, 0, 400) if near+x < c[0]-0.3)
    print(f"  BASKET drive in raised: arm over near rim {rim:.2f}; sample bottom over far lip (45) {c[1]-0.75-45:.2f}")
    hit = [x for x in steps(0, e, 300) if claw(x, TH)[0] > near and 37 < claw(x, TH)[1] < 45]
    print(f"  raising while already seated puts the claw through the basket (lift {hit[0]:.0f} to {hit[-1]:.0f}): so raise first, then drive in")
    e, th = PRESET["WALL"]
    print(f"  WALL drive in: jaw tip to wall face at the stop {STUB_U-(claw(e,th)[0]+0.75):.2f}; grab; raise 4 (claw z {claw(e+4,th)[1]:.1f}); back off 6")
    print(f"  arm swing between -TH and +TH passes level: claw tip {AU+L+0.75-STUB_U:.1f} past the stubs, so back off 6 in first (software)")
    # leaving a target: after the automatic back-off, lift moves first, then the arm swings
    def swing(lift, pts):
        return min(seg(p, pivot(lift), claw(lift, t)) - rr - ARM_HALF for t in steps(-TH, TH, 200) for p, rr in pts)
    pipes = [((CU+6, 25.48), 0.525), ((CU+6, 12.48), 0.525)]
    rims = [((CU-2.75+8, 43.0), 0), ((CU+2.75+8, 45.0), 0)]
    print(f"  swing after CHAMBER back-off 6: at FLOOR lift {swing(PRESET['FLOOR'][0], pipes):.2f}, at WALL lift {swing(PRESET['WALL'][0], pipes):.2f} from the pipes")
    drop = min(seg(p, pivot(x), claw(x, TH)) - ARM_HALF for x in steps(PRESET['FLOOR'][0], PRESET['BASKET'][0], 300) for p, _ in rims)
    print(f"  lowering after BASKET back-off 8: {drop:.2f} from the rim")

def arm_and_lift():
    print("== arm, lift")
    tq = 3.2*4; g = (0.30 + 0.15/2)*9.81*L*0.0254
    arm_m = L*cos(r(TH))*0.0254
    print(f"  Core Hex x 40/10: stall {tq:.1f} Nm; gravity load level {g:.2f} Nm = {100*g/tq:.0f}%; push held at CHAMBER {tq/arm_m:.0f} N")
    per = 0.105*5.23*5.23; rp = 0.120/(2*pi)        # sourced stall, ratio; 120 mm per pulley turn
    W = cg(0, 90)[0]*9.81
    print(f"  lift: mass {W/9.81:.1f} kg, weight {W:.0f} N; two motors stall {2*per/rp:.0f} N = {100*W/(2*per/rp):.0f}% of stall")

def cg(e, th):
    a = pivot(e)
    parts = [(3.8, (6.75, 2.8)), (1.0, (2.0, 4.0)),            # chassis+drive; battery+hubs
             (0.9, (3.5, 6.0)), (0.3, (2.0, 7.0)),             # lift motors on the pulley axis; latch, brackets
             (2.44, (TU, PZ + 5.6 + 0.45*e)),                  # two slides (1.22 kg each, sourced)
             (0.45, a), (0.45, (a[0]+0.55*L*cos(r(th)), a[1]+0.55*L*sin(r(th))))]
    m = sum(p for p, _ in parts)
    return m, (sum(p*q[0] for p, q in parts)/m, sum(p*q[1] for p, q in parts)/m)

# ---------- LEVEL 2: hook on LOW RUNG (top 20), arm straight up
RUNG = 20.0
def pose(e, shift=(0, 0)):
    """Free hang from the hook: returns a function robot point -> world (x forward of the rung, z), and pitch."""
    m, g = cg(e, 90); g = (g[0]+shift[0], g[1]+shift[1]); sup = (HU, HZ+e)
    t = atan2(g[0]-sup[0], sup[1]-g[1])
    def w(p):
        du, dz = p[0]-sup[0], p[1]-sup[1]
        return (du*cos(t)+dz*sin(t), RUNG - du*sin(t) + dz*cos(t))
    return w, t
def outline(e):
    c = claw(e, 90)
    pts = [(0, 0.6), (LEN, 1.0), (LEN, 5), (0, 5), (HOOK_REAR, HZ+e-1.2), (c[0], c[1]+0.75), (c[0]+1, c[1]),
           (TU-0.6, PZ+RET+e), (TU+0.6, PZ+RET+e), (STUB_U, STUB_Z-0.25), (LEN, STUB_Z-0.25)]
    return pts
def low_point(w, e):
    low = min(w(p)[1] for p in outline(e))
    return min(low, min(w((u, WR))[1]-WR for u in (WR, LEN-WR)))
def climb():
    print("== LEVEL 2 move: arm up, lift 15, back until the rear rail meets the barrier, retract")
    e_up = 15.0
    print(f"  hook seat {HZ+e_up:.1f} (lip bottom {HZ+e_up-1.2:.1f}, rung top {RUNG}); rear face to barrier at seat over rung: {(HU+0.35)*-1:.2f} clear")
    off = None; bar = rung = 99; touch = []
    for e in steps(e_up, 0, 520):
        w, t = pose(e); low = low_point(w, e)
        if low > 0 and off is None: off = e
        if low <= 0:                      # front still down: pitch where the lowest point just touches the tiles
            lo, hi = 0.0, t
            for _ in range(30):
                mid = (lo+hi)/2; sup = (HU, HZ+e)
                w = lambda p, m=mid, s=sup: ((p[0]-s[0])*cos(m)+(p[1]-s[1])*sin(m), RUNG-(p[0]-s[0])*sin(m)+(p[1]-s[1])*cos(m))
                if low_point(w, e) > 0: lo = mid
                else: hi = mid
        under = [(i*0.25, 0.6) for i in range(0, 4*13+1)] + [(0, z*0.25) for z in range(3, 21)]
        deep = 0
        for p in under + [(WR+WR*cos(a/8), WR+WR*sin(a/8)) for a in range(51)]:
            x, z = w(p)
            if -0.65 <= x <= 0.35 and z < 2.0:                  # SUBMERSIBLE barrier, 2 in high, face 0.35 out from the rung
                deep = max(deep, 0.35-x)
        if deep > 0: touch.append((e, deep))
        for p in under:
            x, z = w(p); rung = min(rung, hypot(x, z-(RUNG-0.5)) - 0.5)
    for e in (15, 11, 8, 6, 4, 2, 0):
        w, t = pose(e); low = low_point(w, e)
        hr = seg((0, 16.0), (w(pivot(e))[0], w(pivot(e))[1]-RUNG), (w(claw(e, 90))[0], w(claw(e, 90))[1]-RUNG)) - 0.5 - ARM_HALF
        print(f"  lift {e:4.1f}: free-hang pitch {degrees(t):4.1f}, lowest {low:5.1f}{' (front still resting on the tiles)' if low <= 0 else ''}; arm to HIGH RUNG {hr:.1f}")
    print(f"  whole retraction: the LOW RUNG at least {rung:.1f}")
    if touch: print(f"  rear wheels and rail press the barrier face from lift {max(t[0] for t in touch):.1f} to {min(t[0] for t in touch):.1f}, wanting to swing up to {max(t[1] for t in touch):.1f} in past it: they ride up it")
    w, t = pose(0)
    low = [w(p) for p in outline(0)+[(i*0.25,0.6) for i in range(53)]+[(0,z*0.25) for z in range(3,21)]]
    near = [x-0.35 for x, z in low if z < 2.0]
    print(f"  end: everything below barrier height is at least {min(near):.1f} in out from the barrier face" if near else "  end: nothing is below barrier height")
    print(f"  clear of the tiles from lift {off:.1f} down")
    w, t = pose(0)
    print(f"  end: pitch {degrees(t):.0f}, lowest {low_point(w,0):.1f}; stub underside {w((STUB_U,STUB_Z-0.25))[1]:.1f}, front wheel {w((LEN-WR,WR))[1]-WR:.1f}")
    for du, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        w, t = pose(0, (du, dz)); print(f"  CG off by u{du:+d} z{dz:+d}: lowest {low_point(w,0):.1f}, pitch {degrees(t):.0f}")

def basket_range():
    print("== BASKET distance from each wall 4 to 9 in (unmeasured): arm angle and lift that fit, stubs on both walls")
    for wall in (4, 4.5, 5, 6, 6.5, 7, 8, 9):
        diag = wall*2**0.5; found = None
        for half in (W_HALF, 7.5, 7.0, 9.0):
            u = STUB_U + half - diag
            if not -1 <= (u-AU)/L <= 1: continue
            th = degrees(acos((u-AU)/L)); z = max(47.5, 44.0+2.75*tan(r(th))); e = z - AZ - L*sin(r(th))
            if 0 <= e <= TRAVEL and th <= 65: found = (half, th, e); break
        print(f"  {wall:>4} in: " + (f"stub half-spacing {found[0]}, arm {found[1]:.0f} deg, lift {found[2]:.1f}" if found else "no fit"))

def tipping():
    print(f"== tipping (wheel contact at u={WR} and {LEN-WR:.2f})")
    for name, e, th in (("BASKET", 26.1, TH), ("floor, arm level", 1.0, 0)):
        m, (u, z) = cg(e, th)
        print(f"  {name}: CG u={u:.1f} z={z:.1f}; tips at {(u-WR)/z:.2f} g accelerating, {((LEN-WR)-u)/z:.2f} g braking")
    m, (u, z) = cg(10, TH)
    print(f"  CHAMBER push of 47 N: {47*(CU-(LEN-WR))*0.0254:.1f} Nm against {m*9.81*((LEN-WR)-u)*0.0254:.0f} Nm of weight about the front axle... lift of rear: {47*(CU-(LEN-WR))/(((LEN-WR)-u)*m*9.81)*100:.0f}%")

if __name__ == "__main__":
    presets(); moves(); arm_and_lift(); climb(); basket_range(); tipping()
    print("== hang load")
    w, t = pose(0); W = cg(0, 90)[0]*9.81
    print(f"  at the end the pull along the slides is {W*cos(t):.0f} N (pitch {degrees(t):.0f}); moment at the slide base {W*sin(t)*(HZ-PZ)*0.0254:.1f} Nm")
    print(f"  worst moment at the slide base during the lift {max(W*sin(pose(e)[1])*(HZ+e-PZ)*0.0254 for e in steps(0, 6, 60)):.1f} Nm once clear of the tiles")
