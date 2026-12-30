import json, math
O="/home/user/hondar-kutxa/ftc-robot-lab/teams/outreach/swerve-module/designs/motor-on-axis/"
c=json.load(open(O+"design.json")); A=c["axis"][0]; P=c["parts"]
col={"motor":"#c0c0c0","servo":"#7aa7e0","sensor":"#2e8b57","magnet":"#d02020","wheel":"#555555","bearing":"#f0a030","shaft":"#202080","gear":"#e5d040","belt":"#888","printed":"#cfe8cf","plug":"#e6b0e6","fastener":"#999999"}
S=3.6; W=int(2*130*S+80); H=int(270*S)
def bb(p):
    x,y,z=p["at"]
    if p["shape"]=="box": sx,sy,sz=p["size"]
    elif p["shape"]=="hex": sx=p["flats"]*(1.1547 if p.get("axis","z")=="z" else 1); sy=p["flats"]; sz=p["len"]; 
    else: sx=sy=p["d"]; sz=p["len"]
    if p["shape"]!="box":
        ax=p.get("axis","z")
        if ax=="y": sx,sy,sz=sx,p["len"],p.get("d",p.get("flats"))
        if ax=="x": sx,sy,sz=p["len"],sy,p.get("d",p.get("flats"))
    return x-sx/2,x+sx/2,y-sy/2,y+sy/2,z-sz/2,z+sz/2
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="12"><rect width="100%" height="100%" fill="white"/>']
def rect(x,y,w,h,f,op=0.85,stroke="#333",sw=0.6,dash=""):
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}" {dash}/>')
# side: section in the plane y = x_axis (through the steering axis), seen from the robot's outer edge y=0; horizontal = y (axle), so the crown side shows
X0,Z0=60,H-60
def sx(v): return X0+v*S
def sz(v): return Z0-v*S
def cuts(p):
    x0,x1,*_=bb(p)
    if p["name"].startswith(("motor","servo case","servo pinion","neck","side","crown","axis","wheel","axle","drive","bearing","deck:ring","deck:lip","inner")): return x0<A+8 and x1>A-8
    return x0<=A+0.3 and x1>=A-0.3 or p["name"].startswith("fork+") and x0<A+10
for p in P:
    x0,x1,y0,y1,z0,z1=bb(p)
    xc=(x0+x1)/2
    if not cuts(p): continue
    if p["shape"]=="tube" and p.get("axis","z")=="z":
        yc=p["at"][1]; R=p["d"]/2; r=p["hole"]/2
        for a,b in ((yc-R,yc-r),(yc+r,yc+R)): rect(sx(a),sz(z1),(b-a)*S,(z1-z0)*S,col[p["group"]])
    else: rect(sx(y0),sz(z1),(y1-y0)*S,(z1-z0)*S,col[p["group"]],0.8 if p["group"]!="motor" else 0.5)
o.append(f'<line x1="{sx(A)}" x2="{sx(A)}" y1="{sz(235)}" y2="{sz(-2)}" stroke="red" stroke-dasharray="10 4 2 4"/>')
o.append(f'<line x1="{sx(-5)}" x2="{sx(110)}" y1="{sz(0)}" y2="{sz(0)}" stroke="black" stroke-width="2"/>')
for v in (0,82.5): o.append(f'<line x1="{sx(v)}" x2="{sx(v)}" y1="{sz(240)}" y2="{sz(0)}" stroke="#777" stroke-dasharray="4 4"/>')
def label(px,py,tx,ty,t):
    o.append(f'<line x1="{px}" y1="{py}" x2="{tx}" y2="{ty-4}" stroke="#000" stroke-width="0.5"/><text x="{tx}" y="{ty}">{t}</text>')
lx=sx(68)
for (py,pz,ty,t) in [(A,230,229,"top 230 (motor plug)"),(A+8,170,175,"HD Hex, 4:1 cartridge, shaft down"),(A+2,115,134,"motor face 115, top plate"),
        (A+14,104,121,"neck gear 22T, wedge screw"),(A+12,96,108,"two 6003 in the deck"),(A+8,81,95,"one-piece cap + neck, root in a loose collar"),
        (A+28,71,82,"cap: 608s over the m1 24:24 spurs"),(A+31,58,62,"side shaft, third 608"),(A+29,47,49,"12T pinion on 28T crown, floor under it"),
        (A+30,36,37,"+y struts (fork half)"),(A+10,25,25,"wheel 60 x 25"),(A+17,30,13,"dead axle, two 608 in wheel")]:
    label(sx(py),sz(pz),lx+40,sz(ty),t)
o.append(f'<text x="{sx(0)}" y="{H-25}">SIDE: section through the steering axis (red), looking along x. Dashed: 82.5 mm square. Floor at 0.</text>')
# top view
TX,TY=W//2+90, 100+100*S
def tx(v): return TX+v*S
def ty(v): return TY-v*S
order=[p for p in P if p["group"] not in ("fastener",)]
for p in sorted(order,key=lambda p:bb(p)[5]):
    n=p["name"]
    if n.startswith(("deck:","fork","bearing","inner","top:","cap:","neck collar")): continue
    x0,x1,y0,y1,z0,z1=bb(p)
    f=col[p["group"]]
    if p["shape"] in ("cyl","tube") and p.get("axis","z")=="z": o.append(f'<circle cx="{tx((x0+x1)/2)}" cy="{ty((y0+y1)/2)}" r="{p["d"]/2*S}" fill="{f}" fill-opacity="0.35" stroke="#333"/>')
    elif p["shape"]=="hex" and p.get("axis","z")=="z":
        R=p["flats"]/math.sqrt(3); pts=" ".join(f"{tx(A+R*math.cos(math.radians(60*i))):.1f},{ty(A+R*math.sin(math.radians(60*i))):.1f}" for i in range(6))
        o.append(f'<polygon points="{pts}" fill="{f}" fill-opacity="0.5" stroke="#333"/>')
    elif p.get("rot"):
        cx,cy=p["at"][:2]; a=math.radians(p["rot"][2]); w,h=p["size"][0]/2,p["size"][1]/2
        pts=" ".join(f"{tx(cx+i*w*math.cos(a)-j*h*math.sin(a)):.1f},{ty(cy+i*w*math.sin(a)+j*h*math.cos(a)):.1f}" for i,j in ((-1,-1),(1,-1),(1,1),(-1,1)))
        o.append(f'<polygon points="{pts}" fill="{f}" fill-opacity="0.3" stroke="#333"/>')
    else: rect(tx(x0),ty(y1),(x1-x0)*S,(y1-y0)*S,f,0.3)
rect(tx(0),ty(82.5),82.5*S,82.5*S,"none",1,"#000",1.5,'stroke-dasharray="6 4"')
o.append(f'<circle cx="{tx(A)}" cy="{ty(A)}" r="{math.hypot(60,25)/2*S}" fill="none" stroke="red" stroke-dasharray="4 3"/>')
o.append(f'<text x="{tx(0)}" y="{ty(0)+18}">outer corner (0,0); red circle: wheel sweep r 32.5</text>')
for (px,py,qx,qy,t) in [(A,A,-2,96,"motor on the steering axis"),(52,66,40,103,"servo, shaft down"),(64,18,55,-12,"sensor gear, AS5600 above"),(7.5,75,-2,89,"3 standoffs")]:
    o.append(f'<line x1="{tx(px)}" y1="{ty(py)}" x2="{tx(qx)+10}" y2="{ty(qy)}" stroke="#000" stroke-width="0.5"/><text x="{tx(qx)}" y="{ty(qy)}">{t}</text>')
o.append(f'<text x="{tx(0)}" y="{ty(-22)}">TOP: deck, top plate and fork left out. Same scale as the side view.</text>')
o.append("</svg>")
open(O+"sketch.svg","w").write("".join(o))
