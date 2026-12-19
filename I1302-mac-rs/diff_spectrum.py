#!/usr/bin/env python3
"""I1302-mac-rs: where rs320w56 - a320w56 lives, in s and in its harmonics, beside the two solves' spectral tails.

    python3 diff_spectrum.py RS320.npz A320.npz A256.npz

For the blocks p1 and c0 (centre), p[0], m[0] and c[7] (nodes 0 and 7), m_h and a_h: the index j of the largest |d|
(s_j = pi j / 320), the full-circle harmonic k (e^{iks}) where |d|'s spectrum peaks and its largest coefficient below
k 50, all over the block's largest coefficient of the M' 320 solve; and that solve's largest coefficient in k 200-256 and
above 256, and the M' 256 solve's in k 200-256, over their own largest. Information only.
"""
import json
import sys

import numpy as np


def load(p):
    d = np.load(p)
    return np.asarray(d["zh"], float) + np.asarray(d["zl"], float), json.loads(str(d["meta"]))


def spec(f, odd):
    M = len(f)
    return np.abs(np.fft.rfft(np.r_[f, -f] if odd else np.r_[f, f])) / (2 * M)


r, mr = load(sys.argv[1])
a, ma = load(sys.argv[2])
b, mb = load(sys.argv[3])
M, Mb, K = int(ma["M"]), int(mb["M"]), len(ma["nodes"])
par = ["odd", "even"] + ["odd", "odd", "even", "even"] * K + ["odd", "even"]
names = ["p1", "c0"] + [f"{f}[{i}]" for i in range(K) for f in "pmac"] + ["m_h", "a_h"]
print(f"map {ma['map']}, M' {M} (and {Mb}); s0 at index {ma['map'][0] * M / np.pi:.1f}")
for n in ("p1", "p[0]", "m[0]", "m_h", "a_h", "c0", "c[7]"):
    j = names.index(n)
    odd = par[j] == "odd"
    F, G, R = a[j * M:(j + 1) * M], b[j * Mb:(j + 1) * Mb], r[j * M:(j + 1) * M]
    cF, cG, cd = spec(F, odd), spec(G, odd), spec(R - F, odd)
    top = cF.max()
    print(f"{n:>4}: argmax |d| at j {int(np.argmax(np.abs(R - F)))}; |d| spectrum peak at k {int(np.argmax(cd))}, "
          f"{cd.max() / top:.2e}, below k 50 {cd[:50].max() / top:.2e}; M' {M} tail k 200-256 {cF[200:257].max() / top:.2e}, "
          f"k > 256 {cF[257:].max() / top:.2e}; M' {Mb} tail k 200-256 {cG[200:].max() / cG.max():.2e}")
