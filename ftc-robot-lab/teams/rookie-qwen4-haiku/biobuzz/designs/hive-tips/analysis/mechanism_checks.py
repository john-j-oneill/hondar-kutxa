#!/usr/bin/env python3
"""hive-tips mechanism re-checks. Sketch side view: x=(Y+80)*4 px, y=330-4Z (4 px/in)."""
import math

IN2MM = 25.4
G = 9.80665          # m/s^2 standard
GIN = G * 39.3701    # in/s^2 ~ 386.1

def px2yz(px, py):
    return (px/4.0 - 80.0, (330.0 - py)/4.0)

print("="*70); print("A. MAGAZINE (sketch px -> in)")
gate = px2yz(88, 302); top = px2yz(66, 274)
dY, dZ = top[0]-gate[0], top[1]-gate[1]
axis = math.hypot(dY, dZ); tilt = math.degrees(math.atan2(abs(dY), dZ))
print(f" gate (Y={gate[0]:.2f},Z={gate[1]:.2f})  top (Y={top[0]:.2f},Z={top[1]:.2f})")
print(f" axis={axis:.3f} in, tilt={tilt:.2f} deg from vertical")
for d in (2.65, 2.80, 2.95):
    print(f"  ball {d:.2f}: 4 need axis {4*d:.2f} -> as-drawn holds floor({axis:.2f}/{d:.2f})={int(axis//d)}")
print(f"  rise 7.0 at {tilt:.1f} deg = axis {7.0/math.cos(math.radians(tilt)):.2f} = {7.0/math.cos(math.radians(tilt))/2.8:.2f} balls@2.8")
print(f"  diagnostic: 4*2.8*sin({tilt:.1f})={4*2.8*math.sin(math.radians(tilt)):.2f} (concept's '7.0' = horizontal offset)")
for t in (tilt, 45.0, 48.0):
    for ax in (11.9, 12.0):
        rise = ax*math.cos(math.radians(t)); off = ax*math.sin(math.radians(t))
        print(f"  fixed col axis {ax}, tilt {t:.1f}: rise {rise:.2f} -> top Z {gate[1]+rise:.2f} (+cap .3) ; top Y {gate[0]-off:.2f} (env Y>=-71.5, Z<=17)")
print(f"  5th ball blocked: 5*2.95={5*2.95:.2f} > 12.0 axis -> yes")

print("="*70); print("B. CHUTE")
P = [(98,315),(92,302),(80,292),(71,280)]  # cubic bezier px, as drawn
def bez(t):
    u=1-t; x=0;y=0
    for i,p in enumerate(P):
        w = [u**3, 3*u*u*t, 3*u*t*t, t**3][i]
        x+=w*p[0]; y+=w*p[1]
    return x,y
L=0.0; prev=bez(0)
for i in range(1,401):
    cur=bez(i/400); L+=math.hypot(cur[0]-prev[0],cur[1]-prev[1]); prev=cur
L_in=L/4.0
s,e = px2yz(*P[0]), px2yz(*P[-1])
ang = math.degrees(math.atan2(e[1]-s[1], abs(e[0]-s[0])))
print(f" as-drawn chute: {L:.1f} px = {L_in:.2f} in = {L_in*IN2MM:.0f} mm, {ang:.1f} deg from horiz")
print(f"  bed 256x256: straight part fits? {L_in*IN2MM<=256}")
W=3.9*IN2MM  # channel 3.15 + walls ~ assumed
best=min((max(L_in*IN2MM*math.cos(math.radians(a))+W*math.sin(math.radians(a)),
              L_in*IN2MM*math.sin(math.radians(a))+W*math.cos(math.radians(a))) for a in [i/10 for i in range(901)]))
print(f"  diagonal packing of {L_in*IN2MM:.0f}x{W:.0f} mm: min bbox side {best:.0f} mm vs 256 -> {'FITS' if best<=256 else 'DOES NOT FIT'}")
# corrected: feed port at fixed column top (axis 12, tilt 45)
port = (gate[0]-12*math.sin(math.radians(45)), gate[1]+12*math.cos(math.radians(45)))
lip = px2yz(98,315)
cl = math.hypot(port[0]-lip[0], port[1]-lip[1])
ca = math.degrees(math.atan2(port[1]-lip[1], abs(port[0]-lip[0])))
print(f" corrected chute scoop{lip} -> port({port[0]:.1f},{port[1]:.1f}): {cl:.2f} in = {cl*IN2MM:.0f} mm, {ca:.1f} deg")
surf = math.pi*1.0*125/60
print(f" intake surface speed = pi*1in*125rpm/60 = {surf:.3f} in/s [sourced 125 rpm, kit 1-in wheel]")
print(f" transit floor: as-drawn {L_in/surf:.2f} s, corrected {cl/surf:.2f} s per ball (no slip)")
rimF = 3.2/0.0127
print(f" Core Hex rim force = 3.2 Nm / 0.0127 m = {rimF:.0f} N vs ball weight 0.2-2 N -> torque not binding; slip untested")

print("="*70); print("C. LAUNCHER (direct drive HD Hex: 6000 rpm free, 0.105 Nm stall [sourced])")
r=0.045; mw=0.088; ts=0.105; wf=6000*2*math.pi/60
I_disc=0.5*mw*r*r; I_rim=mw*r*r
print(f" I disc={I_disc:.3e}  rim={I_rim:.3e} kg m^2 (wheel 88 g [sourced]; distribution assumed)")
v_set=222*0.0254; v_lo=209*0.0254; v_hi=235*0.0254
print(f" window {v_lo:.3f}-{v_hi:.3f} m/s, setpoint {v_set:.3f} m/s")
for I,tag in ((I_disc,'disc'),(I_rim,'rim ')):
    for eff in (0.8,0.5,0.3):
        mset=(wf - v_set/(eff*r))*I/(v_set*r); mlo=(wf - v_lo/(eff*r))*I/(v_lo*r)
        print(f"  {tag} I, eff {eff}: break mass (omega0>6000) @222: {mset*1000:.0f} g, @209: {mlo*1000:.0f} g")
for m in (0.02,0.05,0.1,0.15,0.2):
    for eff in (0.8,0.3):
        w0=v_set/(eff*r)+m*v_set*r/I_disc
        print(f"   disc I, m={m*1000:.0f} g eff {eff}: required omega0={w0*60/6.2832:.0f} rpm {'>6000 FAIL' if w0>wf else ''}")
print(f"  depletion per gram @222 in/s: disc {0.001*v_set*r/I_disc*60/6.2832:.1f} rpm/g, rim {0.001*v_set*r/I_rim*60/6.2832:.1f} rpm/g")
# recovery time omega_f -> omega0 with tau(w)=ts(1-w/wf)
for m in (0.02,0.05,0.1,0.15):
    for I,tag in ((I_disc,'disc'),(I_rim,'rim ')):
        wfr=v_set/(0.8*r); w0=wfr+m*v_set*r/I
        if w0>wf: print(f"   recover {tag} m={m*1000:.0f}g: unreachable"); continue
        T=I*wf/ts; t=T*math.log((wf-wfr)/(wf-w0))
        print(f"   recover {tag} I, m={m*1000:.0f} g eff0.8: {t:.2f} s (stall-torque floor {I*(w0-wfr)/ts:.2f} s)")
# cartridge rescue
ratio=68/13; rpmw=6000/ratio; surf_in=rpmw*math.pi*3.5433/60
print(f"  1 cartridge ({ratio:.2f}:1): wheel free {rpmw:.0f} rpm -> surface {surf_in:.1f} in/s; eff needed for 209: {209/surf_in:.3f}, for 222: {222/surf_in:.3f}")
for m in (0.02,0.1,0.15):
    print(f"  recoil impulse per shot m={m*1000:.0f}g: {m*v_set:.2f} N s (vertical comp x sin68 = {m*v_set*math.sin(math.radians(68)):.2f}); robot mass NOT sourced")
print(f"  max mech power = ts*wf/4 = {ts*wf/4:.1f} W; KE/shot @100g = {0.5*0.1*v_set**2:.2f} J")
print(f"  solid-PE-like 2.8in ball (assumed density 0.95 g/cm^3): {4/3*math.pi*(1.4*2.54)**3*0.95:.0f} g  [ASSUMED - not sourced]")

print("="*70); print("D. BALLISTICS (launch pt from sketch; edges field-39/40 + top-view Y)")
Y0,Z0=-54.5,5.5
A=(-19.0,53.5); B=(-12.0,65.6)   # lower, upper edge (Y,Z)
def crosses(v,ang):
    """Analytic: first t>0 where trajectory meets line AB; frac in [0,1] = within segment."""
    vy=v*math.sin(math.radians(ang)); vx=v*math.cos(math.radians(ang))
    ax,az=A; bx,bz=B
    dY,dZ=bx-ax,bz-az                       # (7, 12.1) nominal
    c2=0.5*GIN*dY
    c1=vx*dZ-vy*dY
    c0=(Y0-ax)*dZ-(Z0-az)*dY
    disc=c1*c1-4*c2*c0
    if disc<0: return None
    roots=[(-c1+math.sqrt(disc))/(2*c2),(-c1-math.sqrt(disc))/(2*c2)]
    ts=[t for t in roots if t>0]
    if not ts: return None
    t=min(ts)
    Y=Y0+vx*t; Z=Z0+vy*t-0.5*GIN*t*t
    frac=((Y-ax)*dY+(Z-az)*dZ)/(dY*dY+dZ*dZ)
    return t,Y,Z,vx,vy-GIN*t,frac
def window(ang):
    lo=hi=None
    v=150.0
    while v<320:
        c=crosses(v,ang)
        if c and 0.0<=c[5]<=1.0:
            if lo is None: lo=v
            hi=v
        v+=0.05
    return lo,hi
lo,hi=window(68.0)
print(f" fixed 68 deg window: [{lo:.1f},{hi:.1f}] in/s (concept: [209,235], min@72.1=216)")
c=crosses(222.0,68.0)
t,Y,Z,vyy,vz,frac=c
u=((B[0]-A[0]),(B[1]-A[1])); ul=math.hypot(*u); u=(u[0]/ul,u[1]/ul)
n=(u[1],-u[0])
if (vyy,vz)[0]*n[0]+(vyy,vz)[1]*n[1] > 0: n=(-n[0],-n[1])
vm=math.hypot(vyy,vz); cosang=abs(vyy*n[0]+vz*n[1])/vm
print(f" setpoint entry: t={t:.3f}s at (Y={Y:.1f},Z={Z:.1f}), |v|={vm:.1f} in/s, {math.degrees(math.acos(cosang)):.1f} deg from plane normal")
# global min speed over angle
best=(1e9,None)
for a in [x*0.5 for x in range(100,181)]:
    l,h=window(a)
    if l and l<best[0]: best=(l,a)
print(f" global min speed {best[0]:.1f} in/s @ {best[1]:.1f} deg (concept claim: 216.0 @ 72.1)")
# sensitivity: edges +/-2 in (gaps #9), launch pt +/-1 in
print(" sensitivity:")
for dZ in (-2,2):
    for dY in (-2,2):
        A2=(-19+dY,53.5+dZ); B2=(-12+dY,65.6+dZ)
        old=(A,B); A,B=A2,B2
        l,h=window(68.0); A,B=old
        print(f"  edges +({dY},{dZ}): window [{l:.1f},{h:.1f}]")
for d in (-1,1):
    Y0b=Y0+d; old=Y0; Y0=Y0b
    l,h=window(68.0); Y0=old
    print(f"  launch pt Y{d:+d}: window [{l:.1f},{h:.1f}]")
Z0b=Z0+1; old=Z0; Z0=Z0b
l,h=window(68.0); Z0=old
print(f"  launch pt Z+1: window [{l:.1f},{h:.1f}]")

print("="*70); print("E. TOLERANCE STACK (nose-in; field-01/02 +/-1 in general; gaps#6 applies it to Fig 9-12)")
print(f" mouth 3.3 vs cubby 3.55: nominal clear {3.55-3.3:.2f}; worst cubby 2.55 -> interference {3.3-2.55:.2f} in")
print(f" insertion 3.4 vs depth 3.57: margin {3.57-3.4:.2f}; worst 2.57 -> over {3.4-2.57:.2f} in")
print(f" under-middle-ring space: nominal 3.55-0.43-2.8={3.55-0.43-2.8:.2f}; worst (2.55)-(1.43)-(2.95)={2.55-1.43-2.95:.2f}")
print(f" lower ring hole 2.79 +/-1 [field-58,field-02] vs ball 2.8+/-0.15 [gaps#5]: hole 1.79..3.79 -> press-fit or free-fall, indeterminate")
print(f" printed play ~0.2 mm/dim (assumed) vs field tol 25.4 mm: field dominates x{25.4/0.2:.0f}")

print("="*70); print("F. S1 GATE TORQUE (REV-41-3334: dims+62 g only [sourced]; torque NOT in workspace)")
for th in (38.2,45.0):
    F=4*0.1*G*math.cos(math.radians(th))
    print(f" tilt {th}: 4x100g stack axial load {F:.2f} N; x arm 0.03 m, k=1..2 -> tau {F*0.03:.3f}..{2*F*0.03:.3f} Nm")
for m in (0.05,0.2):
    F=4*m*G*math.cos(math.radians(45)); print(f"  m={m*1000:.0f} g @45deg: tau {F*0.03:.3f}..{2*F*0.03:.3f} Nm (arm/k assumed)")
print(" legality spec at 6 V [robot-86/87]; hub rail 5 V [robot-91] + 'may not work properly' caveat")

print("="*70); print("G. DRIVE REPRO")
ratio=(68/13)**2; rpm=6000/ratio; circ=math.pi*3.5433
print(f" ratio {ratio:.2f}:1, {rpm:.1f} rpm, no-load {rpm*circ/60:.1f} in/s (concept 41); stall/motor {0.105*ratio:.2f} Nm (no eff)")
print(f" 1-cartridge fallback: {6000/(68/13)*circ/60:.0f} in/s (concept 213)")