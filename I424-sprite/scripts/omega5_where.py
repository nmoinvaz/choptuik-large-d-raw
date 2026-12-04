"""Issue #424: where |Omega_5^+| peaks on a stored RT state (rt_constraint.omega5 at 192 bits), and its value at xi = 0
from the centre identity Omega_5^+(t, 0) = -2 mu (omega_2^-(t, 0) - omega_3^-(t, 0)) (rt_centre.py E).
    python3 omega5_where.py STATE.npz"""
import sys, os
import numpy as np
import flint
sys.path.insert(0, sys.argv[2] if len(sys.argv) > 2 else "solver/rt")
from rt_mp import RTmp
from rt_constraint import omega5
import rt_mpsolve as mps
flint.ctx.prec = 192
d = np.load(sys.argv[1])
rm = RTmp(float(d["D"]), int(d["Nt"]), int(d["N"]), prec=192)
z = mps.from_dd(d["zh"], d["zl"])
O5 = np.vectorize(lambda v: float(v.mid()))(omega5(rm, z))
col = np.abs(O5).max(axis=0)
j = int(col.argmax())
w1, w2, w3, w4, mu = rm.unpack(mps.to_f64(z))
cen = 2 * mu[0, 0, 0] * np.abs((w2[0] - w3[0]) @ rm.r0)
print(f"max|Omega_5^+| {col.max():.3e} at xi = {rm.xi[j]:+.4f} (j = {j}); by |xi|: "
      + ", ".join(f"|xi| < {b}: {col[np.abs(rm.xi) < b].max():.2e}" for b in (0.05, 0.2, 0.5, 1.01)))
print(f"2 mu max_t |eps2 - eps3| at xi = 0 (barycentric): {cen.max():.3e}")
print(f"profile max_t |Omega_5^+| at xi = +1, 0.5, near 0, -0.5, -1: "
      + ", ".join(f"{col[np.abs(rm.xi - x).argmin()]:.2e}" for x in (1, 0.5, 0.01, -0.5, -1)))
