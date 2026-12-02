#!/usr/bin/env python3
"""#542: the weak ladder of the Ruiz-scaled mode matrix S = Dr M Dc at several complex lambda.

    python3 -I ladder_542.py STATE.npz KF M CACHE OUT.json [--threads=N]

Per lambda: the number of singular values of S (float64 SVD of hi + lo) below 1e-8, 1e-12, 1e-16, the smallest ten,
and the smallest singular value from a double-double inverse iteration (|b| / |S^-1 b|, power-of-two scaled), which
float64 cannot give. The cosine between the smallest right singular vectors at two lambda says whether the junk
vectors move with lambda."""
import json
import sys
import time

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import inst542 as I  # noqa: E402
import inst542dd as D  # noqa: E402
import multidouble as md  # noqa: E402

state, kf, M, cache, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
threads = 8
for a in sys.argv[6:]:
    if a.startswith("--threads="):
        threads = int(a.split("=")[1])
base = D.RealDD(state, kf, M, cache, threads, log=print, fmax=1e-15)
sc = base.Dr[:, None] * base.Dc[None, :]
rng = np.random.default_rng(1)
res, vecs = [], []
for lam in (1.0 + 1.0j, 0.5 + 2.0j, 0.199572 + 0.254752j, 2.0 + 0.0j):
    t = time.time()
    b = base.build(lam)
    S = ((b[0] + b[1]) + 1j * (b[2] + b[3])) * sc
    U, s, Vh = np.linalg.svd(S)
    n = S.shape[0]
    Ah, Al = D.block(tuple(a * sc for a in b))
    vh, vl = D.invit(Ah, Al, rng.standard_normal(2 * n), np.zeros(2 * n), 3)
    rh, rl = md.dd_matvec(Ah, Al, vh, vl)
    sig_dd = float(np.linalg.norm(rh + rl) / np.linalg.norm(vh))
    v = Vh[-1].conj()
    vecs.append(v)
    row = dict(lam=[lam.real, lam.imag], n=n, below_1e8=int((s < 1e-8).sum()), below_1e12=int((s < 1e-12).sum()),
               below_1e16=int((s < 1e-16).sum()), smallest10=[float(x) for x in s[-10:][::-1]], sigma_min_f64=float(s[-1]),
               sigma_min_dd_inverse_iteration=sig_dd, s_s=time.time() - t)
    res.append(row)
    print(json.dumps(row), flush=True)
cs = [[float(abs(np.vdot(a, b))) for b in vecs] for a in vecs]
print("cosines between the smallest right singular vectors at the four lambda:", json.dumps(cs))
json.dump(dict(state=state, kf=kf, M=M, rows=res, cos=cs), open(out, "w"), indent=1)
