import json, math, sys, os
from pathlib import Path
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/hondar-kutxa/ftc-robot-lab/teams/outreach/swerve-module/designs/top-belt-crown")
C = lambda **k: k
# ---- main sizes (mm)
D, W = float(os.environ.get("D",62)), 25.0   # wheel
A = float(os.environ.get("A",35.75))                              # steering axis from both outer edges
zA = D/2
mc, zc = 1.5, None                     # crown module
Zp, Zc = 12, int(os.environ.get("ZC",24))
rp, Rc = mc*Zp/2, mc*Zc/2
ys = W/2 + 1.25*mc + rp                # side shaft off axis
T1, T2 = int(os.environ.get("T1",20)), int(os.environ.get("T2",18))                        # central, side spur teeth
ms = 2*ys/(T1+T2)
zp = zA + Rc                           # pinion mid height
Tpod, Tsrv, mg = 22, int(os.environ.get("TS",27)), 1.5
Rpod, Rsrv = Tpod*mg/2, Tsrv*mg/2
BT = 40; Cb = (200 - BT*2)/2           # belt centre distance
M = A + Cb/math.sqrt(2)                # motor centre
# servo shaft: distance Rpod+Rsrv from axis, angle so body runs beside the belt
dsv = Rpod+Rsrv
q = 26.0; p = math.sqrt(dsv**2-q**2)
R2 = math.sqrt(0.5)
def diag(pp, qq): return (A+(pp+qq)*R2, A+(pp-qq)*R2)   # pp along belt, qq toward +x/-y
SX, SY = diag(p, q)
SEN = (A, A+2*Rpod)                    # sensor gear centre

P = []
def add(name, group, shape, at, print_=None, steers=False, **k):
    d = dict(name=name, group=group, shape=shape, at=[round(v,3) for v in at], **k)
    if steers: d["steers"] = True
    d["_print"] = print_
    P.append(d); return d
def cyl(n,g,x,y,z0,z1,d,pr=None,st=False,hole=None,**k):
    if hole: k["hole"]=round(hole,3)
    return add(n,g,"tube" if hole else "cyl",(x,y,(z0+z1)/2),pr,st,d=round(d,3),len=round(z1-z0,3),**k)
def cyly(n,g,x,z,y0,y1,d,pr=None,st=False,hole=None,**k):
    if hole: k["hole"]=round(hole,3)
    return add(n,g,"tube" if hole else "cyl",(x,(y0+y1)/2,z),pr,st,d=round(d,3),len=round(y1-y0,3),axis="y",**k)
def box(n,g,x0,x1,y0,y1,z0,z1,pr=None,st=False,**k):
    return add(n,g,"box",((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),pr,st,size=[round(x1-x0,3),round(y1-y0,3),round(z1-z0,3)],**k)
def pbox(n,x0,x1,y0,y1,z0,z1,pr,**k):   # pod box, wheel frame relative to the axis
    return box(n,"printed",A+x0,A+x1,A+y0,A+y1,z0,z1,pr,True,**k)

# ---- wheel
cyly("wheel","wheel",A,zA,A-W/2,A+W/2,D,"wheel",True,hole=22)
cyly("wheel mid lip","printed",A,zA,A-5.5,A+9,22,"wheel",True,hole=19)
cyly("wheel crown-side hub","printed",A,zA,A+12.5,A+16,25,"wheel",True,hole=22)
cyly("crown teeth","gear",A,zA,A+W/2,A+W/2+2.25*mc,2*(Rc+3),"wheel",True,hole=2*(Rc-3))
for s,y0 in (("-y",-12.5),("+y",9)):
    cyly(f"wheel 608 {s}","bearing",A,zA,A+y0,A+y0+7,22,None,True,hole=8)
cyly("axle sleeve","printed",A,zA,A-13,A+16,8,"sleeve",True,hole=5.8)
cyly("axle sleeve flange","printed",A,zA,A+16,A+17,11,"sleeve",True,hole=5.8)
add("axle","shaft","hex",(A,A+3.5,zA),None,True,flats=5,len=40,axis="y")
# ---- fork
pbox("fork -y cheek",-14,14,-18,-13,22,63,"fork")
pbox("fork +y cheek",-17,17,17,20.5,22,45.8,"fork")
pbox("fork axle pad",-17,17,20.5,24.5,24,38,"fork")
pbox("fork pinion shelf",-11.5,11.5,20.5,27,43.3,45.8,"fork")
for s,x0,x1 in (("l",-17,-11.5),("r",11.5,17)):
    pbox(f"fork leg {s}",x0,x1,17,27,43.3,63,"fork")
    pbox(f"fork leg top {s}",x0,x1,12.5,27,63,71,"fork")
    pbox(f"fork boss {s}",12.5 if s=="r" else -21,21 if s=="r" else -12.5,-8,12.5,63,71,"fork")
pbox("fork -y deck",-14,14,-18,-12,63,71,"fork")
cyl("fork centre seat","printed",A,A,64,71,25,"fork",True,hole=22)
cyl("fork centre floor","printed",A,A,63,64,25,"fork",True,hole=11)
cyl("fork side seat","printed",A,A+ys,64,71,24.4,"fork",True,hole=22)
cyl("fork side floor","printed",A,A+ys,63,64,24.4,"fork",True,hole=11)
cyl("central 608 lower","bearing",A,A,64,71,22,None,True,hole=8)
cyl("side 608 lower","bearing",A,A+ys,64,71,22,None,True,hole=8)
# ---- side shaft, pinion, spurs
add("side shaft","shaft","hex",(A,A+ys,66.25),None,True,flats=5,len=40)
cyl("crown pinion","gear",A,A+ys,zp-3,zp+3,2*rp+2*mc,"pinion",True,hole=5.8)
cyl("pinion hub","gear",A,A+ys,zp+3,62.8,10,"pinion",True,hole=5.8)
cyl("side spur lower journal","gear",A,A+ys,64,71,8,"side spur",True,hole=5.8)
cyl("side spur","gear",A,A+ys,72,79,ms*T2+2*ms,"side spur",True,hole=5.8)
cyl("side spur hub","gear",A,A+ys,71,72,10.5,"side spur",True,hole=5.8)
cyl("side spur boss","gear",A,A+ys,79,80,10.5,"side spur",True,hole=5.8)
cyl("side spur journal","gear",A,A+ys,80,87,8,"side spur",True,hole=5.8)
cyl("side 608 upper","bearing",A,A+ys,80,87,22,None,True,hole=8)
cyl("central journal","gear",A,A,64,71,8,"central spur",hole=5.8)
cyl("central spur hub","gear",A,A,71,72,10.5,"central spur",hole=5.8)
cyl("central spur","gear",A,A,72,79,ms*T1+2*ms,"central spur",hole=5.8)
# ---- lid
cyl("lid side seat","printed",A,A+ys,80,87,24.4,"lid",True,hole=22)
cyl("lid side roof","printed",A,A+ys,87,88,24.4,"lid",True)
cyl("lid centre","printed",A,A,80,89,22,"lid",True,hole=7)
for s,sg in (("l",-1),("r",1)):
    pbox(f"lid ear {s}",*sorted((sg*10,sg*22)),-8,8,80,88,"lid")
    pbox(f"lid post {s}",*sorted((sg*15.5,sg*22)),-8,8,71,80,"lid")
    pbox(f"lid side web {s}",*sorted((sg*11.5,sg*13.5)),8,18,80,88,"lid")
for s_,sg in (("l",-1),("r",1)):   # tongue on each lid post, 2 deep into the fork deck (J3)
    pbox(f"lid tongue {s_}",*sorted((sg*16,sg*21)),4,8,69,71,"lid")
# ---- neck + steering gear
cyl("neck tube","printed",A,A,86,101,17,"neck",True,hole=7)
cyl("neck collar","printed",A,A,99,101,21,"neck",True,hole=17)
cyl("pod gear","gear",A,A,101,108,2*Rpod+2*mg,"neck",True,hole=7)
cyl("steering 6003","bearing",A,A,89,99,35,None,False,hole=17)
# ---- middle deck (z 90..100), walls, sensor posts
MD="middle deck"
cyl("deck bearing ring","printed",A,A,90,99,42,MD,hole=35)
cyl("deck bearing lip","printed",A,A,99,100,42,MD,hole=32)
sx,sy=SEN
cyl("deck sensor ring","printed",sx,sy,93,100,27,MD,hole=22)
cyl("deck sensor lip","printed",sx,sy,92,93,27,MD,hole=19)
h=A-18.5; H=A+18.5
box("deck outer x",  "printed",0,h,0,96,90,100,MD)
box("deck outer y",  "printed",h,96,0,h,90,100,MD)
box("deck inner x",  "printed",H,57,h,96,90,100,MD)
box("deck inner y",  "printed",57,96,h,56,90,100,MD)
box("deck mid","printed",h,H,H,sy-13,90,100,MD)
box("deck far","printed",h,H,sy+13,96,90,100,MD)
for n,z0,z1,t0 in (("low",90,103,96),("groove web",103,107,96),("high",107,125,96)):
    t=2 if n=="groove web" else 4
    box(f"wall x {n}","printed",96,96+t,0,56,z0,z1,MD)
    box(f"wall y {n}","printed",0,56,96,96+t,z0,z1,MD)
box("deck edge x","printed",96,100,56,57,90,100,MD)
BX=[(93,96,2,10),(93,96,44,52)]; BY=[(2,10,93,96),(47,55,93,96)]
for i,(x0,x1,y0,y1) in enumerate(BX): box(f"wall boss x{i}","printed",x0,x1,y0,y1,111,125,MD)
for i,(x0,x1,y0,y1) in enumerate(BY): box(f"wall boss y{i}","printed",x0,x1,y0,y1,111,125,MD)
POST=[(16,sy-15),(16,sy+18)]
for i,(x,y) in enumerate(POST): box(f"sensor post {i}","printed",x-4,x+4,y-4,y+4,100,113.6,MD)
# ---- sensor gear, magnet, board
cyl("sensor gear","gear",sx,sy,101,108,2*Rpod+2*mg,"sensor gear",hole=6)
cyl("sensor gear floor","gear",sx,sy,101,105.5,6,"sensor gear")
cyl("sensor gear collar","gear",sx,sy,100,101,11,"sensor gear")
cyl("sensor journal","gear",sx,sy,93,100,8,"sensor gear")
cyl("sensor 608","bearing",sx,sy,93,100,22,None,hole=8)
cyl("magnet","magnet",sx,sy,105.5,108,6)
cyl("AS5600 chip","sensor",sx,sy,109.5,112,6)
box("AS5600 board","sensor",sx-11.5,sx+11.5,sy-11.5,sy+11.5,112,113.6)
box("sensor plug","plug",sx-26.5,sx-11.5,sy-5,sy+5,108,113.6)
br="sensor bridge"
box("bridge plate","printed",sx-13,sx+16,sy-16,sy+16,113.6,120.6,br)
box("bridge stop lug 0","printed",sx+12.5,sx+16,sy-3,sy+3,108.4,113.6,br)
box("bridge stop lug 1","printed",sx-3,sx+3,sy+12.5,sy+16,108.4,113.6,br)
box("bridge arm low","printed",12,sx-13,sy-21,sy-11,113.6,120.6,br)
box("bridge arm high","printed",12,sx-13,sy+11,sy+20.5,113.6,120.6,br)
# ---- motor (under top deck), plugs
add("motor","motor","hex",(M,M,75),flats=38,len=100,rot=[0,0,15])
cyl("motor boss","shaft",M,M,125,131,22)
for s,o in (("power",-1),("encoder",1)):
    cx,cy=M+o*13.5*R2,M-o*13.5*R2
    box(f"motor {s} plug","plug",cx-5,cx+5,cy-5,cy+5,10,25)
add("motor stub shaft","shaft","hex",(M,M,134.5),flats=5,len=25)
# ---- top deck
TD="top deck"
cyl("top bearing ring","printed",A,A,124,132,27,TD,hole=22)
cyl("top bearing lip","printed",A,A,123,124,27,TD,hole=19)
cyl("central 608 top","bearing",A,A,124,131,22,hole=8)
def plate(n,x0,x1,y0,y1): box(n,"printed",x0,x1,y0,y1,125,132,TD)
plate("top corner",0,A-13,0,A-13)
plate("top west",0,A-13,A-13,100-3)
plate("top south",A-13,SX-30,0,A-13)
plate("top north",A-13,56,A+27,100)
plate("top east rim",96,100,0,56)
plate("top south-east",SX+14,96,0,14)
plate("top servo south",SX-30,SX+14,0,6)
box("motor mount","printed",56,100,56,100,125,132,TD)
box("top near bridge","printed",86,96,40,56,125,132,TD)
for i,(x0,x1,y0,y1) in enumerate(BX): box(f"top over boss x{i}","printed",93,100,y0,y1,125,132,TD)
box("top tongue x","printed",97,99,12,40,123,125,TD)    # 2 mm tongues into the wall tops (J3)
box("top tongue y","printed",14,42,97,99,123,125,TD)
# ---- servo (shaft down), gear
def srv(n,g,pp,qq,z0,z1,lp,wq,**k):
    x,y=diag(pp,qq); return add(n,g,"box",(x,y,(z0+z1)/2),size=[lp,wq,z1-z0],rot=[0,0,45],**k)
L,WS,off=40.7,20.0,10.0
body_c=p+off-L/2
srv("servo","servo",body_c,q,108.5,151.5,L,WS)
srv("servo ears far","shaft",body_c-L/2-3.4,q,118.5,121,6.8,WS)
srv("servo ears near","shaft",body_c+L/2+3.4,q,118.5,121,6.8,WS)
srv("servo lead plug","plug",body_c-L/2-7.5,q,143,149,15,8)
cyl("servo spline","shaft",SX,SY,103,108.5,6)
cyl("servo horn","shaft",SX,SY,104,106.5,20)
cyl("servo gear","gear",SX,SY,101,108,2*Rsrv+2*mg,"servo gear")
# ears hang on bosses of the top deck (ear holes 49.5 x 10 assumed)
EAR=[(body_c+s*(L/2+4.4), q+t*5) for s in (-1,1) for t in (-1,1)]
for s,n in ((-1,"far"),(1,"near")):
    srv(f"top servo boss {n}","printed",body_c+s*(L/2+4.2),q,121,125,8,WS,print_=TD)
    srv(f"top servo land {n}","printed",body_c+s*(L/2+4.2),q,125,132,8,WS,print_=TD)
# ---- pulleys and belt, central shaft
add("central shaft","shaft","hex",(A,A,106),flats=5,len=84)
for n,c,pr,z0 in (("central",(A,A),"shaft pulley",131),("motor",(M,M),"motor pulley",132.3)):
    x,y=c
    cyl(f"{n} pulley hub low","printed",x,y,z0,133,11,pr,hole=5.8)
    cyl(f"{n} pulley","gear",x,y,133,141,28,pr,hole=5.8)
    cyl(f"{n} pulley hub","printed",x,y,141,148,23,pr,hole=5.8)
cyl("central pulley journal","printed",A,A,124,131,8,"shaft pulley",hole=5.8)
for s,o in (("a",-1),("b",1)):
    d0=Cb/2
    x,y=diag(Cb/2, o*13.4)
    add(f"belt run {s}","belt","box",(x,y,137),size=[Cb,1.3,6],rot=[0,0,45])

byname={x["name"]:x for x in P}
def ok(a,b,why): byname[a].setdefault("ok_with",{})[b]=why
def of(pr): return [x["name"] for x in P if x["_print"]==pr]
# same printed part
for x in P:
    for y in P:
        if x is not y and x["_print"] and x["_print"]==y["_print"]: ok(x["name"],y["name"],"one printed part")
# real joints
J=lambda a,b,w:[ok(i,j,w) for i in a for j in b]
J(["crown teeth"],["crown pinion"],"gear mesh")
J(["central spur"],["side spur"],"gear mesh")
J(["pod gear"],["servo gear","sensor gear"],"gear mesh")
J(["axle"],of("fork"),"axle sits in hex holes of the fork cheeks")
J(["side shaft"],of("pinion")+of("side spur"),"hex shaft in hex bore")
J(["central shaft"],of("central spur")+of("shaft pulley"),"hex shaft in hex bore")
J(["motor stub shaft"],of("motor pulley"),"hex shaft in hex bore")
J(["motor stub shaft"],["motor boss","motor"],"stub in the motor's hex socket")
J(["motor stub shaft"],["motor mount"],"passes through the mount's boss hole")
J(["central journal"],["central 608 lower"],"journal in bearing bore")
J(["side spur lower journal"],["side 608 lower"],"journal in bearing bore")
J(["central spur hub"],["central 608 lower"],"hub rests on the inner ring")
J(["lid centre","neck collar"],["steering 6003"],"inner ring clamped between lid and collar")
J(["neck tube"],["steering 6003"],"neck fits the bearing bore")
J(["axle sleeve"],["wheel 608 -y","wheel 608 +y"],"sleeve fits the bearing bore")
J(["side spur journal"],["side 608 upper"],"journal in bearing bore")
J(["central pulley journal"],["central 608 top"],"journal in bearing bore")
J(["sensor journal"],["sensor 608"],"journal in bearing bore")
J(["motor boss"],["motor mount","motor"],"boss in the mount's hole")
J(["neck tube"],["lid centre"],"3 mm key of the neck in the lid")
J(["servo gear"],["servo horn","servo spline"],"horn let into the gear")
J(["servo spline"],["servo","servo horn"],"servo's own parts")
J(["servo"],["servo ears far","servo ears near"],"servo's own ears")
J(["belt run a","belt run b"],of("shaft pulley")+of("motor pulley"),"belt on pulley")
J(["magnet"],of("sensor gear"),"magnet glued in its pocket")

J(["lid tongue l","lid tongue r"],["fork boss l","fork boss r"],"tongue in its slot")
J(["top tongue x"],["wall x high"],"tongue in its slot"); J(["top tongue y"],["wall y high"],"tongue in its slot")
# ---- fasteners
FAST=[]; INS=[]
AX={"x":(1,0,0),"y":(0,1,0),"z":(0,0,1)}
def screw(label,kind,length,seat,axis,sgn,through,into=None,headless=False):
    """seat = point under the head, sgn = direction of the tip along axis"""
    i=len(FAST); FAST.append((label,kind))
    u=[c*sgn for c in AX[axis]]
    mid=[s+v*length/2 for s,v in zip(seat,u)]
    hm=[s-v*1.5 for s,v in zip(seat,u)]
    k={} if axis=="z" else {"axis":axis}
    a=add(f"screw {i}","fastener","cyl",mid,d=3,len=length,**k); h_=add(f"head {i}","fastener","cyl",hm,d=5.5,len=3,**k)
    a["_st"]=h_["_st"]=None
    for n in (a,h_):
        byname[n["name"]]=n
        if label.startswith(("pod:",)): n["steers"]=True
    ok(a["name"],h_["name"],"one screw")
    for t in through: ok(a["name"],t,"screw passes through or threads in"); ok(h_["name"],t,"head sits in its counterbore")
    if into:
        tip=[s+v*length for s,v in zip(seat,u)]
        im=[m+v*5.7/2 for m,v in zip(into,u)]
        ins=add(f"insert {len(INS)}","fastener","tube",im,d=4.6,len=5.7,hole=3,**k); INS.append(label)
        byname[ins["name"]]=ins
        if label.startswith("pod:"): ins["steers"]=True
        for t in through+[a["name"]]: ok(ins["name"],t,"heat-set insert")
fork=of("fork"); lid=of("lid"); neck=of("neck")
for i,ang in enumerate((90,210,330)):
    x,y=A+6.1*math.cos(math.radians(ang)),A+6.1*math.sin(math.radians(ang))
    screw("pod: neck to lid","M3x20-SHCS",20,(x,y,105),"z",-1,neck+lid,(x,y,89))
for s in (-1,1):
    screw("pod: lid to fork","M3x18-SHCS",18,(A+s*18.8,A,85),"z",-1,lid+fork,(A+s*18.8,A,71))
screw("pod: axle set screw","M3x8-SHCS",8,(A+10.5,A+21.5,zA),"x",-1,fork+["axle"],(A+9,A+21.5,zA))
for n,c,pr in (("central","shaft pulley",0),("motor","motor pulley",0)):
    cx,cy=(A,A) if n=="central" else (M,M)
    sh="central shaft" if n=="central" else "motor stub shaft"
    screw(f"{n} pulley set screw","M3x6-SHCS",6,(cx-8.5,cy,144.5),"x",1,of(c)+[sh],(cx-8.7,cy,144.5))
for deg in (45,225):
    ang=math.radians(deg)
    x,y=M+16*math.cos(ang),M+16*math.sin(ang)
    screw("motor face","M3x8-SHCS",8,(x,y,128),"z",-1,["motor mount","motor","motor boss"])
for (x0,x1,y0,y1) in BX+BY:
    x,y=(x0+x1)/2+ (2 if x0==93 and x1==96 else 0),(y0+y1)/2+(2 if y0==93 else 0)
    screw("top deck to walls","M3x8-SHCS",8,(x,y,129),"z",-1,of(TD)+of(MD),(x,y,125))
for pp,qq in EAR:
    x,y=diag(pp,qq)
    screw("servo to top deck","M3x8-SHCS",8,(x,y,118.5),"z",1,of(TD)+["servo ears far","servo ears near"],(x,y,121))
for x,y in POST:
    screw("sensor bridge","M3x8-SHCS",8,(x,y,117.6),"z",-1,of(br)+of(MD),(x,y,113.6))
for s in (-1,1):
    screw("sensor board","M3x6-SHCS",6,(sx+9*s,sy+9*s,112),"z",1,of(br)+["AS5600 board"],(sx+9*s,sy+9*s,113.6))
for n,(x,y,z,ax) in enumerate([(100,6,95,"x"),(100,48,95,"x"),(100,48,115,"x"),(6,100,95,"y"),(51,100,95,"y"),(51,100,115,"y")]):
    seat=[x,y,z]; i_=0 if ax=="x" else 1
    seat[i_]+=4                      # head in the frame, outside the module
    into=[x,y,z]
    tip=8
    u=(-1,0,0) if ax=="x" else (0,-1,0)
    # frame screw lives in the frame: only the insert is modelled here
    ins=add(f"insert frame {n}","fastener","tube",[c+v*2.85 for c,v in zip(into,u)],d=4.6,len=5.7,hole=3,axis=ax); INS.append("frame joint")
    byname[ins["name"]]=ins
    for t in of(MD): ok(ins["name"],t,"heat-set insert")

# ---- pieces
import collections
def vol(x):
    if x["shape"]=="box": return math.prod(x["size"])
    if x["shape"]=="hex": return 0.866*x["flats"]**2*x["len"]
    return math.pi/4*(x["d"]**2-x.get("hole",0)**2)*x["len"]
printed=["wheel","sleeve","fork","lid","neck","pinion","side spur","central spur","middle deck","top deck","sensor bridge","sensor gear","servo gear","shaft pulley","motor pulley"]
pieces=[]
for pr in printed:
    v=sum(vol(x) for x in P if x["_print"]==pr)
    g=round(v/1000*1.27*(0.75 if v<30000 else 0.5))
    pieces.append(C(what=pr+" (PETG)",kind="printed",qty=1,grams=max(g,1)))
pieces.append(C(what="tread (TPU)",kind="printed",qty=1,grams=round(math.pi*D*2.5*W/1000*1.2)))
B=lambda w,part,q_,kind="bought":pieces.append(C(what=w,kind=kind,part=part,qty=q_))
B("drive motor with one 5:1 cartridge","REV-41-1600",1); B("steering servo with horn and screws","MG995-360",1)
B("angle sensor board","AS5600-board-23x23",1); B("magnet 6 x 2.5 diametric","magnet-6x2.5",1)
B("608 bearing","608-2RS",7); B("6003 bearing","6003-2RS",1); B("GT2 200 belt","GT2-200-6",1)
B("5 hex shaft 90 mm (cut to 84, and to 40 + 40)","REV-41-1348",2)
B("sensor cable (cut REV cable, soldered)","REV-cables",1)
cnt=collections.Counter(k for _,k in FAST); cnt["M3x10-SHCS"]+=6
for k,n in sorted(cnt.items()): B(k,k,n,"fastener")
B("M3 washer (servo ears)","M3-washer",4,"fastener")
B("M3 heat-set insert","M3x5.7-insert",len(INS),"insert")

# ---- steps
S=[]
def st(*a): S.extend(a)
def sc(label):
    for i,(l,k) in enumerate([f for f in FAST if f[0]==label]): st(f"drive {k} {i+1}: {label}")
st("cut hex bar 1 to 84 mm (central shaft)","cut 40 mm from hex bar 2 (side shaft)","cut 40 mm from hex bar 2 (axle)","cut 25 mm of the motor kit's hex shaft (motor stub)",
   "solder the cut REV cable to the AS5600 board","glue the magnet into the sensor gear (check by compass)","press the TPU tread on the wheel core")
ci=collections.Counter(INS)
for k,n in ci.items():
    for i in range(n): st(f"set heat-set insert {i+1}: {k}")
st("press the -y 608 into the wheel","press the +y 608 into the wheel","push the axle sleeve through both 608s, flange on the crown side",
   "press the centre 608 into the fork from above","press the side 608 into the fork from above",
   "lift the wheel into the fork from below","push the axle in from +y through cheek and sleeve"); sc("pod: axle set screw")
st("slide the crown pinion onto the shelf from +y, into the crown teeth","set the side spur (lower journal into the side 608)","drop the side shaft through spur into pinion",
   "set the central spur (journal into the centre 608)","press the upper side 608 into the lid","lower the lid onto the fork"); sc("pod: lid to fork")
st("press the sensor 608 into the middle deck from above","drop the sensor gear into it","press the 6003 up into the middle deck from below",
   "put the neck down through the 6003, meshing the pod gear with the sensor gear","hold the pod under the deck and seat the neck's flats in the lid"); sc("pod: neck to lid")
st("fix the AS5600 board under the sensor bridge"); sc("sensor board"); st("set the bridge on the posts"); sc("sensor bridge")
st("screw the servo horn into the servo gear with the servo's own screws","fit the gear on the spline with the servo's centre screw","press the top 608 into the top deck")
for i in range(4): st(f"hang the servo under the top deck: washer {i+1}")
sc("servo to top deck")
st("push the motor stub shaft into the motor","hang the motor under the top deck"); sc("motor face")
st("slide the central shaft down through the neck into the central spur","lower the top deck onto the walls, servo gear meshing the pod gear"); sc("top deck to walls")
st("fit the shaft pulley","fit the motor pulley","put the 200 belt on both pulleys"); sc("central pulley set screw"); sc("motor pulley set screw")
st("push the motor outward in its slots to tension the belt, tighten the motor screws","plug in the motor power and encoder cables","plug in the servo lead","plug in the sensor cable")
for i in range(6): st(f"drive frame screw {i+1}: M3x10 from the frame into the module")
for x in P: x.pop("_print",None); x.pop("_st",None)
design=C(layout="top-belt-crown",wheel=C(d=D,width=W),axis=[A,A],cartridges=[5.23],
 drive=[C(what="200 GT2 belt 40:40",ratio=1,side="before"),C(what=f"spur gears {T1}:{T2} module {ms:.3f}",ratio=T2/T1,side="after"),C(what=f"crown {Zc} and pinion {Zp} module {mc}",ratio=Zc/Zp,side="after")],
 steer=[C(what=f"servo gear {Tsrv}T to pod gear {Tpod}T module {mg}",ratio=Tsrv/Tpod,radius=Rpod,play=0.2)],
 sensor=C(wheel_turns=1,centring=0.25,stages=[C(what="pod gear to sensor gear 1:1",ratio=1,radius=Rpod,play=0.2)]),
 belts=[C(length=200,teeth=[BT,BT],centre=Cb)],parts=P,pieces=pieces,steps=S)
(OUT/"design.json").write_text(json.dumps(design,indent=1)+"\n")
print("ys",ys,"ms",round(ms,3),"M",round(M,2),"servo",round(SX,2),round(SY,2),"inserts",len(INS),"screws",len(FAST)+6)
