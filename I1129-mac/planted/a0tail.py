"""#1129: A_0's own terms near order N in a horizon series (ampl.py run), at z_J: T(k) = max over U, V, X, c, G of
max_theta |y_k| t_J^k / max_theta |S(t_J)|, printed at orders N - 60 .. N - 1 (A_0 only) and the per-order slope over
[N - 60, N - 1]; the extrapolated A_0 sum past N is T(N - 1) r / (1 - r), r = 10^slope. A measurement, no verdict.
    a0tail.py SERIES.npz --N=499 [--zJ=0.6666666666666667] [--json=OUT.json]"""
import sys
import json
import numpy as np
import mpmath as mp

FIELDS = ("U", "V", "X", "c", "G")
opt = lambda n, d: next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{n}=")), d)  # noqa: E731
path = [x for x in sys.argv[1:] if not x.startswith("--")][0]
d = np.load(path)
mp.mp.dps = int(d["dps"]) + 10
a, N, z = mp.mpf(float(d["a"])), int(opt("N", "499")), mp.mpf(opt("zJ", "0.6666666666666667"))
tJ = (1 - z) / (1 + a * z)
K = len(d["U"]) - 1
T = [mp.mpf(0)] * (K + 1)
for nm in FIELDS:
    y = [[mp.mpf(s) for s in d[nm][k]] for k in range(K + 1)]
    S = [mp.fsum(y[k][i] * tJ ** k for k in range(K + 1)) for i in range(len(y[0]))]
    nS = max(abs(v) for v in S)
    for k in range(K + 1):
        T[k] = max(T[k], max(abs(v) for v in y[k]) * tJ ** k / nS)
lg = [float(mp.log10(T[k])) if T[k] else -999.0 for k in range(K + 1)]
ks = list(range(N - 60, N))
sl = float(np.polyfit(ks, [lg[k] for k in ks], 1)[0])
r = 10 ** sl
ext = lg[N - 1] + np.log10(r / (1 - r)) if r < 1 else float("inf")
print(f"{path}: a {float(a)}, N {N}, K {K}, z_J {float(z):.4f} (t_J {float(tJ):.6f}); log10 T(k) at k = N-60, N-40, "
      f"N-20, N-1: {lg[N - 60]:.2f}, {lg[N - 40]:.2f}, {lg[N - 20]:.2f}, {lg[N - 1]:.2f}; slope {sl:.4f} per order; "
      f"A_0's extrapolated sum past N 1e{ext:.2f}; log10 T(k) at N, N+20, K: {lg[N]:.2f}, {lg[min(N + 20, K)]:.2f}, "
      f"{lg[K]:.2f}")
jo = opt("json", "")
if jo:
    json.dump(dict(series=path, a=float(a), N=N, K=K, zJ=float(z), tJ=float(tJ), log10_T=lg, slope=sl, log10_ext=float(ext)),
              open(jo, "w"), indent=1)
