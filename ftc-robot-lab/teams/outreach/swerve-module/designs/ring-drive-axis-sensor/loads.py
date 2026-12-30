"""Rough strength sums on design.json. Assumed (as the reviews): PETG 50 MPa along the layers, 30 across;
5 mm hex yield 205 to 415 MPa (303 stainless); M3 preload 500 N; friction 0.3. N, mm, N mm."""
import json, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = {p['name']: p for p in json.load(open(HERE/'design.json'))['parts']}
half = lambda n: P[n].get('len', P[n].get('size', [0, 0, 0])[2])/2
top = lambda n: P[n]['at'][2] + half(n)
bot = lambda n: P[n]['at'][2] - half(n)
ax = P['neck']['at'][0]
F = 250.0; SF = 1.3
z0 = P['tyre_and_hub']['at'][2]

# ---- the neck: PETG tube round a 5 hex core. The core has long yielded when the PETG breaks, so it adds its plastic moment.
def petg_Z(d, hole=True):                      # I/c of the round, less the hex hole (I of a 5 hex = 37.6)
    return (math.pi*d**4/64 - (37.6 if hole else 0))/(d/2)
ZP_HEX = 24.0                                   # plastic section modulus of a 5 mm hex, mm3
def capacity(d, core=None):
    return 50*petg_Z(d, core is not None) + (core*ZP_HEX if core else 0)
def row(what, d, lever, core=205, preload=0.0):
    M = capacity(d, core) + preload*petg_Z(d, False)
    print(f'{what:58s} {M/lever:4.0f} N   with 1.3: {M/lever/SF:4.0f} N')
low = bot('brg_neck_low'); seat = bot('brg_ring'); dn = P['neck']['d']
print('-- neck, force at the floor that breaks it')
row('as reviewed: 16.9 solid, lever 86.6', 16.9, 86.6, None)
row('lever only: ring bearing and deck lowered', dn, low, None)
row('+ M3 bolt up the middle at 500 N (+2.2 MPa squeeze)', dn, low, None, 500/224)
row('+ 5 hex steel core, yield 205 (BUILT)', dn, low)
row('same, core at 415', dn, low, 415)
row('same, at the middle of the lower bearing (205)', dn, low+5)
row('at the ring bearing\'s seat, under the lower bearing (205)', dn, seat)
row('for comparison: 20 mm bore bearings (6004, not allowed)', 19.9, low)
need = 350*SF*low
print(f'350 N with 1.3 needs {need/1000:.1f} N m at z {low:.1f}: a solid PETG neck of {(32*need/(50*math.pi))**(1/3):.1f} mm, against 16.9 in a 6003')
M = F*low; core = 205*ZP_HEX
print(f'at 250 N: {(M-core)/petg_Z(dn):.0f} MPa in the PETG under the lower bearing (core yielding), {M/petg_Z(dn, False):.0f} if there were no core')
zl, zu = P['brg_neck_low']['at'][2], P['brg_neck_up']['at'][2]
print(f'6003s on the neck: lower {F*zu/(zu-zl):.0f} N, upper {F*zl/(zu-zl):.0f} N radial (static rating about 3200)')
print(f'deck junction, d{P["neck_foot"]["d"]}: {F*bot("neck_foot")/(math.pi*P["neck_foot"]["d"]**3/32):.0f} MPa')

# ---- axle: a simple beam, each support half way along the hex inside its hole
a = P['axle']; y1, y2 = a['at'][1]-a['len']/2-ax, a['at'][1]+a['len']/2-ax
face_l = P['fk_armL']['at'][1]+P['fk_armL']['size'][1]/2-ax; face_r = P['fk_web']['at'][1]-P['fk_web']['size'][1]/2-ax
yl, yr = (y1+face_l)/2, (y2+face_r)/2
b1, b2 = P['wheel_brg_left']['at'][1]-ax, P['wheel_brg_right']['at'][1]-ax
def axle(loads):
    Rr = sum(f*(y-yl) for y, f in loads)/(yr-yl); Rl = sum(f for _, f in loads)-Rr
    return max(abs(Rl*(y-yl) - sum(f*(y-q) for q, f in loads if q < y)) for y, _ in loads)
print(f'-- wheel axle: bearings at {b1:g} and {b2:g}, supports at {yl:.1f} and {yr:.1f}; hex Z 13 mm3, plastic 24')
for W in (660, 1320):
    R1 = W*b2/(b2-b1); R2 = W-R1; M = axle([(b1, R1), (b2, R2)])
    print(f'{W} N up: {M/1000:.2f} N m, {M/13:.0f} MPa; first yield at 205 = 2.7 N m, fully plastic at 205 = 4.9 N m; 608s {R1:.0f} and {R2:.0f} N')
R = F*z0/(b2-b1); M = axle([(b1, R), (b2, -R)])
print(f'250 N sideways: axle {M/13:.0f} MPa; 608s {R:.0f} N radial, {F:.0f} N axial on one (C0 about 1370)')

# ---- fork arms: one arm takes the side push at axle height plus the wheel's couple as +- force in the sockets
V = F*z0/(yr-yl)
for n, arm, ys, k in (('left arm', 'fk_armL', yl, 1), ('right arm (two legs)', 'fk_legb', yr, 2)):
    q = P[arm]; h = q['size'][1]; w = q['size'][0]*k
    Ma = F*(bot('fk_deck')-z0) + V*abs(ys-(q['at'][1]-ax)); s = Ma/(w*h*h/6)
    print(f'{n}: {s:.0f} MPa at the deck, breaks at {F*50/s:.0f} N')

# ---- frame flanges
FL = [P[f'frame_scr{i}_s']['at'][:2] for i in range(4)]
ledge = bot('dk_flange0')
cx, cy = sum(p[0] for p in FL)/4, sum(p[1] for p in FL)/4
sxx = sum((p[0]-cx)**2 for p in FL); syy = sum((p[1]-cy)**2 for p in FL); sxy = sum((p[0]-cx)*(p[1]-cy) for p in FL)
def screws(fx, fy, fz, at):
    rx, ry, rz = at[0]-cx, at[1]-cy, at[2]-ledge
    mx = ry*fz - rz*fy; my = rz*fx - rx*fz
    det = sxx*syy - sxy*sxy; s1, s2 = -my, mx
    b = (s1*syy - s2*sxy)/det; c = (s2*sxx - s1*sxy)/det
    return max(fz/4 + b*(p[0]-cx) + c*(p[1]-cy) for p in FL)
side = max(screws(F*math.cos(t), F*math.sin(t), 0, (ax, ax, 0)) for t in (math.radians(k) for k in range(0, 360, 5)))
up = screws(0, 0, 660, (ax, ax, 0))
print(f'-- frame: worst screw {side:.0f} N at 250 N sideways, {up:.0f} N at 660 up, preload 500; friction 600 N against {F:.0f} N shear')
pull = max(side, up)
for i, (col, k) in enumerate((('dk_wally2', 0), (None, 0), ('dk_col2', 1), ('dk_col3', 1))):
    if col is None:
        print(f'  flange 1: a column each side of the screw, no offset; thinner one {pull/(P["dk_col1b"]["size"][0]*P["dk_col1b"]["size"][1]):.0f} MPa with the whole pull')
        continue
    c = P[col]; e = abs(FL[i][k]-c['at'][k]); h = c['size'][k]; w = c['size'][1-k]
    print(f'  flange {i} column {w:g} x {h:g}, offset {e:.1f}: {pull*e/(w*h*h/6):.0f} MPa')
print('-- 2000 N at the corner')
rib = P['dk_rib_corner']['size']
print(f'corner rib {rib[1]} x {rib[2]:.0f}: {2000/(rib[1]*rib[2]):.0f} MPa; walls 2 x 3 x 30: {2000/180:.0f} MPa')

# ---- the clutch: the split pulley clamps the neck
mu, d, c = 0.3, P['neck_tip']['d'], 1.3         # c: between flat shoes (1) and a full wrap (1.57)
T = 1700.0; clamp = T/(mu*c*d)
stall = 1.177; r = 30/math.pi
print(f'-- clutch: slips at {T/1000} N m with about {clamp:.0f} N in the pinch screw ({clamp/(math.pi*d*4.5):.1f} MPa on the neck)')
print(f'servo stall {stall} N m x 1.2 = {stall*1.2:.2f} at the axis, so it does not slip in use; at slip the servo sees {T/1.2/1000:.2f} N m, '
      f'the belt {T/r:.0f} N, each horn screw {T/1.2/(4*7.25):.0f} N')
print(f'set it: pull the tyre tip (30 from the axis) with {T/30:.0f} N = {T/30/9.81:.1f} kg')

# ---- drive at motor stall
Tm = 0.105*76/21*1000; Tr = Tm*34/19; Ts = Tr*16/23
def lewis(T, rr, face, Y, m=1.25): return T/rr/(face*m*Y)
print('-- drive at motor stall (0.105 N m x 3.62)')
print(f'drive belt {Tm/(40/math.pi):.0f} N on 40T; jack gear {lewis(Tm, 19*.625, 8, .31):.0f} MPa, ring {lewis(Tr, 23*.625, 4, .33):.0f}, '
      f'pod pinion {lewis(Ts, 16*.625, 4, .29):.0f}, crown pinion {lewis(Ts, 13*.625, 6, .26):.0f} MPa')
