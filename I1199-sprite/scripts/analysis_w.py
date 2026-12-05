"""One Taylor disc in a chart (warped or x), the estimators of #1196's analysis.py on the warped recursion (#1199)."""
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
sys.path.insert(0, "/home/sprite/out1196/scripts")
sys.path.insert(0, "/home/sprite/out1193/scripts")
import analysis as An  # noqa: E402
import disc as Dc  # noqa: E402
import warp as W  # noqa: E402

L = An.L


def choose_lam(D, Delta, nd, tilt, K0=120, mutate=""):
    om = 2 * np.pi / Delta
    gx, gp = W.gaps(nd, tilt, om)
    lam = 0.1 * max(gp, 1e-9) / om
    for _ in range(2):
        P = W.coeffs_w(D, Delta, nd, K0, lam, tilt, mutate)
        pr = Dc.prony2(P[3], K0 // 2, K0)
        if np.isfinite(pr["R"]) and 1e-3 < pr["R"] < 1e3:
            lam *= pr["R"]
    return lam


def analyze_w(S, nd, tilt, K=300, lam=None, mutate=""):
    D, Delta, M = S["D"], S["Delta"], S["M"]
    om = 2 * np.pi / Delta
    gx, gp = W.gaps(nd, tilt, om)
    lam = lam or choose_lam(D, Delta, nd, tilt, mutate=mutate)
    P = W.coeffs_w(D, Delta, nd, K, lam, tilt, mutate)
    return estimate(P, nd, D, M, om, gx, gp, lam, K, None if tilt is None else tilt["A"]), P


def estimate(P, nd, D, M, om, gx, gp, lam, K, A):
    """the estimators of #1196 on coefficient arrays P (four (K+1, M) float64 arrays in the scaled variable)"""
    names = "pmac"
    Fp, fr = Dc.harmonics(nd["p"][None, :], even=False)
    Fc, _ = Dc.harmonics(nd["c"][None, :], even=True)
    res = dict(xi=nd["x"], D=D, M=M, omega=om, K=K, lam=lam, g_x=gx, g_p=gp, beta_p=Dc.decay_rate(Fp[0], fr), beta_c=Dc.decay_rate(Fc[0], fr), A=A)
    fields = {}
    Ns = [np.max(np.abs(Y), axis=1) for Y in P]
    Ns.append(np.max(np.vstack(Ns), axis=0))
    Nh = An.hankel_seq(P)
    for nm, N in zip(list(names) + ["all"], Ns):
        e = L.est_radius(N, K // 2)
        fields[nm] = dict(ds=[w["ds"] * lam for w in L.windows(N)], ds_half=e["ds"] * lam, ls3=e["ls3"] * lam, last=e["last"] * lam)
    eh = [w["ds"] * lam for w in L.windows(Nh)]
    pr = {}
    for nm, Y in zip(names, P):
        q = Dc.prony2(Y, K // 2, K)
        sf, _ = Dc.sign_fraction(Y, K // 2, K)
        pr[nm] = dict(R=q["R"] * lam, phi=q["phi"], kind=q["kind"], misfit=q["misfit"], sign_fraction=sf)
        fields[nm].update(prony=pr[nm])
    nmin = min(names, key=lambda q: pr[q]["R"] if np.isfinite(pr[q]["R"]) else np.inf)
    head = pr[nmin]
    res.update(fields=fields, hankel_ds=eh, head=dict(field=nmin, R=head["R"], phi=head["phi"], kind=head["kind"], sign_fraction=head["sign_fraction"],
               misfit=head["misfit"]))
    ests = [head["R"], fields["all"]["ds_half"], fields["all"]["ls3"], eh[1]]
    res["estimator_spread"] = [min(ests), max(ests)]
    res["R_omega_over_gx"] = head["R"] * om / gx if gx > 0 else None
    res["R_omega_over_gp"] = head["R"] * om / gp if gp > 0 else None
    res["flag_x0"] = bool(abs(head["R"] - nd["x"]) < 0.05 * nd["x"] and abs(head["phi"] - np.pi) < 0.1)
    return res
