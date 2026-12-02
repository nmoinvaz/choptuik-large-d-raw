"""#1129: the odd-harmonic content of the step between two chord iterates (M 48, blocks 0-5 + Delta), per block:
|c_k| = sqrt(a_k^2 + b_k^2) of f(theta_j) = sum_k a_k cos(k theta_j) + b_k sin(k theta_j), theta_j = pi j / M, odd k
(pinning.band_coeffs' transform), the step summed exactly from the eight parts. Even blocks (c0, c) are reported with
even k. pmove.py's 'harmonic' is the grid index j, not k.
Usage: hstep.py A.npz B.npz [--M=48] [--top=6]"""
import sys
import mpmath as mp
import numpy as np

M = int(next((x.split("=")[1] for x in sys.argv if x.startswith("--M=")), "48"))
TOP = int(next((x.split("=")[1] for x in sys.argv if x.startswith("--top=")), "6"))
mp.mp.dps = 80


def load(p):
    z = np.load(p)
    parts = [z["zh"], z["zl"]] + [z[f"z{i}"] for i in range(2, 8)]
    return [mp.fsum(mp.mpf(float(q[i])) for q in parts) for i in range(len(z["zh"]))]


a, b = [load(p) for p in sys.argv[1:3]]
d = [y - x for x, y in zip(a, b)]
names = ["p1", "c0", "p", "m", "c", "m_h"]  # form S's block order on one node (groups_s, K = 1)
th = [mp.pi * j / M for j in range(M)]
for blk in range(6):
    f = d[blk * M:(blk + 1) * M]
    even = names[blk] in ("c0", "c")
    ks = range(0, M + 1, 2) if even else range(1, M, 2)
    amp = []
    for k in ks:
        s = mp.fsum(f[j] * mp.expj(-k * th[j]) for j in range(M)) * 2 / M
        if even and k in (0, M):
            s /= 2
        amp.append((float(abs(s)), k))
    amp.sort(reverse=True)
    lead = ", ".join(f"k {k}: {v:.3e}" for v, k in amp[:TOP])
    print(f"block {blk} ({names[blk]}): grid max {float(max(abs(x) for x in f)):.4e}; largest harmonics {lead}")
print(f"Delta: step {mp.nstr(d[6 * M], 12)}")
