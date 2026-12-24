"""gains, step matrix and first step at a state: R.json then NAME=STATE:KF:TAILK ...; TAILK 0 keeps the state's own tail"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, Reduced, with_tail
from ladder_solve import setup, newton
from octo_corrector import load_o
mp.mp.dps = 60
quot = json.load(open(sys.argv[1]))["quotients"]
th, M = np.pi * np.arange(32) / 32, 32
for spec in sys.argv[2:]:
    name, rest = spec.split("=", 1)
    path, kf, tk = rest.rsplit(":", 2)
    kf, tk, k = int(kf), int(tk), int(kf) + 1
    z8, meta = load_o(path)
    z = [C(np.array(q)) for q in z8[:4]]
    if tk:
        z, q = with_tail(z, M, tk, 23, None, quot)
    p = np.asarray(z[0])[:M]
    c_ = {n: complex(p @ np.cos(n * th), p @ np.sin(n * th)) for n in range(1, 24, 2)}
    q = {n: c_[n] / c_[n - 2] for n in range(kf + 2, 24, 2)}
    def system(zh):
        c = setup(meta, "74", kf, 400, 2, zh); c.tie_tail(q); return c
    c = system(z[0])
    z, nF, ok = newton(c, z, None, 1e-10, 12, say=name)
    c = system(z[0])
    r = Reduced(c, z, None, k)
    for retake in range(3):
        got = r.at(z, (np.zeros(k), np.zeros(k)), np.zeros(k), min(1e-31, 1e-13 / float(r.gv.max())))
        z, s, S, it, nF = got
        if retake == 2:
            break
        c.plan(z[0], 1e-38); r = Reduced(c, z, None, k)
    row = S / np.abs(S).max(axis=1)[:, None]
    dt = -np.linalg.solve(row, s[0] / np.abs(S).max(axis=1))
    sv = np.linalg.svd(row, compute_uv=False)
    big = np.argsort(-np.abs(dt))[:3]
    print(f"{name}: kf {kf}, Delta {z[0][-1]:.10f}, gains, the {k} held, weakest three " + " ".join(f"{g:.1e}" for g in np.sort(r.gv[:k])[:3])
          + f"; row-scaled step matrix, smallest singular values over the largest " + " ".join(f"{v / sv[0]:.1e}" for v in sv[::-1][:4])
          + f"; first step {np.abs(dt).max():.1e}, largest along directions " + ", ".join(f"{i} (gain {r.gv[i]:.1e}) {dt[i]:+.1e}" for i in big), flush=True)
