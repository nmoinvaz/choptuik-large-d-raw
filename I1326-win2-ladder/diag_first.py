"""replays ladder_reduce's first point: START R.json D KF K_RETAKES"""
import json, sys, time
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp
import numpy as np
from ladder_reduce import C, Reduced, approach, with_tail
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
D, kf, n_re = sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
k = kf + 1
z = [C(np.array(q)) for q in z8[:4]]
z, q = with_tail(z, 32, 5, 23, None, json.load(open(sys.argv[2]))["quotients"])
def system(zh):
    c = setup(meta, D, kf, 400, 4, zh)
    c.tie_tail({n: v for n, v in q.items() if n > kf})
    return c
z, nF, ok = approach(system(z[0]), z, None, k, 1e-10, False)
c = system(z[0])
r = Reduced(c, z, None, k)
t, s = np.zeros(k), (np.zeros(k), np.zeros(k))
t0 = time.time()
for i in range(n_re + 1):
    print(f"retake {i}: gains " + " ".join(f"{g:.1e}" for g in r.gv) + f", |F| {np.abs(np.asarray(r.F(z, s)[0])).max():.1e}", flush=True)
    got = r.at(z, s, t, min(1e-31, 1e-13 / float(r.gv.max())), show=True)
    if got is None:
        print("no point", flush=True)
        break
    z, s, S, it, nF = got
    print(f"  point: it {it}, |s| {' '.join(f'{abs(v):.1e}' for v in s[0])}, |F| {nF:.0e}, Delta {z[0][-1]:.12f}, sv(S) "
          + " ".join(f"{v:.1e}" for v in np.linalg.svd(S, compute_uv=False)) + f", {time.time() - t0:.0f} s", flush=True)
    c.plan(z[0], 1e-38)
    r = Reduced(c, z, None, k)
    s = (np.zeros(k), np.zeros(k))
