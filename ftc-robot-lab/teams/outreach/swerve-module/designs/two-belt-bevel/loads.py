#!/usr/bin/env python3
"""Sideways force at the floor, along the axle, that reaches each limit (N). Strengths are the first look's (assumed):
PETG 50 MPa along the layers, 30 across; hex yield 205 MPa; screw preload 500 N. Also 660 N up, and the snag."""
import math
S_along, S_across, S_hex, PRE = 50, 30, 205, 500
rows = []
def row(what, F): rows.append((F, what))

# yoke plates: two 38 x 8 cantilevers from the bridge (z 93.5), tied at z 58, loaded at the axle (z 30)
a, b = 93.5-58, 93.5-30
R = (3*b-a)/(4*a)                         # tie tension per newton
Z = 38*8**2/6
row('plate root at the bridge (printed flat in the layers), no corner factor', S_along*Z/max(R*a, b-R*a))
row('same, with a stress factor of 1.5 at the corner (assumed)', S_along*Z/max(R*a, b-R*a)/1.5)
# loaded plate at the cross bearing (z 76.5): 38 x 8 less a 22 x 7 pocket
A1, c1, A2, c2 = 38*8, 4, 22*7, 3.5
An = A1-A2; cg = (A1*c1-A2*c2)/An
I = 38*8**3/12 + A1*(c1-cg)**2 - (22*7**3/12 + A2*(c2-cg)**2)
Zp = I/max(cg, 8-cg)
zc = 76.47
row('loaded plate through the cross bearing pocket', S_along*Zp/((zc-30) - R*(zc-58)))
row('tie screws, insert pull-out 1170 N each (second-hand), two', 2*1170/R)
# yoke to turntable: four M3, two in tension, smallest lever 47.5
row('yoke to disc joint opens', 2*PRE*47.5/100)
# pod moment about the 6003 (z 118.5) is a couple: disc face on one side, 6003 on the other
rc, rf, rp = 33, 30, 17                     # contact radius, follower distance, its pocket radius
arm = rc*(rc**2+rf**2-rp**2)/(2*rc*rf)     # worst heading: tilt toward the follower pocket
P = 118.5/arm
row(f'three pulley screws (collar joint) open; contact arm {arm:.1f}', 3*PRE/P)
row('6003 axial, static taken as half of C0 3250 (assumed)', 0.5*3250/P)
row('mid plate between disc face and 6003 lip (M = 16.5 P, 40 x 11.75 section)', S_along*(40*11.75**2/6)/(16.5*P))
# 608s and axle: floor couple F*30 on bearings 27 apart
row('wheel 608 radial (C0 1370)', 1370/(30/27))
row('wheel 608 axial, static taken as half of C0 (assumed)', 0.5*1370)
M_axle = (30/27*27/38)*5.5
row('wheel axle, 5 hex, Z 13 mm3', S_hex*13/M_axle)
row('axle sleeve end on the plate, 24 mm2', S_along*24)
row('frame joint opens: two M3, 55 lever, floor force about the top edge (z 139)', 2*PRE*55/139)
row('frame joint, force along x: four screws by friction 0.3', 4*0.3*PRE*81/139)
for F, what in sorted(rows): print(f'{F:6.0f} N  {what}')
# neck before the disc touches: theta = gap / contact radius, neck 10.5 long, E 2000 (assumed)
I = math.pi*(17**4-5.8**4)/64 - 3*math.pi*3.4**2/4*5.5**2/2
for gap in (0.25, 0.5):
    M = gap/33*2000*I/10.5
    print(f'neck stress with a {gap} gap: {M*8.5/I:.0f} MPa (limit {S_across} across layers)')
print(f'neck with NO disc contact at 250 N: {250*118.5*8.5/I:.0f} MPa')
# 660 N up through the wheel
up_bearings = (660*18/27, 660*9/27)
RA = (up_bearings[0]*32.5 + up_bearings[1]*5.5)/38
print(f'660 N up: wheel 608s {up_bearings[0]:.0f} and {up_bearings[1]:.0f} N; axle {RA*5.5/13:.0f} MPa (yield {S_hex})')
# pod belt
kt = 0.105*84/29*20/12                      # spool torque per 8.5 A, Nm
r = 22*2/(2*math.pi)
print(f'pod belt pull: stall {kt*1000/r:.0f} N, code limit 5 A {kt*1000/r*5/8.5:.0f} N')
print(f'snag 2.5 Nm: steering belt {2500/(32/math.pi):.0f} N on 32T; pulley screws hold {3*PRE*0.3*5.5/1000:.1f} Nm by friction 0.3')
