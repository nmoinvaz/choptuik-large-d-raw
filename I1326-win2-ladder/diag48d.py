"""horizon series truncation at the resampled state: max change of the horizon block between series lengths, by M and hmob: STATE ..."""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C
from ladder_solve import setup
from form_s import resample_s
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
K = len(meta["nodes"])
for M, mob in ((48, 4.0), (48, 0.0), (32, 8.0), (32, 4.0)):
    y = z8 if M == 32 else resample_s(z8, 32, M, K)
    z = [C(np.array(q)) for q in y[:4]]
    th = np.pi * np.arange(M) / M
    p = np.asarray(z[0])[:M]
    c_ = {n: complex(p @ np.cos(n * th), p @ np.sin(n * th)) for n in range(1, 24, 2)}
    F = {}
    for ks in (400, 500, 600, 900):
        c = setup(dict(meta, M=M, hmob=mob), meta["D_str"], 9, ks, 4, z[0])
        c.tie_tail({n: c_[n] / c_[n - 2] for n in range(11, 24, 2)})
        F[ks] = [np.asarray(q)[3 * M * K:3 * M * (K + 1)] for q in c.F(z)]
    print(f"M {M} hmob {mob:g}: " + ", ".join(f"|F({b}) - F({a})| {np.abs(sum(y_ - x_ for x_, y_ in zip(F[a], F[b]))).max():.1e}"
                                              for a, b in ((400, 500), (500, 600), (600, 900))), flush=True)
