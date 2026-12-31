"""Small test prints for the frame's fits. python3 coupons.py writes coupons/*.stl (cad.py empties print/, so they live here)."""
from pathlib import Path

from build123d import Pos, export_stl

import frame as F


def key_half():
    """One arm end with its half of the H groove. Print two, turn one round, butt them, drop a corner key in."""
    s = F.block((F.KX - 6, F.KX + 6), (F.F0 - 14, F.F0), (F.KEY_Z[0] - 4, F.ZW))
    return F.one(s - F.key_slot("x"), "key half")


def switch_cut():
    """A 3 thick plate with the switch's cut-out."""
    s = F.block((0, 40), (0, 24), (0, 3))
    s -= F.block((20 - F.SW_CUT[0] / 2, 20 + F.SW_CUT[0] / 2), (12 - F.SW_CUT[1] / 2, 12 + F.SW_CUT[1] / 2), (-1, 4))
    return F.one(s, "switch cut")


def insert_block():
    """One insert hole from the top and one level one, as in the side part."""
    s = F.block((0, 28), (0, 12), (0, 14))
    s -= F.insert_hole((7, 6, 14), (0, 0, -1))
    s -= F.insert_hole((20, 12, 7), (0, -1, 0), F.RECESS)
    return F.one(s, "insert block")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "coupons"
    out.mkdir(exist_ok=True)
    for name, s in (("coupon-key-half", key_half()), ("coupon-switch-cut", switch_cut()), ("coupon-insert", insert_block())):
        b = s.bounding_box()
        export_stl(Pos(-b.min.X, -b.min.Y, -b.min.Z) * s, str(out / f"{name}.stl"), tolerance=0.05, angular_tolerance=0.2)
        print(name, [round(v, 1) for v in b.size], round(s.volume / 1000, 1), "cm3")
