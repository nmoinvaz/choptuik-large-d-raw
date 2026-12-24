"""Delta's and A's Newton shift when the horizon series is lengthened from --a to --b terms: STATE KF A B"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp
import numpy as np
from ladder_solve import setup
from multidouble import dd_solve
from octo_corrector import load_o
mp.mp.dps = 60
C = np.ascontiguousarray
z8, meta = load_o(sys.argv[1])
kf, ksa, ksb = (int(v) for v in sys.argv[2:5])
z = [C(np.array(q)) for q in z8[:4]]
th = np.pi * np.arange(32) / 32
h = {n: 2 / 32 * complex(z[0][:32] @ np.cos(n * th), z[0][:32] @ np.sin(n * th)) for n in range(1, 24, 2)}
q = {n: h[n] / h[n - 2] for n in range(kf + 2, 24, 2)}
def system(ks):
    c = setup(meta, meta["D_str"], kf, ks, 2, z[0])
    c.tie_tail(q)
    return c
a, b = system(ksa), system(ksb)
dF = sum(np.asarray(b.F(z)[i]) - np.asarray(a.F(z)[i]) for i in range(4))
J = a.J(z)
d = np.asarray(dd_solve(C(J[0]), C(J[1]), C(-dF), C(0 * dF))[0])
zn = z[0] + d
A = lambda v: abs(2 / 32 * complex(v[:32] @ np.cos(th), v[:32] @ np.sin(th))) * np.sqrt(a.n)
print(f"{sys.argv[1].split('/')[-2]}/{sys.argv[1].split('/')[-1]} kf {kf}: ks {ksa} -> {ksb}: |dF| {np.abs(dF).max():.1e}, dDelta {d[-1]:+.2e}, dA {A(zn) - A(z[0]):+.2e}")
