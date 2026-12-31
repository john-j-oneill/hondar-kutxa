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


def squash():
    """A short bumper corner, printed like the bumper (TPU, standing): press it on a scale."""
    return F.bumper(end=40.0, pegs=())


def squash_base():
    """PETG V block that holds the squash corner tip up on the scale: the two back faces rest in its groove."""
    w, deep = 30.0, 8.0
    s = F.prism([(-w, -deep), (w, -deep), (w, w - 2.0), (w - 2.0, w), (0, 2.0), (-w + 2.0, w), (-w, w - 2.0)], "x", 0, 56.0)
    return F.one(s, "squash base")


def peg_coupon():
    """One bumper peg on a small TPU pad, standing as on the bumper."""
    s = F.block((-10, 10), (-6.0, -F.BU_GAP), (F.ZW - 8, F.BU_Z[1])) + F.peg(0.0)
    return F.one(s, "peg")


def window_coupon():
    """The fin with one window, on a foot (PETG), as on the side part."""
    s = F.block((-15, 15), F.FIN_Y, (F.ZW - 6, F.FIN_Z[1])) + F.block((-15, 15), (F.FIN_Y[0], 16.0), (F.ZW - 9, F.ZW - 6 + 0.01))
    z = F.ZW
    s -= F.prism([(-2.5, z + 1.0), (2.5, z + 1.0), (2.5, z + 5.0), (0, z + 7.5), (-2.5, z + 5.0)], "y", F.FIN_Y[0] - 1,
                 F.FIN_Y[1] + 0.01)
    return F.one(s, "window")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "coupons"
    out.mkdir(exist_ok=True)
    for name, s in (("coupon-key-half", key_half()), ("coupon-switch-cut", switch_cut()), ("coupon-insert", insert_block()),
                    ("coupon-squash-tpu", squash()), ("coupon-squash-base", squash_base()),
                    ("coupon-peg-tpu", peg_coupon()), ("coupon-window", window_coupon())):
        b = s.bounding_box()
        export_stl(Pos(-b.min.X, -b.min.Y, -b.min.Z) * s, str(out / f"{name}.stl"), tolerance=0.05, angular_tolerance=0.2)
        print(name, [round(v, 1) for v in b.size], round(s.volume / 1000, 1), "cm3")
