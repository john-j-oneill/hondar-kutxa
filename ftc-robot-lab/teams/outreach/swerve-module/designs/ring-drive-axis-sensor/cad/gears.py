"""Involute spur gears and the face (crown) gear. Millimetres. Slow solids are cached outside the repo
(folder in CAD_CACHE, else the system's temporary folder), keyed on this file and the arguments."""
import hashlib, math, os, tempfile
from pathlib import Path

import numpy as np
from build123d import (Face, Polyline, Solid, Vector, Wire, export_brep, extrude, import_brep, make_face)
from nanocct.BRepBuilderAPI import (BRepBuilderAPI_MakeFace, BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeSolid,
                                BRepBuilderAPI_Sewing)
from nanocct.BRepLib import BRepLib
from nanocct.BRepOffsetAPI import BRepOffsetAPI_ThruSections
from nanocct.TopAbs import TopAbs_SHELL
from nanocct.TopExp import TopExp_Explorer
from nanocct.TopoDS import Shell as to_shell
from nanocct.gp import gp_Pnt

CACHE = Path(os.environ.get("CAD_CACHE", Path(tempfile.gettempdir()) / "swerve-cad-cache"))
ALPHA = math.radians(20)
ROOT_CLEAR = 0.25          # root clearance, in modules
ROOT_FILLET = 0.30         # root corner radius, in modules
TIP_RELIEF = 0.05          # taken off each flank at the tip
RELIEF_FROM = 0.40         # tip relief starts this many modules below the tip
FOOT_C, FOOT_T = 0.4, 0.15 # elephant foot: the first FOOT_C of height starts FOOT_T thinner per flank


def cached(name, key, build):
    """build() -> one solid, kept as BREP."""
    src = Path(__file__).read_bytes()
    h = hashlib.md5(src + repr(key).encode()).hexdigest()[:12]
    path = CACHE / f"{name}-{h}.brep"
    if path.exists():
        return import_brep(str(path)).solids()[0]
    s = build()
    CACHE.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    export_brep(s, str(tmp))
    tmp.replace(path)
    return s


def inv(a):
    return math.tan(a) - a


def outline(z, m, x=0.0, thin=0.0, tip=0.0, phase=0.0, relief=TIP_RELIEF, deep=0.0):
    """Outline of an external gear, counter-clockwise, tooth 0 centred on `phase` degrees.
    x: profile shift in modules. thin: tooth thickness taken off at the pitch circle (this gear's share of backlash).
    tip: added to the tip radius. The number of points doesn't depend on thin or tip (so two can be lofted)."""
    r = m * z / 2
    rb = r * math.cos(ALPHA)
    ra = r + m * (1 + x) + tip
    rf = r - m * (1 + ROOT_CLEAR - x) - deep
    s = m * (math.pi / 2 + 2 * x * math.tan(ALPHA)) - thin
    half_p = s / (2 * r)
    pitch = 2 * math.pi / z

    def psi(R):                       # half angle of the tooth at radius R
        a = math.acos(min(1.0, rb / max(R, rb)))
        v = half_p + inv(ALPHA) - inv(a)
        start = ra - RELIEF_FROM * m
        if R > start:
            v -= relief * ((R - start) / (ra - start)) ** 2 / R
        return v

    fil = ROOT_FILLET * m
    low = max(rb, rf + fil)
    half = [(rf, min(psi(low) + fil / rf, pitch / 2 - 0.002))]     # (radius, half angle), root first
    for t in (0.66, 0.33):                                          # rounded root corner
        p0, c, p1 = (rf + fil, psi(low)), (rf, psi(low)), half[0]
        half.append(tuple((1 - t) ** 2 * p0[i] + 2 * t * (1 - t) * c[i] + t * t * p1[i] for i in (0, 1)))
    half = [half[0], half[1], half[2]] + ([(rf + fil, psi(low))] if low > rf + fil + 0.02 else [])
    n = 8
    for k in range(n + 1):
        R = low + (ra - low) * (k / n) ** 1.3
        half.append((R, psi(R)))
    assert psi(ra) > 0.002, f"{z}T: pointed tooth"
    pts = []
    for i in range(z):
        c = math.radians(phase) + i * pitch
        for R, a in half:
            pts.append((R, c - a))
        pts.append((ra, c))
        for R, a in reversed(half):
            pts.append((R, c + a))
        pts.append((rf, c + pitch / 2))
    # keep the same count for every thin and tip: points that coincide are moved apart, not dropped
    out = [pts[0]]
    for R, a in pts[1:]:
        if abs(R - out[-1][0]) < 1e-6 and abs(a - out[-1][1]) < 1e-6:
            continue
        out.append((R, a))
    return [(R * math.cos(a), R * math.sin(a)) for R, a in out]


def poly_wire(pts3):
    mk = BRepBuilderAPI_MakePolygon()
    for p in pts3:
        mk.Add(gp_Pnt(*p))
    mk.Close()
    return mk.Wire()


def spur(z, m, x, thin, z0, z1, phase, foot="bottom", deep=0.0):
    """Spur gear about the origin's Z axis from z0 to z1, thinned at the bed face ("bottom", "top" or None)."""
    full = outline(z, m, x, thin, phase=phase, deep=deep)
    def prism(a, b):
        f = make_face(Polyline(*[(px, py, a) for px, py in full], close=True))
        return extrude(f, amount=b - a, dir=(0, 0, 1))
    if not foot:
        return prism(z0, z1)
    small = outline(z, m, x, thin + 2 * FOOT_T, tip=-FOOT_T, phase=phase, deep=deep)
    at, to = (z0, z0 + FOOT_C) if foot == "bottom" else (z1, z1 - FOOT_C)
    loft = BRepOffsetAPI_ThruSections(True, True)
    loft.AddWire(poly_wire([(px, py, at) for px, py in small]))
    loft.AddWire(poly_wire([(px, py, to) for px, py in full]))
    loft.Build()
    end = Solid(loft.Shape())
    body = prism(z0 + FOOT_C, z1) if foot == "bottom" else prism(z0, z1 - FOOT_C)
    s = body + end
    return s.solids()[0]


# ------------------------------------------------------------------ face gear
class Crown:
    """A face gear generated by its own pinion, as a height field.

    Frame: the crown turns about +Y; h is distance along +Y from the wheel's middle. A crown point is
    (rho sin T, h, rho cos T). The pinion turns about +Z, its axis at h = e, x = 0. Pinion angle phi and crown
    angle psi = phi * zp / zc (both positive) roll together. At each crown point the tooth may only be as high as
    the lowest place the cutter (the pinion, tip extended by the clearance, teeth thickened by the backlash) ever
    reaches there. That envelope is exact for the pinion, and as a height field it has no overhang."""

    def __init__(self, zp, zc, m, x, backlash, face_z, rho, tip_h, base_h, n_rho=6):
        self.zp, self.zc, self.m, self.x = zp, zc, m, x
        self.backlash = backlash
        self.face_z, self.rho, self.tip_h, self.base_h, self.n_rho = face_z, rho, tip_h, base_h, n_rho

    def heights(self, e, rhos, thetas):
        """min over all turns of the lowest h the cutter reaches, on a grid rhos x thetas (radians)."""
        cut = np.array(outline(self.zp, self.m, self.x, thin=-self.backlash, tip=ROOT_CLEAR * self.m,
                               phase=270.0, relief=0.0))
        R, T = np.meshgrid(rhos, thetas, indexing="ij")
        best = np.full(R.shape, np.inf)
        ratio = self.zp / self.zc
        for phi in np.radians(np.arange(-130, 130.01, 0.4)):
            a = T + phi * ratio
            u, w = R * np.sin(a), R * np.cos(a)
            ok = (w >= self.face_z[0]) & (w <= self.face_z[1]) & (np.abs(u) < self.m * (self.zp / 2 + 2))
            if not ok.any():
                continue
            c, s = math.cos(phi), math.sin(phi)
            px, py = c * cut[:, 0] - s * cut[:, 1], s * cut[:, 0] + c * cut[:, 1]
            qx, qy = np.roll(px, -1), np.roll(py, -1)
            uu = u[ok][:, None]
            cross = ((px <= uu) & (qx > uu)) | ((qx <= uu) & (px > uu))
            with np.errstate(divide="ignore", invalid="ignore"):
                v = py + (uu - px) / (qx - px) * (qy - py)
            v = np.where(cross, v, np.inf).min(axis=1)
            cur = best[ok]
            best[ok] = np.minimum(cur, v + e)
        return np.minimum(best, self.tip_h)

    def sections(self, e):
        """Per radius: (theta list over the full turn, h list), the same count everywhere."""
        pitch = 2 * math.pi / self.zc
        rhos = np.linspace(self.rho[0], self.rho[1], self.n_rho)
        fine = np.linspace(0, pitch / 2, 241)
        H = self.heights(e, rhos, fine)
        out, lands = [], []
        for h in H:
            h = np.maximum.accumulate(h)
            low = h[0]
            i1 = max(int(np.searchsorted(h, low + 0.25)) - 1, 1)
            top = h[-1]
            i2 = int(np.searchsorted(h, top - 0.02))
            i2 = min(max(i2, i1 + 8), len(fine) - 4)
            t1, t2 = fine[i1], fine[i2]
            root = [0.0, t1]
            hs = np.linspace(h[i1], h[i2], 8)[1:-1]
            seg_h, seg_t = h[i1:i2 + 1], fine[i1:i2 + 1]
            flank = np.interp(hs, seg_h, seg_t)
            flank = np.maximum.accumulate(flank) + np.arange(len(flank)) * 1e-5
            half_t = root + list(flank) + [t2, pitch / 2]
            half_h = list(np.interp(half_t, fine, h))
            lands.append(((pitch / 2 - t2) * 2, top))
            T, Y = [], []
            for k in range(self.zc):
                c = k * pitch
                T += [c + t for t in half_t] + [c + pitch - t for t in reversed(half_t[1:-1])]
                Y += half_h + list(reversed(half_h[1:-1]))
            out.append((T, Y))
        self.rhos, self.land_rad, self.H_fine, self.fine = rhos, lands, H, fine
        return rhos, out

    def solid(self, e, axle_xy_z):
        ax, ay, z0 = axle_xy_z
        rhos, secs = self.sections(e)

        def top(i):
            T, Y = secs[i]
            return [(ax + rhos[i] * math.sin(t), ay + y, z0 + rhos[i] * math.cos(t)) for t, y in zip(T, Y)]

        def base(i):
            T, _ = secs[i]
            return [(ax + rhos[i] * math.sin(t), ay + self.base_h, z0 + rhos[i] * math.cos(t)) for t in T]

        def ruled(wires):
            loft = BRepOffsetAPI_ThruSections(False, True)
            loft.CheckCompatibility(False)
            for w in wires:
                loft.AddWire(w)
            loft.Build()
            return loft.Shape()

        sew = BRepBuilderAPI_Sewing(1e-4)
        last = len(rhos) - 1
        sew.Add(ruled([poly_wire(top(i)) for i in range(len(rhos))]))
        sew.Add(ruled([poly_wire(base(0)), poly_wire(top(0))]))
        sew.Add(ruled([poly_wire(base(last)), poly_wire(top(last))]))
        face = BRepBuilderAPI_MakeFace(poly_wire(base(last)))
        inner = poly_wire(base(0))
        inner.Reverse()
        face.Add(inner)
        sew.Add(face.Face())
        sew.Perform()
        ex = TopExp_Explorer(sew.SewedShape(), TopAbs_SHELL)
        shell = to_shell(ex.Current())
        solid = BRepBuilderAPI_MakeSolid(shell).Solid()
        BRepLib.OrientClosedSolid_s(solid)
        s = Solid(solid)
        if s.volume < 0:
            s = Solid(solid.Reversed())
        assert s.is_valid, "crown solid is not valid"
        return s
