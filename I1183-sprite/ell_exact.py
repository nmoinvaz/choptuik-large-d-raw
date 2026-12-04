# ell_exact.py: the stored ell_fit.json's least-squares coefficients and this machine's, each against an exact (mpmath, 60 digits) solve
import json, sys, numpy as np, mpmath as mp
mp.mp.dps = 60
stored = json.load(open(sys.argv[1])); new = json.load(open(sys.argv[2]))
D = np.array(stored["D"]); lam = np.array(stored["lam"]); Dl = np.array(stored["Delta"])
def exact_fit(x, y, deg):
    A = mp.matrix([[mp.mpf(float(v)) ** k for k in range(deg + 1)] for v in x]); b = mp.matrix([mp.mpf(float(v)) for v in y])
    return [mp.mpf(v) for v in mp.qr_solve(A, b)[0]]
def exact_fixed(x, y, deg, fixed):
    A = mp.matrix([[mp.mpf(float(v)) ** k for k in range(1, deg + 1)] for v in x]); b = mp.matrix([mp.mpf(float(v)) - fixed for v in y])
    return [mp.mpf(v) for v in mp.qr_solve(A, b)[0]]
rows = []
for fs, fn in zip(stored["fits"], new["fits"]):
    assert (fs["var"], fs["Dmin"], fs["deg"]) == (fn["var"], fn["Dmin"], fn["deg"])
    m = (D >= fs["Dmin"]) & np.isfinite(lam)
    x = 1 / (D[m] - 2) if fs["var"] == "1/n" else 1 / D[m]
    for name, y, key in (("lam", lam[m], "lam_coef"), ("Delta", Dl[m], "Delta_coef")):
        ce = exact_fit(x, y, fs["deg"])
        # cond of the Vandermonde matrix
        cond = float(np.linalg.cond(np.stack([x ** k for k in range(fs["deg"] + 1)], 1)))
        es = max(float(abs(mp.mpf(a) - e) / abs(e)) for a, e in zip(fs[key], ce))
        en = max(float(abs(mp.mpf(a) - e) / abs(e)) for a, e in zip(fn[key], ce))
        rows.append((fs["var"], fs["Dmin"], fs["deg"], name, cond, es, en))
print(f"{'var':4s} {'Dmin':>4s} {'deg':>3s} {'fit':5s} {'cond(A)':>9s} {'stored vs exact':>16s} {'regenerated vs exact':>21s}   (max relative error over the coefficients)")
for r in rows: print(f"{r[0]:4s} {r[1]:4.0f} {r[2]:3d} {r[3]:5s} {r[4]:9.2e} {r[5]:16.2e} {r[6]:21.2e}")
print("max stored", max(r[5] for r in rows), "max regenerated", max(r[6] for r in rows))
