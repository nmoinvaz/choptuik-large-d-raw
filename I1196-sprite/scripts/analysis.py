"""One Taylor disc: coefficients, radius estimators, direction, node data (#1196)."""
import numpy as np

import disc as Dc

L = Dc.L


def node_data(S, nd):
    """gap g = min_theta c - x, theta*, curvature kappa of c at theta*, harmonic decay rates of p and c"""
    M = S["M"]
    c = nd["c"]
    x = nd["x"]
    j = int(np.argmin(c))
    cj = lambda i: c[i % M]  # noqa: E731  c has period pi on the half grid
    h = np.pi / M
    kappa = (cj(j + 1) - 2 * cj(j) + cj(j - 1)) / h ** 2
    Fp, fr = Dc.harmonics(nd["p"][None, :], even=False)
    Fc, _ = Dc.harmonics(nd["c"][None, :], even=True)
    Fm, _ = Dc.harmonics(nd["m"][None, :], even=False)
    return dict(g=float(c[j] - x), jstar=j, theta_star=float(np.pi * j / M), kappa=float(kappa), cmin=float(c.min()), cmax=float(c.max()),
                beta_p=Dc.decay_rate(Fp[0], fr), beta_m=Dc.decay_rate(Fm[0], fr), beta_c=Dc.decay_rate(Fc[0], fr))


def hankel_seq(P):
    """phase-free envelope sqrt(sup (y_k^2 - y_{k+1} y_{k-1})) over theta and fields, per order (exact for one conjugate pair)"""
    K = P[0].shape[0] - 1
    E = np.full(K - 1, 0.0)
    for Y in P:
        E = np.maximum(E, np.max(Y[1:-1] ** 2 - Y[2:] * Y[:-2], axis=1))
    N = np.sqrt(np.maximum(E, 1e-300))
    return np.concatenate([[N[0]], N, [N[-1]]])[:K + 1]


def per_theta_prony(Y, klo, khi):
    """R and phi (scaled units) from the two-term recurrence at each theta separately"""
    out = np.full((Y.shape[1], 2), np.nan)
    for j in range(Y.shape[1]):
        w = Y[klo - 1:khi + 2, j]
        sc = np.max(np.abs(w))
        if sc == 0:
            continue
        w = w / sc
        A = np.vstack([w[1:-1], -w[:-2]]).T
        (a, b), *_ = np.linalg.lstsq(A, w[2:], rcond=None)
        if b > 0 and a * a < 4 * b:
            out[j] = (b ** -0.5, np.arccos(a / (2 * np.sqrt(b))))
        else:
            z = np.roots([1, -a, b])
            z = z[np.argmax(np.abs(z))]
            out[j] = (1 / abs(z), 0.0 if z.real > 0 else np.pi)
    return out


def choose_lam(D, Delta, nd, K0=120, lam0=None, its=2, mutate=""):
    """scale lam so that the scaled radius is about 1 (two passes of the pooled two-term fit on c)"""
    g = float(nd["c"].min() - nd["x"])
    lam = lam0 if lam0 else 0.1 * g / (2 * np.pi / Delta)
    for _ in range(its):
        P = Dc.coeffs(D, Delta, nd, K0, lam, mutate)
        pr = Dc.prony2(P[3], K0 // 2, K0)
        if np.isfinite(pr["R"]) and 1e-3 < pr["R"] < 1e3:
            lam *= pr["R"]
    return lam


def analyze(S, nd, K=300, lam=None, mutate=""):
    D, Delta, M = S["D"], S["Delta"], S["M"]
    om = 2 * np.pi / Delta
    nodeinfo = node_data(S, nd)
    lam = lam or choose_lam(D, Delta, nd, mutate=mutate)
    P = Dc.coeffs(D, Delta, nd, K, lam, mutate)
    names = "pmac"
    res = dict(x=nd["x"], D=D, M=M, omega=om, K=K, lam=lam, **nodeinfo)
    # --- estimators on the sup norms (e1lib's, #1193): Domb-Sykes in three windows, LS3, last ratio
    fields = {}
    Ns = [np.max(np.abs(Y), axis=1) for Y in P]
    Ns.append(np.max(np.vstack(Ns), axis=0))
    Nh = hankel_seq(P)
    for nm, N in zip(list(names) + ["all"], Ns):
        e = L.est_radius(N, K // 2)
        fields[nm] = dict(ds=[w["ds"] * lam for w in L.windows(N)], ds_half=e["ds"] * lam, ls3=e["ls3"] * lam, last=e["last"] * lam)
    eh = [w["ds"] * lam for w in L.windows(Nh)]
    # --- two-term recurrence (direction and radius), pooled over the 8 columns with the largest terms
    pr = {}
    for nm, Y in zip(names, P):
        q = Dc.prony2(Y, K // 2, K)
        sf, _ = Dc.sign_fraction(Y, K // 2, K)
        pr[nm] = dict(R=q["R"] * lam, phi=q["phi"], kind=q["kind"], misfit=q["misfit"], sign_fraction=sf)
        fields[nm].update(prony=pr[nm])
    # per-theta values on c and p
    pt = {}
    for nm in "cp":
        v = per_theta_prony(P["pmac".index(nm)], K // 2, K)
        ok = np.isfinite(v[:, 0])
        pt[nm] = dict(Rmin=float(np.nanmin(v[:, 0]) * lam), Rmed=float(np.nanmedian(v[:, 0]) * lam), Rmax=float(np.nanmax(v[:, 0]) * lam),
                      phi_at_min=float(v[np.nanargmin(v[:, 0]), 1]), phi_med=float(np.nanmedian(v[:, 1])), n_ok=int(ok.sum()))
    # headline: the smallest pooled two-term radius over the four fields
    nmin = min(names, key=lambda q: pr[q]["R"] if np.isfinite(pr[q]["R"]) else np.inf)
    head = pr[nmin]
    res.update(fields=fields, hankel_ds=eh, per_theta=pt, head=dict(field=nmin, R=head["R"], phi=head["phi"], kind=head["kind"],
               sign_fraction=head["sign_fraction"], misfit=head["misfit"]))
    ests = [head["R"], fields["all"]["ds_half"], fields["all"]["ls3"], eh[1]]
    res["estimator_spread"] = [min(ests), max(ests)]
    # a negative-axis singularity at distance x_a is the regular singular point x = 0 of the equations (excited by rounding only)
    res["flag_x0"] = bool(abs(head["R"] - nd["x"]) < 0.05 * nd["x"] and abs(head["phi"] - np.pi) < 0.1)
    res["R_omega_over_g"] = head["R"] * om / nodeinfo["g"]
    res["R_over_beta_g_omega"] = head["R"] * om / (nodeinfo["beta_p"] * nodeinfo["g"]) if nodeinfo["beta_p"] else np.nan
    return res, P
