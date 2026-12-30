"""Writes design.json. Run from anywhere: python3 gen.py. Sizes in mm; x, y from the robot's outer corner.
Sizes marked "measured" are from games/swerve-module/measured.md (the coach's parts and coupons)."""
import json, math, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4] / 'games/swerve-module'))
from check_design import belt_centre

P = dict(axis=38.0, D=60.0, W=25.0, m=1.25, ringT=23, podT=16, cpT=13, crownT=27, upT=34, jackT=19,
         drvT=40, srvT=36, neckT=30, motor=(77.96, 78.54), cart=76/21)
FIT = dict(hex_bore=5.08, hex_press=5.05, seat=0.15, insert_hole=4.2, insert_deep=7.0, dovetail=0.2)   # measured coupons
HORN_D, HORN_T, HORN_PCD = 20.7, 2.4, 14.5        # measured
HORN_TOP_OVER_TABS = 19.1                         # measured
MOTOR_LEN = 74.1 + 32.25 - 6                      # measured: top of output to the front of the can, plus the can
BOARD = (23.0, 23.5, 1.6); HOLES = 8.0            # AS5600 board, measured: four 3.6 holes on a 16 square
m = P['m']; R, rp, rcp, rc, R2, rj = [P[k]*m/2 for k in ('ringT', 'podT', 'cpT', 'crownT', 'upT', 'jackT')]
e = R + rp; J = R2 + rj; ax = P['axis']; A = (ax, ax); z0 = P['D']/2; W = P['W']; M = P['motor']
pr = lambda t: t/math.pi                       # GT2 pitch radius
Cd = belt_centre(200, P['drvT'], P['drvT']); Cs = belt_centre(160, P['neckT'], P['srvT'])
d = math.dist(A, M); phi = math.atan2(M[1]-ax, M[0]-ax) + math.acos((J*J + d*d - Cd*Cd)/(2*J*d))
Jk = (ax + J*math.cos(phi), ax + J*math.sin(phi))
belt_dir = math.degrees(math.atan2(Jk[1]-M[1], Jk[0]-M[0])) % 360
S = (ax + math.sqrt(Cs**2 - 0.25), ax+0.5)                # servo shaft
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
ytube('hub_shoulder', 'printed', (-8.5, 10), 22, 19, body='wheel', **st)
ytube('hub_extL', 'printed', (-15.5, -W/2), 25.4, 22, body='wheel', **st)   # both bearings sit out: shorter axle levers
ytube('hub_ext', 'printed', (W/2, 17), 25.4, 22, body='wheel', **st)
yc = e - rcp                                   # crown pitch plane
ytube('crown_disc', 'gear', (W/2, yc-1.25), 2*rc+6, 2*rc-6, body='wheel', **st)
ytube('crown_teeth', 'gear', (yc-1.25, yc+1.25), 2*rc+6, 2*rc-6, body='wheel', ok={'crown_pinion': 'face gear mesh'}, **st)
ytube('wheel_brg_left', 'bearing', (-15.5, -8.5), 22, 8, **st)
ytube('wheel_brg_right', 'bearing', (10, 17), 22, 8, **st)
ytube('sleeveL_flange', 'printed', (-16, -15.5), 11, 5.8, body='sleeveL', **st)
ytube('sleeveL_stub', 'printed', (-15.5, -8.5), 8, 5.8, body='sleeveL', **st)
ytube('sleeveR_stub', 'printed', (10, 17), 8, 5.8, body='sleeveR', **st)
face = yc + 1.25 + 0.6                         # right arm's inner face
ytube('sleeveR_flange', 'printed', (17, face), 11, 5.8, body='sleeveR', **st)
AXLE = (-19.0, 21.7)                           # 3 deep in the left arm, 3.6 in the right
add('axle', 'shaft', 'hex', [ax, ax+sum(AXLE)/2, z0], flats=5, len=round(AXLE[1]-AXLE[0], 2), axis='y', ok={'fk_armL': 'blind socket', 'fk_web': 'hex bore'}, **st)

# ---------------- pod fork: deck, neck and both arms, one print ----------------
fk = dict(body='fork', steers=True)
def rel(x, y): return (ax+x[0], ax+x[1]), (ax+y[0], ax+y[1])
def fbox(n, x, y, z, **kw): box(n, 'printed', *rel(x, y), z, **fk, **kw)
DECK = (61.0, 67.0)
fbox('fk_deck', (-17.5, 17.5), (-25, 12), DECK)
for s, t in ((-1, 'a'), (1, 'b')):
    fbox('fk_side'+t, sorted((s*11, s*17.3)), (12, 32.2), DECK)
    fbox('fk_rib'+t, sorted((s*17.5, s*22)), (-25, 27), (61, 70.5))
    bar('fk_arcA'+t, 'printed', (ax+s*11.8, ax+31.8), (ax+s*3.5, ax+e+11.2), 1.0, DECK, **fk)
    fbox('fk_wallB'+t, sorted((s*11, s*12)), (face, 31), (52, 61))
    fbox('fk_leg'+t, sorted((s*12, s*19.5)), (face, 29), (31, 61))
fbox('fk_backA', (-4, 4), (e+11, e+11.5), DECK)
tube('fk_lip', 'printed', C, (59, 60), 22.6, 19, **fk)
fbox('fk_armL', (-14, 14), (-25, -16), (22, 61))
fbox('fk_web', (-19.5, 19.5), (face, 29), (21.5, 34))
fbox('fk_post', (-3, 3), (21.4, 27.4), (34, 42.7))
# the neck: a blended foot, a 45 degree seat for the ring bearing, 16.9 through the three 6003s, 14 for the clutch.
# A flat 8.5 wide and 1.1 deep on the print-bed side takes the only supports (not drawn: it can't be subtracted).
Z_RING, Z_LOW = 73.25, 84.45                    # undersides of the ring's 6003 and of the lower frame 6003
Z_UP = Z_LOW + 20; NECK_TOP = Z_UP + 10
cyl('neck_foot', 'printed', A, (DECK[1], 68), 21, **fk)
cyl('neck_low', 'printed', A, (68, 72), 19.5, **fk)
cyl('neck_seat', 'printed', A, (72, Z_RING-0.6), 18.5, **fk)
cyl('neck_seat2', 'printed', A, (Z_RING-0.6, Z_RING), 17.6, **fk)
cyl('neck', 'printed', A, (Z_RING, NECK_TOP), 16.9, **fk)
MAG = (129.5, 132.0)
cyl('neck_top', 'printed', A, (NECK_TOP, 116.2), 14, **fk)
cyl('neck_groove', 'printed', A, (116.2, 119.3), 10.6, **fk)    # the clutch screw runs in this: holds the pod up, lets it turn
cyl('neck_tip', 'printed', A, (119.3, MAG[1]), 14, **fk)
hexs('neck_core', A, (61.2, 106.2), ok={'fork': 'pressed in from below', 'fk_deck': 'core hole', 'neck_foot': 'core hole',
     'neck_low': 'core hole', 'neck_seat': 'core hole', 'neck_seat2': 'core hole', 'neck': 'core hole'}, **st)
# axle set screw, from below
insert('ins_axle', [ax, ax+20.4, 24.35], ok={'fk_web': 'heat-set insert'}, **st)
screw('set_axle', [ax, ax+20.4, 21.5], 6, sign=1, ok={'ins_axle': 'thread', 'fk_web': 'thread', 'axle': 'tip on the flat'}, **st)

# ---------------- side shaft ----------------
tube('brg_B', 'bearing', C, (52, 59), 22, 8, **st)
tube('brg_A', 'bearing', C, (60, 67), 22, 8, **st)
cyl('cp_floor', 'gear', C, (43, 44), 2*rcp, body='crown_pinion', **st)
tube('crown_pinion', 'gear', C, (44, 50), 2*rcp, 5.8, body='crown_pinion', **st)
tube('cp_boss', 'gear', C, (50, 51.8), 11, 5.8, body='crown_pinion', **st)
tube('pp_journal', 'gear', C, (52, 67), 8, 5.8, body='pod_pinion', **st)
tube('pp_boss', 'gear', C, (67, 67.5), 11, 5.8, body='pod_pinion', **st)
tube('pod_pinion', 'gear', C, (67.5, 71.5), 2*rp, 5.8, body='pod_pinion', **st)
cyl('pp_cap', 'gear', C, (71.5, 72), 2*rp-2*m-0.5, body='pod_pinion', **st)
hexs('side_shaft', C, (44, 71.5), ok={'fk_lip': 'clear'}, **st)

# ---------------- ring: 23T below, 34T above with its 6003 dropped in mid-print under a lip ----------------
tube('ring_teeth', 'gear', A, (67.5, 72.25), 2*R, 22, body='ring', ok={'pod_pinion': 'gear mesh'})
tube('ring_floor', 'gear', A, (72.25, Z_RING-0.4), 2*R2, 22, body='ring')
tube('ring_seat', 'gear', A, (Z_RING-0.4, Z_RING), 2*R2, 31, body='ring')
tube('ring_gear', 'gear', A, (Z_RING, Z_RING+10.2), 2*R2, 35+FIT['seat'], body='ring', ok={'jack_gear': 'gear mesh'})
tube('ring_lip', 'gear', A, (Z_RING+10.2, Z_RING+10.8), 2*R2, 32.5, body='ring', ok={'jack_gear': 'gear mesh'})
tube('brg_ring', 'bearing', A, (Z_RING, Z_RING+10), 35, 17)
tube('spacer1', 'printed', A, (Z_RING+10, Z_LOW), 22, 17.1, **st)
tube('brg_neck_low', 'bearing', A, (Z_LOW, Z_LOW+10), 35, 17)
tube('spacer2', 'printed', A, (Z_LOW+10, Z_UP), 22, 17.1, **st)
tube('brg_neck_up', 'bearing', A, (Z_UP, NECK_TOP), 35, 17)

# ---------------- neck pulley, magnet, radial screw ----------------
# The neck pulley clamps the neck with one pinch screw: no free play, and it slips above the torque the screw sets.
# The magnet is in the neck itself, so the sensor reads the wheel whatever the pulley has done.
CLAMP_Y, CLAMP_Z = ax-7.4, 117.75
tube('npu_hub', 'gear', A, (NECK_TOP, 121), 27, 14.05, body='neckpulley', **st)
tube('neck_pulley', 'gear', A, (121, 128), 2*pr(P['neckT']), 14.05, body='neckpulley', ok={'belt': 'teeth'}, **st)
tube('npu_rim', 'gear', A, (128, 129), 21, 14.05, body='neckpulley', ok={'belt': 'teeth'}, **st)
cyl('magnet', 'magnet', A, MAG, 6, ok={'neck_tip': 'glued pocket'}, **st)
insert('ins_clamp', [ax-8.45, CLAMP_Y, CLAMP_Z], 'x', ok={'npu_hub': 'heat-set insert'}, **st)
screw('set_clamp', [ax+6, CLAMP_Y, CLAMP_Z], 16, 'x', -1, ok={'ins_clamp': 'thread', 'npu_hub': 'counterbore and clamp screw'}, **st)

# ---------------- jackshaft ----------------
hb = 5.8                       # round envelope of the printed hex bore (5.08 across flats, 0.8 reliefs: measured)
tube('jack_gear', 'gear', Jk, (74.25, 82.25), 2*rj, hb, body='jack_gear')
tube('jg_boss', 'gear', Jk, (82.25, 83.25), 11, hb, body='jack_gear')
tube('jg_hub', 'gear', Jk, (83.25, 89), 18, hb, body='jack_gear')
tube('jg_journal', 'gear', Jk, (89, 96), 8, hb, body='jack_gear')
tube('brg_jack_low', 'bearing', Jk, (89, 96), 22, 8)
tube('brg_jack_up', 'bearing', Jk, (118, 125), 22, 8)
tube('jp_journal', 'gear', Jk, (118, 125.5), 8, hb, body='jack_pulley')
tube('jp_hub', 'gear', Jk, (125.5, 137), 18, hb, body='jack_pulley')
tube('jp_teeth', 'gear', Jk, (137, 143.8), 2*pr(P['drvT']), hb, body='jack_pulley', ok={'belt': 'teeth'})
cyl('jp_cap', 'gear', Jk, (143.8, 144.8), 27, body='jack_pulley')
hexs('jack_shaft', Jk, (74.25, 143.8))
def radial(n, c, z, body, hub, shaft):
    insert('ins_'+n, [c[0]-5.65, c[1], z], 'x', ok={hub: 'heat-set insert'})
    screw('set_'+n, [c[0]-8.5, c[1], z], 6, 'x', 1, ok={'ins_'+n: 'thread', hub: 'thread', shaft: 'tip on the flat'})
radial('jg', Jk, 86.1, 'jack_gear', 'jg_hub', 'jack_shaft')
radial('jp', Jk, 131.5, 'jack_pulley', 'jp_hub', 'jack_shaft')

# ---------------- motor ----------------
FACE = 125.4                                   # the motor's mounting face
add('motor', 'motor', 'hex', [*M, FACE-MOTOR_LEN/2], flats=38, len=round(MOTOR_LEN, 2), rot=[0, 0, 15])   # a flat squarely toward the pod: the most room for it to turn
cyl('motor_boss', 'motor_part', M, (FACE, FACE+6), 22, ok={'motor_shaft': 'hex socket', 'set_boss': 'kit set screw hole'})
tube('mp_hub', 'gear', M, (FACE+6.3, 137), 18, hb, body='motor_pulley')
tube('mp_teeth', 'gear', M, (137, 143.8), 2*pr(P['drvT']), hb, body='motor_pulley', ok={'belt': 'teeth'})
cyl('mp_cap', 'gear', M, (143.8, 144.8), 27, body='motor_pulley')
hexs('motor_shaft', M, (FACE, 143.8), ok={'motor': 'output socket'})          # socket 6 deep: assumed
radial('mp', M, 134.5, 'motor_pulley', 'mp_hub', 'motor_shaft')
screw('set_boss', [M[0], M[1]-8.2, FACE+2.6], 6, 'y', 1, head=0.1, hd=3, ok={'motor_boss': 'set screw', 'motor_shaft': 'tip on the flat'})
for s, dy in ((0, 13.5), (1, -13.5)):
    box(f'plug_motor{s}', 'plug', (M[0]-4.5, M[0]+4.5), (M[1]+dy-4.5, M[1]+dy+4.5), (FACE-MOTOR_LEN-15, FACE-MOTOR_LEN))

# ---------------- servo ----------------
sx, sy = S
TAB = 100.9                                     # underside of the tabs
HORN = TAB + HORN_TOP_OVER_TABS                 # top of the horn
BODY = (sy-30.5, sy+10.2)                       # 40.7 long, shaft 10.2 from the end
mid = sum(BODY)/2
box('servo', 'servo', (sx-9.85, sx+9.85), BODY, (TAB+10.3-43, TAB+10.3), ok={'servo_ears': 'same servo', 'servo_spline': 'same servo'})
box('servo_ears', 'servo_part', (sx-9.85, sx+9.85), (mid-27, mid+27), (TAB, TAB+2.8))
cyl('servo_spline', 'servo_part', S, (TAB+10.3, HORN), 6, ok={'servo_horn': '25T spline'})
tube('servo_horn', 'servo_part', S, (HORN-HORN_T, HORN), HORN_D, 6, ok={'servo_pulley': 'four horn screws on 14.5'})
tube('servo_pulley', 'gear', S, (HORN, HORN+9), 2*pr(P['srvT']), 6, ok={'belt': 'teeth'})
box('plug_servo', 'plug', (94.9, 98.9), (BODY[1], BODY[1]+15), (72, 76))

# ---------------- belts ----------------
def run(n, c1, r1, c2, r2, z):
    L = math.dist(c1, c2); th = math.atan2(c2[1]-c1[1], c2[0]-c1[0]); beta = math.asin((r1-r2)/L)
    for s, tag in ((1, 'a'), (-1, 'b')):
        a = th + s*(math.pi/2 - beta)
        p1 = (c1[0]+(r1+0.7)*math.cos(a), c1[1]+(r1+0.7)*math.sin(a)); p2 = (c2[0]+(r2+0.7)*math.cos(a), c2[1]+(r2+0.7)*math.sin(a))
        bar(n+tag, 'belt', p1, p2, 1.3, (z-3, z+3))
run('belt_drive', M, pr(P['drvT']), Jk, pr(P['drvT']), 140.4)
run('belt_steer', A, pr(P['neckT']), S, pr(P['srvT']), 124.5)

# ---------------- fixed deck, one print ----------------
dk = dict(body='deck')
def dbox(n, x, y, z): box(n, 'printed', x, y, z, **dk)
def toward(a, b, r): t = r/math.dist(a, b); return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
tube('dk_housing', 'printed', A, (Z_LOW, NECK_TOP), 41, 35+FIT['seat'], **dk)
tube('dk_lip', 'printed', A, (Z_LOW+10, Z_UP), 35+FIT['seat'], 31, **dk)
tube('dk_jack_low', 'printed', Jk, (89, 96), 27, 22+FIT['seat'], **dk)
tube('dk_jack_mid', 'printed', Jk, (96, 118), 27, 18, **dk)
tube('dk_jack_up', 'printed', Jk, (118, 125), 27, 22+FIT['seat'], **dk)
tube('dk_jack_collar', 'printed', Jk, (125, 129), 27, 25, **dk)
bar('dk_rib_jack', 'printed', toward(A, Jk, 19), toward(Jk, A, 13), 10, (96, NECK_TOP), **dk)
dbox('dk_wallx', (0, 3), (0, 58), (Z_LOW, NECK_TOP))
dbox('dk_wally', (0, 62), (0, 3), (Z_LOW, NECK_TOP))
dbox('dk_wally2', (50, 64), (0, 9), (Z_LOW, 126))          # column beside flange 0's ledge
dbox('dk_corner', (3, 12), (3, 12), (Z_LOW, NECK_TOP))
bar('dk_rib_corner', 'printed', (8, 8), toward(A, (8, 8), 19), 9, (Z_LOW, NECK_TOP), **dk)
bar('dk_rib_wall', 'printed', (2, 56), toward(A, (2, 56), 19), 6, (Z_LOW, 110), **dk)
dbox('dk_back', (3, 54), (92, 96), (96, 112))
dbox('dk_back_pad', (3, 54), (96, 99.9), (96, 112))
bar('dk_rib_back', 'printed', toward(Jk, (6, 93), 13), (6, 93), 6, (99, 112), **dk)
dbox('dk_post_m', (46, 54.5), (57, 66), (101, FACE+4))
bar('dk_rib_m', 'printed', toward(A, (50, 58), 19), (50, 58), 8, (101, NECK_TOP), **dk)
dbox('dk_rib_back2', (48, 53), (66, 92), (101, 112))
dbox('dk_cross', (52, 99.9), (55.4, 57), (92.6, 100.6))
dbox('dk_cross_up', (52, 66), (55.4, 60), (100.6, 112))
dbox('dk_cross_pad', (96, 99.9), (57, 62), (96, 112))
tube('dk_motorplate', 'printed', M, (FACE, FACE+4), 38, 26.5, **dk)
dbox('dk_tie_m', (50, 62), (62, 76), (FACE, FACE+4))
dbox('dk_tie_m2', (70, 89), (57, 66), (FACE, FACE+4))
for n, y in (('a', (0, 7)), ('b', (49.2, 57.5))):
    dbox('dk_ledge_'+n, (sx-10, 99.9), y, (TAB-8.5, TAB))
dbox('dk_ledge_tie', (62, sx-10), (0, 3), (TAB-8.5, TAB))
for n, x in (('a', ax-22), ('b', ax+22)):
    dbox('dk_pad_'+n, (x-4.5, x+4.5), (ax-4, ax+4), (NECK_TOP-8.6, NECK_TOP))
dbox('dk_padtie_a', (ax-19, ax-17.5), (ax-4, ax+4), (NECK_TOP-8.6, NECK_TOP))
dbox('dk_padtie_b', (ax+17.5, ax+19), (ax-4, ax+4), (NECK_TOP-8.6, NECK_TOP))
# four flanges under a frame ledge's screws; a lug under each takes shear
FL = ((68.0, 6.0, (64, 74), (0, 10)), (94.5, 58.3, (89, 99.9), (55.4, 61.5)),
      (5.0, 94.9, (0, 10), (86, 99.9)), (49.0, 94.9, (44, 54), (86, 99.9)))
LUG = ((64.5, 8.5), (97.5, 60.5), (8.5, 97.5), (45.5, 97.5))
for n, ((x, y, fx, fy), (lx, ly)) in enumerate(zip(FL, LUG)):
    dbox(f'dk_flange{n}', fx, fy, (118, 126))
    dbox(f'dk_lug{n}', (lx-1.5, lx+1.5), (ly-1.5, ly+1.5), (115, 118))
    insert(f'ins_frame{n}', [x, y, 115.15])            # in the frame's ledge
    screw(f'frame_scr{n}', [x, y, 126], 12, ok={f'dk_flange{n}': 'clearance hole', f'ins_frame{n}': 'thread'})
dbox('dk_col1', (87, 91.7), (57, 60.8), (92.6, 126))
dbox('dk_col1b', (96.9, 99.9), (57, 62), (112, 126))
dbox('dk_col2', (0, 10), (84, 92), (99, 126))
dbox('dk_col2b', (3, 8), (90, 92), (99, 112))
dbox('dk_col3', (44, 54), (84, 92), (99, 126))
dbox('dk_col3b', (46, 52), (90, 92), (99, 112))
# ---- wires (4 mm) and their clips. Motor and encoder leave the motor's end, run to the x = 100 face, climb a leg
# with two clips and leave with the servo lead at deck height; the sensor lead crosses above the belts to a clip post.
def wire(n, x, y, z, **ok):
    box(n, 'wire', x, y, z, ok={'wire': 'bundle', 'plug': 'leaves the plug'})
ME = FACE-MOTOR_LEN-15                         # bottom of the motor plugs
CX = (96.3, 98.8)                              # motor cables are flat, about 2.5 x 4.5 (assumed)
wire('w_pow_low', (M[0]+4.5, CX[1]), (M[1]+11.5, M[1]+15.5), (ME, ME+2.5))
wire('w_pow_run', CX, (38.5, M[1]+15.5), (ME, ME+2.5))
wire('w_pow_up', CX, (38.5, 43), (ME+2.5, 92))
wire('w_enc_low', (M[0]+4.5, CX[1]), (M[1]-15.5, M[1]-11.5), (ME+3, ME+5.5))
wire('w_enc_run', CX, (45.2, M[1]-11.5), (ME+3, ME+5.5))
wire('w_enc_up', CX, (45.2, 48.5), (ME+5.5, 92))
wire('w_srv_up', CX, (58, BODY[1]+15), (76, 91))
wire('w_srv_back', CX, (45.2, BODY[1]+15), (88, 91.5))
wire('w_sen', (ax+4, 99.9), (11, 15), (134.4, 138.4))
dbox('dk_wleg', (96.3, 99.9), (43, 45.2), (10.2, 101))
dbox('dk_wleg_top', (96.3, 99.9), (45.2, 49.2), (92.5, 101))
for i, z in enumerate((24, 70)):
    for t, y in (('a', (38.5, 43)), ('b', (45.2, 48.6))):
        dbox(f'dk_clip{i}{t}', (98.8, 99.9), y, (z, z+4))
dbox('dk_spost', (96.3, 99.9), (5, 10.9), (TAB-8.5, 138.4))
dbox('dk_sclip_lo', (96.3, 99.9), (10.9, 16), (133.4, 134.4))
dbox('dk_sclip_hi', (96.3, 99.9), (15, 16), (134.4, 138.4))
# servo screws, two on a diagonal, both clear of the belt
for i, (x, y) in enumerate(((sx-5, mid-24.75), (sx+5, mid+24.75))):   # tab holes 49.5 x 10
    screw(f'srv_scr{i}', [x, y, TAB+3.3], 16, ok={'servo_ears': 'ear hole', 'dk_ledge_a': 'slot', 'dk_ledge_b': 'slot',
                                                f'srv_nut{i}': 'thread', f'srv_wash{i}': 'washer'})
    tube(f'srv_wash{i}', 'fastener', (x, y), (TAB+2.8, TAB+3.3), 7, 3.2, ok={'servo_ears': 'sits on the ear'})
    tube(f'srv_nut{i}', 'fastener', (x, y), (TAB-12.5, TAB-8.5), 6, 3.0)
# motor screws: two of the six face holes, across the belt, in slots along it
for i, a in enumerate((90, 270)):
    t = math.radians(a)
    screw(f'mot_scr{i}', [M[0]+16*math.cos(t), M[1]+16*math.sin(t), FACE+4], 8,
          ok={'dk_motorplate': 'slot', 'motor': 'thread in motor face', 'dk_tie_m': 'slot', 'dk_tie_m2': 'slot'})
# ---------------- sensor bridge ----------------
br = dict(body='bridge')
BZ = MAG[1] + 2.0                               # underside of the chip: 2.0 over the magnet
PCB = (BZ+1.75, BZ+1.75+BOARD[2]); BAR = (PCB[1], PCB[1]+8)
for n, x in (('a', ax-22), ('b', ax+22)):
    box(f'br_post_{n}', 'printed', (x-4, x+4), (ax-4, ax+4), (NECK_TOP, BAR[0]), **br)
    insert(f'ins_br_{n}', [x, ax, NECK_TOP-2.85], ok={f'dk_pad_{n}': 'heat-set insert', 'dk_housing': 'heat-set insert'})
    screw(f'br_scr_{n}', [x, ax, BAR[1]-4.5], 30, ok={f'br_post_{n}': 'clearance hole', 'br_bar': 'counterbore', f'ins_br_{n}': 'thread', f'dk_pad_{n}': 'thread', 'dk_housing': 'thread'})
box('br_bar', 'printed', (ax-26, ax+26), (ax-11, ax+11), BAR, **br)
box('sensor', 'sensor', (ax-BOARD[0]/2, ax+BOARD[0]/2), (ax-BOARD[1]/2, ax+BOARD[1]/2), PCB, ok={'sensor_chip': 'same board'})
box('sensor_chip', 'sensor_part', (ax-2.5, ax+2.5), (ax-2.5, ax+2.5), (BZ, BZ+1.75))
for i, dy in enumerate((-HOLES, HOLES)):        # two printed pins centre the board, one screw holds it
    cyl(f'br_pin{i}', 'printed', (ax-HOLES, ax+dy), (PCB[0]-0.3, PCB[1]), 3.4, ok={'sensor': 'in the board hole'}, **br)
insert('ins_sn', [ax+HOLES, ax+HOLES, BAR[0]+2.85], ok={'br_bar': 'heat-set insert'})
screw('sn_scr', [ax+HOLES, ax+HOLES, PCB[0]], 6, sign=1, head=2.0, ok={'sensor': 'board hole', 'ins_sn': 'thread', 'br_bar': 'thread'})
box('plug_sensor', 'plug', (ax-4, ax+4), (ax-BOARD[1]/2-15, ax-BOARD[1]/2), (134.9, 137.9))

# ---- joints
def joint(a, others, why):
    for p in parts:
        if p['name'] == a: p['ok_with'].update({o: why for o in others})
joint('spacer1', ['brg_ring', 'brg_neck_low'], 'clamps the inner race')
joint('spacer2', ['brg_neck_low', 'brg_neck_up'], 'clamps the inner race')
joint('wire', [], '')
for p in parts:
    if p['name'].startswith(('dk_clip', 'dk_sclip', 'dk_spost', 'dk_wleg', 'dk_cross_pad')): p['ok_with']['wire'] = 'held'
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
HOLE_LIST = [  # insert, body it sits in, axis, way out of the mouth
    ('ins_axle', 'fork', 'z', -1, 5.7), ('ins_clamp', 'neckpulley', 'x', -1, 7), ('ins_jg', 'jack_gear', 'x', -1, 5.7), ('ins_jp', 'jack_pulley', 'x', -1, 5.7),
    ('ins_mp', 'motor_pulley', 'x', -1, 5.7), ('ins_br_a', 'deck', 'z', 1, 7), ('ins_br_b', 'deck', 'z', 1, 7), ('ins_sn', 'bridge', 'z', -1, 7)]
u = (math.cos(math.radians(belt_dir)), math.sin(math.radians(belt_dir)))     # from the motor to the jackshaft
v = ((A[0]-S[0])/Cs, (A[1]-S[1])/Cs)                                          # from the servo to the neck
slides = [dict(what='motor', toward=[round(t, 4) for t in u], centre=round(Cd, 2), travel=[58.8, 60.8],
               moves=['motor', 'motor_boss', 'motor_shaft', 'mp_*', 'ins_mp', 'set_mp_*', 'set_boss_*', 'mot_scr*', 'plug_motor*'], belt='belt_drive*'),
          dict(what='servo', toward=[round(t, 4) for t in v], centre=round(Cs, 2), travel=[45.5, 48.0],
               moves=['servo', 'servo_ears', 'servo_spline', 'servo_horn', 'servo_pulley', 'srv_*', 'plug_servo'], belt='belt_steer*')]
json.dump(dict(bodies=bodies, holes=HOLE_LIST, hole=[FIT['insert_hole'], FIT['insert_deep']], slides=slides), open(HERE/'bodies.json', 'w'))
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
                   ('pod pinion', 'pod_pinion', .9), ('ring gear', 'ring', .7), ('spacer 1.2', 'spacer1', 1), ('spacer 10', 'spacer2', 1),
                   ('neck clutch pulley 30T', 'neckpulley', .9), ('servo pulley 36T', 'servo_pulley', .9), ('jack gear', 'jack_gear', .8),
                   ('jack pulley 40T', 'jack_pulley', .7), ('motor pulley 40T', 'motor_pulley', .7)):
    pc(what, 'printed', g=grams(b, f))
pc('TPU tyre', 'printed', g=round(math.pi*(30**2 - 26**2)*25*1.21/1000, 1))
CUTS = dict(jack=69.6, side=27.5, core=45, axle=round(AXLE[1]-AXLE[0], 1), motor=18.4)
for what, part, q in (('HD Hex with 4:1 cartridge', 'REV-41-1600', 1), ('MG995 with horn and its screws', 'MG995-360', 1),
                      ('AS5600 board', 'AS5600-board-23x23', 1), ('magnet 6 x 2.5', 'magnet-6x2.5', 1), ('6003 bearing', '6003-2RS', 3),
                      ('608 bearing', '608-2RS', 6), ('cut shaft: ' + ', '.join(f'{k} {v}' for k, v in CUTS.items()), 'REV-41-1347', 5),
                      ('GT2 200 belt (drive)', 'GT2-200-6', 1), ('GT2 160 belt (steering)', 'GT2-160-6', 1),
                      ('cable: sensor (cut REV cable)', 'REV-cables', 1), ('cable: motor power', 'REV-cables', 1), ('cable: encoder', 'REV-cables', 1)):
    pc(what, 'bought', q, part)
ins = sum(p['name'].startswith('ins_') for p in parts)
pc('heat-set insert (4 of them in the frame ledge)', 'insert', ins, 'M3x5.7-insert')
for L, q in ((6, 5), (8, 2), (12, 4), (16, 3), (30, 2)):          # the motor's own set screw comes with it
    pc(f'M3x{L} socket head', 'fastener', q, f'M3x{L}-SHCS')
pc('M3 nylock', 'fastener', 2, 'M3-nylock'); pc('M3 washer', 'fastener', 2, 'M3-washer')

steps = []
def s(*x): steps.extend(x)
s(*[f'cut shaft: {k} {v}' for k, v in CUTS.items()], 'solder the sensor cable to the AS5600')
for n, c in (('pod fork (axle screw)', 1), ('neck pulley', 1), ('jack gear', 1), ('jack pulley', 1), ('motor pulley', 1),
             ('fixed deck (bridge posts)', 2), ('sensor bridge (board)', 1), ('frame ledge', 4)):
    s(*[f'insert {i+1} in {n}' for i in range(c)])
s('pause the ring print at 16.0 mm and drop in its 6003',
  'push the steel core up into the neck', '608 A into the fork deck from above', '608 B in from the right, up into the fork deck',
  '608 into the left of the wheel hub', '608 into the right of the wheel hub', 'left sleeve into its bearing', 'right sleeve into its bearing',
  'tyre onto the hub', 'lift the wheel up between the fork arms', 'push the axle in through the right arm', 'axle set screw from below',
  'slide the crown pinion in from the right onto the post', 'drop the side shaft through A and B into the crown pinion', 'slide the pod pinion down over the shaft',
  'ring down the neck into the pod pinion', 'spacer 1.2 on the neck',
  '6003 into the deck from below', 'spacer 10 into the deck from above', '6003 into the deck from above',
  '608 into the deck, jack lower', '608 into the deck, jack upper', 'jack gear up into the lower 608', 'jack shaft into the gear', 'set screw in the jack gear',
  'lower the deck onto the neck and ring', 'jack pulley onto the shaft and upper 608', 'set screw in the jack pulley',
  'neck pulley onto the neck', 'clamp screw through the groove, finger tight', 'magnet into the neck with a drop of glue; check with a compass',
  'motor shaft into the boss', 'tighten the boss set screw', 'motor up under the plate', 'motor screw 1', 'motor screw 2',
  'motor pulley onto the shaft', 'set screw in the motor pulley',
  'set the horn on the servo pulley', 'horn screw 1', 'horn screw 2', 'horn screw 3', 'horn screw 4', 'servo down into the deck',
  'servo screw 1', 'washer 1', 'nylock 1', 'servo screw 2', 'washer 2', 'nylock 2', 'push horn and pulley onto the spline', 'horn centre screw (with servo)',
  'loop the steering belt', 'loop the drive belt', 'adjust: slide the motor to tension the drive belt', 'adjust: slide the servo to tension the steering belt',
  'adjust: tighten the clamp screw until the wheel slips at 1.7 Nm (5.8 kg at the tyre tip)',
  'lay the AS5600 on the bridge pins', 'board screw', 'bridge onto the deck', 'bridge screw 1', 'bridge screw 2',
  'plug motor power in and press it into the clips', 'plug the encoder in and press it into the clips',
  'plug the servo lead into the Servo Hub, through the upper clip', 'plug the sensor into the Control Hub, through its clip',
  'module into the frame from above: flange screw 1', 'flange screw 2', 'flange screw 3', 'flange screw 4',
  'adjust: set the sensor zero in software')

data = dict(layout='ring-drive-axis-sensor', wheel=dict(d=int(P['D']), width=int(W)), axis=[ax, ax], cartridges=[round(P['cart'], 2)],
    drive=[dict(what='GT2 belt motor to jackshaft', ratio=1, side='before'), dict(what='jack gear to ring', ratio=round(P['upT']/P['jackT'], 4), side='before'),
           dict(what='ring to pod pinion', ratio=round(P['podT']/P['ringT'], 4), side='after'), dict(what='crown pinion to crown', ratio=round(P['crownT']/P['cpT'], 4), side='after')],
    steer=[dict(what='GT2 belt servo to neck', ratio=round(P['srvT']/P['neckT'], 4), radius=round(pr(P['neckT']), 2), play=0.25)],
    sensor=dict(wheel_turns=1, centring=0.25, stages=[]),
    belts=[dict(length=200, teeth=[P['drvT'], P['drvT']], centre=round(Cd, 2)), dict(length=160, teeth=[P['neckT'], P['srvT']], centre=round(Cs, 2))],
    parts=parts, pieces=pieces, steps=steps)
json.dump(data, open(HERE/'design.json', 'w'), indent=1)
print('jack', [round(v, 1) for v in Jk], 'servo', [round(v, 1) for v in S], 'e', e, 'belt dir', round(belt_dir, 1), 'Cs', round(Cs, 2))
