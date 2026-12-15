#!/usr/bin/env python3
"""#1153 h22: are the harmonics |k| >= KC of m_h and a_h noise in D? On mm5's walk (M 320, W9 W7 W6 W5 W4, spacing 3.125e-5).

    python3 hold_noise_b4.py [KC] [--m384]

Prints max|high part| of m_h and a_h for the differences of consecutive states, and the error of each extrapolation to W9
(copy of W7, secant W7 W6, parabola W7 W6 W5, cubic W7 W6 W5 W4) in that part, with Lagrange weights at x = -2 (W7 = 0, W6 = 1, ...).
No equation of the solve is evaluated here: it measures the state, not the residual.
"""
import os
import sys

HP = os.path.expanduser("~/Source/choptuik-1153-nh/hp")
sys.path.insert(0, HP)
sys.path.insert(0, os.path.join(HP, "i1153"))
import numpy as np  # noqa: E402
from hpkernel.driver import load  # noqa: E402

import march_rn  # noqa: E402

R = os.path.expanduser("~/Source/choptuik-large-d-raw-push/I1153-mm5/frontier/h22")
F = dict(W9="W9/nh310625h22w_D3.010625_M320.npz", W7="W7/nh3106875h22w_D3.010687_M320.npz", W6="W6/nh31071875h22w_D3.010719_M320.npz",
         W5="W5/nh31075h22w_D3.010750_M320.npz", W4="W4/nh31078125h22w_D3.010781_M320.npz")


def lagrange(xs, x):
    return [float(np.prod([(x - xj) / (xi - xj) for j, xj in enumerate(xs) if j != i])) for i, xi in enumerate(xs)]


H = os.path.expanduser("~/Source/choptuik-large-d-raw/I1153-dh610/nh/h22")
F384 = dict(T="D3.01475f/cj301475fh22_D3.014750_M384_fail.npz", N1="D3.0150/cj30150h22_D3.0150_M384_fail.npz",
            N2="conv/cj30155h22c_D3.0155_M384.npz", N3="conv/cj30160h22c_D3.0160_M384.npz", N4="conv/cj30170h22c_D3.0170_M384.npz")


def main384(kc):
    """leave one out at M 384: 3.01475f predicted from 3.0150f, 3.0155, 3.0160, 3.0170 (nodes at their real D)"""
    z, d = {}, {}
    for k, p in F384.items():
        h, l, m = load(f"{H}/{p}")
        z[k], d[k] = h + l, float(m["D"])
    M, K = 384, 21 + 1
    lay = {n: (s, par) for n, s, par in march_rn.layout(M, K) if n in ("m_h", "a_h")}
    print("D:", d)
    for label, st in (("copy N1", ["N1"]), ("secant N1 N2", ["N1", "N2"]), ("parabola N1 N2 N3", ["N1", "N2", "N3"]),
                      ("cubic N1 N2 N3 N4", ["N1", "N2", "N3", "N4"])):
        w = lagrange([d[s] for s in st], d["T"])
        e = sum(wi * z[s] for wi, s in zip(w, st)) - z["T"]
        out = []
        for n, (s0, par) in lay.items():
            x = e[s0:s0 + M]
            h = march_rn.p_hi(x, par, kc)
            out.append(f"{n} high {np.abs(h).max():.3e} low {np.abs(x - h).max():.3e}")
        print(f"  {label:20s} weights {[round(v, 2) for v in w]}: " + "   ".join(out))
    for a, b in (("T", "N1"), ("N1", "N2"), ("N2", "N3"), ("N3", "N4")):
        print(f"  {a}-{b} (dD {d[b] - d[a]:.2e}): " + "  ".join(
            f"{n} high {np.abs(march_rn.p_hi((z[a] - z[b])[s0:s0 + M], par, kc)).max():.3e}" for n, (s0, par) in lay.items()))


def main():
    kc = int(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else 60
    if "--m384" in sys.argv:
        return main384(kc)
    z = {}
    for k, p in F.items():
        h, l, m = load(f"{R}/{p}")
        z[k] = h + l
    M, K = 320, 22
    names = ["m_h", "a_h"]
    lay = {n: (s, par) for n, s, par in march_rn.layout(M, K) if n in names}

    def part(v, n):
        s, par = lay[n]
        return v[s:s + M], par

    def hi(v, n):
        x, par = part(v, n)
        return march_rn.p_hi(x, par, kc)

    print("consecutive differences, |k| >= %d part (max abs):" % kc)
    for a, b in (("W9", "W7"), ("W7", "W6"), ("W6", "W5"), ("W5", "W4")):
        print(f"  {a}-{b}: " + "  ".join(f"{n} {np.abs(hi(z[a] - z[b], n)).max():.3e}" for n in names))
    print("extrapolation to W9 minus W9, |k| >= %d part and |k| < %d part:" % (kc, kc))
    for label, st in (("copy W7", ["W7"]), ("secant W7 W6", ["W7", "W6"]), ("parabola W7 W6 W5", ["W7", "W6", "W5"]),
                      ("cubic W7 W6 W5 W4", ["W7", "W6", "W5", "W4"])):
        w = lagrange(list(range(len(st))), -2.0)
        e = sum(wi * z[s] for wi, s in zip(w, st)) - z["W9"]
        out = []
        for n in names:
            x, par = part(e, n)
            h = march_rn.p_hi(x, par, kc)
            out.append(f"{n} high {np.abs(h).max():.3e} low {np.abs(x - h).max():.3e}")
        print(f"  {label:20s} weights {[round(v, 2) for v in w]}: " + "   ".join(out))


if __name__ == "__main__":
    main()
