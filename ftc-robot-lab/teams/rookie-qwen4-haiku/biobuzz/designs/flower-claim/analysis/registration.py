#!/usr/bin/env python3
"""Hit rate of the NECTAR drop into one FLOWER's top ring, with the head registered on the backstop (flower-claim v2.5).

    python3 analysis/registration.py

Two parts. (1) Given a seated head (lugs on the backstop face, prongs outside its ends), the chance the NECTAR goes
through the 4.0 in top opening: a 2D Monte Carlo, because flight.py only models one direction. (2) The chance the
head seats at all, for a rookie whose lateral aim is off by a normal error of sigma_aim (assumed, not measured).

Sources and status (each input is tagged):
  bore 4.0 in: sourced (field-52, field-59).  NECTAR 3.6 in, 3.45 to 3.75 range: assumed (flight_shared.json).
  backstop face at bore + 1.89: sourced-ish (field-54, field-67 via flight_shared obstacle).
  calibration error of the backstop face after T405, sigma 0.05 in: assumed.
  prong clearance 0.10 in each side: computed from layout.json (scripts/layout.py, analysis/contacts.py).
  lane rails at |y| 1.95: computed from layout.json; ball slack in the aperture = 1.95 - r.
  lateral aim sigma 0.3, 0.5, 1.0 in: assumed (rookie driver, no test). Capture half-width without a lead-in chamfer
  is the prong clearance (0.1); with a 45 degree lead-in chamfer it is assumed 0.5 (not in the layout).
"""
import numpy as np
from math import erf, sqrt

RNG = np.random.default_rng(510045132956)
N = 400_000
BORE_R = 2.0            # sourced: 4.0 in opening
R_NOM, R_LO, R_HI = 1.8, 1.725, 1.875    # NECTAR radius, 3.45 to 3.75 in (assumed range)
SIG_CAL = 0.05          # assumed: backstop face position after the T405 calibration
PRONG_CLEAR = 0.10      # computed: prong inner face at |y| 2.1 vs backstop end at 2.0
RAIL_Y = 1.95           # computed: rail inner faces at |y| 1.95 (aperture half-width)


def phi(z):
    return 0.5 * (1 + erf(z / sqrt(2)))


def seated_hit_rate():
    r = RNG.uniform(R_LO, R_HI, N)                     # ball radius
    sig_r = (R_HI - R_LO) / sqrt(12)                   # spread of a uniform range
    x = RNG.normal(0, sqrt(SIG_CAL ** 2 + sig_r ** 2), N)          # ball centre x vs bore (seated against the wall)
    dy_head = RNG.uniform(-PRONG_CLEAR, PRONG_CLEAR, N)            # head lateral after the prongs
    slack = RAIL_Y - r                                             # ball room between the rails
    y_lane = RNG.uniform(-1, 1, N) * slack                         # ball position between the rails
    y = dy_head + y_lane
    hit = np.hypot(x, y) <= (BORE_R - r)
    return hit.mean(), np.std(hit) / sqrt(N)


def seat_rate(sigma_aim, capture):
    return 2 * phi(capture / sigma_aim) - 1


if __name__ == "__main__":
    p_hit, se = seated_hit_rate()
    print(f"seated head, NECTAR through the 4.0 in opening: {p_hit:.3f} (MC error {se:.4f})")
    sx = sqrt(SIG_CAL ** 2 + ((R_HI - R_LO) / sqrt(12)) ** 2)
    print(f"  x error after seating: sigma {sx:.3f} in (calibration 0.05 assumed, ball radius spread 0.043)")
    print(f"  y: head within +/-{PRONG_CLEAR} in, ball within +/-{RAIL_Y - R_NOM:.2f} in of the aperture centre at nominal size")
    print("rookie seat rate (head seats on the backstop before a release) by lateral aim sigma:")
    for cap, label in ((PRONG_CLEAR, "no lead-in chamfer"), (0.5, "45 deg lead-in chamfer, capture 0.5 in (assumed)")):
        for s in (0.3, 0.5, 1.0):
            ps = seat_rate(s, cap)
            print(f"  {label:45s} sigma {s:.1f} in: seat {ps:.2f}; hit per release {ps * p_hit:.2f} if the drive is retried until seated")
