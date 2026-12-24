"""the first Newton step of the stage at a start: its size along each weak direction, and what it changes: START R.json KF"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp, numpy as np
from ladder_reduce import C, Reduced, with_tail, move
from ladder_solve import setup, newton
from form_s import scale_s
from octo_corrector import load_o
mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
quot, kf = json.load(open(sys.argv[2]))["quotients"], int(sys.argv[3])
M, K, k = 32, len(meta["nodes"]), kf + 1
z, q = with_tail([C(np.array(v)) for v in z8[:4]], M, 5, 23, None, quot)
def system(zh):
    c = setup(meta, "74", kf, 500, 2, zh); c.tie_tail({n: v for n, v in q.items() if n > kf}); return c
c = system(z[0]); z, nF, ok = newton(c, z, None, 1e-10, 30, say="near"); c = system(z[0])
r = Reduced(c, z, None, k)
for retake in range(3):
    z, s, S, it, nF = r.at(z, (np.zeros(k), np.zeros(k)), np.zeros(k), min(1e-31, 1e-13 / float(r.gv.max())))
    if retake < 2:
        c.plan(z[0], 1e-38); r = Reduced(c, z, None, k)
row = S / np.abs(S).max(axis=1)[:, None]
dt = -np.linalg.solve(row, s[0] / np.abs(S).max(axis=1))
u, sv, vt = np.linalg.svd(row)
th = np.pi * np.arange(M) / M
amp = lambda v: {n: 2 / M * complex(v @ np.cos(n * th), v @ np.sin(n * th)) for n in range(1, 16, 2)}
n_ = float(74) - 2.0
a0 = amp(np.asarray(z[0])[:M])
def show(label, d):
    dz = (r.V @ d) / r.w
    a1 = amp(np.asarray(z[0])[:M] + dz[:M])
    y = scale_s(np.asarray(z[0]) + dz, 74.0, M, K) - scale_s(np.asarray(z[0]), 74.0, M, K)
    blocks = [slice(0, M), slice(M, 2 * M)] + [slice(2 * M + 3 * M * i, 2 * M + 3 * M * (i + 1)) for i in range(K)] + [slice(2 * M + 3 * M * K, 2 * M + 3 * M * K + M)]
    print(f"{label}: |d| {np.abs(d).max():.1e}; linear change Delta {dz[-1]:+.3e}, A {(abs(a1[1]) - abs(a0[1])) * np.sqrt(n_):+.3e}; "
          f"p1 harmonics' change over their size " + " ".join(f"{n}: {abs(a1[n] - a0[n]) / abs(a0[n]):.1e}" for n in a0)
          + "; largest scaled change by block (p1 c0 nodes mh) " + " ".join(f"{np.abs(y[b]).max():.0e}" for b in blocks), flush=True)
print(f"Delta {z[0][-1]:.10f}, A {abs(a0[1]) * np.sqrt(n_):.5f}; row-scaled step matrix, singular values over the largest "
      + " ".join(f"{v / sv[0]:.1e}" for v in sv), flush=True)
show("first step", dt)
show("unit step along the softest direction", vt[-1])
