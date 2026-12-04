# sigdss_variants.py: sigdss_etac.py's fits under other float64 routes, against the stored file (fits at eta_max 0.195, 0.21, 0.23)
import os, sys, json
import numpy as np
from scipy.optimize import least_squares
HERE = sys.argv[1]
rs = [json.loads(l) for l in open(os.path.join(HERE, "data", "sigdss_d4eta15.jsonl"))]
rs = [r for r in rs if abs(r["D"] - 4) < 1e-9 and r["eps"] > 0]
eta = np.array([1 / r["eps"] for r in rs]); Dl = np.array([r["Delta"] for r in rs])
o = np.argsort(eta); eta, Dl = eta[o], Dl[o]
stored = json.load(open(sys.argv[2]))["fits"]
def run(emax, **kw):
    sel = eta <= emax + 1e-12
    f = lambda p: -p[0] * np.log(eta[sel] - p[2]) + p[1] - Dl[sel]
    res = least_squares(f, [0.39, 0.0, 0.17], bounds=([0, -10, 0.1], [5, 10, eta[sel].min() - 1e-6]), **kw)
    return res.x, res.nfev, res.status
variants = {"as the script (default tolerances 1e-8)": {}, "ftol=xtol=gtol=1e-15": dict(ftol=1e-15, xtol=1e-15, gtol=1e-15),
            "ftol=xtol=gtol=1e-12": dict(ftol=1e-12, xtol=1e-12, gtol=1e-12), "method=dogbox": dict(method="dogbox"), "x_scale=jac": dict(x_scale="jac"),
            "jac=3-point": dict(jac="3-point")}
for name, kw in variants.items():
    print(name)
    for emax in ("0.195", "0.21", "0.23"):
        x, nfev, st = run(float(emax), **kw)
        s = stored[emax]
        dev = max(abs(x[0] - s["a"]) / abs(s["a"]), abs(x[1] - s["b"]) / abs(s["b"]), abs(x[2] - s["eta_c"]) / abs(s["eta_c"]))
        same = [x[0] == s["a"], x[1] == s["b"], x[2] == s["eta_c"]]
        print(f"   eta_max {emax}: a {x[0]!r} b {x[1]!r} eta_c {x[2]!r} nfev {nfev} status {st}; max rel dev from stored {dev:.2e}; bitwise equal (a,b,eta_c) {same}")
