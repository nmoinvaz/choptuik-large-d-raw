"""y0.py W CENTRE J,M,N: the terms of Y0 and Z2 at a small block in double-double -- where |F| sits, what v is there,
and the largest Y0 the radii polynomial would take at Z = 0.74"""
import sys
sys.path.insert(0, sys.argv[1])
import numpy as np
import nk_second as ns

ns.RHO = (1, 48); cen = ns.load_centre(sys.argv[2])
blk = tuple(int(x) for x in sys.argv[3].split(","))
b = ns.Bounds(cen, *blk, 5.0, 130, 1000, kout=4.0, kfar=16.0, dd=True)
e = b.e; FY, Fc = ns.upper(e["FY"]), ns.upper(e["Fc"]); R = max(FY.shape[0], Fc.shape[0]); Mg = ns.hw(FY)
WY, Wc = b.weights(R, Mg, False)
print(f"centre J {cen.J}, M {cen.M}; F rows j < {FY.shape[0]}, |mu| <= {Mg}")
for name, F, W in (("Y", FY, WY[:FY.shape[0]]), ("c", Fc, Wc[:Fc.shape[0]])):
    j = np.arange(F.shape[0])[:, None]; m = np.abs(np.arange(-ns.hw(F), ns.hw(F) + 1))[None, :]
    inb = (j <= b.B.JB) & (m <= (b.B.MB if name == "Y" else b.B.NB))
    for where, mask in (("in the block", inb), ("outside", ~inb)):
        T = np.where(mask, W * F, 0); i = np.unravel_index(T.argmax(), T.shape)
        print(f"F_{name} {where:12s}: sum |F| {F[mask].sum():.2e}, sum v|F| {T.sum():.2e}, largest at j {i[0]}, |mu| {abs(i[1] - ns.hw(F))}: "
              f"v {W[i]:.2e} x |F| {F[i]:.2e}")
    for lim in ((0, 40, 20), (40, 70, 30), (70, 91, 42), (91, 200, 500)):
        sel = (j >= lim[0]) & (j < lim[1])
        print(f"    rows {lim[0]:3d} <= j < {lim[1]:3d}: sum |F| {np.where(sel, F, 0).sum():.2e}, max |F| {np.where(sel, F, 0).max():.2e}")
Y0 = b.y0(); Aop = b.Aop(); K = b.Kbound(1e-20)
print(f"Y0 {Y0:.3e}, |A| {Aop:.3e}, K {K:.3e}, Z2 {Aop * K:.3e}; at Z = 0.74 the polynomial takes Y0 <= {0.26 ** 2 / (4 * Aop * K):.3e}")
