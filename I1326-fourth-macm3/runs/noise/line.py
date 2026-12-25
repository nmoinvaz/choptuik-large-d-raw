"""line.py : c.F along the Newton step d taken at it1 (stall_64_it2 - stall_64_it1): the horizon block's departure from a straight
line, at full and small fractions t of d, and the sizes of d's parts."""
import json, sys
sys.path[:0] = ["/Users/nathan/Source/choptuik-1328s4/hp", "/Users/nathan/Source/choptuik-1328s4/solver/proof"]
import mpmath as mp
import numpy as np
from multidouble import qd_axpy
from form_s import resample_s
from ladder_reduce import move, with_tail
from ladder_solve import C, setup
from octo_corrector import load_o

mp.mp.dps = 60
M = 64
z8, meta = load_o("../top33/D30.npz")
z8, meta = resample_s(z8, int(meta["M"]), M, len(meta["nodes"])), dict(meta, M=M, kc=330)
z0 = [C(np.array(q)) for q in z8[:4]]
quot = json.load(open("../top33/D30.quot.json"))["quotients"]
_, q = with_tail(z0, M, 5, 33, None, quot)


def load(p):
    return [C(np.array(x)) for x in load_o(p)[0][:4]]


a, b = load("stall_64_it1.npz"), load("stall_64_it2.npz")
c = setup(meta, meta["D_str"], 13, 500, 5, a[0])
c.tie_tail({n: v for n, v in q.items() if n > 13})
o = np.zeros(c.L)
d = qd_axpy(-1.0, *a, *b)
d = [C(np.asarray(x)) for x in d]
dh = np.asarray(d[0])
K = c.K
for name, i in [("p1", np.s_[:M]), ("c0", np.s_[M:2 * M])] + [(f"node {n}", np.s_[2 * M + 3 * M * n:5 * M + 3 * M * n]) for n in range(K)] \
        + [("m_h", np.s_[c.L - 1 - M:c.L - 1]), ("Delta", np.s_[c.L - 1:])]:
    print(f"d {name}: max {np.abs(dh[i]).max():.1e}, state {np.abs(np.asarray(a[0])[i]).max():.1e}", flush=True)
r0 = 3 * M * K
fa = c.F(a)
row = None
for t in (1.0, 0.5, 2.0 ** -3, 2.0 ** -10, 2.0 ** -30, 2.0 ** -60):
    zt = move(a, t * dh, t * np.asarray(d[1]))
    f = c.F(zt)
    if t == 1.0:
        f1 = f
    line = qd_axpy(t, *qd_axpy(-1.0, *fa, *f1), *fa)
    dev = np.asarray(qd_axpy(-1.0, *[C(np.asarray(x)) for x in line], *f)[0])[r0:]
    print(f"t {t:.1e}: off the line in the horizon block {np.abs(dev).max():.2e} (row {int(np.abs(dev).argmax())}), "
          f"elsewhere {np.abs(np.asarray(qd_axpy(-1.0, *[C(np.asarray(x)) for x in line], *f)[0])[:r0]).max():.2e}", flush=True)
