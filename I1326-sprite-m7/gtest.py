"""g, Dg and the harmonic Newton step at one fixed p under a setting: gtest.py NAME NTERMS PREC TOL N PFILE OUT"""
import json, os, sys, time
name, nt, prec, tol, N, pf, out = sys.argv[1:8]
os.environ["CERTIFY_M_PREC"] = prec
os.environ["CERTIFY_M_RHO"] = os.environ["CERTIFY_M_XI1"] = "0.12"
sys.path.insert(0, os.path.expanduser("~/w1326slope/solver/proof"))
import certify_M as CM, certify_M_sys as CS, m7_zero_mp as MZ
from flint import arb, arb_mat, ctx
CM.NUM_N, CM.NUM_TOL = int(N), float(tol)
if nt != "0":
    CS.optimal_n = lambda p, M, r0: (int(nt), 0.0)
p = open(pf).read().strip().split(",")
t = time.time()
g, Dg, steps = CM.numerics_point(7, p, log=None)
ctx.prec = 768
A = arb_mat([[Dg[i][j] for j in range(2, 8)] for i in range(2, 8)]); b = arb_mat([[g[i]] for i in range(2, 8)])
x = A.solve(b)
json.dump({"name": name, "g": [v.str(40, radius=False) for v in g], "H_step": [x[i, 0].str(15, radius=False) for i in range(6)], "steps": steps,
           "path": [str(v) for v in CM.path_for(7)], "sec": time.time() - t}, open(out, "w"), indent=1)
print(name, "max|g|", max(float(abs(v).mid()) for v in g), "H step", max(float(abs(x[i, 0]).mid()) for i in range(6)), "steps", steps, f"{time.time() - t:.0f} s", flush=True)
