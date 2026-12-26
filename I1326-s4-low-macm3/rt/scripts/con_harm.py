"""con_harm.py SRC STATE.rts [...]: harmonics of constraint/factor, the part in 0..10 and the part above, per node."""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1] + "/solver/rt")
from rt_shoot_check import Eqs, unpack

for path in sys.argv[2:]:
    D, mu, M, nodes, _, st, _ = unpack(path)
    q = Eqs(D, mu, M)
    print(f"{path}: D {D} M {M}\n  xi    max, harmonics 0..10   max, 11 and up   largest at harmonic")
    for x, y in zip(nodes, st):
        a, b, *_ = q.rest(x, y)
        d = q.rhs(x, y.ravel()).reshape(7, M)
        e = (q.dt(y[0]) + mu * x * d[0] + mu * y[0] + (a - b) / (2 * x)) / ((1 - x) * (y[0] + y[1] - y[2]) / 2)
        c = np.fft.rfft(e)
        lo, hi = c.copy(), c.copy()
        lo[11:] = 0
        hi[:11] = 0
        print(f"  {x:<5} {np.abs(np.fft.irfft(lo, M)).max():.1e}                {np.abs(np.fft.irfft(hi, M)).max():.1e}          {np.abs(c).argmax()}")
