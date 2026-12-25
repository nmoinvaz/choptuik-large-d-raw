"""mh.py : after the Newton step d from a = stall_64_it1 to b = it2, solve m_h alone so that the horizon block's m rows take their
linear value F(a) + J d, and print what each field's rows of the horizon block are left off it."""
import json, sys, time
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
from multidouble import dd_matvec, dd_solve
t0 = time.time()
r0, L = 3 * M * c.K, c.L
Jh, Jl = (np.asarray(x) for x in c.J(a))
fa = c.F(a)


def part(z):
    return [C(np.asarray(x)) for x in z]


d = part(qd_axpy(-1.0, *a, *b))
lin = dd_matvec(Jh, Jl, np.asarray(d[0]), np.asarray(d[1]))
o = np.zeros(L)


def off(z):
    f = qd_axpy(-1.0, *fa, *c.F(z))
    return np.asarray(qd_axpy(-1.0, C(np.asarray(lin[0])), C(np.asarray(lin[1])), o, o, *part(f))[0])[r0:]


def show(name, e, extra=""):
    print(f"{name}: off the linear value, p rows {np.abs(e[:M]).max():.2e}, m rows {np.abs(e[M:2 * M]).max():.2e}, "
          f"c rows {np.abs(e[2 * M:]).max():.2e}{extra}, {time.time() - t0:.0f} s", flush=True)


cols, rows = np.s_[L - 1 - M:L - 1], np.s_[r0 + M:r0 + 2 * M]
e = off(b)
show("the full step", e)
z, delta = b, np.zeros(M)
for it in range(4):
    x = dd_solve(Jh[rows, cols], Jl[rows, cols], C(-e[M:2 * M]), o[:M])
    dh = np.zeros(L)
    dh[cols] = np.asarray(x[0])
    z = move(z, dh, o)
    delta += dh[cols]
    e = off(z)
    show(f"m_h solved, it {it}", e, f", |d m_h| {np.abs(dh[cols]).max():.1e}, moved {np.abs(delta).max():.1e}")
