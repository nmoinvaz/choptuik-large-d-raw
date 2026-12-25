"""tauprobe.py a b K DIR J M N i dN[,dN...] SAMPLE.npz [nk_point's options]: nk_box.py's tau and tau_F at node i for several dN, without the matrices' sweep.
The lines of Box.sample that form tau, with XA taken from SAMPLE.npz of that node. An estimate to choose dN: the sample's own print is the value. Run from OUT/code."""
import os
import sys
import time
from fractions import Fraction

sys.path.insert(0, os.getcwd())
import numpy as np
from flint import arb

import nk_box
import nk_point
from nk_box import node
from nk_point import Norms, kw, top, up

a = [v for v in sys.argv[1:] if not v.startswith("--")]
lo, hi, K, folder, J, M, N, i = Fraction(a[0]), Fraction(a[1]), int(a[2]), a[3], int(a[4]), int(a[5]), int(a[6]), int(a[7])
stored = np.load(a[9])
s = nk_box.Box(lo, hi, K, folder, J, M)
for dN in a[8].split(","):
    kw["dN"] = dN
    t0 = time.time()
    x = node(i, N)
    p = s.point(x)
    s.read(p)
    s.at(p, x)
    st = p.st
    st.derivative_fields()

    class mt:
        e0, w0, rf = float(st.e), float(st.w), float(st.rho)
        f, err = {}, {}

    for key in ("c", "W", "G", "Y1", "Z1", "R1", "Z", "Y", "E", "P"):
        mt.f[key], mt.err[key] = getattr(st, key).floats()
    p.exact = nk_point.Exact(st)

    xs = sorted([float(node(k, N)) for k in range(N)])
    g = [-1.0] + [(u + v) / 2 for u, v in zip(xs, xs[1:])] + [1.0]
    r = xs.index(float(x))
    gap = max(g[r + 1] - xs[r], xs[r] - g[r]) * (1 + 1e-9)
    k2 = np.minimum(2.0, np.arange(s.K) ** 2 * gap)
    a_, h = float(s.a), float(s.h)
    de = h * gap
    e = float(p.e)
    low = max(a_, e - de)
    w1 = float(s.aw @ k2)

    def near(n, m_, sigma, q):
        return s.change(p.exact, m_, de, float(s.normY(sigma, q) @ k2), w1, sigma, q, low)

    k = 1 / (1 - w1 / float(p.w)) * (1 + 1e-12)
    XA = float(stored["XA"])
    far = Norms(mt, extra=True, near=near)
    f = far.n
    b, rf = e + de, p.rf
    t = b / (1 - b)
    TE = Td = Tw = np.inf
    good = [q for q in np.arange(1.1, 1.75, 0.05) if Norms(mt, x=q).q < 0.5]
    for q in good[-1:-6:-2]:
        v = Norms(mt, x=q, extra=True, near=near)
        if not v.q < 1:
            continue
        u, rx = v.n, rf * q
        TE = min(TE, q ** -float(p.N + 1) * (u["P"] + t * rx * u["E"] * (u["P"] + u["E"])))
        arg = lambda src, d: u["Z1"] * (u["W"] * d / 2 + src) + u["R1"] * d
        Td = min(Td, q ** -float(p.N - p.J) * (u["Y1"] + arg(u["c"] / rx, v.d0)))
        zs = u["Z"] * k / mt.w0
        Tw = min(Tw, q ** -float(p.N + 1) * arg(zs, u["Z1"] * zs / (1 - v.q)))
    q, d0 = far.q, top(far.d0, f["Z1"] * f["Z"] * k / mt.w0 / (1 - far.q))
    src = top(f["c"] / rf, f["Z"] * k / mt.w0)
    tE = 1.01 * TE / (1 - q)
    dc = 1.01 * f["c"] * rf * tE / 2
    dW = dc * f["Y"]
    dZ = 1.01 * k * dW / rf
    ds = top(dc / rf, dZ * k / mt.w0)
    dG = 1.01 * (dc * f["Z"] + f["c"] * dZ)
    dP = 1.01 * b * rf * f["Z"] * dZ
    dd = (top(Td, Tw) + t * rf * tE * f["Y"] + 1.01 * b * rf * ((1 + t * rf * f["E"]) * dZ + t * rf * tE * f["Z"]) * (f["W"] * d0 / 2 + src) + f["Z1"] * (dW * d0 / 2 + ds) + t * rf * (dP + 2 * tE) * d0) / (1 - q) * 1.01
    tV = 1.01 * XA * (rf * f["G"] * dd / 2 + dG * rf * d0 / 2 + dc * (f["W"] * d0 / 2 + src) + f["c"] * (dW * d0 / 2 + f["W"] * dd / 2 + ds) + dG * k / mt.w0) + 20 * s.K * 2.3e-16 * s.nX.sum() * (2 + far.op)
    tF = 1.01 * XA * dG + 20 * s.K * 2.3e-16 * s.nX.sum() * up(sum((abs(z) for z in p.inblock()), arb(0)))
    rounding = 20 * s.K * 2.3e-16 * s.nX.sum()
    print(f"dN {dN} (N {p.N}): tau {tV:.2e}, tau_F {tF:.2e}; weights {[round(float(q), 2) for q in good[-1:-6:-2]]}, Td {Td:.2e}, Tw {Tw:.2e}, tE {tE:.2e}; "
          f"rounding part {rounding * (2 + far.op):.2e}; far q {far.q:.3f} op {far.op:.1f}; {time.time() - t0:.0f} s", flush=True)
