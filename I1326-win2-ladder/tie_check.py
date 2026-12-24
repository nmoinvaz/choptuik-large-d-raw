"""F at the saved kf 11 state under the ratios the stage used (with_tail of the kf 9 state) and under the state's own: KF9 SOLVED R.json"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, with_tail
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 60
z9, _ = load_o(sys.argv[1])
z8, meta = load_o(sys.argv[2])
quot = json.load(open(sys.argv[3]))["quotients"]
M, K, kf = 32, len(meta["nodes"]), int(meta["kfreeze"])
_, used = with_tail([C(np.array(q)) for q in z9[:4]], M, 9, 23, None, quot)
z, th = [C(np.array(q)) for q in z8[:4]], np.pi * np.arange(M) / M
amp = lambda v: {n: 2 / M * complex(v @ np.cos(n * th), v @ np.sin(n * th)) for n in range(1, M, 2)}
c_ = amp(np.asarray(z[0])[:M])
own = {n: c_[n] / c_[n - 2] for n in range(kf + 2, 24, 2)}
print("used against own, relative: " + " ".join(f"{n}: {abs(used[n] - own[n]) / abs(own[n]):.1e}" for n in own))
print("p1's harmonics: " + " ".join(f"{n}: {abs(c_[n]):.1e}" for n in range(9, M, 2)))
for label, q in (("used", used), ("own", own)):
    c = setup(meta, meta["D_str"], kf, 400, 2, z[0])
    c.tie_tail({n: v for n, v in q.items() if n > kf})
    F = c.F(z)
    h = np.asarray(F[0])[3 * M * K:3 * M * K + M] + np.asarray(F[1])[3 * M * K:3 * M * K + M]
    a = amp(h)
    print(f"{label}: max |F| {np.abs(np.asarray(F[0])).max():.1e}; horizon p rows' largest harmonics "
          + " ".join(f"{n}: {abs(a[n]):.1e}" for n in sorted(a, key=lambda n: -abs(a[n]))[:5]), flush=True)
