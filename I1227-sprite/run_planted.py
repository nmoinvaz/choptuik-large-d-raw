"""Step 4 of #1227 (PASS_RULES.md R9, R9a, R9b, R10, C5, Amendment A1): a planted truth with a branch point at zeta_s, fitted on the real rows
(same D set, same sigma, same K, same code path as the stored fits: hp/formula_cut_refit.py System), continued to complex D by cutcont.py.
Writes planted.json.

    nice -n 10 ~/venv/bin/python -I run_planted.py
"""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HP = os.path.expanduser("~/w1227/hp")
sys.path.insert(0, HERE)
sys.path.insert(0, HP)
import mpmath as mp  # noqa: E402
import numpy as np  # noqa: E402
from flint import arb, ctx  # noqa: E402

import cutcont as C  # noqa: E402

COMMIT, TILTED = "b540c8c9e", os.path.join(HERE, "inputs", "tilted_points_a7.csv")
BITS, NS = 256, -18.2
LEVELS = ("1e-12", "1e-10", "1e-6")
NOISES = (0.0, 0.15, 1.0)
SEEDS = range(5)
OUT = {}


def setup():
    import formula_cut_refit as R
    R.set_roles = lambda rows: None
    rows = R.load_rows(COMMIT, TILTED, 1e-25)
    assert len(rows) == 1285
    T = R.basis(rows, NS, 56, BITS)
    ctx.prec = BITS
    zs = [R.zeta(r, NS) for r in rows]
    use = list(range(len(rows)))
    sys_ = {K: R.System(rows, T, use, K, BITS) for K in (48, 56)}
    return R, rows, zs, sys_


def formula_from(c_arb, K):
    ctx.prec = BITS
    J = dict(K=K, n_s_exact=C.load(48)["n_s_exact"], c=[x.mid().str(50, radius=False) for x in c_arb])
    return C.Formula(J)


def poly_p(zeta_s, F56):
    """P (cubic) with sqrt(zeta_s - zeta) P(zeta) = Delta_K56 at D = inf, 100, 10, 3.0425"""
    cs = [mp.mpf(s) for s in F56.cs]
    zk, vk = [mp.mpf(0)], [mp.re(C.series_value(cs, mp.mpf(-1)))]                 # D = inf: zeta = 0, x = -1
    for Ds in ("100", "10", "3.0425"):
        D = C.cplx(Ds)
        zk.append(mp.re(F56.zeta(D)[2]))
        vk.append(mp.re(F56.value(D)))
    zs_ = mp.mpf(zeta_s)
    A = mp.matrix([[mp.sqrt(zs_ - z) * z ** j for j in range(4)] for z in zk])
    return list(mp.lu_solve(A, mp.matrix(vk)))


def truth_mp(D, zeta_s, p, F):
    z = F.zeta(D)[2]
    return mp.sqrt(mp.mpf(zeta_s) - z) * sum(pj * z ** j for j, pj in enumerate(p))


def data_arb(zs, zeta_s, p):
    ctx.prec = BITS
    pa = [arb(mp.nstr(x, 55)) for x in p]
    zsa = arb(zeta_s)
    out = []
    for z in zs:
        out.append((zsa - z).sqrt() * (pa[0] + z * (pa[1] + z * (pa[2] + z * pa[3]))))
    return out


def fit_all(sys_, y):
    return {K: sys_[K].solve(y) for K in (48, 56)}


def max_r(sys_, fits, y, idx):
    ctx.prec = BITS
    return {K: float(np.abs(sys_[K].resid(fits[K], idx, y)).max()) for K in (48, 56)}


def noisy(y, rows, level, seed):
    if level == 0.0:
        return y
    g = np.random.default_rng(seed).standard_normal(len(y))
    ctx.prec = BITS
    return [yi + arb(float(level * r.sigma * gi)) for yi, r, gi in zip(y, rows, g)]


def main():
    mp.mp.dps = 60
    R, rows, zs, sys_ = setup()
    idx = list(range(len(rows)))
    F56 = C.Formula(C.load(56))
    pts = [("10", s) for s in ("1e-6", "0.25", "0.5", "1", "2")] + [("5", "1"), ("20", "1")]
    pts += [(r, i) for r in ("5", "10", "20", "50") for i in ("0", "0.5", "1", "2", "4", "8")]
    OUT["points"] = pts

    # R10: polynomial truth, exact
    ctx.prec = BITS
    pl = [arb("1.5"), arb("0.7"), arb("-0.4"), arb("0.3")]
    ypoly = [pl[0] + z * (pl[1] + z * (pl[2] + z * pl[3])) for z in zs]
    fp = fit_all(sys_, ypoly)
    r10 = {}
    ok10 = True
    for K in (48, 56):
        F = formula_from(fp[K], K)
        worst = (mp.mpf(0), None)
        for re, im in pts:
            D = C.cplx(re, im)
            z = F.zeta(D)[2]
            t = mp.mpf("1.5") + mp.mpf("0.7") * z - mp.mpf("0.4") * z ** 2 + mp.mpf("0.3") * z ** 3
            d = abs(F.value(D) - t)
            lim = max(mp.mpf("1e-30"), 3 * F.b_round(D))
            ok10 &= d <= lim
            if d / lim > worst[0]:
                worst = (d / lim, (re, im, mp.nstr(d, 3), mp.nstr(lim, 3)))
        r10[K] = dict(max_ratio_to_limit=mp.nstr(worst[0], 4), at=worst[1])
        print(f"R10 K{K}: max |fit - f_poly| / max(1e-30, 3 B_round) = {mp.nstr(worst[0], 4)} at {worst[1]}")
    # C5 on the polynomial fit: bump c_10
    c5 = {}
    for K in (48, 56):
        cc = list(fp[K])
        cc[10] = cc[10] + arb("1e-12")
        ctx.prec = BITS
        rr = float(np.abs(sys_[K].resid(cc, idx, ypoly)).max())
        c5[K] = rr
    print("C5 (poly truth, c_10 + 1e-12): max |r|/sigma", c5, "(must exceed 3.5)")
    OUT["R10"] = dict(ok=bool(ok10), detail=r10, C5=c5, C5_ok=all(v > 3.5 for v in c5.values()))
    print("R10", "PASS" if ok10 else "FAIL", "C5", "PASS" if OUT["R10"]["C5_ok"] else "FAIL")

    # R9a: zeta_s = 1; R9b: smallest zeta_s on a 1e-3 grid with both K <= 0.83
    def resid_for(zs_str):
        p = poly_p(zs_str, F56)
        y = data_arb(zs, zs_str, p)
        fits = fit_all(sys_, y)
        return p, y, fits, max_r(sys_, fits, y, idx)

    pa, ya, fa, ra = resid_for("1.000")
    print("R9a zeta_s 1.000: noise-free max |r|/sigma", ra, "P", [mp.nstr(x, 6) for x in pa])
    OUT["R9a"] = dict(max_r=ra, ok=all(v <= 3.5 for v in ra.values()), P=[mp.nstr(x, 12) for x in pa])
    lo, hi = 0, 600                                    # grid index: zeta_s = 1 + i/1000
    while hi - lo > 1:
        mid = (lo + hi) // 2
        r = resid_for(f"{1 + mid / 1000:.3f}")[3]
        print("  bisect zeta_s", f"{1 + mid / 1000:.3f}", r)
        if all(v <= 0.83 for v in r.values()):
            hi = mid
        else:
            lo = mid
    zsb = f"{1 + hi / 1000:.3f}"
    pb, yb, fb, rb = resid_for(zsb)
    okb = all(v <= 0.83 for v in rb.values())
    print(f"R9b zeta_s {zsb}: noise-free max |r|/sigma {rb}: {'PASS' if okb else 'FAIL'}; P {[mp.nstr(x, 6) for x in pb]}")
    cc = {}
    for K in (48, 56):
        c = list(fb[K])
        c[10] = c[10] + arb("1e-12")
        ctx.prec = BITS
        cc[K] = float(np.abs(sys_[K].resid(c, idx, yb)).max())
    print("C5 (R9b truth, c_10 + 1e-12):", cc, "(must exceed 3.5)")
    OUT["R9b"] = dict(zeta_s=zsb, max_r=rb, ok=bool(okb), P=[mp.nstr(x, 12) for x in pb], C5=cc, C5_ok=all(v > 3.5 for v in cc.values()))
    # D where zeta_s sits: u_s = (zeta_s + 1/zeta_s)/2 ; D = ...
    zsv = mp.mpf(zsb)
    us = (zsv + 1 / zsv) / 2
    Dsv = mp.mpf(F56.nss) + 2
    OUT["R9b"]["D_of_zeta_s_first_sheet_image"] = mp.nstr(((3 - Dsv) * us + 3 + Dsv) / 2, 8)

    variants = {"R9b": (zsb, pb, yb), "R9a": ("1.000", pa, ya)}
    OUT["variants"] = {}
    for name, (zs_str, p, y0) in variants.items():
        V_ = OUT["variants"][name] = dict(zeta_s=zs_str, noise={})
        for lev in NOISES:
            seeds = [0] if lev == 0.0 else list(SEEDS)
            runs = []
            for sd in seeds:
                y = noisy(y0, rows, lev, sd)
                fits = fit_all(sys_, y)
                runs.append(dict(seed=sd, F={K: formula_from(fits[K], K) for K in (48, 56)}, rr=max_r(sys_, fits, y, idx)))
            V_["noise"][str(lev)] = dict(real_axis_max_r=[x["rr"] for x in runs])
            # point table: per point, median/max over seeds of err48, err56, spread
            tab = []
            for re, im in pts:
                D = C.cplx(re, im)
                t = truth_mp(D, zs_str, p, F56)
                e48, e56, sp = [], [], []
                for x in runs:
                    a, b = x["F"][48].value(D), x["F"][56].value(D)
                    e48.append(abs(a - t))
                    e56.append(abs(b - t))
                    sp.append(abs(b - a))
                tab.append(dict(Re=re, Im=im, err48_med=mp.nstr(np.median([float(v) for v in e48]), 4), err48_max=mp.nstr(max(e48), 4),
                                err56_med=mp.nstr(np.median([float(v) for v in e56]), 4), err56_max=mp.nstr(max(e56), 4),
                                spread_med=mp.nstr(np.median([float(v) for v in sp]), 4), spread_max=mp.nstr(max(sp), 4),
                                q_max=mp.nstr(max(max(a, b) / s for a, b, s in zip(e48, e56, sp)) if min(sp) > 0 else mp.inf, 4)))
            V_["noise"][str(lev)]["points"] = tab
            # crossings of the max-over-seeds error, K 48 and K 56, and of the spread
            cr = {}
            for re in ("5", "10", "20", "50"):
                curves = {"err48": [], "err56": [], "spread": []}
                ims = C.scan_ims()
                for im in ims:
                    D = mp.mpc(mp.mpf(re), mp.mpf(str(im)))
                    t = truth_mp(D, zs_str, p, F56)
                    a = [x["F"][48].value(D) for x in runs]
                    b = [x["F"][56].value(D) for x in runs]
                    curves["err48"].append(max(abs(v - t) for v in a))
                    curves["err56"].append(max(abs(v - t) for v in b))
                    curves["spread"].append(max(abs(v - w) for v, w in zip(a, b)))
                for cn, vals in curves.items():
                    for lv in LEVELS:
                        L = mp.mpf(lv)
                        k = next((j for j, v in enumerate(vals) if v > L), None)
                        if k is None:
                            cr[f"{re}|{cn}|{lv}"] = None
                        else:
                            # linear interpolation in log-error between the bracketing scan points, to 3 digits
                            i0, i1 = (ims[k - 1] if k else ims[0]), ims[k]
                            cr[f"{re}|{cn}|{lv}"] = dict(bracket=[str(i0), str(i1)])
                cr[f"{re}|peak_err56"] = mp.nstr(max(curves["err56"]), 4)
                cr[f"{re}|peak_err48"] = mp.nstr(max(curves["err48"]), 4)
            V_["noise"][str(lev)]["crossings"] = cr
            print(name, "noise", lev, "done; real-axis max |r|/sigma per run:", [x["rr"] for x in runs][:2])
    json.dump(OUT, open(os.path.join(HERE, "planted.json"), "w"), indent=1, default=str)


main()
