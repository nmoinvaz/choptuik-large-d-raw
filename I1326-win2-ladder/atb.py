"""the reduced system built at state B as the stage builds it: its s, ds/dt, next step, and where state A lies: START R.json A B"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, Reduced, with_tail
from ladder_solve import setup
from octo_corrector import load_o
mp.mp.dps = 60
start, meta = load_o(sys.argv[1])
_, q = with_tail([C(np.array(v)) for v in start[:4]], 32, 5, 23, None, json.load(open(sys.argv[2]))["quotients"])
A, B = ([C(np.array(v)) for v in load_o(p)[0][:4]] for p in sys.argv[3:5])
c = setup(meta, "74", 5, 500, 1, B[0])
c.tie_tail({n: v for n, v in q.items() if n > 5})
print(f"max |F(B)| {np.abs(np.asarray(c.F(B)[0])).max():.1e}, max |F(A)| {np.abs(np.asarray(c.F(A)[0])).max():.1e}", flush=True)
r = Reduced(c, B, None, 6)
print("gains", " ".join(f"{g:.0e}" for g in r.gv), flush=True)
z, s, S, it, nF = r.at(B, (np.zeros(6), np.zeros(6)), np.zeros(6), min(1e-31, 1e-13 / float(r.gv.max())))
R = 1.0 / np.abs(S).max(axis=1)
dt = -np.linalg.solve(S * R[:, None], s[0] * R)
print(f"at(B, t = 0): {it} Newton steps, |F + U s| {nF:.1e}, |s| {np.abs(s[0]).max():.1e}, Delta moved {float(z[0][-1] - B[0][-1]):+.2e}, next step {np.abs(dt).max():.1e}")
print(f"A in these coordinates: |t| {np.abs(r.along(A)).max():.1e}; row-scaled ds/dt singular values over the largest",
      " ".join(f"{v:.1e}" for v in (lambda x: x / x[0])(np.linalg.svd(S * R[:, None], compute_uv=False))))
