import json, math, sys
sys.path.insert(0, '/home/user/hondar-kutxa/ftc-robot-lab/games/swerve-module')
from check_design import solid, belt_centre
OUT = '/home/user/hondar-kutxa/ftc-robot-lab/teams/outreach/swerve-module/designs/two-belt-bevel/design.json'

# ---------- main sizes ----------
D, W = 60, 25                       # wheel
A = 36.0                            # steering axis from both outer edges
CART = 2.897                        # 3:1 cartridge (84/29)
T_top = (40, 40)                    # motor, centre pulley on 200 belt
BEV = (12, 20); MOD = 1.5           # bevel teeth
T_pod = (20, 40)                    # cross shaft, wheel (160 belt)
T_st = (30, 26)                     # servo, pod (160 belt)
pr = lambda t: t / math.pi          # GT2 pitch radius
c_top = belt_centre(200, *T_top); c_pod = belt_centre(160, *T_pod); c_st = belt_centre(160, *T_st)
zw = D / 2
zc = zw + c_pod                     # cross shaft height
rp, rg = MOD * BEV[0] / 2, MOD * BEV[1] / 2
M = A + c_top / math.sqrt(2)        # motor axis, x = y
XS = A + c_st                       # servo shaft x
FY = A + 30                         # sensor follower y
P = []

def add(name, group, shape, at, piece=None, steers=False, ok=None, **kw):
    p = dict(name=name, group=group, shape=shape, at=[round(v, 3) for v in at], **kw)
    if steers: p['steers'] = True
    if ok: p['ok_with'] = dict(ok)
    p['_piece'] = piece
    P.append(p)
    return p

def box(name, x, y, z, group='printed', **kw):
    add(name, group, 'box', [sum(x)/2, sum(y)/2, sum(z)/2], size=[round(x[1]-x[0], 3), round(y[1]-y[0], 3), round(z[1]-z[0], 3)], **kw)

def cyl(name, c, d, a, b, axis='z', hole=None, group='printed', **kw):
    """cylinder/tube along axis from a to b; c = the two other coords"""
    m = (a + b) / 2
    at = {'x': [m, c[0], c[1]], 'y': [c[0], m, c[1]], 'z': [c[0], c[1], m]}[axis]
    kw.update(d=round(d, 3), len=round(b - a, 3), axis=axis)
    if hole: add(name, group, 'tube', at, hole=round(hole, 3), **kw)
    else: add(name, group, 'cyl', at, **kw)

def tiles(rect, cuts):
    xs = sorted({rect[0], rect[1], *[v for c in cuts for v in c[:2] if rect[0] < v < rect[1]]})
    ys = sorted({rect[2], rect[3], *[v for c in cuts for v in c[2:] if rect[2] < v < rect[3]]})
    cells = []
    for j in range(len(ys)-1):
        run = None
        for i in range(len(xs)-1):
            x, y = (xs[i]+xs[i+1])/2, (ys[j]+ys[j+1])/2
            if not any(c[0] < x < c[1] and c[2] < y < c[3] for c in cuts):
                if run and run[1] == xs[i]: run[1] = xs[i+1]
                else:
                    run = [xs[i], xs[i+1], ys[j], ys[j+1]]; cells.append(run)
    return cells

def plate(prefix, piece, rect, z, cuts, **kw):
    for i, (x0, x1, y0, y1) in enumerate(tiles(rect, cuts)):
        box(f'{prefix} {i}', (x0, x1), (y0, y1), z, piece=piece, **kw)

def sq(x, y, h): return (x-h, x+h, y-h, y+h)

# ---------- wheel, axle ----------
ya, yb = A - W/2, A + W/2
steer = dict(steers=True)
cyl('wheel', (A, zw), D, ya, yb, 'y', hole=22, group='wheel', piece='wheel', **steer)
cyl('wheel web', (A, zw), 22, ya+7, yb-7, 'y', hole=18, piece='wheel', ok={'wheel': 'one print'}, **steer)
cyl('wheel pulley 40T', (A, zw), 28, yb, A+21, 'y', hole=16, group='gear', piece='wheel', ok={'wheel': 'one print', 'pod belt +': 'belt on pulley', 'pod belt -': 'belt on pulley'}, **steer)
cyl('608 wheel A', (A, zw), 22, ya, ya+7, 'y', hole=8, group='bearing', piece=None, **steer)
cyl('608 wheel B', (A, zw), 22, yb-7, yb, 'y', hole=8, group='bearing', **steer)
cyl('axle sleeve', (A, zw), 8, ya, yb, 'y', hole=5.8, piece='sleeve', **steer)
cyl('axle sleeve collar', (A, zw), 11, ya+7, yb-7, 'y', hole=8, piece='sleeve', ok={'axle sleeve': 'one print'}, **steer)
AX0, AX1 = A-16.5, A+25.5
add('wheel axle 5 hex', 'shaft', 'hex', [A, (AX0+AX1)/2, zw], flats=5, len=AX1-AX0, axis='y', **steer)

# ---------- side plates ----------
CB = (A-20.5, A-13.5, A+22, A+29)   # cross shaft bearing A y0,y1  B y0,y1
def side(prefix, y0, y1, holes):
    cuts = [(h[0]-h[2], h[0]+h[2], h[1]-h[2], h[1]+h[2]) for h in holes]
    for i, (x0, x1, z0, z1) in enumerate(tiles((A-18, A+18, 22, 109), cuts)):
        box(f'{prefix} {i}', (x0, x1), (y0, y1), (z0, z1), piece=prefix, steers=True)

# plate A: axle pocket, cross bearing, 2 screws
pa = 'side plate A'
side(pa, A-17.5, A-13.5, [(A, zw, 3), (A, zc, 13), (A-14, 105, 1.7), (A+14, 105, 1.7)])
cyl(pa+' axle boss', (A, zw), 12, A-16.5, ya, 'y', hole=5.8, piece=pa, ok={}, **steer)
cyl(pa+' axle cap', (A, zw), 12, A-17.5, A-16.5, 'y', piece=pa, **steer)
cyl(pa+' bearing boss', (A, zc), 26, CB[0], A-13.5, 'y', hole=22, piece=pa, **steer)
cyl(pa+' bearing cap', (A, zc), 26, CB[0]-1.5, CB[0], 'y', piece=pa, **steer)
# plate B
pb = 'side plate B'
XI = A + 13.75; ZI = 55
side(pb, A+22.5, A+26.5, [(A, zw, 3), (A, zc, 13), (A-14, 105, 1.7), (A+14, 105, 1.7), (XI, ZI, 1.7)])
cyl(pb+' axle boss', (A, zw), 12, yb, A+18, 'y', hole=5.8, piece=pb, **steer)
cyl(pb+' axle boss root', (A, zw), 14.5, A+18, A+25.5, 'y', hole=5.8, piece=pb, **steer)
cyl(pb+' axle cap', (A, zw), 12, A+25.5, A+26.5, 'y', piece=pb, **steer)
cyl(pb+' bearing boss', (A, zc), 26, CB[2], CB[3], 'y', hole=22, piece=pb, **steer)
cyl(pb+' bearing cap', (A, zc), 26, CB[3], CB[3]+1.5, 'y', piece=pb, **steer)

# ---------- cross spool: 20T pulley + bevel crown on a 5 hex ----------
cs = 'cross spool'
cyl('608 cross A', (A, zc), 22, CB[0], CB[1], 'y', hole=8, group='bearing', **steer)
cyl('608 cross B', (A, zc), 22, CB[2], CB[3], 'y', hole=8, group='bearing', **steer)
cyl(cs+' journal A', (A, zc), 8, CB[0], CB[1], 'y', hole=5.8, piece=cs, **steer)
cyl(cs+' hub', (A, zc), 11, CB[1], A+5, 'y', hole=5.8, piece=cs, **steer)
cyl(cs+' crown 20T', (A, zc), 2*rg+1.6, A+5, A+12.5, 'y', hole=5.8, group='gear', piece=cs, ok={'pinion 12T': 'bevel mesh'}, **steer)
cyl(cs+' pulley 20T', (A, zc), 15, A+12.5, CB[2], 'y', hole=5.8, group='gear', piece=cs, ok={'pod belt +': 'belt on pulley', 'pod belt -': 'belt on pulley'}, **steer)
cyl(cs+' journal B', (A, zc), 8, CB[2], CB[3], 'y', hole=5.8, piece=cs, **steer)
add('cross shaft 5 hex', 'shaft', 'hex', [A, (CB[0]+CB[3])/2, zc], flats=5, len=CB[3]-CB[0], axis='y', **steer)

# pod belt and its idler
r1, r2 = pr(T_pod[0]), pr(T_pod[1])
tilt = math.degrees(math.asin((r2-r1)/c_pod)); xm = (r1+r2)/2
for s, n in ((1, '+'), (-1, '-')):
    add(f'pod belt {n}', 'belt', 'box', [A+s*xm, A+17, (zw+zc)/2], size=[1.4, 6, round(c_pod, 2)], rot=[0, -s*round(tilt, 2), 0], **steer)
cyl('pod idler', (XI, ZI), 10, yb+0.5, A+22, 'y', hole=6.2, piece='pod idler', ok={'belt': 'idler presses the belt'}, **steer)
cyl('pod idler screw head', (XI, ZI), 5.5, A+13.5, A+16.5, 'y', group='fastener', **steer)
cyl('pod idler screw M3x16', (XI, ZI), 3, A+16.5, A+32.5, 'y', group='fastener', ok={'side plate B': 'through slot', 'pod idler': 'screw through roller', 'pod idler nylock': 'thread'}, **steer)
cyl('pod idler washer', (XI, ZI), 7, A+26.5, A+27, 'y', hole=3.2, group='fastener', **steer)
cyl('pod idler nylock', (XI, ZI), 6.2, A+27, A+31, 'y', hole=3, group='fastener', **steer)
# slot bore in the roller
next(p for p in P if p['name'] == 'pod idler')['hole'] = 6.2

# ---------- pod head: joins plates, pinion bearing, sensor gear, neck, steering pulley ----------
ph = 'pod head'
HZ = (100, 109)
ins = [(A+s*14, y0, y1) for s in (-1, 1) for y0, y1 in ((A-13.5, A-7.8), (A+16.8, A+22.5))]
for z, h, tag in ((HZ[0:1] + (102,), 13, 'lower'), ((102, HZ[1]), 11, 'seat')):
    cuts = [sq(A, A, h)] + [(x-2.3, x+2.3, y0, y1) for x, y0, y1 in ins]
    z = (z[0], z[1])
    # split the layer at the insert height
    zs = [z[0], *[v for v in (102.7, 107.3) if z[0] < v < z[1]], z[1]]
    for k in range(len(zs)-1):
        mid = (zs[k]+zs[k+1])/2
        plate(f'{ph} {tag}{k}', ph, (A-18, A+18, A-13.5, A+22.5), (zs[k], zs[k+1]), cuts if 102.7 < mid < 107.3 else cuts[:1], steers=True)
cyl(ph+' seat ring', (A, A), 26, 102, 109, hole=22, piece=ph, **steer)
cyl(ph+' gear 30T', (A, A), 32, 109, 113, hole=7, group='gear', piece=ph, ok={'follower gear': 'sensor gear mesh'}, **steer)
cyl(ph+' neck', (A, A), 17, 113, 124.5, hole=6.4, piece=ph, **steer)
cyl(ph+' pulley 26T', (A, A), 16.05, 124.5, 132.7, hole=6.4, group='gear', piece=ph, ok={'steer belt +': 'belt on pulley', 'steer belt -': 'belt on pulley'}, **steer)
for i, (x, y0, y1) in enumerate(ins):
    cyl(f'insert plate {i}', (x, 105), 4.6, y0, y1, 'y', hole=3, group='fastener', ok={ph: 'heat-set insert'}, **steer)
# plate screws M3x8
for i, x in enumerate((A-14, A+14)):
    cyl(f'screw plate A {i} head', (x, 105), 5.5, A-20.5, A-17.5, 'y', group='fastener', **steer)
    cyl(f'screw plate A {i}', (x, 105), 3, A-17.5, A-9.5, 'y', group='fastener', ok={'fastener': 'screw in insert', pa: 'through hole', ph: 'clearance'}, **steer)
    cyl(f'screw plate B {i} head', (x, 105), 5.5, A+26.5, A+29.5, 'y', group='fastener', **steer)
    cyl(f'screw plate B {i}', (x, 105), 3, A+18.5, A+26.5, 'y', group='fastener', ok={'fastener': 'screw in insert', pb: 'through hole', ph: 'clearance'}, **steer)

# central bearings, pinion, shaft
cyl('608 pod', (A, A), 22, 102, 109, hole=8, group='bearing', **steer)
cyl('6003 neck', (A, A), 35, 113, 123, hole=17, group='bearing')
cyl('pinion 12T', (A, A), 2*rp+3, 90, 96, group='gear', piece='pinion', ok={cs+' crown 20T': 'bevel mesh', 'centre shaft 5 hex': 'hex bore', 'pinion screw': 'thread'}, **steer)
cyl('pinion hub', (A, A), 17, 96, 102, hole=5.8, piece='pinion', ok={'pinion 12T': 'one print', 'pinion screw': 'thread', 'pinion insert': 'insert'}, **steer)
cyl('pinion spigot', (A, A), 8, 102, 109, hole=5.8, piece='pinion', **steer)
box('pinion insert', (A-8.5, A-2.8), (A-2.3, A+2.3), (96.8, 101.4), group='fastener', ok={'pinion hub': 'heat-set insert', 'pinion screw': 'thread'}, **steer)
box('pinion screw', (A-8.5, A-2.5), (A-1.5, A+1.5), (97.6, 100.6), group='fastener', ok={'centre shaft 5 hex': 'clamps the flat'}, **steer)
box('pinion screw head', (A-11.5, A-8.5), (A-2.75, A+2.75), (96.4, 101.9), group='fastener', **steer)
add('centre shaft 5 hex', 'shaft', 'hex', [A, A, (91+151)/2], flats=5, len=60, axis='z', ok={'centre pulley screw': 'clamps the flat'}, **steer)

# ---------- deck 608 and drive pulleys ----------
cyl('608 deck', (A, A), 22, 134, 141, hole=8, group='bearing')
TZ = (143, 150)
def drive_pulley(tag, x, y, steers):
    kw = dict(steers=steers)
    cyl(tag+' pulley 40T', (x, y), 28, 142, 151, hole=5.8, group='gear', piece=tag+' pulley', ok={'top belt +': 'belt on pulley', 'top belt -': 'belt on pulley', tag+' pulley screw': 'thread', tag+' pulley insert': 'insert'}, **kw)
    box(tag+' pulley insert', (x-8.5, x-2.8), (y-2.3, y+2.3), (144.2, 148.8), group='fastener', **kw)
    box(tag+' pulley screw', (x-11.5, x-2.5), (y-1.5, y+1.5), (145, 148), group='fastener', ok={'shaft': 'clamps the flat', tag+' pulley insert': 'thread'}, **kw)
drive_pulley('centre', A, A, True)
cyl('centre pulley spigot', (A, A), 8, 134, 141, hole=5.8, piece='centre pulley', steers=True)
cyl('centre pulley collar', (A, A), 11, 141, 142, hole=5.8, piece='centre pulley', steers=True)
drive_pulley('motor', M, M, False)
add('motor stub 5 hex', 'shaft', 'hex', [M, M, (130+151)/2], flats=5, len=21, axis='z', ok={'motor': 'in the hex socket', 'motor boss': 'female hex socket'})

# top belt + idler
u = (1/math.sqrt(2), 1/math.sqrt(2)); n = (u[1], -u[0])
mid = ((A+M)/2, (A+M)/2)
for s, nm in ((1, '+'), (-1, '-')):
    add(f'top belt {nm}', 'belt', 'box', [mid[0]+s*n[0]*pr(40), mid[1]+s*n[1]*pr(40), 146.5], size=[round(c_top, 2), 1.4, 6], rot=[0, 0, 45])
off = pr(40) + 0.7 + 5 - 2.0
IT = (A + 0.65*(M-A) + n[0]*off, A + 0.65*(M-A) + n[1]*off)
cyl('top idler', IT, 10, 142, 151, hole=6.2, piece='top idler', ok={'top belt +': 'idler presses the belt', 'top idler screw': 'screw through roller'})
cyl('top idler screw head', IT, 5.5, 148, 151, group='fastener', ok={'top idler': 'sunk in roller'})
cyl('top idler screw M3x20', IT, 3, 128, 148, group='fastener', ok={'deck': 'through slot', 'top idler nylock': 'thread'})
cyl('top idler washer', IT, 7, 133.5, 134, hole=3.2, group='fastener')
cyl('top idler nylock', IT, 6.2, 129.5, 133.5, hole=3, group='fastener')

# ---------- motor, servo ----------
add('motor', 'motor', 'hex', [M, M, 84], flats=38, len=100, axis='z', rot=[0, 0, 15])
cyl('motor boss', (M, M), 22, 134, 140, group='motor_boss')
box('motor plug', (M-9, M+9), (M-9, M+9), (19, 34), group='plug')
SY = (7, 47)
box('servo', (XS-10, XS+10), SY, (80, 123), group='servo', ok={})
box('servo ear 0', (XS-10, XS+10), (0, SY[0]), (110.5, 113), group='servo_ear')
box('servo ear 1', (XS-10, XS+10), (SY[1], 54), (110.5, 113), group='servo_ear')
cyl('servo spline', (XS, A), 6, 123, 129, group='servo_spline', ok={'servo pulley': 'spline'})
box('servo plug', (XS-5, XS+5), (14, 24), (65, 80), group='plug')
cyl('servo pulley 30T', (XS, A), 22, 125.3, 133.3, group='gear', piece='servo pulley', ok={'steer belt +': 'belt on pulley', 'steer belt -': 'belt on pulley', 'servo spline': 'spline'})
r1, r2 = pr(T_st[1]), pr(T_st[0])
for s, nm in ((1, '+'), (-1, '-')):
    add(f'steer belt {nm}', 'belt', 'box', [A+c_st/2, A+s*(r1+r2)/2, 128.5], size=[round(c_st, 2), 1.4, 6], rot=[0, 0, round(s*math.degrees(math.asin((r2-r1)/c_st)), 2)])
ears = [(XS+dx, y) for dx in (-5, 5) for y in (3.5, 50.5)]
for i, (x, y) in enumerate(ears):
    cyl(f'servo screw {i} head', (x, y), 5.5, 107.5, 110.5, group='fastener')
    cyl(f'servo screw {i} M3x20', (x, y), 3, 110.5, 130.5, group='fastener', ok={'servo_ear': 'ear hole', 'mid': 'slot', f'servo nylock {i}': 'thread'})
    cyl(f'servo washer {i}', (x, y), 7, 125, 125.5, hole=3.2, group='fastener')
    cyl(f'servo nylock {i}', (x, y), 6.2, 125.5, 129.5, hole=3, group='fastener')

# ---------- sensor follower ----------
cyl('follower gear', (A, FY), 32, 109.5, 112.5, hole=6, group='gear', piece='follower', ok={'pod head gear 30T': 'sensor gear mesh', 'follower screw': 'screw', 'follower screw head': 'counterbored'})
cyl('follower collar', (A, FY), 11, 112.5, 115, hole=3.4, piece='follower')
cyl('follower spigot', (A, FY), 8, 115, 118.5, hole=3.4, piece='follower')
cyl('cap spigot', (A, FY), 8, 118.5, 122, hole=4.4, piece='magnet cap')
cyl('cap', (A, FY), 11, 122, 130, piece='magnet cap', ok={'follower insert': 'insert', 'magnet': 'pocket', 'follower screw': 'screw'})
cyl('608 sensor', (A, FY), 22, 115, 122, hole=8, group='bearing')
cyl('follower insert', (A, FY), 4.6, 118.5, 124.2, hole=3, group='fastener', ok={'cap spigot': 'insert', 'follower screw': 'thread'})
cyl('follower screw head', (A, FY), 5.5, 109.5, 112.5, group='fastener')
cyl('follower screw', (A, FY), 3, 112.5, 122.5, group='fastener', ok={'follower': 'through', 'follower collar': 'through', 'follower spigot': 'through', 'cap spigot': 'through'})
cyl('magnet', (A, FY), 6, 127.5, 130, group='magnet')
box('AS5600 chip', (A-2.5, A+2.5), (FY-3, FY+3), (131.2, 132.8), group='sensor')
box('AS5600 board', (A-11.5, A+11.5), (FY-11.5, FY+11.5), (132.8, 134.4), group='sensor', ok={'AS5600 chip': 'soldered', 'sensor screw': 'board hole'})
box('sensor plug', (A-26.5, A-11.5), (FY-5, FY+5), (131.4, 135.4), group='plug', ok={'AS5600 board': 'socket'})
sh = 'sensor holder'
cyl(sh+' ring', (A, FY), 22, 122, 125, hole=18, piece=sh, ok={})
corn = [(A+i*8.5, FY+j*8.5) for i in (-1, 1) for j in (-1, 1)]
hs = [(A-14.5, FY), (A+14.5, FY)]
plate(sh+' flat', sh, (A-18, A+18, FY-11.5, FY+11.5), (125, 127), [sq(A, FY, 7)] + [sq(x, y, 1.7) for x, y in hs])
for i, (x, y) in enumerate(corn):
    cyl(f'{sh} post {i}', (x, y), 7.5, 127, 132.8, hole=4.6, piece=sh)
    cyl(f'sensor insert {i}', (x, y), 4.6, 127.1, 132.8, hole=3, group='fastener', ok={f'sensor screw {i}': 'thread'})
    cyl(f'sensor screw {i} head', (x, y), 5.5, 134.4, 137.4, group='fastener')
    cyl(f'sensor screw {i}', (x, y), 3, 128.4, 134.4, group='fastener', ok={'AS5600 board': 'board hole', f'sensor insert {i}': 'thread'})
for i, (x, y) in enumerate(hs):
    cyl(f'holder screw {i} head', (x, y), 5.5, 127, 130, group='fastener')
    cyl(f'holder screw {i}', (x, y), 3, 121, 127, group='fastener', ok={'mid': 'screw in insert', f'holder insert {i}': 'thread', sh: 'through'})
    cyl(f'holder insert {i}', (x, y), 4.6, 119.3, 125, hole=3, group='fastener', ok={'mid': 'heat-set insert'})

# ---------- mid plate (fixed) ----------
mp = 'mid plate'
posts = [(62, 50), (52, 93), (15, 15)]
post_ins = [(f'post insert {i}', x, y) for i, (x, y) in enumerate(posts)]
frame_ins = [('frame insert x', (94.3, 100), (49.7, 54.3), (113.7, 118.3), 'x'),
             ('frame insert y0', (7.7, 12.3), (94.3, 100), (116.7, 121.3), 'y'),
             ('frame insert y1', (33.7, 38.3), (94.3, 100), (116.7, 121.3), 'y')]
cuts = [sq(A, A, 19), sq(A, FY, 11), (XS-10.2, 101, SY[0]-0.2, SY[1]+0.2), (56.8, 101, 56.8, 101)]
cuts += [sq(x, y, 1.7) for x, y in ears]
levels = [113, 113.7, 116.7, 118.3, 119.3, 121.3, 125]
for k in range(len(levels)-1):
    z0, z1 = levels[k], levels[k+1]; zm = (z0+z1)/2
    cc = list(cuts)
    cc += [(x[0], x[1], y[0], y[1]) for _, x, y, z, _ in frame_ins if z[0] < zm < z[1]]
    if zm > 119.3: cc += [sq(x, y, 2.3) for _, x, y in post_ins] + [sq(x, y, 2.3) for x, y in hs]
    plate(f'{mp} {k}', mp, (0.5, 100, 0.5, 100), (z0, z1), cc)
cyl(mp+' 6003 seat', (A, A), 38, 113, 123, hole=35, piece=mp)
cyl(mp+' 6003 lip', (A, A), 38, 123, 125, hole=31, piece=mp)
cyl(mp+' 608 lip', (A, FY), 24, 113, 115, hole=18, piece=mp)
cyl(mp+' 608 seat', (A, FY), 24, 115, 125, hole=22, piece=mp)
for name, x, y, z, ax in frame_ins:
    box(name, x, y, z, group='fastener', ok={'mid': 'heat-set insert'})
for name, x, y in post_ins:
    cyl(name, (x, y), 4.6, 119.3, 125, hole=3, group='fastener', ok={'mid': 'heat-set insert'})

# ---------- deck ----------
dk = 'deck'
cuts = [sq(A, A, 14), sq(M, M, 11.5), (8, 49, FY-13, FY+13), sq(*IT, 1.7)]
ms = [(M+16*math.cos(math.radians(a)), M+16*math.sin(math.radians(a))) for a in (105, 165, 285, 345)]
cuts += [sq(x, y, 1.7) for x, y in ms] + [sq(x, y, 1.7) for x, y in posts]
plate(dk, dk, (10, 99.7, 10, 99.7), (134, 138), cuts)
cyl(dk+' 608 seat', (A, A), 30, 134, 141, hole=22, piece=dk)
cyl(dk+' 608 lip', (A, A), 30, 133.2, 134, hole=18, piece=dk)
for i, (x, y) in enumerate(posts):
    cyl(f'{dk} post {i}', (x, y), 8, 125, 134, hole=3.4, piece=dk, ok={f'post screw {i}': 'through'})
    cyl(f'post screw {i} head', (x, y), 5.5, 138, 141, group='fastener')
    cyl(f'post screw {i} M3x18', (x, y), 3, 120, 138, group='fastener', ok={'deck': 'through', 'mid': 'into insert', f'post insert {i}': 'thread'})
for i, (x, y) in enumerate(ms):
    cyl(f'motor screw {i} head', (x, y), 5.5, 138, 141, group='fastener')
    cyl(f'motor screw {i} M3x8', (x, y), 3, 130, 138, group='fastener', ok={'motor': 'tapped face hole', 'deck': 'through'})

# ---------- same printed piece may overlap itself ----------
names = {}
for p in P:
    if p['_piece']: names.setdefault(p['_piece'], []).append(p['name'])
for p in P:
    pc = p.pop('_piece')
    if pc:
        for o in names[pc]:
            if o != p['name']:
                p.setdefault('ok_with', {})[o] = 'same printed part'

# ---------- pieces ----------
vol = {}
for p in P:
    for k, ns in names.items():
        if p['name'] in ns: vol[k] = vol.get(k, 0) + solid(p).volume
g = lambda k, f=0.75: max(1, round(vol.get(k, 0) * 1.27e-3 * f))
pieces = []
def printed(what, key=None, qty=1, grams=None): pieces.append(dict(what=what, kind='printed', qty=qty, grams=grams or g(key or what)))
def bought(what, part, qty=1, kind='bought', **kw): pieces.append(dict(what=what, kind=kind, part=part, qty=qty, **kw))
printed('wheel with 40T pulley (one print)', 'wheel', grams=round(g('wheel', 0.4)))
printed('TPU tread', grams=14)
for k in ('sleeve', 'side plate A', 'side plate B', 'cross spool', 'pod idler', 'pod head', 'pinion', 'centre pulley', 'motor pulley', 'servo pulley', 'top idler', 'follower', 'magnet cap', 'sensor holder'):
    printed(k)
printed('mid plate', grams=g('mid plate', 0.5)); printed('deck with 3 posts', 'deck', grams=g('deck', 0.6))
bought('HD Hex + UltraPlanetary with one 3:1 cartridge', 'REV-41-1600')
bought('MG995 360 servo with horn screw', 'MG995-360')
bought('AS5600 board 23 x 23', 'AS5600-board-23x23')
bought('6 x 2.5 diametric magnet', 'magnet-6x2.5')
bought('608-2RS bearing', '608-2RS', 6)
bought('6003-2RS bearing', '6003-2RS', 1)
bought('160 mm GT2 belt (pod, steering)', 'GT2-160-6', 2)
bought('200 mm GT2 belt (top)', 'GT2-200-6', 1)
bought('5 hex shaft cut: 60, 49.5, 42, 21 mm', 'REV-41-1362', 4)
bought('M3x6 SHCS (pinion, 2 drive pulleys, 4 sensor board, 2 holder)', 'M3x6-SHCS', 9, 'fastener')
bought('M3x8 SHCS (4 plates, 4 motor)', 'M3x8-SHCS', 8, 'fastener')
bought('M3x10 SHCS (magnet cap)', 'M3x10-SHCS', 1, 'fastener')
bought('M3x16 SHCS (pod idler)', 'M3x16-SHCS', 1, 'fastener')
bought('M3x18 SHCS (deck posts)', 'M3x18-SHCS', 3, 'fastener')
bought('M3x20 SHCS (4 servo, 1 top idler)', 'M3x20-SHCS', 5, 'fastener')
bought('M3 nylock', 'M3-nylock', 6, 'fastener')
bought('M3 washer (under each nylock)', 'M3-washer', 6, 'fastener')
# inserts: 4 plate, pinion, 2 pulleys, magnet cap, 4 sensor posts, 2 holder, 3 posts, 3 frame
n_ins = sum(1 for p in P if 'insert' in p['name'])
bought('M3 x 5.7 heat-set insert', 'M3x5.7-insert', n_ins, 'insert')

# ---------- steps: one per piece placed, screw, insert, cut, solder ----------
S = []
S += [f'set insert: {w}' for w in ['pod head, plate A left', 'pod head, plate A right', 'pod head, plate B left', 'pod head, plate B right', 'pinion hub', 'centre pulley', 'motor pulley', 'magnet cap',
      'sensor holder post 1', 'post 2', 'post 3', 'post 4', 'mid plate, holder 1', 'holder 2', 'mid plate, deck post 1', 'deck post 2', 'deck post 3', 'mid plate edge x', 'mid plate edge y1', 'mid plate edge y2']]
S += ['cut centre shaft 60 mm', 'cut cross shaft 49.5 mm', 'cut wheel axle 42 mm', 'cut motor stub 21 mm', 'solder cut REV sensor cable to the AS5600 board']
S += ['stretch TPU tread onto wheel', 'push 608 wheel A into wheel', 'push sleeve through 608 A', 'push 608 wheel B onto sleeve and into wheel', 'loop 160 pod belt over wheel pulley',
      'push wheel axle into side plate B pocket', 'slide wheel and sleeve onto axle', 'push 608 cross B into side plate B', 'push cross shaft through cross spool', 'push spool journal B into 608 B, loop belt over 20T',
      'drop 608 cross A into side plate A', 'close side plate A over the axle and spool journal A', 'push 608 pod up into pod head seat', 'push pinion spigot up into 608 pod', 'slide pod head onto the two plates (tongues)']
S += [f'screw M3x8 plate screw {i}' for i in range(1, 5)]
S += ['place pod idler roller and M3x16 through plate B slot', 'fit pod idler washer', 'fit pod idler nylock', 'tension pod belt and tighten',
      'slide 6003 down over pulley onto the pod neck', 'push centre shaft down through neck into pinion', 'start pinion M3x6 on the shaft flat (through head opening)',
      'push 608 sensor into mid plate seat from above', 'push follower spigot up into 608 sensor from below', 'push magnet into magnet cap (check by compass)', 'set magnet cap on the bearing', 'screw M3x10 up through follower into cap',
      'place sensor holder over the bearing', 'screw holder M3x6 1', 'screw holder M3x6 2', 'place AS5600 board on holder posts'] + [f'screw sensor M3x6 {i}' for i in range(1, 5)]
S += ['lower mid plate over pod until the 6003 seats under its lip', 'place servo from below through mid plate'] + [f'screw servo M3x20 {i}' for i in range(1, 5)] + [f'fit servo washer {i}' for i in range(1, 5)] + [f'fit servo nylock {i}' for i in range(1, 5)]
S += ['press servo pulley onto spline', 'drive horn screw', 'loop 160 steering belt over both pulleys', 'slide servo to tension and tighten its 4 screws',
      'place deck on motor face', 'screw motor M3x8 1', 'motor M3x8 2', 'motor M3x8 3', 'motor M3x8 4', 'push motor stub into the hex socket', 'tighten the motor output set screw (part of the motor)',
      'push 608 deck into deck seat from above', 'lower deck and motor onto the mid plate and centre shaft'] + [f'screw post M3x18 {i}' for i in range(1, 4)]
S += ['place centre pulley in 608 deck over shaft', 'screw M3x6 in centre pulley', 'loop 200 belt and slide motor pulley on stub', 'screw M3x6 in motor pulley', 'place top idler roller with M3x20 through deck slot', 'fit top idler washer', 'fit top idler nylock', 'tension top belt and tighten',
      'plug motor power and encoder cables', 'plug servo lead', 'plug sensor cable', 'read the sensor zero with the wheel straight and enter it in code']

design = dict(layout='two-belt-bevel', wheel=dict(d=D, width=W), axis=[A, A], cartridges=[3],
    drive=[dict(what='top belt 40:40', ratio=1, side='before'), dict(what='bevel 12:20', ratio=BEV[1]/BEV[0], side='after'), dict(what='pod belt 20:40', ratio=2, side='after')],
    steer=[dict(what='steering belt 30T servo to 26T pod', ratio=T_st[0]/T_st[1], radius=round(pr(T_st[1]), 3), play=0.2)],
    sensor=dict(wheel_turns=1, centring=0.25, stages=[dict(what='spur 30:30 m1', ratio=1, radius=15, play=0.2)]),
    belts=[dict(length=200, teeth=list(T_top), centre=round(c_top, 2)), dict(length=160, teeth=list(T_pod), centre=round(c_pod, 2)), dict(length=160, teeth=list(T_st), centre=round(c_st, 2))],
    parts=P, pieces=pieces, steps=S)
json.dump(design, open(OUT, 'w'), indent=0)
print('c', c_top, c_pod, c_st, 'zc', zc, 'M', M, 'XS', XS)
