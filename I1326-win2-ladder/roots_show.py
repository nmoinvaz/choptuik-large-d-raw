"""Delta, A, the top harmonics and the difference of s of two converged states at one point: RATIOS.json STATE_P STATE_M"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
sys.path.insert(0, "D:/choptuik-ladder8-out")
import mpmath as mp
import numpy as np
from ladder_reduce import C
from octo_corrector import load_o

mp.mp.dps = 60
ratios, paths = sys.argv[1], sys.argv[2:4]
sys.argv = ["x", "none"]
src = open("D:/choptuik-ladder8-out/diag_tests.py").read()
exec(src[:src.index('if mode == "planted":')])                        # build() and the helpers, no mode run
out = []
for p in paths:
    c, z, meta = build(p, ratios)
    M, D = int(meta["M"]), mp.mpf(float(meta["D"]))
    part = lambda i: mp.fsum(mp.mpf(float(np.asarray(q)[i])) for q in z)                                        # noqa: E731
    harm = lambda o, n: abs(mp.fsum(part(o + i) * mp.expjpi(mp.mpf(n * i) / M) for i in range(M)) * 2 / M)     # noqa: E731
    A = harm(0, 1) * mp.sqrt(D - 2)
    tops = {f"m node{b} n={n}": harm(2 * M + 3 * M * b + M, n) for b in (4, 5) for n in (47, 45, 43)}
    tops.update({f"c0 n={n}": harm(M, n) for n in (46, 44)})
    delta = part(c.L - 1)
    out.append((delta, A, tops, np.asarray(c.F(z)[0])))
    print(f"{p.split('/')[-1]}: Delta {mp.nstr(delta, 34)}, A {mp.nstr(A, 12)}; " + ", ".join(f"{k} {mp.nstr(v, 12)}" for k, v in tops.items()))
(d1, a1, t1, f1), (d2, a2, t2, f2) = out
print(f"difference: Delta {mp.nstr(d1 - d2, 3)}, A {mp.nstr(a1 - a2, 3)}, top harmonics "
      + ", ".join(f"{k} {mp.nstr(t1[k] - t2[k], 2)}" for k in t1) + f"; |F(p) - F(m)| (the s of the two) {np.abs(f1 - f2).max():.1e}")
