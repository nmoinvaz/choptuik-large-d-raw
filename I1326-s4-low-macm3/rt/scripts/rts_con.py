"""rts_con.py SRC STATE.rts [...]: omega_3^+ of a state against the value the node constraint gives it.

The constraint is linear in omega_3^+ with the factor (1 - xi)(omega_1 + d_2)/2, so constraint / factor is the error of
omega_3^+ when the other unknowns are right. It uses rt_shoot_check.py's equations, not the converter's."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
from rt_shoot_check import Eqs, unpack

for path in sys.argv[2:]:
    D, mu, M, nodes, _, st, _ = unpack(path)
    q = Eqs(D, mu, M)
    print(f"{path}: D {D} M {M}\n  xi    smallest |factor|  max |omega_3^+ - constraint's|  at t/2pi")
    for x, y in zip(nodes, st):
        a, b, *_ = q.rest(x, y)
        d = q.rhs(x, y.ravel()).reshape(7, M)
        C = q.dt(y[0]) + q.mu * x * d[0] + q.mu * y[0] + (a - b) / (2 * x)
        fac = (1 - x) * (y[0] + y[1] - y[2]) / 2
        e = np.abs(C / fac)
        print(f"  {x:<5} {np.abs(fac).min():.2e}           {e.max():.1e}                       {e.argmax() / M:.2f}")
