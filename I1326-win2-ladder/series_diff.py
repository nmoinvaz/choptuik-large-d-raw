"""max |F(ks 600) - F(ks 400)| and max |F(kc 400) - F(kc 260)| by block at solved states, each with its own tail tied: STATE ..."""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 60
for path in sys.argv[1:]:
    z8, meta = load_o(path)
    M, K, kf = int(meta["M"]), len(meta["nodes"]), int(meta["kfreeze"])
    z, th = [C(np.array(q)) for q in z8[:4]], np.pi * np.arange(M) / M
    p = np.asarray(z[0])[:M]
    c_ = {n: complex(p @ np.cos(n * th), p @ np.sin(n * th)) for n in range(1, 24, 2)}
    def F(kc, ks):
        c = setup(dict(meta, kc=kc), meta["D_str"], kf, ks, 2, z[0])
        c.tie_tail({n: c_[n] / c_[n - 2] for n in range(kf + 2, 24, 2)})
        return [np.asarray(q) for q in c.F(z)]
    base = F(260, 400)
    for label, other in (("ks 600 - ks 400", F(260, 600)), ("kc 400 - kc 260", F(400, 400))):
        d = np.abs(sum(y - x for x, y in zip(base, other)))
        print(f"{path.split('states/')[-1]} (kf {kf}, M {M}, hmob {meta['hmob']:g}): max |F({label})| by block, center to horizon "
              + " ".join(f"{d[3 * M * b:3 * M * (b + 1)].max():.1e}" for b in range(K + 1)), flush=True)
