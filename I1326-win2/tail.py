#!/usr/bin/env python3
"""Set p1's harmonics above 13 of a form-S state, which the truncated system holds at zero, to the values its harmonics 9, 11 and 13 point to.
    python3 tail.py STATE.npz OUT.npz TOP [SCALE]
In the phase of h1, r_k = c_k/(c_1/|c_1|)^k: ln|r_(k+2)/r_k| and the phase step are extended linearly in k. SCALE multiplies the tail (0: the control)."""
import sys
import numpy as np
from octo_corrector import load_o, save_o
path, out, top, scale = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
z8, m = load_o(path); M = int(m["M"]); v = np.asarray(z8[0])[:M]
c = np.fft.rfft(np.r_[v, -v]) / M; u = c[1] / abs(c[1])
r = {k: c[k] / u ** k for k in (9, 11, 13)}
s = [np.log(-r[11] / r[9]), np.log(-r[13] / r[11])]
add = np.zeros(M); j = np.arange(M)
rk, st = r[13], s[1]
for k in range(15, top + 1, 2):
    st = st + (s[1] - s[0]) * 0.6 ** ((k - 13) // 2)
    rk = -rk * np.exp(st)
    ck = scale * rk * u ** k
    add += np.real(ck * np.exp(1j * np.pi * k * j / M))
    print(f"h{k}: |c_k/c_1| {abs(ck) / abs(c[1]):.3e} phase {np.angle(rk):+.4f}")
p = [np.array(q, dtype=float) for q in z8]
hi = p[0][:M] + add; bb = hi - p[0][:M]; err = (p[0][:M] - (hi - bb)) + (add - bb)
p[0][:M] = hi; p[1][:M] += err
save_o(out, [np.ascontiguousarray(q) for q in p], dict(m, tail=f"harmonics 15 to {top} of p1 extended from 9, 11, 13, times {scale}"))
