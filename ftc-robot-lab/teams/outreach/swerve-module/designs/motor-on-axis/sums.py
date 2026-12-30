#!/usr/bin/env python3
"""Strength sums, with the review's assumed strengths: PETG 50 MPa along layers and 30 across, hex yield 205, screw preload 500 N.
Lengths come from gen.py's sizes. Run: python3 sums.py"""
from math import pi
zl, zu, zs = 84.5, 95.5, 79.5        # lower and upper 6003 middles, and the lower bearing's face, above the floor
def Ztube(D, d): return pi/32*(D**4-d**4)/D
print("-- 250 N sideways on the wheel at the floor, along the axle")
Z = 467                               # neck 17, bore 6.8, wedge flat on the neutral axis (summed numerically)
s = 250*zs/Z
print(f"neck at the lower 6003's face: {s:.1f} MPa nominal along the layers (50); breaks at {250*50/s:.0f} N, {250*50/s/1.15:.0f} N with a 1.15 stress factor")
Rl = 250*zu/(zu-zl)
print(f"lower 6003: {Rl:.0f} N radial (static rating 3250 N); at rating {250*3250/Rl:.0f} N")
print(f"deck ring hoop (4 wall x 10): {Rl/(2*4*10):.0f} MPa (50)")
p = 250*77/(pi*11.5**2)
print(f"ceiling under the neck root, 2.5 thick: {p/2.5:.0f} MPa shear (30)")
couple = 250*30/23                      # wheel bearings at y -9 and +14
for name, b, h, n, root, lever in (("+y struts", 6.25, 12, 2, 51.75, 28-14), ("-y leg", 36, 7, 1, 61, 16.5-9)):
    Zs, area = n*b*h*h/6, n*b*h
    M = 250*(root-30) + couple*lever
    s = M/Zs + (couple+250)/area
    print(f"{name}: {s:.0f} MPa (50); breaks at {250*50/s:.0f} N")
F = 250*71/32/2                       # cap rails: couple over 32 mm, two ends to each rail
print(f"cap rail, 3 out x 10 x 4: {F*1.5/(10*4**2/6):.0f} MPa across the layers (30); fork slot lip 3.5: {F*1.5/(10*3.5**2/6):.0f} MPa (50)")
print(f"neck windup: {1000*28.5/(725*7700)*180/pi:.2f} deg per Nm between the cap and the neck gear")
print(f"snag 2.5 Nm: neck gear tooth {2500/16.5/(7.5*1.5*0.35):.0f} MPa (50)")
print("-- 660 N up through the wheel (1320 peak in brackets)")
R = 660*14/23
Zhex = 0.104*5**3                       # bending across corners
s = R*(15-9)/Zhex                       # bearing centre to the middle of the socket
print(f"axle: {s:.0f} MPa ({2*s:.0f}) against 205")
Zs = 2*6.25*12**2/6; Rp = 660*9/23
s = Rp*(28-14)/Zs + Rp/150
print(f"+y struts: {s:.0f} MPa ({2*s:.0f}) against 50")
print("-- gear teeth, Lewis, Y 0.25 pinion")
F = 0.105*76/21*1000/7.5
print(f"crown pinion at motor stall: {F:.0f} N, {F/(5.5*1.25*0.25):.0f} MPa (50)")
