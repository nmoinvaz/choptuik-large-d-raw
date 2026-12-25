"""d2hfit.py BOX FD [--mutate=...]: t5's H hypothesis for d2check's offset (REPORT_360s5.md).
offset[i,j,k] = mid - FD = sum_{l=2..5} dH[l][j] YD2[i,l,k] for j in {0,1}, k in 2..5, i in 0..5: 24 equations, 4 unknowns per j.
YD2 = Y D2c from the finite differences (the same numbers d2check compares). Rows are divided by |FD| of the equation.
Controls: --plant: offset replaced by a planted dH (random, 1e-3 scale) times the same regressors (must be recovered);
--random: offset replaced by a random vector of its norm (the fit must not absorb it)."""
import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import numpy as np
import certify_M2 as C2, la
from flint import arb
args = [a for a in sys.argv[1:] if not a.startswith("--")]; opt = [a for a in sys.argv[1:] if a.startswith("--")]
bx = json.load(open(args[0])); fd = json.load(open(args[1]))
M = bx["M"]; m = M + 1
A = C2.assemble(bx)
D2 = np.array(fd["D2"]); err = np.nan_to_num(np.array(fd["err"]), nan=0.0)
G = [[float(arb(x).mid()) for x in r] for r in bx["Gamma"]]
D1 = np.array([[float(A["LV0"][i, j].mid()) for j in range(m)] for i in range(m)])
D2c = D2.copy()
for j in range(2):
    for k in range(2):
        for i in range(2, m):
            D2c[:, j, k] += D1[:, i] * G[i - 2][j + k]
Yn = np.array([[float(A["Y"][i, j].mid()) for j in range(m)] for i in range(m)])
pairs = C2.C2.pair_list(m)
YD = np.zeros((m, m, m)); MID = np.zeros((m, m, m)); TOL = np.zeros((m, m, m))
for p, (j, k) in enumerate(pairs):
    yfd = la.matmul(Yn, D2c[:, j, k]); yerr = la.matmul(np.fabs(Yn), err[:, j, k])
    for i in range(m):
        z = A["G2"][i][p]
        for (a, b) in ((j, k), (k, j)):
            YD[i, a, b] = yfd[i]; MID[i, a, b] = float(z.mid()); TOL[i, a, b] = 3 * yerr[i] + 1e-10 * abs(yfd[i]) + 1e-300
rng = np.random.default_rng(1)
dHp = rng.normal(size=(4, 2)) * 1e-3
for j in (0, 1):
    rows, b, tol = [], [], []
    for k in range(2, m):
        for i in range(m):
            rows.append([YD[i, l, k] / abs(YD[i, j, k]) for l in range(2, m)])
            b.append((MID[i, j, k] - YD[i, j, k]) / abs(YD[i, j, k])); tol.append(TOL[i, j, k] / abs(YD[i, j, k]))
    Am = np.array(rows); b = np.array(b); tol = np.array(tol)
    if "--plant" in opt: b = Am @ dHp[:, j]
    if "--random" in opt: r = rng.normal(size=b.shape); b = r / np.linalg.norm(r) * np.linalg.norm(np.array([(MID[i, j, k] - YD[i, j, k]) / abs(YD[i, j, k]) for k in range(2, m) for i in range(m)]))
    res = la.lstsq(Am, b, cov=False)
    x = np.asarray(res.x); resid = b - Am @ x
    print(f"j = {j}: |offset| {np.linalg.norm(b):.3e}  |residual| {np.linalg.norm(resid):.3e}  ratio {np.linalg.norm(resid) / np.linalg.norm(b):.3f}  "
          f"max |residual|/tol {np.max(np.abs(resid) / tol):.2e}  max|offset|/tol {np.max(np.abs(b) / tol):.2e}  cond {res.cond:.1e}")
    print("   dH[2..5][%d] =" % j, " ".join("%+.4e" % v for v in x), ("  planted " + " ".join("%+.4e" % v for v in dHp[:, j])) if "--plant" in opt else "")
if "--table" in opt:
    for j in (0, 1):
        print(f"table j = {j}: k i  offset/|FD|  offset/tol  residual/tol (fit over k = 2..5)")
        rows, b, tol, lab = [], [], [], []
        for k in range(2, m):
            for i in range(m):
                rows.append([YD[i, l, k] / abs(YD[i, j, k]) for l in range(2, m)]); lab.append((k, i))
                b.append((MID[i, j, k] - YD[i, j, k]) / abs(YD[i, j, k])); tol.append(TOL[i, j, k] / abs(YD[i, j, k]))
        Am = np.array(rows); b = np.array(b); tol = np.array(tol)
        x = np.asarray(la.lstsq(Am, b, cov=False).x); r = b - Am @ x
        for q, (k, i) in enumerate(lab):
            print(f"  {k} {i}  {b[q]:+.2e}  {b[q] / tol[q]:+9.2f}  {r[q] / tol[q]:+9.2f}")
if "--pairs" in opt:
    print("pair   median|off|/|FD|  max|off|/|FD|  median tol/|FD|  fails")
    for (j, k) in pairs:
        o = np.array([abs(MID[i, j, k] - YD[i, j, k]) / abs(YD[i, j, k]) for i in range(m)])
        t = np.array([TOL[i, j, k] / abs(YD[i, j, k]) for i in range(m)])
        print(f"({j},{k})  {np.median(o):.2e}  {o.max():.2e}  {np.median(t):.2e}  {int(sum(o > t))}")
if "--sym" in opt:
    print("pair (j,k), j outer k inner: relative |YD[j,k]-YD[k,j]|/|YD| (max over rows) | box mid vs YD[j,k] | box mid vs YD[k,j] | err[j,k]/|D2| | err[k,j]/|D2|")
    for j in (0, 1):
        for k in range(2, m):
            a = la.matmul(Yn, D2c[:, j, k]); bb = la.matmul(Yn, D2c[:, k, j])
            p = pairs.index((j, k)); mid = np.array([float(A["G2"][i][p].mid()) for i in range(m)])
            ea = la.matmul(np.fabs(Yn), err[:, j, k]); eb = la.matmul(np.fabs(Yn), err[:, k, j])
            r = lambda x, y: np.max(np.abs(x - y) / np.abs(x))
            print(f"({j},{k})  {r(a, bb):.2e} | {r(a, mid):.2e} | {r(bb, mid):.2e} | {np.max(ea / np.abs(a)):.2e} | {np.max(eb / np.abs(bb)):.2e}")
if "--scale" in opt:
    print("signed eps = MID/YD - 1 for pairs (j outer, k inner), rows i = 0..5")
    for j in (0, 1):
        for k in range(2, m):
            print(f" ({j},{k}) " + " ".join("%+.2e" % (MID[i, j, k] / YD[i, j, k] - 1) for i in range(m)))

if "--copies" in opt:
    print("entries with |mid - FD(j,k)| >= 10 |FD(j,k) - FD(k,j)| (Y D2c, as d2check); i row, ratio = offset / copy disagreement")
    n = 0; tot = 0; bad = []
    for j in (0, 1):
        for k in range(2, m):
            a = la.matmul(Yn, D2c[:, j, k]); bb = la.matmul(Yn, D2c[:, k, j]); p = pairs.index((j, k))
            for i in range(m):
                off = abs(float(A["G2"][i][p].mid()) - a[i]); dis = abs(a[i] - bb[i]); tot += 1
                ratio = off / dis if dis > 0 else float("inf")
                if ratio >= 10: n += 1
                else: bad.append((j, k, i, ratio, off / abs(a[i]), dis / abs(a[i])))
    print(f"{n} of {tot} entries qualify")
    for b in bad: print("  not: (%d,%d) row %d  offset/disagreement %.2f  offset/|FD| %.2e  disagreement/|FD| %.2e" % b)
    print("offset/|FD| of the qualifying entries: median %.2e" % np.median([abs(float(A["G2"][i][pairs.index((j, k))].mid()) - la.matmul(Yn, D2c[:, j, k])[i]) / abs(la.matmul(Yn, D2c[:, j, k])[i]) for j in (0, 1) for k in range(2, m) for i in range(m)]))
