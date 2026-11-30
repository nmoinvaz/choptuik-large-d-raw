"""#1129: decay of the horizon series below N at the join (reported, not judged; ../README.md, the w paragraph).
    wdecay.py SERIES.npz [SERIES.npz ...] [--N=499] [--json=OUT.json]
Per file: the join point x_J is w_J = 1 for the w series (a = inf) and t_J = 1/(2 + a) for t. Per field and order k < N,
l(k) = log10(max_theta |y_k| x_J^k / max_j max_theta |y_j| x_J^j); L(k) = max over fields. k_0 = the first order from
which L stays below -64 through N - 1 (None when it does not). Also the fitted rate: the least-squares slope of L(k)
over the last third of the orders before k_0 (or before N), in decades per order."""
import sys
import json
import math
import numpy as np
import mpmath as mp

FIELDS = ("U", "V", "X", "c", "G")


def analyse(path, N):
    d = np.load(path)
    mp.mp.dps = int(d["dps"])
    a = float(d["a"])
    xJ = mp.mpf(1) if math.isinf(a) else 1 / (2 + mp.mpf(a))
    L = [-math.inf] * N
    per = {}
    for nm in FIELDS:
        m = []
        for k in range(N):
            v = max(abs(mp.mpf(s)) for s in d[nm][k]) * xJ ** k
            m.append(float(mp.log10(v)) if v else -math.inf)
        top = max(m)
        per[nm] = [x - top for x in m]
        L = [max(x, y) for x, y in zip(L, per[nm])]
    k0 = None
    for k in range(N):
        if all(x < -64 for x in L[k:]):
            k0 = k
            break
    hi = k0 if k0 else N
    lo = max(1, hi - hi // 3)
    xs = list(range(lo, hi))
    ys = [L[k] for k in xs]
    xm, ym = sum(xs) / len(xs), sum(ys) / len(ys)
    rate = sum((x - xm) * (y - ym) for x, y in zip(xs, ys)) / sum((x - xm) ** 2 for x in xs)
    return dict(file=path, a=a, xJ=float(xJ), N=N, k0=k0, rate=rate, L_at={k: L[k] for k in (50, 100, 136, 200, 300,
                                                                                                400, N - 1) if k < N},
                L=L)


def main():
    N = next((int(x.split("=")[1]) for x in sys.argv if x.startswith("--N=")), 499)
    out = []
    for p in [x for x in sys.argv[1:] if not x.startswith("--")]:
        r = analyse(p, N)
        out.append(r)
        print(f"{p}: a {r['a']}, x_J {r['xJ']:.6f}, k_0 (1e-64) {r['k0']}, rate {r['rate']:.4f} decades/order "
              f"(1/rate x 64 = {64 / -r['rate'] if r['rate'] < 0 else float('nan'):.0f}); L at " +
              ", ".join(f"{k}: {v:.1f}" for k, v in r["L_at"].items()), flush=True)
    jo = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--json=")), None)
    if jo:
        with open(jo, "w") as fh:
            json.dump(out, fh)


if __name__ == "__main__":
    main()
