"""Planted families of criteria.md C3-C5, on the grids of a stored state (XGRID x half grid), through the pipeline's Pulse.

form "orig": C3 as first written (periodic exp(k (cos 2 phi - 1)) profile, cos(phi) for p and m, one mirror pulse).
form "exact": the family of Amendment 1 (Gaussian in phi / s_th summed over images, widely separated mirror pulses).
"""
import numpy as np

import lib1204 as L

TH0 = {"orig": dict(p=1.03, m=-0.39, a=0.18), "exact": dict(p=np.pi / 4, m=np.pi / 4, a=np.pi / 4)}
SCALE = {"orig": dict(sx=0.012, sl=2.0, sth=0.40), "exact": dict(sx=0.006, sl=1.5, sth=0.08)}


def _amp(u, sl):
    return np.where(u > 0, np.exp(-u * u / 2), np.exp(-u * u / (2 * sl * sl)))


def _q(phi, s, signed):
    out = 0.0
    for j in range(-3, 4):
        out = out + (-1.0 if (signed and j % 2) else 1.0) * np.exp(-(phi - j * np.pi) ** 2 / (2 * s * s))
    return out


def fields(D, M, form="exact", d=0.0, bg=0.0, ea=0.7, ep=0.4, sh=0.7, drift="lobe"):
    """p, m, a on XGRID x half grid"""
    r = (D - 3.0) / 0.1
    c = SCALE[form]
    xc, sx, s = 0.0254 * r ** 0.43, c["sx"] * r ** 0.43, c["sth"] * r ** 0.70
    X = L.XGRID[:, None]
    th = (np.pi * np.arange(M) / M)[None, :]
    u = (X - xc) / sx
    A = _amp(u, c["sl"])
    out = {}
    for name, h in (("p", 2.1 * r ** -ep), ("m", 1.7 * r ** -ep)):
        thr = TH0[form][name] + sh * u * s
        if form == "orig":
            kap = 1.0 / (4 * s * s)
            g = lambda phi: np.cos(phi) * np.exp(kap * (np.cos(2 * phi) - 1))  # noqa: E731
            out[name] = h * A * (g(th - thr) - g(th + thr))
        else:
            out[name] = h * A * (_q(th - thr, s, True) - _q(th + thr, s, True))
    thr = TH0[form]["a"] + sh * u * s
    if form == "orig":
        kap = 1.0 / (4 * s * s)
        shape = np.exp(kap * (np.cos(2 * (th - thr)) - 1))
    else:
        shape = _q(th - thr, s, False) + _q(th + thr, s, False)
    br = A * shape
    if d:
        if drift == "lobe":
            # satellite lobes at +-2 s of the pulse's angle, periodic in pi like _q, so the mirror pulse has them too
            lobe = lambda phi: sum(np.exp(-((phi - j * np.pi) / s - 2.0) ** 2 / (2 * 0.7 ** 2))  # noqa: E731
                                   + np.exp(-((phi - j * np.pi) / s + 2.0) ** 2 / (2 * 0.7 ** 2)) for j in range(-3, 4))
            G = np.exp(-u * u / 2) * (lobe(th - thr) + lobe(th + thr))
        else:
            # first derivative of the x-profile: a translation of the ridge
            G = np.exp(0.5) * u * np.exp(-u * u / 2) * (_q(th - thr, s, False) + _q(th + thr, s, False))
        br = br + d * np.log(0.1 / (D - 3.0)) * G
    out["a"] = 1.0 + 4.3 * r ** -ea * br + bg
    return out["p"], out["m"], out["a"]


def pulses(Ds, Ms, **kw):
    res = []
    for D, M in zip(Ds, Ms):
        p, m, a = fields(D, M, **kw)
        res.append(L.Pulse(D, M, p, m, a))
    return res
