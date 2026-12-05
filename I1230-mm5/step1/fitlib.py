"""#1230 steps 2-3: the fit of one coordinate across D, in mpmath (150 digits).

A coordinate c(D) is fitted by a polynomial in x = 1/(D - 1) (the ladder fit's variable), in Chebyshev form on the fixed
interval x in [x(20000), x(250)] so the basis does not move when a state is left out. Least squares through the
normal equations at 150 digits (the basis is ill-conditioned in double, not here). The degree d is chosen by leave-one-out:
for each d the LOO residuals of the points are e_i / (1 - h_ii) (hat matrix), and the chosen d minimizes the rms LOO error
(ties to the lower d); max d is min(n - 2, DMAX). The reported prediction at a target D is the chosen degree's;
"spread" is the range of the predictions of the degrees within 2 of the chosen one that have n - d - 1 >= 2.
Error bars named, none a rigorous enclosure: loo_rms (all points) and loo_max are the scatter of the held-out residuals at
the data points, dominated by the end points; loo_nbr is the larger held-out error at the two data points beside the target;
spread is the range over the degrees within 2 of the chosen one.
"""
import mpmath as mp

mp.mp.dps = 150
XLO, XHI = mp.mpf(1) / 19999, mp.mpf(1) / 249  # x(D = 20000), x(D = 250)
DMAX = 14


def xof(D):
    return 1 / (mp.mpf(D) - 1)


def cheb_row(x, d):
    t = (2 * x - XLO - XHI) / (XHI - XLO)
    row = [mp.mpf(1), t]
    for j in range(2, d + 1):
        row.append(2 * t * row[-1] - row[-2])
    return row[: d + 1]


def fit_degree(Ds, ys, d):
    """coefficients, hat diagonal and residuals of the degree-d least squares"""
    n = len(Ds)
    A = mp.matrix(n, d + 1)
    for i, D in enumerate(Ds):
        r = cheb_row(xof(D), d)
        for j in range(d + 1):
            A[i, j] = r[j]
    G = A.T * A
    Gi = mp.inverse(G)
    b = A.T * mp.matrix([mp.mpf(y) for y in ys])
    coef = Gi * b
    res = [mp.mpf(ys[i]) - mp.fsum(A[i, j] * coef[j] for j in range(d + 1)) for i in range(n)]
    h = [mp.fsum(A[i, j] * (Gi * A[i, :].T)[j] for j in range(d + 1)) for i in range(n)]
    return coef, h, res


def predict(coef, D):
    r = cheb_row(xof(D), len(coef) - 1)
    return mp.fsum(c * v for c, v in zip(coef, r))


def fit(Ds, ys, targets=(), degree=None, dmax=DMAX):
    """the LOO-chosen fit (or a fixed degree). Returns a dict of floats and strings; ys may be mpf or strings."""
    n = len(Ds)
    ys = [mp.mpf(y) for y in ys]
    table = {}
    for d in range(0, min(n - 2, dmax) + 1):
        coef, h, res = fit_degree(Ds, ys, d)
        loo = [r / (1 - hh) for r, hh in zip(res, h)]
        rms = mp.sqrt(mp.fsum(e * e for e in loo) / n)
        # standardized LOO: e_i sqrt(1 - h_i) has the same variance at every point (the raw LOO error of an end point is larger)
        std = [e * mp.sqrt(1 - hh) for e, hh in zip(loo, h)]
        table[d] = dict(coef=coef, loo=loo, std=std, rms=rms, mx=max(abs(e) for e in loo))
    dsel = degree if degree is not None else min(table, key=lambda d: (table[d]["rms"], d))
    t = table[dsel]
    out = dict(degree=dsel, loo_rms=t["rms"], loo_max=t["mx"], loo=[(Ds[i], t["loo"][i]) for i in range(n)],
               loo_std=[(Ds[i], t["std"][i]) for i in range(n)],
               by_degree={d: (table[d]["rms"], table[d]["mx"]) for d in table}, n=n)
    pr = {}
    for T in targets:
        near = [d for d in table if abs(d - dsel) <= 2 and n - d - 1 >= 2]
        vals = [predict(table[d]["coef"], T) for d in near]
        p = predict(t["coef"], T)
        lo = max([D for D in Ds if D < T], default=None)
        hi = min([D for D in Ds if D > T], default=None)
        nb = [abs(t["loo"][Ds.index(D)]) for D in (lo, hi) if D is not None]
        pr[T] = dict(pred=p, spread=max(vals) - min(vals), degrees=near, loo_nbr=max(nb) if nb else None, nbrs=(lo, hi))
    out["pred"] = pr
    return out


def selftest():
    # exact polynomial of degree 5 in x, noiseless: the fit returns it at a left-out D to 1e-100, at any degree >= 5
    Ds = [250, 300, 360, 432, 519, 622, 747, 896, 1291, 1549, 2000, 2231, 2828, 3214, 4000, 4628, 5555, 6666, 8000, 10000, 20000]
    f = lambda D: 3 + 2 * xof(D) * 250 - 7 * (xof(D) * 250) ** 2 + (xof(D) * 250) ** 5
    r = fit(Ds, [f(D) for D in Ds], targets=(1000,))
    err = abs(r["pred"][1000]["pred"] - f(1000))
    print(f"selftest exact polynomial: degree {r['degree']}, |pred - truth| at D 1000 {mp.nstr(err, 3)} (bar 1e-100)")
    return err < mp.mpf(10) ** -100


if __name__ == "__main__":
    import sys
    sys.exit(0 if selftest() else 1)
