"""Two probes of the M 48 entries 1792-2463 (#1169, order d): the singular denominator x - c of the p equation along the
nodes, and the harmonic spectrum of the qd error and of the response to a qd-sized input change.

    python3 -I where_probe.py <jets_inputs_inputs.npz> <jets_o48.npz> <jets_new.npz> <jets_o48_pert.npz>

z layout (M = 48): p1, c0 | node_j (p, m, a, c; 4M each), j = 0..12 | m_h, a_h | Delta. The equations (hp/src/model.rs):
x (x - c) p_x = ..., x (x + c) m_x = ..., so a node where x - c passes through zero at some theta is a sonic crossing.
"""
import math
import sys
import types

import numpy as np

HERE = __file__.rsplit("/", 1)[0]
src = open(f"{HERE}/../bump/jetsize/jet_size.py").read().split("def main():")[0]
J = types.ModuleType("J")
exec(src, J.__dict__)
M = 48
NODES = [0.005, 0.01, 0.02, 0.05, 0.1, 0.16, 0.23, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]
inp = np.load(sys.argv[1])
z = inp["zh_48"] + inp["zl_48"]
print("Delta", z[-1], " z length", len(z))
fld = lambda j, q: z[2 * M + 4 * M * j + q * M: 2 * M + 4 * M * j + (q + 1) * M]
print("\nnode x, then x - c at grid 0..47 summarized: min |x-c| and its grid, grid points with x-c of each sign")
for j, x in enumerate(NODES):
    d = x - fld(j, 3)
    i = int(np.argmin(np.abs(d)))
    print(f" node {j:2d} x {x:5.3f}: min|x-c| {abs(d[i]):.4f} at grid {i:2d}; x-c in [{d.min():+.4f}, {d.max():+.4f}]; "
          f"x-c<0 at {int((d < 0).sum()):2d} of 48 grid points; c in [{fld(j, 3).min():.4f}, {fld(j, 3).max():.4f}]; a in [{fld(j, 2).min():.3f}, {fld(j, 2).max():.3f}]")
od = np.load(sys.argv[2])["od_48_8"]
new = np.load(sys.argv[3])["qd_48_8"]
pt = np.load(sys.argv[4])
o, a = J.exact(od), J.exact(new)
p0 = J.exact(pt["od_48_8_d0"])
s = J.scale(o)


def signed(u, v, k, lo, n=M):
    return np.array([float((u[k][i] - v[k][i]) / s[k]) / J.U for i in range(lo, lo + n)])


def spectrum(e, even):
    full = np.concatenate([e, e if even else -e])
    c = np.abs(np.fft.rfft(full)) / len(full)
    return c


print("\nharmonic spectrum of the error (rows: harmonics of the 96-point full grid, fraction of the 2-norm squared in bands)")
for name, blk, q, k in (("block 10 field a, k 5", 10, 2, 5), ("block 11 field a, k 1", 11, 2, 1), ("block 12 field a, k 3", 12, 2, 3), ("block 10 field p, k 5", 10, 0, 5)):
    lo = blk * 192 + q * M
    even = q >= 2
    for lab, e in (("qd error", signed(a, o, k, lo)), ("response", signed(p0, o, k, lo))):
        c = spectrum(e, even)
        tot = float((c ** 2).sum())
        bands = [(0, 8), (8, 16), (16, 24), (24, 33)]
        fr = [float((c[b0:b1] ** 2).sum()) / tot for b0, b1 in bands]
        top = np.argsort(-c)[:4]
        print(f" {name:24s} {lab:9s} max |e| {np.abs(e).max():9.3g} at grid {int(np.argmax(np.abs(e))):2d}; "
              f"band energy k0-7 {fr[0]:.2f} 8-15 {fr[1]:.2f} 16-23 {fr[2]:.2f} 24-32 {fr[3]:.2f}; top harmonics {sorted(int(t) for t in top)}")
    ea, ep = signed(a, o, k, lo), signed(p0, o, k, lo)
    print(f"   corr(qd error, response) over the 48 grid points: {np.corrcoef(ea, ep)[0, 1]:+.3f}")
