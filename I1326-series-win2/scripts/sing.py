"""sing.py STATE.npz...: the nearest singularity of the v-series, from a linear recurrence of order 2 to 6 on the last coefficients, and u_s = a v_s / (1 - v_s)"""
import sys
import numpy as np
from conv_v import ConvV
for p in sys.argv[1:]:
    z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); Y = s.unpack(z["x"])[0]
    for m in (2, 4, 6):
        rows, rhs = [], []
        for k in range(Y.shape[1]):
            c = Y[s.J // 2: s.J - 8, k]; sc = np.abs(c).max()
            if sc < 1e-8: continue
            for i in range(len(c) - m): rows.append(c[i:i + m] / sc); rhs.append(c[i + m] / sc)
        cf = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]; r = np.roots(np.r_[1, -cf[::-1]]); vs = 1 / r; vs = vs[np.argsort(np.abs(vs))]
        us = s.a * vs / (1 - vs)
        print(f"{p.split('/')[-1]} a {s.a} order {m}: nearest v_s", " ".join(f"{abs(q):.3f}@{np.angle(q) / np.pi:+.2f}pi" for q in vs[:3]), "| u_s", " ".join(f"{q.real:+.4f}{q.imag:+.4f}i" for q in us[:2]))
