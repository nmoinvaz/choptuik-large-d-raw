"""stall.py STATE.npz M QUOT : ladder_reduce's solve at kf 13 up to the stall, then, at each Newton step d, the rows that hold
|F|, and F(z+d) against the linear prediction, by block. Saves the states in stall_<M>_it<n>.npz."""
import json, sys, time
sys.path[:0] = ["/Users/nathan/Source/choptuik-1328s4/hp", "/Users/nathan/Source/choptuik-1328s4/solver/proof"]
import mpmath as mp
import numpy as np
from multidouble import DDLu, qd_axpy
from form_s import resample_s
from ladder_reduce import Reduced, approach, move, with_tail
from ladder_solve import C, setup
from octo_corrector import load_o, save_o

path, M, qf = sys.argv[1], int(sys.argv[2]), sys.argv[3]
mp.mp.dps = 60
z8, meta = load_o(path)
if M != int(meta["M"]):
    z8, meta = resample_s(z8, int(meta["M"]), M, len(meta["nodes"])), dict(meta, M=M)
meta = dict(meta, kc=330)
z = [C(np.array(q)) for q in z8[:4]]
quot = json.load(open(qf))["quotients"]
z, q = with_tail(z, M, 5, 33, None, quot)
D = meta["D_str"]


def system(z):
    c = setup(meta, D, 13, 500, 5, z[0])
    c.tie_tail({n: v for n, v in q.items() if n > 13})
    return c


z, nF, ok = approach(system(z), z, None, 14, 1e-6, False)
c = system(z)
r = Reduced(c, z, None, 14)
L, K, o = c.L, c.K, np.zeros(c.L)
s = (np.zeros(14), np.zeros(14))


def where(v):
    v = np.abs(v)
    names = ["center"] + [f"node {i}" for i in range(K - 1)] + [f"node {K - 1} / horizon"]
    i = int(v.argmax())
    return (" ".join(f"{v[3 * M * b:3 * M * (b + 1)].max():.0e}" for b in range(K + 1)) + f" last {v[3 * M * (K + 1):].max():.0e}"
            if len(v) > 3 * M * (K + 1) else " ".join(f"{v[3 * M * b:3 * M * (b + 1)].max():.0e}" for b in range(len(v) // (3 * M)))
            + f" rest {v[3 * M * (len(v) // (3 * M)):].max():.0e}") + f" (max at row {i})"


f = r.F(z, s)
for it in range(5):
    Bh, Bl = r.border(z)
    lu = DDLu(Bh, Bl)
    g = r.along(z)
    d = lu.solve(C(-np.append(np.asarray(f[0]), g)), C(-np.append(np.asarray(f[1]), 0 * g)))
    dh, dl = np.asarray(d[0]), np.asarray(d[1])
    zn = move(z, dh[:L], dl[:L])
    sn0 = s[0] + dh[L:]
    sn = (sn0, (s[0] - sn0) + dh[L:] + s[1] + dl[L:])
    fn = r.F(zn, sn)
    print(f"it {it}: |F| {np.abs(f[0]).max():.2e} by block {where(np.asarray(f[0]))}", flush=True)
    print(f"   |d| {np.abs(r.w * dh[:L]).max():.1e}, |ds| {np.abs(dh[L:]).max():.1e}, F(z+d) by block {where(np.asarray(fn[0]))}", flush=True)
    for e in (20, 40):
        h = 2.0 ** -e
        fp, fm = r.F(move(z, h * dh[:L], h * dl[:L]), (s[0] + h * dh[L:], s[1] + h * dl[L:])), \
            r.F(move(z, -h * dh[:L], -h * dl[:L]), (s[0] - h * dh[L:], s[1] - h * dl[L:]))
        jd = qd_axpy(-1.0, *fm, *fp)
        err = np.asarray(qd_axpy(1.0 / (2 * h), *jd, *f)[0])
        print(f"   h 2^-{e}: (F(z+hd) - F(z-hd))/2h + F by block {where(err)}", flush=True)
    save_o(f"stall_{M}_it{it}.npz", list(z) + [o] * 4, meta)
    z, s, f = zn, sn, fn
