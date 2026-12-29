#!/usr/bin/env python3
"""Hand-formula loads. F = sideways force on the wheel at the floor, along the axle, N. Lengths mm, moments Nmm.
Assumed: PETG 50 MPa along layers, 30 across; hex yield 205 MPa; screw preload 500 N; 6003 axial static = C0 / 2."""
import math
ALONG, ACROSS, HEX, PRE = 50, 30, 205, 500
zA, zB, PAD, ZDU, TOP = 31, 95, 30.5, 88.8, 132
Zhex = 13.0
rect = lambda b, h: b * h * h / 6
out = []
def path(what, F, note=""): out.append((F, what, note))

P1 = zB / PAD                 # pad force per newton of F, pads taking all of the moment about the 6003's middle
path("wheel 608s, radial couple", 1370 / (zA / 21.5))
R = zA / (19 + 14.8); path("axle bending (seats taken mid-hole)", HEX * Zhex / (R * 6.5))
R = zA / (16.1 + 12.6); path("axle bending (seats taken at the inner faces)", HEX * Zhex / (R * 3.6), "other model")
path("-y cheek root, 36 x 9, across layers", ACROSS * rect(36, 9) / (32 - 1.08 * 4.9), "the axle's lift opposes the push")
path("+y fork legs, two 6 x 14, across layers", ACROSS * 2 * rect(6, 14) / (32 - 1.08 * 7.9))
path("lid on fork: 4 screws at y +-18, posts to y +-23", PRE * (2 * 41 + 2 * 5) / 71, "joint opens")
path("lid -y pad root", ALONG * rect(37, 8) / (PAD - 23) / P1)
path("lid +y pads root", ALONG * 2 * rect(6.9, 8) / (PAD - 26) / P1)
path("lid plate at y = 13, between pads and posts, 40 x 8", ALONG * rect(40, 8) / (PAD - 13) / P1)
path("neck on lid: 3 screws in tension from the pad force", 3 * PRE / P1, "joint opens")
path("6003 axial", 1625 / P1)
lip = 1.2
path("middle deck lower lip under the 6003", ALONG * lip ** 2 / (6 * 0.75) * math.pi * 33.5 / P1)
path("frame joint, one face, about its bottom edge", PRE * 2 * ((93 - ZDU) + (119 - ZDU)) / ZDU, "joint opens")
path("frame joint, one face, about its top edge", PRE * 2 * ((TOP - 93) + (TOP - 119)) / TOP, "joint opens")
print("sideways capacity, N (must be 250 or more)")
for F, what, note in sorted(out): print(f"{F:6.0f}  {what}  {note}")
# neck alone, pads not touching: joint opens about the edge of the inner ring clamp (r 11), screws on r 6.1
M = PRE * sum(11 + 6.1 * math.sin(math.radians(a)) for a in (90, 210, 330))
print(f"neck joint with NO help from the pads: opens at {M / 1000:.1f} Nm, F = {M / 90:.0f} N")
print(f"pad force at 250 N: {250 * P1:.0f} N; pad gap 0.1 is a pod tilt of {math.degrees(0.1 / PAD) * 60:.0f} arc minutes")

# 660 N up through the wheel
for F in (660, 1320):
    F1 = F * 12.5 / 21.5; F2 = F - F1
    for name, a, b in (("inner faces", -12.6, 16.1), ("mid-hole", -14.8, 19.0)):
        Rl = (F1 * (b + 9) + F2 * (b - 12.5)) / (b - a)
        M = max(Rl * (-9 - a), (F - Rl) * (b - 12.5))
        print(f"{F} N up: axle {M / Zhex:.0f} MPa ({name})")
print(f"1320 N on the 1.5 mm top lip: {6 * 1320 / (math.pi * 33.5) * 0.75 / 1.5 ** 2:.0f} MPa")
for T in (2500, 8000):
    print(f"snag {T / 1000} Nm: pod gear 17T m2 face 8: {T / 17 / (8 * 2 * 0.303):.0f} MPa; back to the servo {T / 1000 * 19 / 17:.1f} Nm")
