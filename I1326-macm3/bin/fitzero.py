"""Start for Newton: quadratic fits in (A, w) of r1 and of the tuned harmonics over tuned points, evaluated at the
zero of the fitted r1.  usage: fitzero.py out.json rec.json [rec.json ...]  (converged m7_wind.py tune records)"""
import json
import sys

import mpmath as mp

mp.mp.dps = 60
num = lambda x: mp.mpf(x.strip("[]").split("+/-")[0].strip() or 0)
recs = [json.load(open(f)) for f in sys.argv[2:]]
assert all(d["status"] == "converged" for d in recs) and len(recs) >= 7
A0 = sum(num(d["A"]) for d in recs) / len(recs)
w0 = sum(num(d["w"]) for d in recs) / len(recs)
basis = lambda x, y: [1, x, y, x * x, x * y, y * y]
X = mp.matrix([basis(num(d["A"]) - A0, num(d["w"]) - w0) for d in recs])


def fit(v):
    y = mp.matrix(v)
    return mp.lu_solve(X.T * X, X.T * y)


ev = lambda c, x, y: sum(a * b for a, b in zip(c, basis(x, y)))
r = [fit([num(d["r1"][i]) for d in recs]) for i in (0, 1)]
x, y = mp.findroot([lambda x, y: ev(r[0], x, y) * mp.mpf(10) ** 23, lambda x, y: ev(r[1], x, y) * mp.mpf(10) ** 23],
                   (mp.mpf("3.48") - A0, mp.mpf("0.201") - w0))
h = [fit([num(d["p_tuned"][k]) for d in recs]) for k in range(2, 8)]
p = [A0 + x, w0 + y] + [ev(c, x, y) for c in h]
resid = max(abs(ev(c, num(d["A"]) - A0, num(d["w"]) - w0) - num(d["p_tuned"][k + 2]))
            for d in recs for k, c in enumerate(h))
rr = max(abs(ev(r[i], num(d["A"]) - A0, num(d["w"]) - w0) - num(d["r1"][i])) for d in recs for i in (0, 1))
json.dump({"p_tuned": [mp.nstr(v, 30) for v in p], "points": sys.argv[2:], "fit_resid_harmonics": float(resid),
           "fit_resid_r1": float(rr)}, open(sys.argv[1], "w"), indent=1)
print(f"{len(recs)} points: zero A {mp.nstr(p[0], 8)} w {mp.nstr(p[1], 8)}; harmonics {[mp.nstr(v, 6) for v in p[2:]]}; "
      f"largest fit residual: harmonics {float(resid):.1e}, r1 {float(rr):.1e}")
