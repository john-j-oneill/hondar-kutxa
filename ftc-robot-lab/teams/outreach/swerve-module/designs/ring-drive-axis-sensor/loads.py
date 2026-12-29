"""Rough strength sums on design.json. Assumed (as the review): PETG 50 MPa along the layers, 30 across;
5 mm hex yield 205 MPa; M3 preload 500 N. Forces in N, lengths in mm, moments in N mm."""
import json, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
P = {p['name']: p for p in json.load(open(HERE/'design.json'))['parts']}
top = lambda n: P[n]['at'][2] + P[n].get('len', P[n].get('size', [0, 0, 0])[2])/2
bot = lambda n: P[n]['at'][2] - P[n].get('len', P[n].get('size', [0, 0, 0])[2])/2
Z = lambda d: math.pi*d**3/32
ax = P['neck']['at'][0]
F = 250.0
z0 = P['tyre_and_hub']['at'][2]
print('-- 250 N sideways on the wheel at the floor, along the axle')
zl, zu = P['brg_neck_low']['at'][2], P['brg_neck_up']['at'][2]
dn = P['neck']['d']
for what, z, d, allow in (('neck under the lower 6003', bot('brg_neck_low'), dn, 50), ('neck at the lower 6003 middle', zl, dn, 50),
                          ('neck at the shoulder, x1.2 step', top('neck_low'), dn/1.2**(1/3), 50), ('deck junction, d19.5', bot('neck_low'), P['neck_low']['d'], 50)):
    s = F*z/Z(d)
    print(f'{what}: {s:.0f} MPa, breaks at {F*allow/s:.0f} N')
print(f'  same neck printed upright (30 MPa): {F*30/(F*bot("brg_neck_low")/Z(dn)):.0f} N')
print(f'6003s on the neck: lower {F*zu/(zu-zl):.0f} N, upper {F*zl/(zu-zl):.0f} N radial (static rating about 3200)')

# axle: simple beam, support 1.5 mm inside each socket mouth
yl = P['fk_armL']['at'][1]+P['fk_armL']['size'][1]/2 - ax - 1.5
yr = P['fk_web']['at'][1]-P['fk_web']['size'][1]/2 - ax + 1.5
b1, b2 = P['wheel_brg_left']['at'][1]-ax, P['wheel_brg_right']['at'][1]-ax
Zh = 13.0    # 5 mm hex, worst way
def axle(loads):
    """loads = [(y, force)]; returns the largest bending moment."""
    Rr = sum(f*(y-yl) for y, f in loads)/(yr-yl); Rl = sum(f for _, f in loads)-Rr
    return max(abs(Rl*(y-yl) - sum(f*(y-q) for q, f in loads if q < y)) for y, _ in loads)
R = F*z0/(b2-b1)
M = axle([(b1, R), (b2, -R)])
print(f'608 pair: {R:.0f} N radial each, {F:.0f} N axial on one (C0 about 1370)')
print(f'axle: {M/Zh:.0f} MPa, yields at {F*205/(M/Zh):.0f} N')
# arms: one arm takes the whole side push at axle height, plus the wheel couple as +-force in the sockets
V = F*z0/(yr-yl)
for n, arm, y_sock in (('left arm', 'fk_armL', yl), ('right arm (two legs)', 'fk_legb', yr)):
    q = P[arm]; h = q['size'][1]; w = q['size'][0]*(2 if arm == 'fk_legb' else 1)
    Ma = F*(bot('fk_deck')-z0) + V*abs(y_sock - (q['at'][1]-ax))
    s = Ma/(w*h*h/6)
    print(f'{n}: {s:.0f} MPa at the deck, breaks at {F*50/s:.0f} N')

# frame screws: linear share over the four flanges about the ledge top
FL = [P[f'frame_scr{i}_s']['at'][:2] for i in range(4)]
ledge = bot('dk_flange0')
cx, cy = sum(p[0] for p in FL)/4, sum(p[1] for p in FL)/4
sxx = sum((p[0]-cx)**2 for p in FL); syy = sum((p[1]-cy)**2 for p in FL); sxy = sum((p[0]-cx)*(p[1]-cy) for p in FL)
def screws(fx, fy, fz, at):
    """Largest pull on a screw for a force (fx, fy, fz) applied to the module at `at`."""
    rx, ry, rz = at[0]-cx, at[1]-cy, at[2]-ledge
    mx = ry*fz - rz*fy; my = rz*fx - rx*fz          # moment of the load about the flange centre
    # pulls P_i = a + b dx + c dy (on the frame side) balance it
    a = fz/4; det = sxx*syy - sxy*sxy
    s1, s2 = -my, mx          # sum P dx, sum P dy
    b = (s1*syy - s2*sxy)/det; c = (s2*sxx - s1*sxy)/det
    return max(a + b*(p[0]-cx) + c*(p[1]-cy) for p in FL)
worst = max(screws(F*math.cos(t), F*math.sin(t), 0, (ax, ax, 0)) for t in (math.radians(k) for k in range(0, 360, 5)))
up = screws(0, 0, 660, (ax, ax, 0))
print(f'frame flanges: worst pull {worst:.0f} N per screw at 250 N sideways (preload 500: stays shut); '
      f'friction {4*500*0.3:.0f} N holds the {F:.0f} N shear')

# each flange hangs on a column beside its frame ledge: pull x offset, bending in the column (printed top face down: across layers)
for i, (col, i_ax) in enumerate((('dk_wally2', 0), ('dk_col1', 0), ('dk_col2', 1), ('dk_col3', 1))):
    c = P[col]; e = abs(FL[i][i_ax] - c['at'][i_ax]); h = c['size'][i_ax]; w = c['size'][1-i_ax]
    s = max(worst, 452)*e/(w*h*h/6)
    print(f'  flange {i} column {w:g} x {h:g}, offset {e:.1f}: {s:.0f} MPa')
print('-- 660 N up through the wheel')
R1 = 660*b2/(b2-b1); R2 = 660-R1
M = axle([(b1, R1), (b2, R2)])
print(f'axle: {M/Zh:.0f} MPa now, {2*M/Zh:.0f} at a 1320 N springy peak (yield 205 to 415)')
print(f'608s: {R1:.0f} and {R2:.0f} N; neck shoulder {660/(math.pi/4*(P["neck_low"]["d"]**2-17.1**2)):.0f} MPa; frame screw {up:.0f} N')
print('-- 2000 N at the corner')
rib = P['dk_rib_corner']['size']
print(f'corner rib {rib[1]} x {rib[2]:.0f}: {2000/(rib[1]*rib[2]):.0f} MPa; walls 2 x 3 x 30: {2000/180:.0f} MPa')

print('-- drive at motor stall (0.105 Nm x 3.62)')
Tm = 0.105*76/21*1000
ratio_j = 34/19
def lewis(T, pr, face, Y, m=1.25): return T/pr/(face*m*Y)
Tr = Tm*ratio_j; Ts = Tr*16/23; 
print(f'drive belt: {Tm/(40/math.pi):.0f} N on 40T')
print(f'jack gear {lewis(Tm, 19*0.625, 8, .31):.0f} MPa, ring teeth {lewis(Tr, 23*.625, 4.5, .33):.0f}, '
      f'pod pinion {lewis(Ts, 16*.625, 4.5, .29):.0f}, crown pinion {lewis(Ts, 13*.625, 6, .26):.0f} MPa')
