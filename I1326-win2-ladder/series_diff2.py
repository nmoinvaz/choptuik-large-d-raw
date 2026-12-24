"""at a solved state, own tail tied: max |F| at ks 400, and max |F(ks) - F(400)| for longer series, by block: STATE ..."""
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
    def F(ks):
        c = setup(meta, meta["D_str"], kf, ks, 2, z[0])
        c.tie_tail({n: c_[n] / c_[n - 2] for n in range(kf + 2, 24, 2)})
        return [np.asarray(q) for q in c.F(z)]
    base = F(400)
    block = lambda v: " ".join(f"{np.abs(v[3 * M * b:3 * M * (b + 1)]).max():.1e}" for b in range(K + 1))
    print(f"{path.split('states/')[-1]} (kf {kf}): |F| at ks 400 by block, center to horizon: {block(base[0])}", flush=True)
    for ks in (500, 600):
        print(f"    |F(ks {ks}) - F(ks 400)|: {block(sum(y - x for x, y in zip(base, F(ks))))}", flush=True)
