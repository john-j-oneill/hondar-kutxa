import json, math, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Circle
import sys
from pathlib import Path
F=str(Path(__file__).resolve().parent)+"/"
c=json.load(open(F+"design.json")); A=c["axis"][0]
COL=dict(printed="#e8b04a",gear="#d9772b",bearing="#3f7fbf",shaft="#555555",motor="#8a8a8a",servo="#2f8f5b",sensor="#8e44ad",magnet="#c0392b",wheel="#303030",belt="#111111",plug="#f2a0a0",fastener="#222222")
def rect(p):  # y0,y1,z0,z1 extents and x0,x1
    x,y,z=p["at"]; ax=p.get("axis","z")
    if p["shape"]=="box":
        sx,sy,sz=p["size"]; a=math.radians(p.get("rot",[0,0,0])[2])
        hx=abs(sx*math.cos(a))/2+abs(sy*math.sin(a))/2; hy=abs(sx*math.sin(a))/2+abs(sy*math.cos(a))/2; hz=sz/2
    elif p["shape"]=="hex":
        r=p["flats"]/2; L=p["len"]/2
        hx,hy,hz=(r*1.1,r*1.1,L) if ax=="z" else (r*1.1,L,r)
    else:
        r=p["d"]/2; L=p["len"]/2
        hx,hy,hz={"z":(r,r,L),"y":(r,L,r),"x":(L,r,r)}[ax]
    return x-hx,x+hx,y-hy,y+hy,z-hz,z+hz
def section(p):
    x0,x1,y0,y1,z0,z1=rect(p); x,y,z=p["at"]; ax=p.get("axis","z")
    if not x0<=A<=x1: return []
    if p["shape"] in ("cyl","tube") and ax in "zy":
        dx=A-x; R=p["d"]/2; h=p.get("hole",0)/2
        o=math.sqrt(max(R*R-dx*dx,0)); i=math.sqrt(max(h*h-dx*dx,0))
        spans=[(-o,o)] if i==0 else [(-o,-i),(i,o)]
        if ax=="z": return [(y+a,y+b,z0,z1) for a,b in spans]
        return [(y0,y1,z+a,z+b) for a,b in spans]
    return [(y0,y1,z0,z1)]
fig,(s,t)=plt.subplots(1,2,figsize=(17,9),gridspec_kw=dict(width_ratios=[1.35,1.25]),facecolor="white")
# side view: cut at x = axis; parts beyond the cut are dotted outlines
for p in c["parts"]:
    g=p["group"]; n=p["name"]
    if g=="fastener": continue
    sec=section(p)
    for y0,y1,z0,z1 in sec:
        s.add_patch(Rectangle((y0,z0),y1-y0,z1-z0,fc=COL[g],ec="black",lw=.4,alpha=.85,zorder=2 if g in("printed","motor") else 3))
    if not sec and g in("motor","servo","plug","sensor","wall") or n in("servo gear","motor pulley","motor pulley hub","motor stub shaft","sensor gear","motor boss"):
        x0,x1,y0,y1,z0,z1=rect(p)
        s.add_patch(Rectangle((y0,z0),y1-y0,z1-z0,fill=False,ec=COL[g],ls="--",lw=1.2,zorder=5))
s.axhline(0,color="black",lw=1.5); s.add_patch(Rectangle((0,0),100,150,fill=False,ec="red",ls=":",lw=1))
s.plot([A,A],[-4,160],color="red",lw=.7,ls="-.")
s.plot([78.2,78.2,A,A,A+23.4,A+23.4,A+15],[60,137,137,75.5,75.5,49,36],color="#0044ff",ls="--",lw=1.6,zorder=8)
def lab(ax,txt,xy,xt): ax.annotate(txt,xy=xy,xytext=xt,fontsize=8.5,arrowprops=dict(arrowstyle="-",lw=.6),va="center",zorder=10,bbox=dict(fc="white",ec="none",pad=.5))
for txt,xy,z in [("guard: holds shaft and pulleys down",(A-12,145),163),("shaft pulley 40T",(A-12,137),151),("top 608 and top deck",(A-9,128),139),
    ("pod gear 17T on the neck",(A-14,106),122),("6003, lipped both sides",(A-15,95),106),("lid side pads, 0.1 under the deck",(A-27,86),89),("spur gears 20T : 18T",(A-10,75),73),
    ("lower 608s in fork deck",(A-9,67),57),("crown wheel 24T on tyre face",(A+14,48),40),("wheel 62 x 25, two 608",(A-8,26),26),("fork cheek, 5 hex axle",(A-18,31),12)]:
    lab(s,txt,xy,(-82,z))
for txt,xy,z in [("servo, shaft down (behind)",(30,145),163),("200 GT2 belt",(56,137),151),("servo gear 19T (behind)",(45,106),126),("AS5600 board under top deck (behind)",(80,115),110),
    ("motor, shaft up (behind)",(90,66),82),("side shaft and 12T pinion",(A+27,49),62),("motor plugs, 15 mm",(88,17),17)]:
    lab(s,txt,xy,(112,z))
s.set_xlim(-84,180); s.set_ylim(-8,172); s.set_aspect("equal"); s.set_title("Side view: cut through the steering axis (x = 35.75). Heights in mm; dashed blue = drive path",fontsize=10)
s.set_xlabel("y from the robot's outer edge, mm"); s.set_ylabel("height, mm")
# top view
for p in sorted(c["parts"],key=lambda p:rect(p)[5]):
    g=p["group"]; n=p["name"]
    if g=="fastener" or n.startswith(("deck","wall","top ","guard","lid","neck","board","sensor stop")): continue
    x,y,z=p["at"]; ax=p.get("axis","z"); kw=dict(fc=COL[g],ec="black",lw=.5,alpha=.35 if g in("printed","gear") else .55)
    if p["shape"]=="box" and p.get("rot"):
        sx,sy,_=p["size"]; a=math.radians(p["rot"][2]); ca,sa=math.cos(a),math.sin(a)
        t.add_patch(Polygon([(x+u*ca-v*sa,y+u*sa+v*ca) for u,v in ((-sx/2,-sy/2),(sx/2,-sy/2),(sx/2,sy/2),(-sx/2,sy/2))],**kw))
    elif p["shape"]=="hex" and ax=="z":
        R=p["flats"]/math.sqrt(3); r0=p.get("rot",[0,0,0])[2]
        t.add_patch(Polygon([(x+R*math.cos(math.radians(r0+60*i)),y+R*math.sin(math.radians(r0+60*i))) for i in range(6)],**kw))
    elif p["shape"] in("cyl","tube") and ax=="z": t.add_patch(Circle((x,y),p["d"]/2,**kw))
    else:
        x0,x1,y0,y1,_,_=rect(p); t.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,**kw))
t.add_patch(Rectangle((0,0),100,100,fill=False,ec="red",lw=1.4))
t.add_patch(Circle((A,A),math.hypot(62,25)/2,fill=False,ec="black",ls=":",lw=1))
t.add_patch(Circle((A,A),35.75,fill=False,ec="red",ls=":",lw=.8))
for x0,y0,w,h in ((97,0,3,56),(0,97,56,3)): t.add_patch(Rectangle((x0,y0),w,h,fc=COL["printed"],ec="black",lw=.5))
t.plot([78.2,A,A],[78.2,A,A+23.4],color="#0044ff",ls="--",lw=1.6)
t.plot(A,A,"r+",ms=12)
for txt,xy,pos in [("motor",(88,88),(118,96)),("40T pulleys and belt",(62,58),(118,78)),("sensor plug",(15,70),(-55,84)),("sensor board",(28,77),(-55,100)),
    ("servo, above the pod",(62,22),(118,30)),("servo gear",(85,36),(118,52)),("wheel sweep r 33.4",(12,22),(-55,14)),("pod reach",(3,40),(-55,42)),("steering axis",(A,A),(-55,64)),("servo lead plug",(40,8),(118,4)),("wall to frame",(98,10),(118,16)),("wall to frame",(8,99),(-55,116))]:
    lab(t,txt,xy,pos)
t.set_xlim(-58,165); t.set_ylim(-10,125); t.set_aspect("equal"); t.set_title("Top view (100 x 100 square, robot corner at 0,0). Decks left out",fontsize=10)
t.set_xlabel("x, mm"); t.set_ylabel("y, mm")
plt.tight_layout(); plt.savefig(F+"sketch.svg",facecolor="white"); plt.savefig((sys.argv[1] if len(sys.argv)>1 else "/tmp/sketch.png"),dpi=120,facecolor="white")
