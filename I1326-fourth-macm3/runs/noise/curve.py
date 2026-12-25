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
rng = np.random.default_rng(5)
fa = c.F(a)
again = c.F(a)
print("the same state twice: max difference", np.abs(np.asarray(qd_axpy(-1.0, *fa, *again)[0])).max())


def second(u, e):
    v = [C(np.asarray(x)) for x in qd_axpy(-2.0, *fa, *c.F(move(a, e * u, 0 * u)))]
    v = np.asarray(qd_axpy(1.0, *c.F(move(a, -e * u, 0 * u)), *v)[0])[r0:]
    return np.abs(v).max(), int(np.abs(v).argmax())


mh, delta, node = np.zeros(c.L), np.zeros(c.L), np.zeros(c.L)
mh[c.L - 1 - M:c.L - 1] = rng.standard_normal(M)
delta[c.L - 1] = 1.0
node[2 * M + 3 * M * (K - 1):c.L - 1 - M] = rng.standard_normal(3 * M)
for name, u in (("d's m_h and Delta", np.where(mh + delta != 0, dh, 0) * 2.0 ** 57), ("random m_h", mh), ("Delta", delta),
                ("random last node (linear: the control)", node)):
    for e in (2.0 ** -80, 2.0 ** -57, 2.0 ** -33):
        v, row = second(u, e)
        print(f"{name}: size {e * np.abs(u).max():.1e}, second difference {v:.2e} (row {row}), over size^2 {v / (e * np.abs(u).max()) ** 2:.1e}", flush=True)
