#!/usr/bin/env python3
"""Writes design.json (beside this file). Change a size here and everything that depends on it moves."""
import json, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4] / 'games/swerve-module'))
from check_design import solid, belt_centre

# ---------- main sizes (mm) ----------
D, W = 60, 25                        # wheel
A = 36.0                             # steering axis from both outer edges
CART = 84 / 29
T_top = (40, 40)                     # motor, centre pulley; 200 belt
BEV = (12, 20); MOD = 1.5
T_pod = (22, 44)                     # cross spool, wheel; 160 belt
T_st = (34, 32)                      # servo, pod; 160 belt
GAP = 0.25                           # disc to mid plate
pr = lambda t: t / math.pi
c_top = belt_centre(200, *T_top); c_pod = belt_centre(160, *T_pod); c_st = belt_centre(160, *T_st)
zw = D / 2
zc = round(zw + c_pod, 2)            # cross axle height
rp, rg = MOD * BEV[0] / 2, MOD * BEV[1] / 2
M = A + c_top / math.sqrt(2)         # motor axis, x = y
XS = round(A + c_st, 2)              # servo shaft
FY = A + 30                          # follower
DZ0, DZ1 = 100, 108                  # turntable disc
RD = 35.7
MU = DZ1 + GAP                       # mid plate underside
MT = 123.5                           # mid plate top
FACE = 135                           # motor face, deck underside
P = []

def add(name, group, shape, at, piece=None, steers=False, ok=None, **kw):
    p = dict(name=name, group=group, shape=shape, at=[round(v, 3) for v in at], **kw)
    if steers: p['steers'] = True
    if ok: p['ok_with'] = dict(ok)
    p['_piece'] = piece or name
    P.append(p); return p
def box(name, x, y, z, group='printed', **kw):
    return add(name, group, 'box', [sum(x)/2, sum(y)/2, sum(z)/2], size=[round(x[1]-x[0], 3), round(y[1]-y[0], 3), round(z[1]-z[0], 3)], **kw)
def cyl(name, c, d, a, b, axis='z', hole=None, group='printed', **kw):
    m = (a+b)/2
    at = {'x': [m, c[0], c[1]], 'y': [c[0], m, c[1]], 'z': [c[0], c[1], m]}[axis]
    kw.update(d=round(d, 3), len=round(b-a, 3), axis=axis)
    if hole: return add(name, group, 'tube', at, hole=round(hole, 3), **kw)
    return add(name, group, 'cyl', at, **kw)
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
                else: run = [xs[i], xs[i+1], ys[j], ys[j+1]]; cells.append(run)
    return [c for c in cells if c[1]-c[0] > 0.05 and c[3]-c[2] > 0.05]
def plate(prefix, piece, rect, z, cuts, **kw):
    for i, (x0, x1, y0, y1) in enumerate(tiles(rect, cuts)):
        box(f'{prefix} {i}', (x0, x1), (y0, y1), z, piece=piece, **kw)
def sq(x, y, h): return (x-h, x+h, y-h, y+h)
def screw(name, c, a, b, head_at, axis='z', d=3, hd=5.5, hh=3, group='fastener', ok=None, **kw):
    """shank a..b along axis, head beyond end `head_at` ('lo' or 'hi')"""
    h = (b, b+hh) if head_at == 'hi' else (a-hh, a)
    cyl(name, c, d, a, b, axis, group=group, piece=name, ok=ok, **kw)
    cyl(name+' head', c, hd, *h, axis, group=group, piece=name, ok={name: 'one screw'}, **kw)

K = dict(steers=True)
Y = lambda v: A + v                   # y from the steering axis

# ---------- wheel: two 608 on a sleeve on a fixed 5 hex axle ----------
ya, yb = Y(-12.5), Y(12.5)
belt_ok = {'pod belt +': 'belt on pulley', 'pod belt -': 'belt on pulley'}
cyl('wheel', (A, zw), D, ya, yb, 'y', hole=22, group='wheel', piece='wheel', **K)
cyl('wheel web', (A, zw), 22, Y(-5.5), yb, 'y', hole=18, piece='wheel', **K)
cyl('wheel pulley 44T', (A, zw), 31, yb, Y(21.5), 'y', hole=22, group='gear', piece='wheel', ok=belt_ok, **K)
cyl('608 wheel A', (A, zw), 22, Y(-12.5), Y(-5.5), 'y', hole=8, group='bearing', **K)
cyl('608 wheel B', (A, zw), 22, Y(14.5), Y(21.5), 'y', hole=8, group='bearing', **K)
cyl('wheel sleeve', (A, zw), 8, Y(-12.5), Y(21.5), 'y', hole=5.8, piece='wheel sleeve', **K)
cyl('wheel sleeve collar', (A, zw), 11, Y(-5.5), Y(14.5), 'y', hole=8, piece='wheel sleeve', **K)

def axle(name, z, a, b):
    add(name, 'shaft', 'hex', [A, (Y(a)+Y(b))/2, z], flats=5, len=b-a, axis='y', **K)
axle('wheel axle 5 hex', zw, -21.5, 26.5)

# ---------- cross spool on its own axle, two 608 in the yoke ----------
cyl('608 cross A', (A, zc), 22, Y(-20.5), Y(-13.5), 'y', hole=8, group='bearing', **K)
cyl('608 cross B', (A, zc), 22, Y(22.5), Y(29.5), 'y', hole=8, group='bearing', **K)
for tag, (a, b), (f0, f1) in (('A', (-20.5, -13.5), (-13.5, -13.0)), ('B', (22.5, 29.5), (22.0, 22.5))):
    cyl(f'hex bush {tag}', (A, zc), 8, Y(a), Y(b), 'y', hole=5.8, piece=f'hex bush {tag}', **K)
    cyl(f'hex bush {tag} flange', (A, zc), 11, Y(f0), Y(f1), 'y', hole=5.8, piece=f'hex bush {tag}', **K)
cs = 'cross spool'
cyl(cs+' hub', (A, zc), 11, Y(-12.9), Y(5), 'y', hole=5.8, piece=cs, **K)
cyl(cs+' crown 20T', (A, zc), 31.6, Y(5), Y(12.5), 'y', hole=5.8, group='gear', piece=cs, ok={'pinion 12T': 'bevel mesh'}, **K)
cyl(cs+' pulley 22T', (A, zc), 16.5, Y(12.5), Y(21.9), 'y', hole=5.8, group='gear', piece=cs, ok=belt_ok, **K)
axle('cross axle 5 hex', zc, -21.5, 29.5)

r1, r2 = pr(T_pod[0]), pr(T_pod[1])
tilt = math.degrees(math.asin((r2-r1)/c_pod)); xm = (r1+r2)/2
for s, n in ((1, '+'), (-1, '-')):
    add(f'pod belt {n}', 'belt', 'box', [A+s*xm, Y(17.5), (zw+zc)/2], size=[1.4, 6, round(c_pod, 2)], rot=[0, -s*round(tilt, 2), 0], **K)

# idler: a printed pin clamped to plate B from outside, above the tyre
ZI = 64.0
half = r2 - (r2-r1)*(ZI-zw)/c_pod + 0.7
XI = round(A + half + 5 - 2.0, 2)
cyl('pod idler', (XI, ZI), 10, Y(13.5), Y(22.5), 'y', hole=4.6, piece='pod idler', ok={'belt': 'idler presses the belt'}, **K)
cyl('idler insert', (XI, ZI), 4.6, Y(16.8), Y(22.5), 'y', hole=3, group='fastener', ok={'pod idler': 'heat-set insert'}, **K)
screw('idler screw M3x10', (XI, ZI), Y(17.5), Y(27.5), 'hi', 'y', ok={'idler insert': 'thread', 'yoke': 'slot'}, **K)

# ---------- yoke: both side plates and the bridge in one print ----------
YA = (Y(-21.5), Y(-13.5)); YB = (Y(22.5), Y(30.5))
XT = 15.5; ZT = 58.0                          # tie screws
disc_screws = [(A+sx*10, Y(v)) for sx in (-1, 1) for v in (-17, 26)]
yk = 'yoke'
def yslab(tag, x, y, z, cuts):
    """a piece of plate in the x-z plane, with square holes (x, z, half)"""
    cc = [(c[0]-c[2], c[0]+c[2], c[1]-c[2], c[1]+c[2]) for c in cuts]
    for i, (x0, x1, z0, z1) in enumerate(tiles((x[0], x[1], z[0], z[1]), cc)):
        box(f'{yk} {tag} {i}', (x0, x1), y, (z0, z1), piece=yk, **K)
XP = (A-19, A+19)
axle_holes = [(A, zw, 3), (A, zc, 3)]
# plate A: outer 1 mm lip, then the 7 mm with the bearing pocket
tieA = [(A+s*XT, ZT, 1.6) for s in (-1, 1)]
yslab('A lip', XP, (Y(-21.5), Y(-20.5)), (22, 93.5), axle_holes + tieA)
yslab('A', XP, (Y(-20.5), Y(-13.5)), (22, 93.5), [(A, zw, 3), (A, zc, 11)] + tieA)
tieB = [(A+s*XT, ZT, 2.3) for s in (-1, 1)]
yslab('B', XP, (Y(22.5), Y(26.5)), (22, 93.5), [(A, zw, 3), (A, zc, 11), (XI, ZI, 1.7)] + tieB)
yslab('B mid', XP, (Y(26.5), Y(27.5)), (22, 93.5), [(A, zc, 11), (XI, ZI, 1.7)] + tieB)
yslab('B bore', XP, (Y(27.5), Y(29.5)), (22, 93.5), [(A, zc, 11), (XI, ZI, 3.0)] + tieB)
yslab('B outer', XP, (Y(29.5), Y(30.5)), (22, 93.5), [(XI, ZI, 3.0)] + tieB)
cyl(yk+' A axle boss', (A, zw), 12, Y(-13.5), Y(-12.7), 'y', hole=5.8, piece=yk, **K)
cyl(yk+' B axle boss', (A, zw), 12, Y(21.7), Y(22.5), 'y', hole=5.8, piece=yk, **K)
# bridge and the top slab, holes for the disc screw inserts and the pinion screw
ins = [(x-2.3, x+2.3, y-2.3, y+2.3) for x, y in disc_screws]
for z0, z1 in ((93.5, 94.3), (94.3, 96.5)):
    plate(f'{yk} bridge {z0}', yk, (A-19, A+19, Y(-21.5), Y(30.5)), (z0, z1), [sq(A, A, 12.5)] + (ins if z0 >= 94.3 else []), **K)
plate(yk+' top', yk, (A-19, A+19, Y(-30), Y(30.5)), (96.5, 100), [sq(A, A, 12.5)] + ins, **K)
for i, (x, y) in enumerate(disc_screws):
    cyl(f'disc insert {i}', (x, y), 4.6, 94.3, 100, hole=3, group='fastener', ok={'yoke': 'heat-set insert'}, **K)

# tie screws and axle cover on plate A
cv = 'axle cover'
yslab_c = [(A+s*XT, ZT, 1.7) for s in (-1, 1)]
for i, (x0, x1, z0, z1) in enumerate(tiles((A-19, A+19, 53, 63), [(c[0]-c[2], c[0]+c[2], c[1]-c[2], c[1]+c[2]) for c in yslab_c] + [(A-5, A+5, 53, 63)])):
    box(f'{cv} bar {i}', (x0, x1), (Y(-23), Y(-21.5)), (z0, z1), piece=cv, **K)
box(cv+' strip', (A-5, A+5), (Y(-23), Y(-21.5)), (24, 82), piece=cv, **K)
for i, s in enumerate((-1, 1)):
    x = A + s*XT
    screw(f'tie screw {i} M3x50', (x, ZT), Y(-22), Y(28), 'lo', 'y', ok={'yoke': 'through', cv: 'through', f'tie insert {i}': 'thread'}, **K)
    cyl(f'tie insert {i}', (x, ZT), 4.6, Y(24.8), Y(30.5), 'y', hole=3, group='fastener', ok={'yoke': 'heat-set insert'}, **K)

# ---------- turntable: disc, sensor gear, neck (one print) ----------
tt = 'turntable'
pin_holes = [sq(A+5.5*math.cos(a), A+5.5*math.sin(a), 2.3) for a in (math.radians(v) for v in (90, 210, 330))]
for name, z0, z1, d, hole in (('low', DZ0, 106, 2*RD, 22), ('shoulder', 106, DZ1, 2*RD, 7)):
    pass
# the disc, as rings so that the screw holes are empty
def disc_ring(name, d, hole, z0, z1):
    s = cyl(name, (A, A), d, z0, z1, hole=hole, piece=tt, **K)
    return s
disc_ring(tt+' disc low', 2*RD, 63, DZ0, DZ1)                    # outer rim ring
disc_ring(tt+' disc pocket', 30, 22, DZ0, 106)                    # round the 608
disc_ring(tt+' disc shoulder', 22, 14.5, 106, DZ1)
# between r 20.5 and 31.5: the disc less the four screw holes
dcut = [sq(x, y, 3.4) for x, y in disc_screws]
plate(tt+' disc web', tt, (A-22, A+22, Y(-22), Y(22)), (DZ0, DZ1), dcut + [sq(A, A, 10.5)] , **K) if False else None
for tag_, z_, h_ in (('low', (DZ0, 106), 11.2), ('top', (106, DZ1), 7.5)):
    plate(tt+' disc web '+tag_, tt, (A-22, A+22, Y(-22), Y(22)), z_, dcut + [sq(A, A, h_)], **K)
    plate(tt+' disc web+ '+tag_, tt, (A-15, A+15, Y(22), Y(31)), z_, dcut, **K)
disc_ring(tt+' gear 30T', 32, 14.5, DZ1, 111)
disc_ring(tt+' boss', 22, 14.5, 111, 113.5)
disc_ring(tt+' neck', 17, 14.5, 113.5, 123.6)
# neck core with the three screw holes
plate(tt+' neck core low', tt, sq(A, A, 5.9), (106, 108), [sq(A, A, 3.2)], **K)
plate(tt+' neck core', tt, sq(A, A, 5.9), (108, 123.6), [sq(A, A, 3.2)] + pin_holes, **K)
for i, (x, y) in enumerate(disc_screws):
    cyl(f'disc screw {i} M3x12', (x, y), 3, 96, 106.3, group='fastener', piece=f'disc screw {i} M3x12', ok={tt: 'through', f'disc insert {i}': 'thread', 'yoke': 'into insert'}, **K)
    cyl(f'disc screw {i} M3x12 head', (x, y), 6.4, 106.3, 108, group='fastener', piece=f'disc screw {i} M3x12', ok={tt: 'countersink', f'disc screw {i} M3x12': 'one screw'}, **K)

cyl('608 pod', (A, A), 22, 99, 106, hole=8, group='bearing', **K)
cyl('6003 neck', (A, A), 35, 113.5, 123.5, hole=17, group='bearing')
# pinion and centre shaft
ps = 'pinion screw M3x6'
cyl('pinion 12T', (A, A), 2*rp+3, zc+10, zc+16, group='gear', piece='pinion', ok={cs+' crown 20T': 'bevel mesh', 'centre shaft 5 hex': 'hex bore', ps: 'thread'}, **K)
cyl('pinion hub', (A, A), 17, zc+16, 99, hole=5.8, piece='pinion', ok={ps: 'thread', 'pinion insert': 'insert'}, **K)
cyl('pinion spigot', (A, A), 8, 99, 106, hole=5.8, piece='pinion', **K)
box('pinion insert', (A-8.5, A-2.8), (A-2.3, A+2.3), (93.7, 98.3), group='fastener', ok={'pinion hub': 'heat-set insert', ps: 'thread'}, **K)
box(ps, (A-8.5, A-2.5), (A-1.5, A+1.5), (94.5, 97.5), group='fastener', piece=ps, ok={'centre shaft 5 hex': 'clamps the flat'}, **K)
box(ps+' head', (A-11.5, A-8.5), (A-2.75, A+2.75), (93.25, 98.75), group='fastener', piece=ps, ok={ps: 'one screw'}, **K)
add('centre shaft 5 hex', 'shaft', 'hex', [A, A, (zc+11+152)/2], flats=5, len=round(152-zc-11, 2), axis='z', ok={'centre pulley screw M3x6': 'clamps the flat'}, **K)

# steering pulley: collar on the 6003 inner ring, clamped to the neck by three screws
sp = 'steering pulley'
sbelt = {'steer belt +': 'belt on pulley', 'steer belt -': 'belt on pulley'}
def ring_with_holes(name, d, z0, z1, inner, **kw):
    cyl(name+' rim', (A, A), d, z0, z1, hole=inner, group='gear', piece=sp, ok=sbelt, **kw)
ring_with_holes(sp+' collar', 22, 123.6, 125.5, 17.5, **K)
ring_with_holes(sp+' flange low', 23, 125.5, 126.5, 17.5, **K)
ring_with_holes(sp+' teeth 32T', 19.9, 126.5, 132.5, 17.5, **K)
ring_with_holes(sp+' flange top', 23, 132.5, 133.5, 17.5, **K)
heads = [sq(A+5.5*math.cos(math.radians(v)), A+5.5*math.sin(math.radians(v)), 2.9) for v in (90, 210, 330)]
plate(sp+' core low', sp, sq(A, A, 8.75*0.7071+0.9), (123.6, 129), [sq(A, A, 3.2)] + pin_holes, group='gear', ok=sbelt, **K)
plate(sp+' core top', sp, sq(A, A, 8.75*0.7071+0.9), (129, 133.5), [sq(A, A, 3.2)] + heads, group='gear', ok=sbelt, **K)
for i, v in enumerate((90, 210, 330)):
    x, y = A+5.5*math.cos(math.radians(v)), A+5.5*math.sin(math.radians(v))
    screw(f'pulley screw {i} M3x20', (x, y), 109, 129, 'hi', ok={sp: 'through', tt: 'into insert', f'pulley insert {i}': 'thread'}, **K)
    cyl(f'pulley insert {i}', (x, y), 4.6, 108, 113.7, hole=3, group='fastener', ok={tt: 'heat-set insert'}, **K)

# ---------- deck 608 and drive pulleys ----------
cyl('608 deck', (A, A), 22, 135, 142, hole=8, group='bearing')
def drive_pulley(tag, x, y, steers):
    kw = dict(steers=steers); pc = tag+' pulley'; sc = pc+' screw M3x6'
    cyl(pc+' 40T', (x, y), 28, 143, 152, hole=5.8, group='gear', piece=pc, ok={'top belt +': 'belt on pulley', 'top belt -': 'belt on pulley', sc: 'thread', pc+' insert': 'insert'}, **kw)
    box(pc+' insert', (x-8.5, x-2.8), (y-2.3, y+2.3), (145.2, 149.8), group='fastener', **kw)
    box(sc, (x-8.5, x-2.5), (y-1.5, y+1.5), (146, 149), group='fastener', piece=sc, ok={'shaft': 'clamps the flat', pc+' insert': 'thread'}, **kw)
    box(sc+' head', (x-11.5, x-8.5), (y-2.75, y+2.75), (144.75, 150.25), group='fastener', piece=sc, ok={pc+' 40T': 'counterbored', sc: 'one screw'}, **kw)
drive_pulley('centre', A, A, True)
cyl('centre pulley spigot', (A, A), 8, 135, 142, hole=5.8, piece='centre pulley', steers=True)
cyl('centre pulley collar', (A, A), 11, 142, 143, hole=5.8, piece='centre pulley', steers=True)
drive_pulley('motor', M, M, False)
add('motor stub 5 hex', 'shaft', 'hex', [M, M, (131+152)/2], flats=5, len=21, axis='z', ok={'motor': 'hex socket', 'motor boss': 'hex socket'})

u = (1/math.sqrt(2), 1/math.sqrt(2)); n = (u[1], -u[0]); mid = ((A+M)/2, (A+M)/2)
for s, nm in ((1, '+'), (-1, '-')):
    add(f'top belt {nm}', 'belt', 'box', [mid[0]+s*n[0]*pr(40), mid[1]+s*n[1]*pr(40), 147.5], size=[round(c_top, 2), 1.4, 6], rot=[0, 0, 45])
off = pr(40) + 0.7 + 5 - 2.0
IT = (A + 0.65*(M-A) + n[0]*off, A + 0.65*(M-A) + n[1]*off)
cyl('top idler', IT, 10, 143, 152, hole=6.2, piece='top idler', ok={'top belt +': 'idler presses the belt'})
screw('top idler screw M3x20', IT, 129, 149, 'hi', ok={'top idler': 'sunk in roller', 'deck': 'slot', 'top idler nylock': 'thread'})
cyl('top idler washer', IT, 7, 134.5, 135, hole=3.2, group='fastener')
cyl('top idler nylock', IT, 6.2, 130.5, 134.5, hole=3, group='fastener')

# ---------- motor ----------
add('motor', 'motor', 'hex', [M, M, FACE-50], flats=38, len=100, axis='z', rot=[0, 0, 15])
cyl('motor boss', (M, M), 22, FACE, FACE+6, group='motor_boss', piece='motor')
box('motor plug', (M-9, M+9), (M-9, M+9), (20, 35), group='plug')

# ---------- servo, horn, pulley, steering belt ----------
SY = (7, 47)
box('servo', (XS-10, XS+10), SY, (81, 124), group='servo')
box('servo ear 0', (XS-10, XS+10), (0, SY[0]), (111.5, 114), group='servo_ear', piece='servo')
box('servo ear 1', (XS-10, XS+10), (SY[1], 54), (111.5, 114), group='servo_ear', piece='servo')
cyl('servo spline', (XS, A), 6, 124, 129, group='servo_spline', piece='servo', ok={'horn': 'spline', 'horn screw': 'screw', 'servo pulley 34T': 'spline', 'servo pulley skirt': 'spline'})
box('servo plug', (XS-5, XS+5), (14, 24), (66, 81), group='plug')
cyl('horn', (XS, A), 16, 126, 128.5, hole=6, group='servo_horn', ok={'servo pulley 34T': 'horn let into the pulley', 'servo pulley skirt': 'horn let into the pulley', 'servo spline': 'spline'})
spv = 'servo pulley'
cyl(spv+' 34T', (XS, A), 24.5, 128.5, 133.5, hole=6, group='gear', piece=spv, ok=sbelt)
cyl(spv+' skirt', (XS, A), 24.5, 125.5, 128.5, hole=16.2, group='gear', piece=spv, ok=sbelt)
hs_ = [(XS-5.5, A), (XS+5.5, A)]
for i, (x, y) in enumerate(hs_):
    cyl(f'horn tapper {i}', (x, y), 2, 126, 131.5, group='fastener', piece=f'horn tapper {i}', ok={'horn': 'self-tapper', spv+' 34T': 'through', 'steer belt': 'sunk in the pulley'})
    cyl(f'horn tapper {i} head', (x, y), 4, 131.5, 133.5, group='fastener', piece=f'horn tapper {i}', ok={spv+' 34T': 'counterbored', f'horn tapper {i}': 'one screw'})
cyl('horn screw', (XS, A), 2.5, 126, 131, group='fastener', piece='horn screw', ok={spv+' 34T': 'through', 'servo spline': 'screw'})
cyl('horn screw head', (XS, A), 5, 131, 133.5, group='fastener', piece='horn screw', ok={spv+' 34T': 'counterbored', 'horn screw': 'one screw'})
r1, r2 = pr(T_st[1]), pr(T_st[0])
for s, nm in ((1, '+'), (-1, '-')):
    add(f'steer belt {nm}', 'belt', 'box', [A+c_st/2, A+s*(r1+r2)/2, 129.5], size=[round(c_st, 2), 1.4, 6], rot=[0, 0, round(s*math.degrees(math.asin((r2-r1)/c_st)), 2)])
ears = [(XS+dx, y) for dx in (-5, 5) for y in (3.5, 50.5)]
for i, (x, y) in enumerate(ears):
    screw(f'servo screw {i} M3x20', (x, y), 111.5, 131.5, 'lo', ok={'servo_ear': 'ear hole', 'mid': 'slot', f'servo nylock {i}': 'thread'})
    cyl(f'servo washer {i}', (x, y), 7, MT, MT+0.5, hole=3.2, group='fastener')
    cyl(f'servo nylock {i}', (x, y), 6.2, MT+0.5, MT+4.5, hole=3, group='fastener')

# ---------- sensor follower ----------
fo, mc = 'follower', 'magnet cap'
cyl('follower gear', (A, FY), 32, 108.5, 111.5, hole=6, group='gear', piece=fo, ok={tt+' gear 30T': 'spur mesh', 'follower screw M3x10': 'counterbored'})
cyl('follower collar', (A, FY), 11, 111.5, 112.5, hole=3.4, piece=fo)
cyl('follower spigot', (A, FY), 8, 112.5, 115.5, hole=3.4, piece=fo)
cyl('cap spigot', (A, FY), 8, 115.5, 119.5, hole=4.6, piece=mc)
cyl('cap', (A, FY), 11, 119.5, 127.5, piece=mc, ok={'follower insert': 'insert', 'magnet': 'pocket', 'follower screw M3x10': 'screw'})
cyl('608 sensor', (A, FY), 22, 112.5, 119.5, hole=8, group='bearing')
cyl('follower insert', (A, FY), 4.6, 115.6, 121.3, hole=3, group='fastener', ok={'cap spigot': 'insert', 'follower screw M3x10': 'thread'})
screw('follower screw M3x10', (A, FY), 111.3, 121.3, 'lo', ok={'follower': 'through', 'follower collar': 'through', 'follower spigot': 'through', 'cap spigot': 'through'})
cyl('magnet', (A, FY), 6, 125, 127.5, group='magnet')
box('AS5600 chip', (A-2.5, A+2.5), (FY-3, FY+3), (128.7, 130.3), group='sensor', piece='AS5600 board')
box('AS5600 board', (A-11.5, A+11.5), (FY-11.5, FY+11.5), (130.3, 131.9), group='sensor', ok={'sensor screw': 'board hole'})
box('sensor plug', (A-26.5, A-11.5), (FY-5, FY+5), (130, 134), group='plug', ok={'AS5600 board': 'socket'})
br = 'top ring'
R6 = 21.5
cyl(br+' on 6003', (A, A), 37, MT, MT+2, hole=31.5, piece=br, ok={'6003 neck': 'clamps the outer ring'})
cyl(br+' on 608', (A, FY), 22, 119.5, MT, hole=18, piece=br)
ts = [(A+R6*math.cos(math.radians(v)), A+R6*math.sin(math.radians(v))) for v in (225, 315)] + [(A-14.5, FY)]
corn = [(A-8.5, FY-8.5), (A+8.5, FY+8.5)]; dowel = [(A+8.5, FY-8.5), (A-8.5, FY+8.5)]
plate(br+' flat', br, (A-18, A+11.5, FY-11.5, FY+11.5), (MT, MT+2), [sq(A, FY, 7)] + [sq(x, y, 1.7) for x, y in ts] + [sq(x, y, 2.3) for x, y in corn])
plate(br+' arm', br, (A-19, A-11, A-19, FY-11.5), (MT, MT+2), [sq(*ts[0], 1.7)])
for i, (x, y) in enumerate(ts):
    cyl(f'{br} ear {i}', (x, y), 7, MT, MT+2, hole=3.4, piece=br)
    screw(f'ring screw {i} M3x6', (x, y), MT+2-6, MT+2, 'hi', ok={'mid': 'into insert', f'ring insert {i}': 'thread', br: 'through'})
    cyl(f'ring insert {i}', (x, y), 4.6, MT-5.7, MT, hole=3, group='fastener', ok={'mid': 'heat-set insert'})
for i, (x, y) in enumerate(corn):
    cyl(f'{br} boss {i}', (x, y), 7.5, MT, MT+2, hole=4.6, piece=br)
    cyl(f'{br} post {i}', (x, y), 7.5, MT+2, 130.3, hole=4.6, piece=br)
    cyl(f'sensor insert {i}', (x, y), 4.6, 124.6, 130.3, hole=3, group='fastener', ok={f'sensor screw {i} M3x6': 'thread', br: 'heat-set insert'})
    screw(f'sensor screw {i} M3x6', (x, y), 125.9, 131.9, 'hi', ok={'AS5600 board': 'board hole', f'sensor insert {i}': 'thread'})
for i, (x, y) in enumerate(dowel):
    cyl(f'{br} dowel post {i}', (x, y), 6, MT+2, 130.3, piece=br)
    cyl(f'{br} dowel pin {i}', (x, y), 2.5, 130.3, 132, piece=br, ok={'AS5600 board': 'locating pin'})

# ---------- mid plate ----------
mp = 'mid plate'
posts = [(64, 52), (52, 93), (15, 15)]
frame_x = []
frame_low = [(f'frame insert low {i}', (x-2.3, x+2.3), (94.3, 100), (81.7, 86.3)) for i, x in enumerate((8, 30))]
mcuts = [(XS-10.2, 101, SY[0]-0.2, SY[1]+0.2),
         *[(56.6+2*i, 101, max(56.6, 129.9-(58.6+2*i)), 101) for i in range(9)], (74.6, 101, 56.6, 101)]
mcuts += [sq(x, y, 1.7) for x, y in ears]
levels = [MU, 111.75, 113.5, 114, 114.7, 117.8, 119.3, MT]
for k in range(len(levels)-1):
    z0, z1 = levels[k], levels[k+1]; zm = (z0+z1)/2
    cc = list(mcuts)
    if zm < 111.75: cc += [sq(A, A, 16.5), sq(A, FY, 16.5)]
    else:
        cc += [sq(A, A, 17.6 if zm < 113.5 else 17.5), sq(A, FY, 11)]
    if zm < 114: cc += [(XS-10.2, 101, 0, SY[0]), (XS-10.2, 101, SY[1], 54.2)]
    cc += [(x[0], x[1], y[0], y[1]) for _, x, y, z in frame_x if z[0] < zm < z[1]]
    if zm > 117.8: cc += [sq(x, y, 2.3) for x, y in ts + posts]
    plate(f'{mp} {k}', mp, (0.5, 100, 0.5, 100), (z0, z1), cc)
cyl(mp+' 6003 lip', (A, A), 38, 111.75, 113.5, hole=31.5, piece=mp)
cyl(mp+' 6003 seat', (A, A), 38, 113.5, MT, hole=35, piece=mp) if False else None
cyl(mp+' 608 lip', (A, FY), 24, 111.75, 112.5, hole=18, piece=mp)
cyl(mp+' 608 seat', (A, FY), 24, 112.5, MT, hole=22, piece=mp)
# skirt on the y = 100 face for the two low frame screws
plate(mp+' skirt', mp, (1, 40, 92, 100), (80, 81.7), [])
plate(mp+' skirt mid', mp, (1, 40, 92, 100), (81.7, 86.3), [(x[0], x[1], y[0], y[1]) for _, x, y, z in frame_low])
plate(mp+' skirt top', mp, (1, 40, 92, 100), (86.3, MU), [])
for name, x, y, z in frame_x + frame_low:
    box(name, x, y, z, group='fastener', ok={'mid': 'heat-set insert'})
for i, (x, y) in enumerate(posts):
    cyl(f'post insert {i}', (x, y), 4.6, MT-5.7, MT, hole=3, group='fastener', ok={'mid': 'heat-set insert'})

# ---------- deck with posts and the frame tab ----------
dk = 'deck'
ms = [(M+16*math.cos(math.radians(a)), M+16*math.sin(math.radians(a))) for a in (105, 165, 285, 345)]
dcuts = [sq(A, A, 14), sq(M, M, 11.5), sq(*IT, 1.7)] + [sq(x, y, 1.7) for x, y in ms + posts]
plate(dk, dk, (10, 99.7, 10, 92), (FACE, FACE+4), dcuts)
frame_top = [(f'frame insert top {i}', (x-2.3, x+2.3), (94.3, 100), (133.7, 138.3)) for i, x in enumerate((14, 34))]
plate(dk+' back', dk, (10, 99.7, 92, 100), (FACE, FACE+4), [sq(M, M, 11.5), sq(*IT, 1.7)] + [sq(x, y, 1.7) for x, y in ms + posts] + [(x[0], x[1], y[0], y[1]) for _, x, y, z in frame_top])
plate(dk+' tab', dk, (8, 40, 92, 100), (131, FACE), [(x[0], x[1], y[0], y[1]) for _, x, y, z in frame_top])
for name, x, y, z in frame_top:
    box(name, x, y, z, group='fastener', ok={'deck': 'heat-set insert'})
cyl(dk+' 608 seat', (A, A), 30, FACE, 142, hole=22, piece=dk)
cyl(dk+' 608 lip', (A, A), 30, 134.2, FACE, hole=18, piece=dk)
for i, (x, y) in enumerate(posts):
    cyl(f'{dk} post {i}', (x, y), 8, MT, FACE, hole=3.4, piece=dk, ok={f'post screw {i} M3x20': 'through'})
    screw(f'post screw {i} M3x20', (x, y), FACE+4-20, FACE+4, 'hi', ok={'deck': 'through', 'mid': 'into insert', f'post insert {i}': 'thread'})
for i, (x, y) in enumerate(ms):
    screw(f'motor screw {i} M3x8', (x, y), FACE-4, FACE+4, 'hi', ok={'motor': 'tapped face hole', 'deck': 'through'})

# ---------- same printed piece may overlap itself ----------
names = {}
for p in P: names.setdefault(p['_piece'], []).append(p['name'])
printed = ['wheel', 'wheel sleeve', 'hex bush A', 'hex bush B', cs, 'pod idler', 'yoke', 'axle cover', 'turntable', 'pinion',
           'steering pulley', 'top ring', 'centre pulley', 'motor pulley', 'servo pulley', 'top idler', 'follower', 'magnet cap', 'mid plate', 'deck']
# deck posts belong to the deck
names['deck'] += [f'deck post {i}' for i in range(3)]
for i in range(3): names.pop(f'deck post {i}', None)
owner = {nm: k for k, v in names.items() for nm in v}
for p in P:
    k = owner[p['name']]; p['piece'] = k; del p['_piece']
    for o in names[k]:
        if o != p['name']: p.setdefault('ok_with', {})[o] = 'same part'

# ---------- assembly: (step, parts, path as offsets from the final place, ending at 0) ----------
S = []
def step(text, parts=(), path=None, group=None, key=None, key_from=None):
    S.append(dict(step=text, parts=list(parts), path=path or [], group=group, key=key))
def pc(k): return names[k]
def down(h=60): return [(0, 0, h)]
def up(h=60): return [(0, 0, -h)]
def along(axis, d): return [tuple(d if i == 'xyz'.index(axis) else 0 for i in range(3))]

for t in ['yoke, disc screw 1', 'yoke, disc screw 2', 'yoke, disc screw 3', 'yoke, disc screw 4', 'yoke, tie screw 1', 'yoke, tie screw 2', 'idler pin', 'pinion', 'turntable neck 1', 'neck 2', 'neck 3',
          'centre pulley', 'motor pulley', 'magnet cap', 'top ring, sensor post 1', 'sensor post 2', 'mid plate, top ring 1', 'mid plate, top ring 2', 'mid plate, top ring 3',
          'mid plate, deck post 1', 'deck post 2', 'deck post 3', 'frame skirt 1', 'frame skirt 2', 'deck frame tab 1', 'deck frame tab 2']:
    step('set insert: ' + t)
for t in ['cut centre shaft %g mm' % round(152-zc-11, 1), 'cut cross axle 51 mm', 'cut wheel axle 48 mm', 'cut motor stub 21 mm', 'solder the sensor cable to the AS5600 board']:
    step(t)
# wheel
step('stretch the TPU tread on the wheel', ['wheel'] + pc('wheel')[1:], down(0), 'wheel')
step('press 608 A into the wheel', ['608 wheel A'], along('y', -40), 'wheel')
step('push the sleeve through 608 A', pc('wheel sleeve'), along('y', 50), 'wheel')
step('press 608 B into the pulley face, onto the sleeve', ['608 wheel B'], along('y', 40), 'wheel')
step('loop the pod belt over the wheel pulley (the spool goes into it as both slide in)')
# yoke
step('yoke: place the yoke', pc('yoke') + [f'disc insert {i}' for i in range(4)] + [f'tie insert {i}' for i in range(2)], group='yoke')
def side_in(dy): return [(60, dy, 0), (0, dy, 0)]
step('slide 608 cross A in from the side and into its pocket', ['608 cross A'], side_in(7.0), 'yoke')
step('slide 608 cross B in and into its pocket', ['608 cross B'], side_in(-7.0), 'yoke')
step('push hex bush A into 608 A', pc('hex bush A'), side_in(7.5), 'yoke')
step('push hex bush B into 608 B', pc('hex bush B'), side_in(-7.5), 'yoke')
step('slide the cross spool in from the side', pc(cs), along('x', 60), 'yoke')
step('slide the wheel with its belt in from the side', pc('wheel') + pc('608 wheel A') + pc('608 wheel B') + pc('wheel sleeve'), along('x', 70), 'yoke')
step('push the wheel axle in through plate A', ['wheel axle 5 hex'], along('y', -60), 'yoke')
step('push the cross axle in through plate A', ['cross axle 5 hex'], along('y', -60), 'yoke')
step('put the axle cover on plate A', pc('axle cover'), along('y', -30), 'yoke')
step('hold the idler pin in the yoke, under the belt', pc('pod idler') + ['idler insert'], along('x', 60), 'yoke')
step('drive the idler M3x10 through the plate B slot', pc('idler screw M3x10'), along('y', 30), 'yoke', key=(0, 1, 0))
step('adjust: tension the pod belt, tighten the idler screw', pc('idler screw M3x10'), None, 'yoke', key=(0, 1, 0))
step('drive tie screw 1 M3x50', pc('tie screw 0 M3x50'), along('y', -55), 'yoke', key=(0, -1, 0))
step('drive tie screw 2 M3x50', pc('tie screw 1 M3x50'), along('y', -55), 'yoke', key=(0, -1, 0))
# turntable
step('take the turntable', pc(tt) + [f'pulley insert {i}' for i in range(3)], group='tt')
step('push 608 pod up into the turntable', ['608 pod'], up(30), 'tt')
step('push the pinion spigot up into 608 pod', pc('pinion') + ['pinion insert'], up(30), 'tt')
step('drop the centre shaft down the neck into the pinion', ['centre shaft 5 hex'], down(80), 'tt')
step('tighten the pinion M3x6 on the shaft flat', pc(ps), along('x', -30), 'tt', key=(-1, 0, 0))
step('lower the turntable onto the yoke, pinion into the crown', [], down(60), 'yoke+tt')
for i in range(4): step(f'drive disc screw {i+1} M3x12', pc(f'disc screw {i} M3x12'), down(30), 'yoke+tt', key=(0, 0, 1))
# mid plate
step('take the mid plate', pc(mp) + [f'ring insert {i}' for i in range(3)] + [f'post insert {i}' for i in range(3)] + [x[0] for x in frame_x + frame_low], group='mid')
step('drop the 6003 into the mid plate seat from above', ['6003 neck'], down(40), 'mid')
step('drop 608 sensor into its seat from above', ['608 sensor'], down(30), 'mid')
step('push the follower spigot up into 608 sensor', pc(fo), up(30), 'mid')
step('push the magnet into the cap (check by compass)', ['magnet'] + pc(mc) + ['follower insert'], None, 'mid')
step('set the magnet cap on 608 sensor', [], None, 'mid')
step('drive M3x10 up through the follower into the cap', pc('follower screw M3x10'), up(30), 'mid', key=(0, 0, -1))
step('set the top ring over both bearings', pc('top ring') + [f'sensor insert {i}' for i in range(2)], down(30), 'mid')
for i in range(3): step(f'drive top ring screw {i+1} M3x6', pc(f'ring screw {i} M3x6'), down(30), 'mid', key=(0, 0, 1))
step('place the AS5600 board on the posts', pc('AS5600 board'), down(30), 'mid')
for i in range(2): step(f'drive sensor screw {i+1} M3x6', pc(f'sensor screw {i} M3x6'), down(30), 'mid', key=(0, 0, 1))
step('lower the mid plate over the neck until the 6003 sits on its boss', [], down(60), 'yoke+tt+mid')
# steering
step('set the steering pulley on the neck', pc(sp), down(30), 'all')
for i in range(3): step(f'drive pulley screw {i+1} M3x20 into the neck', pc(f'pulley screw {i} M3x20'), down(30), 'all', key=(0, 0, 1))
step('put the servo up through the mid plate', pc('servo'), up(70), 'all')
for i in range(4): step(f'push servo screw {i+1} M3x20 up through the ear', pc(f'servo screw {i} M3x20'), up(40), 'all', key=(0, 0, -1))
for i in range(4): step(f'fit servo washer {i+1}', [f'servo washer {i}'], down(30), 'all')
for i in range(4): step(f'fit servo nylock {i+1} (leave loose)', [f'servo nylock {i}'], down(30), 'all')
step('press the horn on the spline', ['horn'], down(30), 'all')
step('set the 34T pulley over the horn', pc(spv), down(30), 'all')
for i in range(2): step(f'drive horn self-tapper {i+1}', pc(f'horn tapper {i}'), down(30), 'all', key=(0, 0, 1))
step('drive the horn centre screw', pc('horn screw'), down(30), 'all', key=(0, 0, 1))
step('loop the steering belt over both pulleys', ['steer belt +', 'steer belt -'], None, 'all')
step('adjust: slide the servo to tension, tighten its four screws', [], None, 'all')
# deck
step('take the deck', pc(dk) + [x[0] for x in frame_top], group='deck')
step('offer the motor up under the deck', ['motor', 'motor boss'], up(130), 'deck')
for i in range(4): step(f'drive motor screw {i+1} M3x8', pc(f'motor screw {i} M3x8'), down(30), 'deck', key=(0, 0, 1))
step('push the motor stub into the hex socket', ['motor stub 5 hex'], down(30), 'deck')
step('tighten the motor output set screw (part of the motor)')
step('drop 608 deck into its seat', ['608 deck'], down(30), 'deck')
step('lower deck and motor onto the mid plate, shaft through 608 deck', [], down(150), 'all+deck')
for i in range(3): step(f'drive post screw {i+1} M3x20', pc(f'post screw {i} M3x20'), down(30), 'all+deck', key=(0, 0, 1))
step('set the centre pulley on the shaft, into 608 deck', pc('centre pulley') + ['centre pulley insert'], down(30), 'all+deck')
step('tighten the centre pulley M3x6', pc('centre pulley screw M3x6'), along('x', -30), 'all+deck', key=(-1, 0, 0))
step('set the motor pulley on the stub', pc('motor pulley') + ['motor pulley insert'], down(30), 'all+deck')
step('tighten the motor pulley M3x6', pc('motor pulley screw M3x6'), along('x', -30), 'all+deck', key=(-1, 0, 0))
step('loop the 200 belt over both pulleys', ['top belt +', 'top belt -'], None, 'all+deck')
step('place the top idler roller', pc('top idler'), down(30), 'all+deck')
step('drop its M3x20 through the deck slot', pc('top idler screw M3x20'), down(30), 'all+deck', key=(0, 0, 1))
step('fit the top idler washer', ['top idler washer'], None, 'all+deck')
step('fit the top idler nylock (spanner, from the side)', ['top idler nylock'], None, 'all+deck')
step('adjust: tension the top belt, tighten the idler', pc('top idler screw M3x20'), None, 'all+deck', key=(0, 0, 1))
step('plug the motor power cable', ['motor plug'])
step('plug the encoder cable')
step('plug the servo lead', ['servo plug'])
step('plug the sensor cable', ['sensor plug'])
step('pod belt, top belt: spin the wheel by hand and re-check tension')
for i in range(4): step(f'fit the module to the frame: frame screw {i+1} M3x10')
step('read the sensor zero with the wheel straight and enter it in code')

# ---------- pieces ----------
vol = {k: sum(solid(p).volume for p in P if p['piece'] == k) for k in names}
pieces = []
def pr_(what, k, f=0.6, grams=None): pieces.append(dict(what=what, kind='printed', qty=1, grams=grams or max(1, round(vol[k]*1.27e-3*f))))
def bought(what, part, qty=1, kind='bought'): pieces.append(dict(what=what, kind=kind, part=part, qty=qty))
pr_('wheel with 44T pulley', 'wheel', 0.4); pr_('TPU tread', 'wheel', grams=14)
for k in printed[1:]:
    pr_(k, k, {'mid plate': 0.45, 'deck': 0.55, 'yoke': 0.75, 'turntable': 0.75}.get(k, 0.75))
bought('HD Hex + UltraPlanetary with one 3:1 cartridge', 'REV-41-1600')
bought('MG995 360 servo (with horn, horn screws)', 'MG995-360')
bought('horn, centre screw and two self-tappers from the servo bag', 'MG995-360', 4)
bought('AS5600 board 23 x 23', 'AS5600-board-23x23'); bought('6 x 2.5 diametric magnet', 'magnet-6x2.5')
bought('608-2RS bearing', '608-2RS', 6); bought('6003-2RS bearing', '6003-2RS')
bought('160 mm GT2 belt', 'GT2-160-6', 2); bought('200 mm GT2 belt', 'GT2-200-6')
bought('cut 5 hex shaft', 'REV-41-1362', 4)
bought('motor power, encoder and sensor cables (stock REV)', 'REV-cables', 3)
import re
count = {}
for k in names:
    m = re.search(r'M3x\d+', k)
    if m and k not in printed: count[m[0]] = count.get(m[0], 0) + 1
count['M3x10'] += 4                                            # frame screws
for size, n_ in sorted(count.items()):
    bought(f'{size} screw' + (' (countersunk)' if size == 'M3x12' else ''), f'M3x{size[3:]}-' + ('CSK' if size == 'M3x12' else 'SHCS'), n_, 'fastener')
n_nyl = sum(1 for p in P if p['name'].endswith('nylock')); bought('M3 nylock', 'M3-nylock', n_nyl, 'fastener')
n_w = sum(1 for p in P if 'washer' in p['name']); bought('M3 washer', 'M3-washer', n_w, 'fastener')
n_ins = sum(1 for p in P if 'insert' in p['name']); bought('M3 x 5.7 heat-set insert', 'M3x5.7-insert', n_ins, 'insert')
assert n_ins == sum(1 for s in S if s['step'].startswith('set insert')), (n_ins, 'insert steps')

design = dict(layout='two-belt-bevel', wheel=dict(d=D, width=W), axis=[A, A], cartridges=[3],
    drive=[dict(what='top belt 40:40', ratio=1, side='before'), dict(what='bevel 12:20', ratio=BEV[1]/BEV[0], side='after'), dict(what='pod belt 22:44', ratio=T_pod[1]/T_pod[0], side='after')],
    steer=[dict(what='steering belt 34T servo to 32T pod', ratio=T_st[0]/T_st[1], radius=round(pr(T_st[1]), 3), play=0.2)],
    sensor=dict(wheel_turns=1, centring=0.25, stages=[dict(what='spur 30:30 m1', ratio=1, radius=15, play=0.2)]),
    belts=[dict(length=200, teeth=list(T_top), centre=round(c_top, 2)), dict(length=160, teeth=list(T_pod), centre=round(c_pod, 2)), dict(length=160, teeth=list(T_st), centre=round(c_st, 2))],
    parts=P, pieces=pieces, steps=[s['step'] for s in S], assembly=S)
json.dump(design, open(HERE/'design.json', 'w'), indent=0)
print('zc', zc, 'XS', XS, 'XI', XI, 'inserts', n_ins, count)
