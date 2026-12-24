import os
import sys
import numpy as np
import scipy.linalg as sl
from scipy.optimize import minimize
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361ms2/solver/inner_conv")
J, M = int(sys.argv[1]), int(sys.argv[2])
sys.argv = [sys.argv[0]]
import mode_second as ms

F = ms.fld(os.environ["CENTRE"])
om, rho = F["om"], F["rho"]
Lam = ms.lam_nu(F, J, 2 * M + 4)
L, jr, mu = ms.hill(Lam, om, J, M)
Ls = ms.scaling(L, J, M, rho)[0]
w, vl, vr = sl.eig(Ls, left=True, right=True)
n = len(Ls); N = n // 2
tp = np.repeat([0, 1], N); jj = np.tile(jr, 2); mm = np.tile(np.abs(mu), 2); ss = np.tile(mu, 2)
targets = [0, 1, 2, 2.21 + 1.18j, -1.15 + 3.55j]
idx = [int(np.argmin(np.abs(w - z))) for z in targets]


def conds(p):
    logt, logb, loga = p[:3]
    ld = logt * jj + logb * mm + loga * tp
    out = []
    for i in idx:
        r = vr[:, i] * np.exp(-ld); l = vl[:, i] * np.exp(ld)
        out.append(np.linalg.norm(r) * np.linalg.norm(l) / abs(vl[:, i].conj() @ vr[:, i]))
    return np.array(out)


print("p = (log t per power, log b per |mu|, log a for k)")
print("conds at 0:", ["%.2e" % c for c in conds([0, 0, 0])])
res = minimize(lambda p: np.log(conds(p)[:4]).max(), [0.0, 0.0, 0.0], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4, maxiter=3000))
print("best p", res.x, "t", np.exp(res.x[0]), "b", np.exp(res.x[1]), "a", np.exp(res.x[2]))
print("conds there:", ["%.2e" % c for c in conds(res.x)])
for name, p in (("rho only", None), ):
    r2 = minimize(lambda q: np.log(conds([q[0], 0, 0])[:4]).max(), [0.0], method="Nelder-Mead")
    print("t alone", np.exp(r2.x[0]), ["%.2e" % c for c in conds([r2.x[0], 0, 0])])
    r3 = minimize(lambda q: np.log(conds([0, q[0], 0])[:4]).max(), [0.0], method="Nelder-Mead")
    print("b alone", np.exp(r3.x[0]), ["%.2e" % c for c in conds([0, r3.x[0], 0])])
# the profile of the best diagonal scaling of mode 0
i = idx[0]; r = np.abs(vr[:, i]); l = np.abs(vl[:, i])
for t in (0, 1):
    for jv in (0, 5, 10, 20, 30, J):
        sel = (tp == t) & (jj == jv)
        print(f" type {t} j {jv}: |r| {np.linalg.norm(r[sel]):.1e} |l| {np.linalg.norm(l[sel]):.1e}")
    for m in (1, 5, 11, M):
        sel = (tp == t) & (mm == m)
        print(f" type {t} mu {m}: |r| {np.linalg.norm(r[sel]):.1e} |l| {np.linalg.norm(l[sel]):.1e}")
