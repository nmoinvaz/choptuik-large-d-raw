"""#1129 diagnostic (reported, not a test): each hooked split W*_kappa and the base split W* in band 1's equations,
full (lin=False) and linear L_E (lin=True), with forcing F - F_D (F_D from that file's defect) for W*_kappa and F for W*,
at t_0, mid and t_J; worst relative residual over orders 0-10 per equation. Control: W*_kappa with F only.
    h3_probe3.py AMPL.npz STATE.npz --hk=K0.npz,KC.npz        (run from planted/, PYTHONPATH with hp's site)"""
import sys
import numpy as np
sys.argv = [sys.argv[0], "h3", sys.argv[1], sys.argv[2]] + sys.argv[3:]
import a1_step as A
from flint import arb, ctx
pr = A.load(sys.argv[2], sys.argv[3], A.MOBDEF)
Rq = A.residuals(pr)
cprec, p = 1024, 56
A.build_mats(pr, Rq, cprec)
ts, sf = A.grid(pr, 4)
n = len(ts) - 1
imid = min(range(n + 1), key=lambda i: abs(sf[i] - 0.5))
oms = A.OmMats(pr)
paths = A.opt("hk").split(",")
pr.CQD, cbk = {}, {}
for k, path in (("h%d" % j, q) for j, q in enumerate(paths)):
    d, T = A.defect(pr, path)
    pr.CQD[k] = A.dmat(d, T)
    cbk[k] = A.hooked_cb(pr, path)
for lab, i in (("t_0", 0), ("mid", imid), ("t_J", n)):
    C = A.center(pr, ts[i], p, cprec, wstar=True)
    tc = arb(ts[i])
    Wb = {f: np.array(C.WT[f], dtype=object) for f in A.FIELDS}
    for nm, mode in (("full", False), ("lin", True)):
        dd = A.round_cd(pr, C, cprec, oms)
        _, res = A.orders(pr, dd, (Wb["U"][0], Wb["V"][0], Wb["c"][0]), 11, check=Wb, lin=mode)
        print(f"{lab} base W* with F, {nm}: " + " ".join(f"{e} {max(res[e]):.1f}" for e in A.EQS), flush=True)
    for k in cbk:
        CBk, Jk = cbk[k]
        ctx.prec = cprec
        WTk = A.blocks((CBk * A.Smat(tc, Jk + 1, 12)) * pr.ap1N, A.FIELDS, pr.M, 12)
        Wk = {f: np.array(WTk[f], dtype=object) for f in A.FIELDS}
        line = []
        for nm, mode in (("full F-F_D", False), ("lin F-F_D", True)):
            dd = A.round_cd(pr, C, cprec, oms)
            dD = A.round_cd(pr, C, cprec, oms, fsrc=k)
            dd.F = {e: dd.F[e] - dD.F[e] for e in A.EQS}
            _, res = A.orders(pr, dd, (Wk["U"][0], Wk["V"][0], Wk["c"][0]), 11, check=Wk, lin=mode)
            line.append(f"{nm}: " + " ".join(f"{e} {max(res[e]):.1f}" for e in A.EQS))
        dd = A.round_cd(pr, C, cprec, oms)
        _, res = A.orders(pr, dd, (Wk["U"][0], Wk["V"][0], Wk["c"][0]), 11, check=Wk, lin=False)
        line.append("control full F only: " + " ".join(f"{e} {max(res[e]):.1f}" for e in A.EQS))
        print(f"{lab} {k}: " + " | ".join(line), flush=True)
