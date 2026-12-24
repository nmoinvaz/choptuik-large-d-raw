"""The highest harmonics of m at the last two nodes and of c0, in states of one solution on several grids: STATE ..."""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
from octo_corrector import load_o
for path in sys.argv[1:]:
    z, meta = load_o(path)
    z, M, K = sum(np.asarray(q) for q in z[:4][::-1]), int(meta["M"]), len(meta["nodes"])
    th = np.pi * np.arange(M) / M
    out = []
    for name, i, ns in (("c0", M, (30, 44, 46)), (f"m node{K - 2}", 2 * M + 3 * M * (K - 2) + M, (31, 43, 47)),
                        (f"m node{K - 1}", 2 * M + 3 * M * (K - 1) + M, (31, 43, 47))):
        for n in ns:
            if n < M:
                out.append(f"{name} n={n} {abs(2 / M * np.sum(z[i:i + M] * np.exp(1j * n * th))):.3e}")
    print(f"{path.split('choptuik-ladder8-out/')[-1]} M {M}: " + ", ".join(out))
