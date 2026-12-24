"""max |F| at a solved state under the ratios the stage used, by kernel threads, map parameter and ks: KF9 SOLVED R.json"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, with_tail
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 60
o8, _ = load_o(sys.argv[1])
z8, meta = load_o(sys.argv[2])
quot = json.load(open(sys.argv[3]))["quotients"]
M, K, kf = 32, len(meta["nodes"]), int(meta["kfreeze"])
z = [C(np.array(q)) for q in z8[:4]]
_, used = with_tail([C(np.array(q)) for q in o8[:4]], M, 9, 23, None, quot)
F = {}
for mob, ks, thr in ((8.0, 400, 1), (8.0, 400, 2), (8.0, 500, 1), (8.0, 500, 2), (4.0, 400, 1), (4.0, 400, 2), (4.0, 500, 1)):
    c = setup(dict(meta, hmob=mob), "74", kf, ks, thr, z[0])
    c.tie_tail({n: v for n, v in used.items() if n > kf})
    F[mob, ks, thr] = [np.asarray(q) for q in c.F(z)]
    h = np.abs(F[mob, ks, thr][0][3 * M * K:3 * M * (K + 1)]).max()
    other = F.get((mob, 400, 1))
    d = "" if other is None else f", change from ks 400 on 1 thread {np.abs(sum(y - x for x, y in zip(other, F[mob, ks, thr]))).max():.1e}"
    print(f"hmob {mob:g} ks {ks} threads {thr}: horizon max |F| {h:.1e}{d}", flush=True)
