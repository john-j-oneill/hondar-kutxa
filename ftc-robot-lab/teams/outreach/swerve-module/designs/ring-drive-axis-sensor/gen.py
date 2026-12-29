"""Writes design.json. Run from anywhere: python3 gen.py. Sizes in mm; x, y from the robot's outer corner."""
import json, math, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4] / 'games/swerve-module'))
from check_design import belt_centre

P = dict(axis=38.0, D=60.0, W=25.0, m=1.25, ringT=23, podT=16, cpT=13, crownT=27, upT=34, jackT=19,
         drvT=40, srvT=36, neckT=30, motor=(77.2, 78.95), cart=76/21)
m = P['m']; R, rp, rcp, rc, R2, rj = [P[k]*m/2 for k in ('ringT', 'podT', 'cpT', 'crownT', 'upT', 'jackT')]
e = R + rp; J = R2 + rj; ax = P['axis']; A = (ax, ax); z0 = P['D']/2; W = P['W']; M = P['motor']
pr = lambda t: t/math.pi                       # GT2 pitch radius
Cd = belt_centre(200, P['drvT'], P['drvT']); Cs = belt_centre(160, P['neckT'], P['srvT'])
d = math.dist(A, M); phi = math.atan2(M[1]-ax, M[0]-ax) + math.acos((J*J + d*d - Cd*Cd)/(2*J*d))
Jk = (ax + J*math.cos(phi), ax + J*math.sin(phi))
belt_dir = math.degrees(math.atan2(Jk[1]-M[1], Jk[0]-M[0])) % 360
S = (ax + math.sqrt(Cs**2 - 1), ax - 1)        # servo shaft
C = (ax, ax + e)                               # side shaft

parts = []
def add(name, group, shape, at, body=None, steers=False, ok=None, **kw):
    p = dict(name=name, group=group, shape=shape, at=[round(v, 3) for v in at], **kw)
    if steers: p['steers'] = True
    p['_body'] = body; p['ok_with'] = dict(ok or {}); parts.append(p); return p
def box(n, g, x, y, z, **kw):
    add(n, g, 'box', [(x[0]+x[1])/2, (y[0]+y[1])/2, (z[0]+z[1])/2],
        size=[round(x[1]-x[0], 3), round(y[1]-y[0], 3), round(z[1]-z[0], 3)], **kw)
def cyl(n, g, xy, z, dia, **kw): add(n, g, 'cyl', [*xy, (z[0]+z[1])/2], d=round(dia, 3), len=round(z[1]-z[0], 3), **kw)
def tube(n, g, xy, z, dia, hole, **kw):
    add(n, g, 'tube', [*xy, (z[0]+z[1])/2], d=round(dia, 3), hole=round(hole, 3), len=round(z[1]-z[0], 3), **kw)
def ytube(n, g, y, dia, hole, **kw):           # along the axle
    add(n, g, 'tube', [ax, ax+(y[0]+y[1])/2, z0], d=round(dia, 3), hole=round(hole, 3), len=round(y[1]-y[0], 3), axis='y', **kw)
def hexs(n, xy, z, **kw): add(n, 'shaft', 'hex', [*xy, (z[0]+z[1])/2], flats=5, len=round(z[1]-z[0], 3), **kw)
def bar(n, g, p, q, w, z, **kw):               # a box from point p to point q
    add(n, g, 'box', [(p[0]+q[0])/2, (p[1]+q[1])/2, (z[0]+z[1])/2], size=[round(math.dist(p, q), 3), w, round(z[1]-z[0], 3)],
        rot=[0, 0, round(math.degrees(math.atan2(q[1]-p[1], q[0]-p[0])), 3)], **kw)
def screw(n, seat, length, axis='z', sign=-1, head=3.0, hd=5.5, **kw):   # sign: way the shank points
    i = 'xyz'.index(axis)
    for tag, a, b, dia in (('h', 0, -head, hd), ('s', 0, length, 3.0)):
        c = list(seat); c[i] += sign*(a+b)/2
        add(n+'_'+tag, 'fastener', 'cyl', c, d=dia, len=abs(b-a), axis=axis, **kw)
def insert(n, at, axis='z', **kw): add(n, 'fastener', 'tube', at, d=4.6, hole=3.0, len=5.7, axis=axis, **kw)

# ---------------- wheel (all turns with the pod) ----------------
st = dict(steers=True)
ytube('tyre_and_hub', 'wheel', (-W/2, W/2), P['D'], 22, body='wheel', **st)
ytube('hub_shoulder', 'printed', (-5.5, 10), 22, 19, body='wheel', **st)
ytube('hub_ext', 'printed', (W/2, 17), 25.4, 22, body='wheel', **st)    # right bearing sits out, inside the crown: short axle lever
yc = e - rcp                                   # crown pitch plane
ytube('crown_disc', 'gear', (W/2, yc-1.25), 2*rc+6, 2*rc-6, body='wheel', **st)
ytube('crown_teeth', 'gear', (yc-1.25, yc+1.25), 2*rc+6, 2*rc-6, body='wheel', ok={'crown_pinion': 'face gear mesh'}, **st)
ytube('wheel_brg_left', 'bearing', (-12.5, -5.5), 22, 8, **st)
ytube('wheel_brg_right', 'bearing', (10, 17), 22, 8, **st)
ytube('sleeveL_flange', 'printed', (-13, -12.5), 11, 5.8, body='sleeveL', **st)
ytube('sleeveL_stub', 'printed', (-12.5, -5.5), 8, 5.8, body='sleeveL', **st)
ytube('sleeveR_stub', 'printed', (10, 17), 8, 5.8, body='sleeveR', **st)
face = yc + 1.25 + 0.6                         # right arm's inner face
ytube('sleeveR_flange', 'printed', (17, face), 11, 5.8, body='sleeveR', **st)
add('axle', 'shaft', 'hex', [ax, ax+5, z0], flats=5, len=48, axis='y', ok={'fk_armL': 'blind socket', 'fk_web': 'hex bore'}, **st)

# ---------------- pod fork: deck, neck and both arms, one print ----------------
fk = dict(body='fork', steers=True)
def rel(x, y): return (ax+x[0], ax+x[1]), (ax+y[0], ax+y[1])
def fbox(n, x, y, z, **kw): box(n, 'printed', *rel(x, y), z, **fk, **kw)
fbox('fk_deck', (-17.5, 17.5), (-22, 12), (61.5, 69))
for s, t in ((-1, 'a'), (1, 'b')):
    fbox('fk_side'+t, sorted((s*11, s*17.3)), (12, 32.2), (61.5, 69))
    fbox('fk_rib'+t, sorted((s*17.5, s*22)), (-22, 27), (61.5, 74.5))
    bar('fk_arcA'+t, 'printed', (ax+s*11.8, ax+31.8), (ax+s*3.5, ax+e+11.2), 1.0, (61.5, 69), **fk)
    fbox('fk_wallB'+t, sorted((s*11, s*12)), (face, 31), (54, 61.5))
    fbox('fk_leg'+t, sorted((s*12, s*19.5)), (face, 29), (31, 61.5))
fbox('fk_backA', (-4, 4), (e+11, e+11.5), (61.5, 69))
tube('fk_lip', 'printed', C, (61, 62), 22.6, 19, **fk)
fbox('fk_armL', (-14, 14), (-22, -13), (22, 61.5))
fbox('fk_web', (-19.5, 19.5), (face, 29), (21.5, 34))
fbox('fk_post', (-3, 3), (21.4, 27.4), (34, 42.7))
cyl('neck_low', 'printed', A, (69, 76), 19.5, **fk)
cyl('neck', 'printed', A, (76, 116.4), 16.9, **fk)
box('neck_square', 'printed', (ax-5, ax+5), (ax-5, ax+5), (116.4, 121.6), **fk)
# axle set screw, from below
insert('ins_axle', [ax, ax+23.5, 24.35], ok={'fk_web': 'heat-set insert'}, **st)
screw('set_axle', [ax, ax+23.5, 21.5], 6, sign=1, ok={'ins_axle': 'thread', 'fk_web': 'thread', 'axle': 'tip on the flat'}, **st)

# ---------------- side shaft ----------------
tube('brg_B', 'bearing', C, (54, 61), 22, 8, **st)
tube('brg_A', 'bearing', C, (62, 69), 22, 8, **st)
cyl('cp_floor', 'gear', C, (43, 44), 2*rcp, body='crown_pinion', **st)
tube('crown_pinion', 'gear', C, (44, 50), 2*rcp, 5.8, body='crown_pinion', **st)
tube('cp_boss', 'gear', C, (50, 53.8), 11, 5.8, body='crown_pinion', **st)
tube('pp_journal', 'gear', C, (54, 69), 8, 5.8, body='pod_pinion', **st)
tube('pp_boss', 'gear', C, (69, 69.5), 11, 5.8, body='pod_pinion', **st)
tube('pod_pinion', 'gear', C, (69.5, 74), 2*rp, 5.8, body='pod_pinion', **st)
cyl('pp_cap', 'gear', C, (74, 74.5), 2*rp-2*m-0.5, body='pod_pinion', **st)
hexs('side_shaft', C, (44, 74), ok={'fk_lip': 'clear'}, **st)

# ---------------- ring: 23T below, 34T above with its 6003, one print ----------------
tube('ring_teeth', 'gear', A, (69.5, 74.5), 2*R, 20.4, body='ring', ok={'pod_pinion': 'gear mesh'})
tube('ring_hub', 'gear', A, (74.5, 75), 27, 20.4, body='ring')
tube('ring_floor', 'gear', A, (75, 75.6), 2*R2, 20.4, body='ring')
tube('ring_seat', 'gear', A, (75.6, 76), 2*R2, 31, body='ring')
tube('ring_gear', 'gear', A, (76, 86), 2*R2, 35, body='ring', ok={'jack_gear': 'gear mesh'})
tube('brg_ring', 'bearing', A, (76, 86), 35, 17)
tube('spacer1', 'printed', A, (86, 86.6), 22, 17.1, **st)
tube('brg_neck_low', 'bearing', A, (86.6, 96.6), 35, 17)
tube('spacer2', 'printed', A, (96.6, 106.6), 22, 17.1, **st)
tube('brg_neck_up', 'bearing', A, (106.6, 116.6), 35, 17)

# ---------------- neck pulley, magnet, radial screw ----------------
tube('npu_hub', 'gear', A, (116.6, 121.6), 24, 14.2, body='neckpulley', **st)
for i, (dx, dy) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1))):   # socket walls: the neck's 10 mm square, 5 deep
    w = (1.6, 9.6) if dx else (9.6, 1.6)
    box(f'npu_wall{i}', 'gear', (ax+dx*5.85-w[0]/2, ax+dx*5.85+w[0]/2), (ax+dy*5.85-w[1]/2, ax+dy*5.85+w[1]/2), (116.6, 121.6),
        body='neckpulley', ok={'ins_neck': 'heat-set insert', 'set_neck_h': 'thread', 'set_neck_s': 'thread'}, **st)
tube('npu_mid', 'gear', A, (121.6, 123), 24, 6.1, body='neckpulley', **st)
cyl('neck_pulley', 'gear', A, (123, 129), 2*pr(P['neckT']), body='neckpulley', ok={'belt': 'teeth'}, **st)
tube('npu_top', 'gear', A, (129, 132.5), 19, 6.1, body='neckpulley', **st)
cyl('magnet', 'magnet', A, (130, 132.5), 6, ok={'neck_pulley': 'pocket'}, **st)
insert('ins_neck', [ax, ax-8.15, 119.8], 'y', ok={'npu_hub': 'heat-set insert', 'npu_mid': 'heat-set insert'}, **st)
screw('set_neck', [ax, ax-11, 119.8], 6, 'y', 1, ok={'ins_neck': 'thread', 'npu_hub': 'thread', 'npu_mid': 'thread', 'neck_square': 'tip in a groove'}, **st)

# ---------------- jackshaft ----------------
tube('jack_gear', 'gear', Jk, (77, 85), 2*rj, 5.8, body='jack_gear')
tube('jg_boss', 'gear', Jk, (85, 86), 11, 5.8, body='jack_gear')
tube('jg_hub', 'gear', Jk, (86, 92), 18, 5.8, body='jack_gear')
tube('jg_journal', 'gear', Jk, (92, 99), 8, 5.8, body='jack_gear')
tube('brg_jack_low', 'bearing', Jk, (92, 99), 22, 8)
tube('brg_jack_up', 'bearing', Jk, (118, 125), 22, 8)
tube('jp_journal', 'gear', Jk, (118, 125.5), 8, 5.8, body='jack_pulley')
tube('jp_hub', 'gear', Jk, (125.5, 136.6), 18, 5.8, body='jack_pulley')
tube('jp_teeth', 'gear', Jk, (136.6, 143.4), 2*pr(P['drvT']), 5.8, body='jack_pulley', ok={'belt': 'teeth'})
cyl('jp_cap', 'gear', Jk, (143.4, 144.4), 27, body='jack_pulley')
hexs('jack_shaft', Jk, (77, 143.4))
def radial(n, c, z, body, hub, shaft):
    insert('ins_'+n, [c[0]-5.65, c[1], z], 'x', ok={hub: 'heat-set insert'})
    screw('set_'+n, [c[0]-8.5, c[1], z], 6, 'x', 1, ok={'ins_'+n: 'thread', hub: 'thread', shaft: 'tip on the flat'})
radial('jg', Jk, 89, 'jack_gear', 'jg_hub', 'jack_shaft')
radial('jp', Jk, 131, 'jack_pulley', 'jp_hub', 'jack_shaft')

# ---------------- motor ----------------
add('motor', 'motor', 'hex', [*M, 75], flats=38, len=100, rot=[0, 0, round((belt_dir+30) % 60 - 30, 3)])
cyl('motor_boss', 'motor_part', M, (125, 131), 22, ok={'motor_shaft': 'hex socket', 'set_boss': 'kit set screw hole'})
tube('mp_hub', 'gear', M, (131.3, 136.6), 18, 5.8, body='motor_pulley')
tube('mp_teeth', 'gear', M, (136.6, 143.4), 2*pr(P['drvT']), 5.8, body='motor_pulley', ok={'belt': 'teeth'})
cyl('mp_cap', 'gear', M, (143.4, 144.4), 27, body='motor_pulley')
hexs('motor_shaft', M, (121.5, 143.4), ok={'motor': 'output socket'})
radial('mp', M, 134, 'motor_pulley', 'mp_hub', 'motor_shaft')
screw('set_boss', [M[0], M[1]-8.2, 126.7], 6, 'y', 1, head=0.1, hd=3, ok={'motor_boss': 'set screw', 'motor_shaft': 'tip on the flat'})
for s, dy in ((0, 13.5), (1, -13.5)):
    box(f'plug_motor{s}', 'plug', (M[0]-4.5, M[0]+4.5), (M[1]+dy-4.5, M[1]+dy+4.5), (10, 25))

# ---------------- servo ----------------
sx, sy = S
box('servo', 'servo', (sx-10, sx+10), (sy-30, sy+10), (75, 118), ok={'servo_ears': 'same servo', 'servo_spline': 'same servo'})
box('servo_ears', 'servo_part', (sx-10, sx+10), (sy-37, sy+17), (104.9, 107.7))
cyl('servo_spline', 'servo_part', S, (118, 122), 6, ok={'servo_horn': '25T spline'})
tube('servo_horn', 'servo_part', S, (119, 122), 20, 6, ok={'servo_pulley': 'four horn screws'})
tube('servo_pulley', 'gear', S, (122, 130), 2*pr(P['srvT']), 6, ok={'belt': 'teeth'})
box('plug_servo', 'plug', (89.5, 95), (sy+10, sy+25), (77, 81))

# ---------------- belts ----------------
def run(n, c1, r1, c2, r2, z):
    L = math.dist(c1, c2); th = math.atan2(c2[1]-c1[1], c2[0]-c1[0]); beta = math.asin((r1-r2)/L)
    for s, tag in ((1, 'a'), (-1, 'b')):
        a = th + s*(math.pi/2 - beta)
        p1 = (c1[0]+(r1+0.7)*math.cos(a), c1[1]+(r1+0.7)*math.sin(a)); p2 = (c2[0]+(r2+0.7)*math.cos(a), c2[1]+(r2+0.7)*math.sin(a))
        bar(n+tag, 'belt', p1, p2, 1.3, (z-3, z+3))
run('belt_drive', M, pr(P['drvT']), Jk, pr(P['drvT']), 140)
run('belt_steer', A, pr(P['neckT']), S, pr(P['srvT']), 126)

# ---------------- fixed deck, one print ----------------
dk = dict(body='deck')
def dbox(n, x, y, z): box(n, 'printed', x, y, z, **dk)
def toward(a, b, r): t = r/math.dist(a, b); return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
tube('dk_housing', 'printed', A, (86.6, 116.6), 41, 35, **dk)
tube('dk_lip', 'printed', A, (96.6, 106.6), 35, 31, **dk)
tube('dk_jack_low', 'printed', Jk, (92, 99), 27, 22, **dk)
tube('dk_jack_mid', 'printed', Jk, (99, 118), 27, 18, **dk)
tube('dk_jack_up', 'printed', Jk, (118, 125), 27, 22, **dk)
tube('dk_jack_collar', 'printed', Jk, (125, 129), 27, 25, **dk)
bar('dk_rib_jack', 'printed', toward(A, Jk, 19), toward(Jk, A, 13), 10, (99, 116.6), **dk)
dbox('dk_wallx', (0, 3), (0, 58), (86.6, 116.6))
dbox('dk_wally', (0, 62), (0, 3), (86.6, 116.6))
dbox('dk_wally2', (50, 64), (0, 9), (86.6, 126))          # column beside flange 0's ledge
dbox('dk_corner', (3, 12), (3, 12), (86.6, 116.6))
bar('dk_rib_corner', 'printed', (8, 8), toward(A, (8, 8), 19), 9, (86.6, 116.6), **dk)
bar('dk_rib_wall', 'printed', (2, 56), toward(A, (2, 56), 19), 6, (86.6, 112), **dk)
dbox('dk_back', (3, 54), (92, 96), (96, 112))
dbox('dk_back_pad', (3, 54), (96, 99.9), (96, 112))
bar('dk_rib_back', 'printed', toward(Jk, (6, 93), 13), (6, 93), 6, (99, 112), **dk)
dbox('dk_post_m', (46, 54.5), (54, 66), (101, 129))
bar('dk_rib_m', 'printed', toward(A, (50, 58), 19), (50, 58), 8, (101, 116.6), **dk)
dbox('dk_rib_back2', (48, 53), (66, 92), (101, 112))
dbox('dk_cross', (52, 94), (54, 57.3), (92, 112))
dbox('dk_cross_up', (52, 86), (54, 57.3), (112, 125))
dbox('dk_cross_pad', (94, 99.9), (54, 57.3), (96, 112))
tube('dk_motorplate', 'printed', M, (125, 129), 38, 25.5, **dk)
dbox('dk_tie_m', (50, 62), (62, 76), (125, 129))
dbox('dk_tie_m2', (70, 88), (55, 63), (125, 129))
for n, y in (('a', (0, 7)), ('b', (47, 54))):
    dbox('dk_ledge_'+n, (sx-10, sx+9.6), y, (96.4, 104.9))
dbox('dk_ledge_tie', (62, sx-10), (0, 3), (96.4, 104.9))
for n, x in (('a', ax-22), ('b', ax+22)):
    dbox('dk_pad_'+n, (x-4.5, x+4.5), (ax-4, ax+4), (108, 116.6))
dbox('dk_padtie_a', (ax-19, ax-17.5), (ax-4, ax+4), (108, 116.6))
dbox('dk_padtie_b', (ax+17.5, ax+19), (ax-4, ax+4), (108, 116.6))
# four flanges under a frame ledge's screws; a lug under each takes shear
FL = ((68.0, 6.0, (64, 74), (0, 10)), (94.5, 58.0, (89, 99.9), (54, 62)),
      (5.0, 94.9, (0, 10), (86, 99.9)), (49.0, 94.9, (44, 54), (86, 99.9)))
LUG = ((64.5, 8.5), (97.5, 60.0), (8.5, 97.5), (45.5, 97.5))
for n, ((x, y, fx, fy), (lx, ly)) in enumerate(zip(FL, LUG)):
    dbox(f'dk_flange{n}', fx, fy, (118, 126))
    dbox(f'dk_lug{n}', (lx-1.5, lx+1.5), (ly-1.5, ly+1.5), (115, 118))
    insert(f'ins_frame{n}', [x, y, 115.15])            # in the frame's ledge
    screw(f'frame_scr{n}', [x, y, 126], 12, ok={f'dk_flange{n}': 'clearance hole', f'ins_frame{n}': 'thread'})
dbox('dk_col1', (76, 91.7), (54, 59), (100, 126))
dbox('dk_col2', (0, 10), (84, 92), (99, 126))
dbox('dk_col2b', (3, 8), (90, 92), (99, 112))
dbox('dk_col3', (44, 54), (84, 92), (99, 126))
dbox('dk_col3b', (46, 52), (90, 92), (99, 112))
# servo screws, two on a diagonal, both clear of the belt
for i, (x, y) in enumerate(((sx-5, sy-33.5), (sx+5, sy+13.5))):
    screw(f'srv_scr{i}', [x, y, 108.2], 16, ok={'servo_ears': 'ear hole', 'dk_ledge_a': 'slot', 'dk_ledge_b': 'slot',
                                                f'srv_nut{i}': 'thread', f'srv_wash{i}': 'washer'})
    tube(f'srv_wash{i}', 'fastener', (x, y), (107.7, 108.2), 7, 3.2, ok={'servo_ears': 'sits on the ear'})
    tube(f'srv_nut{i}', 'fastener', (x, y), (92.4, 96.4), 6, 3.0)
# motor screws: four of the six face holes, placed so the belt covers none
for i, a in enumerate((30, -30, 150, -150)):
    t = math.radians(belt_dir + a)
    screw(f'mot_scr{i}', [M[0]+16*math.cos(t), M[1]+16*math.sin(t), 129], 8,
          ok={'dk_motorplate': 'slot', 'motor': 'thread in motor face', 'dk_tie_m': 'slot', 'dk_tie_m2': 'slot'})
# ---------------- sensor bridge ----------------
br = dict(body='bridge')
for n, x in (('a', ax-22), ('b', ax+22)):
    box(f'br_post_{n}', 'printed', (x-4, x+4), (ax-4, ax+4), (116.6, 137.85), **br)
    insert(f'ins_br_{n}', [x, ax, 113.75], ok={f'dk_pad_{n}': 'heat-set insert', 'dk_housing': 'heat-set insert'})
    screw(f'br_scr_{n}', [x, ax, 141.2], 30, ok={f'br_post_{n}': 'clearance hole', 'br_bar': 'counterbore', f'ins_br_{n}': 'thread', f'dk_pad_{n}': 'thread', 'dk_housing': 'thread'})
box('br_bar', 'printed', (ax-26, ax+26), (ax-7, ax+7), (137.85, 143.85), **br)
box('sensor', 'sensor', (ax-11, ax+11), (ax-11, ax+11), (136.25, 137.85), ok={'sensor_chip': 'same board'})
box('sensor_chip', 'sensor_part', (ax-2.5, ax+2.5), (ax-2.5, ax+2.5), (134.5, 136.25))
for i, s in enumerate((-1, 1)):
    insert(f'ins_sn{i}', [ax+s*8.5, ax, 140.75], ok={'br_bar': 'heat-set insert'})
    screw(f'sn_scr{i}', [ax+s*8.5, ax, 136.25], 6, sign=1, head=2.0, ok={'sensor': 'board hole', f'ins_sn{i}': 'thread', 'br_bar': 'thread'})
box('plug_sensor', 'plug', (ax-4, ax+4), (ax-26, ax-11), (134.9, 137.9))

# ---- joints
def joint(a, others, why):
    for p in parts:
        if p['name'] == a: p['ok_with'].update({o: why for o in others})
joint('spacer1', ['brg_ring', 'brg_neck_low'], 'clamps the inner race')
joint('spacer2', ['brg_neck_low', 'brg_neck_up'], 'clamps the inner race')
for p in parts:
    if p['_body']:
        for q in parts:
            if q is not p and q['_body'] == p['_body']: p['ok_with'][q['name']] = 'same printed part'
    if p['name'].startswith(('set_', 'frame_scr', 'srv_scr', 'mot_scr', 'br_scr', 'sn_scr')):
        stem = p['name'].rsplit('_', 1)[0]
        p['ok_with'].update({stem+'_h': 'one screw', stem+'_s': 'one screw'})

vol = {}
for p in parts:
    b = p['_body'] or p['name']; s = p['shape']
    vol[b] = vol.get(b, 0) + (math.prod(p['size']) if s == 'box' else math.pi/4*(p['d']**2 - p.get('hole', 0)**2)*p['len'] if s in ('cyl', 'tube') else 0)
grams = lambda b, f: round(vol[b]*f*1.27/1000, 1)
bodies = {}
for p in parts:
    if p['_body']: bodies.setdefault(p['_body'], []).append(p['name'])
json.dump(bodies, open(HERE/'bodies.json', 'w'))
for p in parts:
    del p['_body']
    if not p['ok_with']: del p['ok_with']

pieces = []
def pc(what, kind, qty=1, part=None, g=None):
    x = dict(what=what, kind=kind, qty=qty)
    if part: x['part'] = part
    if g is not None: x['grams'] = g
    pieces.append(x)
for what, b, f in (('pod fork', 'fork', .7), ('fixed deck', 'deck', .5), ('sensor bridge', 'bridge', .6), ('wheel hub with crown', 'wheel', .35),
                   ('left wheel sleeve', 'sleeveL', 1), ('right wheel sleeve', 'sleeveR', 1), ('crown pinion', 'crown_pinion', .9),
                   ('pod pinion', 'pod_pinion', .9), ('ring gear', 'ring', .7), ('spacer 0.6', 'spacer1', 1), ('spacer 10', 'spacer2', 1),
                   ('neck pulley 30T', 'neckpulley', .9), ('servo pulley 36T', 'servo_pulley', .9), ('jack gear', 'jack_gear', .8),
                   ('jack pulley 40T', 'jack_pulley', .7), ('motor pulley 40T', 'motor_pulley', .7)):
    pc(what, 'printed', g=grams(b, f))
pc('TPU tyre', 'printed', g=round(math.pi*(30**2 - 26**2)*25*1.21/1000, 1))
for what, part, q in (('HD Hex with 4:1 cartridge', 'REV-41-1600', 1), ('MG995 with horn and its screws', 'MG995-360', 1),
                      ('AS5600 board', 'AS5600-board-22x22', 1), ('magnet 6 x 2.5', 'magnet-6x2.5', 1), ('6003 bearing', '6003-2RS', 3),
                      ('608 bearing', '608-2RS', 6), ('cut shaft: jack 67, side 30, axle 48, motor 22', 'REV-41-1347', 4),
                      ('GT2 200 belt (drive)', 'GT2-200-6', 1), ('GT2 160 belt (steering)', 'GT2-160-6', 1),
                      ('cable: sensor (cut REV cable)', 'REV-cables', 1), ('cable: motor power', 'REV-cables', 1), ('cable: encoder', 'REV-cables', 1)):
    pc(what, 'bought', q, part)
ins = sum(p['name'].startswith('ins_') for p in parts)
pc('heat-set insert (4 of them in the frame ledge)', 'insert', ins, 'M3x5.7-insert')
for L, q in ((6, 8), (8, 4), (12, 4), (16, 2), (30, 2)):
    pc(f'M3x{L} socket head', 'fastener', q, f'M3x{L}-SHCS')
pc('M3 nylock', 'fastener', 2, 'M3-nylock'); pc('M3 washer', 'fastener', 2, 'M3-washer')

steps = []
def s(*x): steps.extend(x)
s('cut shaft: jack 67', 'cut shaft: side 30', 'cut shaft: axle 48', 'cut shaft: motor 22', 'solder the sensor cable to the AS5600')
for n, c in (('pod fork (axle screw)', 1), ('neck pulley', 1), ('jack gear', 1), ('jack pulley', 1), ('motor pulley', 1),
             ('fixed deck (bridge posts)', 2), ('sensor bridge (board)', 2), ('frame ledge', 4)):
    s(*[f'insert {i+1} in {n}' for i in range(c)])
s('608 A into the fork deck from above', '608 B in from the right, up into the fork deck',
  '608 into the left face of the wheel', '608 into the right face of the wheel', 'left sleeve into its bearing', 'right sleeve into its bearing',
  'tyre onto the hub', 'lift the wheel up between the fork arms', 'push the axle in through the right arm', 'axle set screw from below',
  'slide the crown pinion in from the right side onto the post', 'drop the side shaft through A and B into the crown pinion', 'slide the pod pinion down over the shaft',
  'press the 6003 into the ring from above', 'ring down the neck into the pod pinion', 'spacer 0.6 on the neck',
  '6003 into the deck from below', 'spacer 10 into the deck from above', '6003 into the deck from above',
  '608 into the deck, jack lower', '608 into the deck, jack upper', 'jack gear up into the lower 608', 'jack shaft into the gear', 'set screw in the jack gear',
  'lower the deck onto the neck and ring', 'jack pulley onto the shaft and upper 608', 'set screw in the jack pulley',
  'neck pulley onto the square neck', 'set screw in the neck pulley, pushing down', 'magnet into the neck pulley; check with a compass',
  'motor shaft into the boss', 'tighten the boss set screw', 'motor up under the plate',
  'motor screw 1', 'motor screw 2', 'motor screw 3', 'motor screw 4', 'motor pulley onto the shaft', 'set screw in the motor pulley',
  'set the horn on the servo pulley', 'horn screw 1', 'horn screw 2', 'horn screw 3', 'horn screw 4', 'servo down into the deck',
  'servo screw 1', 'washer 1', 'nylock 1', 'servo screw 2', 'washer 2', 'nylock 2', 'push horn and pulley onto the spline', 'horn centre screw (with servo)',
  'loop the steering belt', 'loop the drive belt', 'adjust: slide the motor to tension the drive belt', 'adjust: slide the servo to tension the steering belt',
  'lay the AS5600 on the bridge', 'screw the board to the bridge: 1', 'board screw 2', 'bridge onto the deck', 'bridge screw 1', 'bridge screw 2',
  'plug: motor power into the motor', 'plug: encoder into the motor', 'plug: servo lead into the Servo Hub', 'plug: sensor into the Control Hub',
  'module into the frame from above: flange screw 1', 'flange screw 2', 'flange screw 3', 'flange screw 4',
  'place motor power cable along the frame', 'place encoder cable along the frame', 'adjust: set the sensor zero in software')

data = dict(layout='ring-drive-axis-sensor', wheel=dict(d=int(P['D']), width=int(W)), axis=[ax, ax], cartridges=[round(P['cart'], 2)],
    drive=[dict(what='GT2 belt motor to jackshaft', ratio=1, side='before'), dict(what='jack gear to ring', ratio=round(P['upT']/P['jackT'], 4), side='before'),
           dict(what='ring to pod pinion', ratio=round(P['podT']/P['ringT'], 4), side='after'), dict(what='crown pinion to crown', ratio=round(P['crownT']/P['cpT'], 4), side='after')],
    steer=[dict(what='GT2 belt servo to neck', ratio=round(P['srvT']/P['neckT'], 4), radius=round(pr(P['neckT']), 2), play=0.25)],
    sensor=dict(wheel_turns=1, centring=0.25, stages=[]),
    belts=[dict(length=200, teeth=[P['drvT'], P['drvT']], centre=round(Cd, 2)), dict(length=160, teeth=[P['neckT'], P['srvT']], centre=round(Cs, 2))],
    parts=parts, pieces=pieces, steps=steps)
json.dump(data, open(HERE/'design.json', 'w'), indent=1)
print('jack', [round(v, 1) for v in Jk], 'servo', [round(v, 1) for v in S], 'e', e, 'belt dir', round(belt_dir, 1), 'Cs', round(Cs, 2))
