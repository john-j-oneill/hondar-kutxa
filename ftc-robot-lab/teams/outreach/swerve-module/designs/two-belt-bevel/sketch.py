import json, math, sys
sys.path.insert(0, __file__.rsplit('/teams/',1)[0]+'/games/swerve-module')
from pathlib import Path
F=str(Path(__file__).resolve().parent)+'/'
d=json.load(open(F+'design.json')); P=d['parts']; A=d['axis'][0]
S=5.0
col={'motor':'#8a8f98','motor_boss':'#8a8f98','servo':'#3b6fb6','servo_ear':'#3b6fb6','servo_spline':'#3b6fb6','sensor':'#1a7f37','magnet':'#c22','wheel':'#444','bearing':'#e8a33d','shaft':'#111','gear':'#7b4fb0','belt':'#d4483b','printed':'#bfd3c1','plug':'#ddd','fastener':'#999'}
def ext(p):
    at=p['at']
    if p['shape']=='box': h=[v/2 for v in p['size']]
    elif p['shape']=='hex':
        a=p.get('axis','z'); r=p['flats']/math.sqrt(3); h=[r,r,r]; h['xyz'.index(a)]=p['len']/2
        if p['group']=='motor': h=[21.19,21.19,p['len']/2]
    else:
        a=p.get('axis','z'); h=[p['d']/2]*3; h['xyz'.index(a)]=p['len']/2
    return at,h
def shape(p,i,j,X,Y):
    at,h=ext(p); g=p['group']
    fill=col.get(g,'#ccc'); style=f'fill="{fill}" fill-opacity="{0.15 if g=="wheel" else 0.65}" stroke="#222" stroke-width="0.6"'
    ax=p.get('axis','z')
    if p['shape'] in('cyl','tube') and 'xyz'[3-i-j]==ax:
        return f'<circle cx="{X(at[i])}" cy="{Y(at[j])}" r="{p["d"]/2*S}" {style}/>'
    if p['shape']=='box' and p.get('rot'):
        rot=p['rot']
        ang=rot[1] if (i,j)==(0,2) else (-rot[2] if (i,j)==(0,1) else 0)
        return f'<rect x="{X(at[i]-h[i])}" y="{Y(at[j]+h[j])}" width="{2*h[i]*S}" height="{2*h[j]*S}" transform="rotate({ang} {X(at[i])} {Y(at[j])})" {style}/>'
    return f'<rect x="{X(at[i]-h[i])}" y="{Y(at[j]+h[j])}" width="{2*h[i]*S}" height="{2*h[j]*S}" {style}/>'
W,H=1500,1000
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="14"><rect width="{W}" height="{H}" fill="white"/>']
# section: y-z plane through the steering axis (x = A), wheel pointing along x
X1=lambda y:110+y*S; Y1=lambda z:880-z*S
o.append('<text x="40" y="30" font-size="18">Section through the steering axis, seen along x (y into robot, z up), mm</text>')
for p in P:
    at,h=ext(p)
    cut = abs(at[0]-A)<=h[0]+0.1 or p['group'] in ('belt','gear') and p.get('steers')
    if cut: o.append(shape(p,1,2,X1,Y1))
o.append(f'<line x1="{X1(-8)}" y1="{Y1(0)}" x2="{X1(105)}" y2="{Y1(0)}" stroke="#000"/><line x1="{X1(A)}" y1="{Y1(-3)}" x2="{X1(A)}" y2="{Y1(160)}" stroke="#000" stroke-dasharray="8 4 2 4"/>')
o.append(f'<line x1="{X1(0)}" y1="{Y1(0)}" x2="{X1(0)}" y2="{Y1(155)}" stroke="#888" stroke-dasharray="4 4"/><line x1="{X1(100)}" y1="{Y1(0)}" x2="{X1(100)}" y2="{Y1(155)}" stroke="#888" stroke-dasharray="4 4"/>')
def lab(x,y,t,tx,ty):
    return f'<line x1="{x}" y1="{y}" x2="{tx-4}" y2="{ty-5}" stroke="#555" stroke-width="0.7"/><text x="{tx}" y="{ty}">{t}</text>'
for y,z,t,tz in [(A,149,'top belt, 40T centre pulley',157),(A,138.5,'608 in deck',144),(A,130,'32T steering pulley, clamps the 6003',132),(A+17,124.5,'top ring holds 6003 and sensor 608',121),(A+14,118,'6003 neck bearing',110),(A+10,109.5,'30T sensor gear on turntable',99),(A+30,104,'disc r 35.7, 0.25 gap',88),(A,92,'12T pinion (bevel)',77),(A+9,70,'20T crown on cross spool',66),(A+26,58,'M3x50 tie (beside the section)',55),(A+18,45,'pod belt 160, 22:44',44),(A+17,28,'608 inside the 44T pulley',33),(A-9,30,'5 hex dead axle, 608, sleeve',22)]:
    o.append(lab(X1(y),Y1(z),f'{t} (z {z:g})',X1(108),Y1(tz)))
o.append(f'<text x="{X1(0)}" y="915">outer edge y=0 ... 100 mm square ... y=100; axis at {A:g}; wheel dia {d["wheel"]["d"]}; floor z=0; top z=152</text>')
# top view
X2=lambda x:900+x*S; Y2=lambda y:620-y*S
o.append('<text x="900" y="30" font-size="18">Top view (printed decks left out), mm</text>')
for p in sorted(P,key=lambda p:p['at'][2]):
    if p['group'] in('printed','fastener','plug'): continue
    o.append(shape(p,0,1,X2,Y2))
o.append(f'<rect x="{X2(0)}" y="{Y2(100)}" width="{100*S}" height="{100*S}" fill="none" stroke="#000" stroke-dasharray="6 4"/><circle cx="{X2(A)}" cy="{Y2(A)}" r="{math.hypot(60,25)/2*S}" fill="none" stroke="#444" stroke-dasharray="3 3"/><circle cx="{X2(A)}" cy="{Y2(A)}" r="3"/>')
M=next(p for p in P if p['name']=='motor')['at'][0]
for x,y,t,lx,ly in [(M,M,'motor (shaft up)',1300,75),(83,20,'servo MG995',1310,668),(A,A+30,'AS5600 on 30T follower',900,75),(A,A-30,'wheel sweep r 32.5',900,668),(62,A,'steering belt',1100,668),(58,66,'top belt',1140,75)]:
    o.append(lab(X2(x),Y2(y),t,lx,ly))
o.append(f'<text x="900" y="705">origin (0,0) = robot outer corner, bottom left; square 100 x 100</text>')
o.append('<text x="900" y="740">orange bearing, purple gear/pulley, red belt, blue servo, grey motor, green sensor board</text></svg>')
open(F+'sketch.svg','w').write(''.join(o))
