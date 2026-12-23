import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd_check as cc
s, zh, zl = cc.fixture(32, "/home/nathan/Source/out-1236")
d = np.load("j_post.npz")
Jh, Jl = d["Jh"], d["Jl"]
n = Jh.shape[0]
rng = np.random.default_rng(1)
bh = rng.standard_normal(n); bl = bh * 1e-17 * rng.standard_normal(n)
print(s.lu_factor(Jh, Jl, False))
x = s.lu_solve(bh, bl); xh, xl = np.asarray(x[0]), np.asarray(x[1])
for mode in ("interleave", "blocks"):
    Ah = np.zeros((2 * n, 2 * n)); Al = np.zeros((2 * n, 2 * n))
    b2h = np.zeros(2 * n); b2l = np.zeros(2 * n)
    if mode == "interleave":
        ev = np.arange(n) * 2; od = ev + 1
    else:
        ev = np.arange(n); od = ev + n
    for q in (ev, od):
        Ah[np.ix_(q, q)] = Jh; Al[np.ix_(q, q)] = Jl
        b2h[q] = bh; b2l[q] = bl
    s2 = s
    try:
        print(s2.lu_factor(Ah, Al, False))
        y = s2.lu_solve(b2h, b2l)
    except Exception as e:
        print(mode, "failed", e); continue
    yh, yl = np.asarray(y[0]), np.asarray(y[1])
    for name, q in (("first copy", ev), ("second copy", od)):
        dh = int((yh[q] != xh).sum()); dl = int((yl[q] != xl).sum())
        rel = float(np.max(np.abs((yh[q] - xh) + (yl[q] - xl)) / np.maximum(np.abs(xh), 1e-300)))
        print(mode, name, "hi differ", dh, "lo differ", dl, "max rel", rel, flush=True)
