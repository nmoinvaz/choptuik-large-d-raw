"""max |F| per block at a solved state, its own tail tied, for several horizon (ks) and center (kc) series lengths: STATE KF ..."""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 60
for path, kf in zip(sys.argv[1::2], map(int, sys.argv[2::2])):
    z8, meta = load_o(path)
    M, K = int(meta["M"]), len(meta["nodes"])
    z, th = [C(np.array(q)) for q in z8[:4]], np.pi * np.arange(M) / M
    p = np.asarray(z[0])[:M]
    c_ = {n: complex(p @ np.cos(n * th), p @ np.sin(n * th)) for n in range(1, 24, 2)}
    for kc, ks in ((260, 400), (260, 600), (400, 400)):
        c = setup(dict(meta, kc=kc), meta["D_str"], kf, ks, 1, z[0])
        c.tie_tail({n: c_[n] / c_[n - 2] for n in range(kf + 2, 24, 2)})
        v = np.asarray(c.F(z)[0])
        print(f"{path.split('states/')[-1]} kc {kc} ks {ks}: max |F| by block, center to horizon "
              + " ".join(f"{np.abs(v[3 * M * b:3 * M * (b + 1)]).max():.1e}" for b in range(K + 1)), flush=True)
