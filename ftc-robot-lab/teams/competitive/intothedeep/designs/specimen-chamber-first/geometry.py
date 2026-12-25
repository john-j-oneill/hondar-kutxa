#!/usr/bin/env python3
# Geometry for specimen-chamber-first: layout boxes, CG, the LEVEL 2 pull as a quasi-static path, tipping, lift, tongue.
from math import *
# body frame: x back from chassis front face, z up (in). All layout values assumed.
C=8.0; XN=13.1; AXF,AXR,R=1.8,11.0,1.48; CLAWX=-2.5; PRONG=-3.5
# name: (x0,x1,y0,y1,z0,z1,mass_kg)
P={'front motor L':(.95,2.65,.4,5.6,.6,2.4,.45),'front motor R':(.95,2.65,-5.6,-.4,.6,2.4,.45),
'rear motor L':(10.15,11.85,.4,5.6,.6,2.4,.45),'rear motor R':(10.15,11.85,-5.6,-.4,.6,2.4,.45),
'wheel FL':(.32,3.28,5.9,7.5,0,2.96,.25),'wheel FR':(.32,3.28,-7.5,-5.9,0,2.96,.25),
'wheel RL':(9.52,12.48,5.9,7.5,0,2.96,.25),'wheel RR':(9.52,12.48,-7.5,-5.9,0,2.96,.25),
'lift motor L':(6.3,8.0,-1.1,4.25,1.3,3.0,.5),'lift motor R':(8.2,9.9,-4.25,1.1,1.3,3.0,.5),
'battery':(3.4,5.6,-2.8,2.8,1.3,3.5,.6),'control hub':(2.8,6.8,4.3,5.5,1.2,6.8,.21),'expansion hub':(2.8,6.8,-5.5,-4.3,1.2,6.8,.21),
'lift slide L':(7.25,8.75,4.4,5.6,1.2,16.3,.9),'lift slide R':(7.25,8.75,-5.6,-4.4,1.2,16.3,.9),
'intake slide':(.8,12.1,-1.0,1.0,4.6,6.2,1.2),'intake motor':(10.5,12.2,-4.0,1.5,3.1,4.6,.45),
'side plate L':(0,12.5,5.6,5.85,1.0,5.6,.5),'side plate R':(0,12.5,-5.85,-5.6,1.0,5.6,.5),
'tongue post L':(10.3,11.0,5.0,5.6,2.4,11.4,.15),'tongue post R':(10.3,11.0,-5.6,-5.0,2.4,11.4,.15),
}
extra=[('cross members, fasteners',6,3,1.2),('claw and arms',2.0,10,0.6),('intake claw, 3 servos',0.0,5.5,0.3),('wiring, camera, sensors, signs, hooks',7,6,0.5)]
def overlap(a,b): return all(min(a[2*i+1],b[2*i+1])-max(a[2*i],b[2*i])>0.02 for i in range(3))
n=list(P); o=[(a,b) for i,a in enumerate(n) for b in n[i+1:] if overlap(P[a],P[b]) and not ('wheel' in a+b and 'motor' in a+b) and not ('post' in a+b and 'motor' in a+b and False)]
print("box overlaps:",o)
items=[((v[0]+v[1])/2,(v[4]+v[5])/2,v[6]) for v in P.values()]+[(x,z,m) for _,x,z,m in extra]
M=sum(m for *_,m in items); CX=sum(x*m for x,_,m in items)/M; CZ=sum(z*m for _,z,m in items)/M
print(f"mass {M:.1f} kg, CG x {CX:.2f} z {CZ:.2f}")
W=12*9.81
TONGUE=11.3
def points(crown):
    pts=[]
    for ax in (AXF,AXR):
        pts+=[(ax+R*cos(t*pi/36),R+R*sin(t*pi/36),'wheel') for t in range(72)]
    def seg(a,b,nm,n=60):
        pts.extend((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,nm) for i in range(n+1))
    seg((0,1),(12.5,1),'belly',250); seg((12.5,1),(12.5,5.6),'rear face'); seg((0,1),(0,5.6),'front face')
    seg((0,1.5),(0,5.5),'prong stowed')
    seg((-2,4.8),(.8,4.8),'intake claw'); seg((-2,4.8),(-2,7),'intake claw')
    seg((CLAWX-.5,crown-1.5),(CLAWX-.5,crown+.5),'spec claw'); seg((11,1),(11,11.4),'post')
    seg((XN+.8,crown-1.2),(XN+.8,crown),'hook tip')
    return pts
def pose(crown,th,face):
    c,s=cos(th),sin(th)
    out=[((x-XN)*c-(z-crown)*s,20+(x-XN)*s+(z-crown)*c,nm) for x,z,nm in points(crown)]
    bad=[]
    for X,Z,nm in out:
        if Z<-0.005: bad.append(nm)
        elif face+0.02<X<face+0.98 and Z<1.98: bad.append(nm)
    return out,bad
def solve(crown,face,cx=CX,cz=CZ):
    best=None
    for i in range(-100,1301):
        th=radians(i*0.05)
        h=20+(cx-XN)*sin(th)+(cz-crown)*cos(th)
        if best and h>=best[0]: continue
        _,bad=pose(crown,th,face)
        if not bad: best=(h,th)
    return best
def run(face,cx=CX,cz=CZ,show=False,TG=None):
    TG=TG or TONGUE
    Hmax=0; Mmax=0; minbar=99; freeat=None
    for k in range(0,53):
        crown=20-k*0.2
        sol=solve(crown,face,cx,cz)
        if not sol: print("NO POSE at crown",crown); return
        h,th=sol; out,_=pose(crown,th,face)
        # CG horizontal offset from rung, rearward positive
        dX=(cx-XN)*cos(th)-(cz-crown)*sin(th)
        front=min(Z for X,Z,nm in out); floor=front<0.03
        wheelbar=[(X,Z) for X,Z,nm in out if nm=='wheel' and abs(X-face)<0.08 and Z<2.05]
        H=W*abs(dX)/(20-1.48) if wheelbar and not floor else (W*abs(dX)/(20-1.48) if wheelbar else 0)
        Hmax=max(Hmax,H)
        Mmax=max(Mmax,W/2*(XN-C)*cos(th)*0.0254)
        if show and k%8==0 or show and k==52:
            low=min(out,key=lambda p:p[1])
            print(f" crown {crown:5.1f} pitch {degrees(th):5.1f} deg  lowest {low[1]:5.2f} ({low[2]})  barrier push {H:4.0f} N")
    low=min(out,key=lambda p:p[1])
    over=[Z for X,Z,nm in out if face<X<face+1]
    # settle onto tongues
    sol=solve(TG,face,cx,cz); out2,_=pose(TG,sol[1],face); low2=min(out2,key=lambda p:p[1])
    over2=[Z for X,Z,nm in out2 if face-.1<X<face+1.1]
    print(f" face {face:+.2f}: max barrier push {Hmax:.0f} N; on tongues pitch {degrees(sol[1]):.0f} deg, lowest {low2[1]:.2f} in ({low2[2]}), lowest over barrier {min(over2) if over2 else 99:.2f}; max slide moment {Mmax:.1f} Nm/side")
print("LEVEL 2 pull, nominal rung"); run(-0.35,show=True)
rows=[]
for face in (-1.35,-.35,.65):
    XN=13.1+(-.35-face)          # hole row set to the measured rung-to-barrier distance
    for cx in (CX-1.5,CX,CX+1.5):
        print(" cg x",round(cx,2),end=""); run(face,cx=cx)
XN=13.1
# tongue: hinge, length, release
hx,L,near=10.75,2.5,XN-.5
phi=acos((near-hx)/L); rel_top=TONGUE-L*sin(phi)+.5
print(f"tongue tip x {hx+L:.2f}, swings {degrees(phi):.0f} deg down, lets the rung past when rung top is below {rel_top:.2f}; lift bottoms at 9.6")
print("hook: crown at 22 in approach, tip bottom",22-1.2,"; travel used in climb",22-9.6)
# tipping limits at chamber
for cx in (CX-1,CX,CX+1):
    up=W*(cx-AXF)/(AXF-CLAWX); down=W*(AXR-cx)/(AXR-CLAWX)
    print(f"CG {cx:.1f}: push UP at claw before rear lifts {up:.0f} N; pull DOWN before front lifts {down:.0f} N")
F=2*0.105*(3.61*3.61*2.89)*0.8/(0.12/(2*pi))
print("lift stall force",round(F),"climb load",round(W+30),"fraction",round((W+30)/F,2),"speed in/s",round(6000/(3.61*3.61*2.89)/60*.12/.0254,1))
print("slide moment from 40 N clip push:",round(40/2*(C-CLAWX)*.0254,1),"Nm/side")
print("travel: claw 9.1..28 -> crown 9.6..28.5 =",28.5-9.6,"of",round(488/25.4,1))
print("start length",round(3.0+XN+1.0,2),"(front-most: claw jaws 0.5 ahead of grip)","; intake extended length",round(2+20+XN+1.0,2))

for cx in (CX,):
    print("push forward at 26 in before front/rear lifts:",round(W*(AXR-cx)/26),"N")
price=160+2*159.99+219.99+375+3*9.99+2*8.75+20.75+29.99+13+5.85+14.61+12.50+4.99+13+2*22.99
print("priced purchases USD",round(price))
