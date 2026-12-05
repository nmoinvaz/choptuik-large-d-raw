"""#1200: smooth or kinked?  g(D) and Delta(D) through the sonic closing.  Rules: PROTOCOL.md.

    part1.py selftest
    part1.py planted_g     --window 3.1 --nreal 60 --nsmooth 200 --procs 3 --out results/p1_planted_g_3.1.json
    part1.py planted_delta --window 3.1 --errmodel C --out ...
    part1.py real_g        --window 3.1 [--mutate none|abs|inject] --out ...
    part1.py real_delta    --window 3.1 --errmodel C [--mutate none|inject] --out ...
"""
import argparse
import csv
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fitlib  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(os.path.dirname(HERE), "results")
SC = 0.06
DC_BOUNDS = (3.0425, 3.0436)
FAMS = ("S", "K32", "KL", "KJ")
UREF = {"K32": 0.01, "KL": 0.01, "KJ": -0.01}   # where the kink size s is read: the kinked side for the jump
KMAX_G, KMAX_D = 10, 12
SW = 0.1
VAR = ["w"]   # smooth-part variable: "w" (primary, Amendment 1) or "u"


def kink_col(fam, u):
    u = np.asarray(u, float)
    if fam == "K32":
        return np.abs(u) ** 1.5
    if fam == "KL":
        return u * np.log(np.maximum(np.abs(u), 1e-300))
    if fam == "KJ":
        return np.where(u < 0, u, 0.0)
    raise ValueError(fam)


def make_design(fam, k, with_const):
    j0 = 0 if with_const else 1

    def d(Dc, D):
        u = np.asarray(D, float) - Dc
        if VAR[0] == "w":
            v = (np.sqrt(np.asarray(D, float) - 3.0) - np.sqrt(Dc - 3.0)) / SW
        else:
            v = u / SC
        cols = [v ** j for j in range(j0, k + 1)]
        if fam != "S":
            cols.append(kink_col(fam, u) / (SC if fam != "K32" else SC ** 1.5))
        return np.column_stack(cols)
    return d


def kink_scale(fam):
    """s = coef_kink * value of the column at UREF"""
    return float(kink_col(fam, UREF[fam]) / (SC if fam != "K32" else SC ** 1.5))


def load_g(window):
    rows = [r for r in csv.DictReader(open(os.path.join(RES, "g_table.csv"))) if r["use"] == "1" and float(r["D"]) <= window + 1e-12]
    rows.sort(key=lambda r: float(r["D"]))
    return (np.array([float(r["D"]) for r in rows]), np.array([float(r["g"]) for r in rows]), np.array([float(r["sigma"]) for r in rows]))


def load_delta(window, errmodel, dmin=0.0):
    rows = [r for r in csv.DictReader(open(os.path.join(RES, "delta_table.csv"))) if float(r["D"]) <= window + 1e-12 and float(r["D"]) >= dmin]
    rows.sort(key=lambda r: float(r["D"]))
    return (np.array([float(r["D"]) for r in rows]), np.array([float(r["Delta"]) for r in rows]),
            np.array([float(r["sigma_" + errmodel]) for r in rows]))


# ------------------------------------------------------------------ analysis of one data vector
def analyze_g(x, y, sig, backend="f64", loo="hat", kmax=KMAX_G, fams=FAMS):
    out = {}
    for fam in fams:
        for k in range(1, kmax + 1):
            p = k + (0 if fam == "S" else 1)
            if len(x) - p < 3:
                continue
            des = make_design(fam, k, with_const=False)
            try:
                f = fitlib.fit_profile(des, DC_BOUNDS, x, y, sig, backend)
            except fitlib.Refused:
                continue
            if loo == "refit":
                lo = fitlib.loo_refit(des, DC_BOUNDS, x, y, sig, f, backend)
            else:
                lo = f.loo_hat
            rec = dict(fam=fam, k=k, Dc=f.theta, chi2=f.chi2, n=f.n, p=f.p + 1, loo=lo, loo_hat=f.loo_hat, cond=f.cond)
            if fam != "S":
                rec.update(b=float(f.coef[-1]), zb=fitlib.zscore(f, len(f.coef) - 1), s=float(f.coef[-1]) * kink_scale(fam),
                           sb=float(np.sqrt(f.cov[-1, -1])) * abs(kink_scale(fam)))
            rec["coef"] = [float(c) for c in f.coef]
            out[(fam, k)] = rec
    return out


def analyze_delta(x, y, sig, Dc, backend="f64", kmax=KMAX_D, fams=FAMS):
    out = {}
    for fam in fams:
        for k in range(1, kmax + 1):
            p = k + 1 + (0 if fam == "S" else 1)
            if len(x) - p < 3:
                continue
            des = make_design(fam, k, with_const=True)
            try:
                f = fitlib.fit_fixed(des, Dc, x, y, sig, backend)
            except (fitlib.Refused, Exception):
                continue
            rec = dict(fam=fam, k=k, chi2=f.chi2, n=f.n, p=f.p, loo=f.loo_hat, cond=f.cond)
            if fam != "S":
                rec.update(b=float(f.coef[-1]), zb=fitlib.zscore(f, len(f.coef) - 1), s=float(f.coef[-1]) * kink_scale(fam),
                           sb=float(np.sqrt(f.cov[-1, -1])) * abs(kink_scale(fam)))
            rec["coef"] = [float(c) for c in f.coef]
            out[(fam, k)] = rec
    return out


def decide(an, r1=0.5, z=5.0):
    """detection of each kink type from an analysis dict (PROTOCOL.md): R1 loo ratio, R2 |z|"""
    s_best = min((v for (fam, k), v in an.items() if fam == "S"), key=lambda v: v["loo"])
    res = {"S_k": s_best["k"], "S_loo": s_best["loo"], "S_Dc": s_best.get("Dc")}
    for fam in FAMS[1:]:
        c = [v for (f, k), v in an.items() if f == fam]
        if not c:
            res[fam] = None
            continue
        b = min(c, key=lambda v: v["loo"])
        res[fam] = dict(k=b["k"], loo=b["loo"], ratio=b["loo"] / s_best["loo"], zb=b["zb"], s=b["s"], sb=b["sb"], Dc=b.get("Dc"),
                        det=bool(b["loo"] <= r1 * s_best["loo"] and abs(b["zb"]) >= z))
    return res


# ------------------------------------------------------------------ planted
def _plant_g(args):
    x, base, sig, fam, s, seed, backend = args
    rng = np.random.default_rng(seed)
    y = base.copy()
    if fam != "S":
        Dc0 = base_dc[0]
        u = x - Dc0
        y = y + s * kink_col(fam, u) / kink_col(fam, UREF[fam])
    y = y + sig * rng.standard_normal(len(x))
    an = analyze_g(x, y, sig, backend=backend, loo="hat")
    return decide(an)


base_dc = [None]


def _init(dc):
    base_dc[0] = dc


def planted_g(window, nreal, nsmooth, procs, sizes, backend="f64", seed0=1000):
    import multiprocessing as mp
    x, y, sig = load_g(window)
    an = analyze_g(x, y, sig, backend="dd", loo="refit", fams=("S",))
    sm = min((v for (f, k), v in an.items() if f == "S"), key=lambda v: v["loo"])
    des = make_design("S", sm["k"], False)
    base = des(sm["Dc"], x) @ np.array(sm["coef"])
    out = dict(window=window, n=len(x), base=dict(k=sm["k"], Dc=sm["Dc"], loo=sm["loo"], chi2=sm["chi2"]), runs={})
    jobs = []
    for r in range(nsmooth):
        jobs.append(("S", 0.0, (x, base, sig, "S", 0.0, seed0 + r, backend)))
    for fam in FAMS[1:]:
        for si, s in enumerate(sizes):
            for r in range(nreal):
                jobs.append((fam, s, (x, base, sig, fam, s, seed0 + 100000 * (1 + FAMS.index(fam)) + 1000 * si + r, backend)))
    with mp.get_context("fork").Pool(procs, initializer=_init, initargs=(sm["Dc"],)) as pool:
        res = pool.map(_plant_g, [j[2] for j in jobs], chunksize=4)
    for (fam, s, _), r in zip(jobs, res):
        out["runs"].setdefault(f"{fam}|{s:g}", []).append(r)
    return out


def summarize_planted(out):
    """detection rates: for each truth (S, K32, KL, KJ at size s) the fraction of realizations in which each type is detected"""
    tab = []
    for key, lst in out["runs"].items():
        fam, s = key.split("|")
        row = dict(truth=fam, s=float(s), n=len(lst))
        for t in FAMS[1:]:
            row["det_" + t] = float(np.mean([bool(r[t] and r[t]["det"]) for r in lst]))
        row["any"] = float(np.mean([any(bool(r[t] and r[t]["det"]) for t in FAMS[1:]) for r in lst]))
        row["S_k_median"] = float(np.median([r["S_k"] for r in lst]))
        dcs = np.array([r["S_Dc"] for r in lst if r["S_Dc"] is not None])
        row["Dc_sd"] = float(dcs.std()) if len(dcs) else None
        tab.append(row)
    return tab


def planted_delta(window, errmodel, Dc, nreal, nsmooth, sizes, procs, seed0=5000):
    x, y, sig = load_delta(window, errmodel)
    an = analyze_delta(x, y, sig, Dc, backend="dd", fams=("S",))
    sm = min((v for (f, k), v in an.items() if f == "S"), key=lambda v: v["loo"])
    des = make_design("S", sm["k"], True)
    base = des(Dc, x) @ np.array(sm["coef"])
    out = dict(window=window, errmodel=errmodel, Dc=Dc, n=len(x), base=dict(k=sm["k"], loo=sm["loo"], chi2=sm["chi2"]), runs={})
    rng = np.random.default_rng(seed0)
    cases = [("S", 0.0)] * nsmooth + [(f, s) for f in FAMS[1:] for s in sizes for _ in range(nreal)]
    for fam, s in cases:
        yy = base.copy()
        if fam != "S":
            yy += s * kink_col(fam, x - Dc) / kink_col(fam, UREF[fam])
        yy += sig * rng.standard_normal(len(x))
        r = decide(analyze_delta(x, yy, sig, Dc, backend="f64"))
        out["runs"].setdefault(f"{fam}|{s:g}", []).append(r)
    return out


# ------------------------------------------------------------------ main
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd")
    ap.add_argument("--window", type=float, default=3.1)
    ap.add_argument("--nreal", type=int, default=60)
    ap.add_argument("--nsmooth", type=int, default=200)
    ap.add_argument("--procs", type=int, default=3)
    ap.add_argument("--errmodel", default="C")
    ap.add_argument("--Dc", type=float, default=3.04312)
    ap.add_argument("--mutate", default="none")
    ap.add_argument("--out", default=None)
    a, _unk = ap.parse_known_args()
    t0 = time.time()
    if a.cmd == "selftest":
        # (1) planted polynomial recovered with D_c; (2) f64 and dd agree; (3) a planted kink is detected, a smooth plant is not
        x, y0, sig = load_g(3.1)
        rng = np.random.default_rng(7)
        Dc0 = 3.04312
        coef = np.array([0.0575 * SC, 0.5 * SC ** 2, -0.8 * SC ** 3, 0.5 * SC ** 4])
        des = make_design("S", 4, False)
        y = des(Dc0, x) @ coef + sig * rng.standard_normal(len(x))
        an_f = analyze_g(x, y, sig, "f64")
        an_d = analyze_g(x, y, sig, "dd")
        sf, sd = an_f[("S", 4)], an_d[("S", 4)]
        print("planted Dc", Dc0, "fit f64", sf["Dc"], "dd", sd["Dc"], "|diff|", abs(sf["Dc"] - sd["Dc"]))
        cf = np.array(sf["coef"]); cd = np.array(sd["coef"])
        print("coef rel diff f64 vs dd", float(np.max(np.abs(cf - cd) / np.abs(cd))))
        assert abs(sf["Dc"] - Dc0) < 5e-8 and abs(sd["Dc"] - Dc0) < 5e-8
        d0 = decide(an_d)
        print("smooth plant detections:", {t: d0[t]["det"] for t in FAMS[1:]})
        yk = y + 1e-6 * kink_col("KJ", x - Dc0) / kink_col("KJ", UREF["KJ"])
        d1 = decide(analyze_g(x, yk, sig, "f64"))
        print("jump plant 1e-6 detections:", {t: d1[t]["det"] for t in FAMS[1:]}, "s_hat", d1["KJ"]["s"])
        print("OK", round(time.time() - t0, 1), "s")
    elif a.cmd == "planted_g":
        sizes = [1e-9, 3e-9, 1e-8, 3e-8, 1e-7, 3e-7, 1e-6]
        out = planted_g(a.window, a.nreal, a.nsmooth, a.procs, sizes)
        tab = summarize_planted(out)
        out["table"] = tab
        out["wall_s"] = time.time() - t0
        json.dump(out, open(a.out, "w"), indent=1)
        for r in tab:
            print(json.dumps(r))
    elif a.cmd == "planted_delta":
        sizes = [1e-10, 3e-10, 1e-9, 3e-9, 1e-8, 1e-7, 1e-6]
        out = planted_delta(a.window, a.errmodel, a.Dc, a.nreal, a.nsmooth, sizes, a.procs)
        tab = summarize_planted(out)
        out["table"] = tab
        out["wall_s"] = time.time() - t0
        json.dump(out, open(a.out, "w"), indent=1)
        for r in tab:
            print(json.dumps(r))


# ------------------------------------------------------------------ real data (Amendment 1: w variable; resolved windows)
def kink_limit(x, y, sig, fam, k, Dc, backend="dd", fit_dc=True, chi2_min=None, n_par=None, nsig=3.0):
    """smallest |s| (kink size at |u| = 0.01, in y units) whose refit with the kink fixed raises chi2 by nsig^2 (scaled by chi2_min/(n-p) if > 1), per sign.
    The smooth part S_k (D_c free for g, fixed for Delta) is refit at each s."""
    des = make_design("S", k, with_const=not fit_dc)
    kc = lambda theta: kink_col(fam, x - theta) / kink_col(fam, UREF[fam])

    def chi2_at(s):
        if fit_dc:
            def f(theta):
                try:
                    return fitlib.fit_fixed(des, theta, x, y - s * kc(theta), sig, backend).chi2
                except Exception:
                    return np.inf
            grid = np.linspace(DC_BOUNDS[0], DC_BOUNDS[1], 25)
            vals = [f(t) for t in grid]
            j = int(np.argmin(vals))
            from scipy.optimize import minimize_scalar
            r = minimize_scalar(f, bounds=(grid[max(j - 1, 0)], grid[min(j + 1, len(grid) - 1)]), method="bounded", options=dict(xatol=1e-12))
            return float(r.fun)
        return fitlib.fit_fixed(des, Dc, x, y - s * kc(Dc), sig, backend).chi2

    c0 = chi2_at(0.0) if chi2_min is None else chi2_min
    npar = (n_par if n_par is not None else k + (1 if fit_dc else 1))
    scale = max(1.0, c0 / max(len(x) - npar, 1))
    out = {}
    for sign in (+1, -1):
        lo, hi = 1e-12, 1e-3
        grid = np.geomspace(lo, hi, 40)
        found = None
        for s in grid:
            if chi2_at(sign * s) - c0 >= nsig ** 2 * scale:
                found = s
                break
        if found is None:
            out[sign] = None
            continue
        a, b = (grid[max(np.where(grid == found)[0][0] - 1, 0)], found)
        for _ in range(30):
            m = np.sqrt(a * b)
            if chi2_at(sign * m) - c0 >= nsig ** 2 * scale:
                b = m
            else:
                a = m
        out[sign] = float(b)
    return dict(plus=out[+1], minus=out[-1], scale=scale, chi2_0=c0)


def real_g(windows, mutate="none", inject_s=None, inject_fam="KJ", out=None, backend="dd"):
    res = {}
    for w in windows:
        x, y, sig = load_g(w)
        if mutate == "abs":
            y = np.abs(y)
        elif mutate == "inject":
            Dc0 = 3.04312
            y = y + inject_s * kink_col(inject_fam, x - Dc0) / kink_col(inject_fam, UREF[inject_fam])
        rec = dict(window=w, n=len(x))
        # misfit table of the u polynomial (reported, not a test)
        VAR[0] = "u"
        an_u = analyze_g(x, y, sig, "f64", "hat", fams=("S",))
        rec["u_poly_hatLOO"] = {str(k): v["loo"] for (f, k), v in an_u.items()}
        VAR[0] = "w"
        an_h = analyze_g(x, y, sig, backend, "hat")
        an_r = analyze_g(x, y, sig, backend, "refit")
        rec["resolved"] = bool(min(v["loo"] for (f, k), v in an_h.items() if f == "S") <= 10.0)
        rec["decide_refit"] = decide(an_r)
        rec["decide_hat"] = decide(an_h)
        rec["table"] = [{kk: vv for kk, vv in v.items() if kk != "coef"} for v in an_r.values()]
        rec["table_hat"] = [{kk: vv for kk, vv in v.items() if kk != "coef"} for v in an_h.values()]
        # D_c spread over the acceptable set (loo within a factor 2 of the best smooth, refit LOO)
        best = rec["decide_refit"]["S_loo"]
        acc = [v for v in an_r.values() if v["loo"] <= 2 * best]
        rec["Dc_best"] = rec["decide_refit"]["S_Dc"]
        rec["Dc_accept"] = dict(n=len(acc), min=min(v["Dc"] for v in acc), max=max(v["Dc"] for v in acc),
                                list=[(v["fam"], v["k"], v["Dc"], v["loo"]) for v in acc])
        # kink limits at the best smooth degree
        kb = rec["decide_refit"]["S_k"]
        sm = an_r[("S", kb)]
        rec["limits"] = {fam: kink_limit(x, y, sig, fam, kb, sm["Dc"], backend, True, chi2_min=sm["chi2"], n_par=sm["p"]) for fam in FAMS[1:]}
        res[str(w)] = rec
        print("window", w, "n", len(x), "resolved", rec["resolved"], "S_k", kb, "S_loo", best, "Dc", rec["Dc_best"],
              {f: (rec["decide_refit"][f]["det"], round(rec["decide_refit"][f]["ratio"], 3), round(rec["decide_refit"][f]["zb"], 2)) for f in FAMS[1:] if rec["decide_refit"][f]},
              flush=True)
    if out:
        json.dump(res, open(out, "w"), indent=1)
    return res


def real_delta(windows, errmodel, Dc, mutate="none", inject_s=None, inject_fam="KJ", out=None, backend="dd", dmin=0.0):
    res = {}
    for w in windows:
        x, y, sig = load_delta(w, errmodel, dmin)
        if mutate == "inject":
            y = y + inject_s * kink_col(inject_fam, x - Dc) / kink_col(inject_fam, UREF[inject_fam])
        rec = dict(window=w, n=len(x), errmodel=errmodel, Dc=Dc)
        VAR[0] = "u"
        an_u = analyze_delta(x, y, sig, Dc, "f64", fams=("S",))
        rec["u_poly_LOO"] = {str(k): v["loo"] for (f, k), v in an_u.items()}
        VAR[0] = "w"
        an = analyze_delta(x, y, sig, Dc, backend)
        rec["resolved"] = bool(min(v["loo"] for (f, k), v in an.items() if f == "S") <= 10.0)
        rec["decide"] = decide(an)
        rec["table"] = [{kk: vv for kk, vv in v.items() if kk != "coef"} for v in an.values()]
        kb = rec["decide"]["S_k"]
        sm = an[("S", kb)]
        rec["limits"] = {fam: kink_limit(x, y, sig, fam, kb, Dc, backend, False, chi2_min=sm["chi2"], n_par=sm["p"]) for fam in FAMS[1:]}
        res[str(w)] = rec
        print("window", w, "n", len(x), "resolved", rec["resolved"], "S_k", kb, "S_loo", rec["decide"]["S_loo"],
              {f: (rec["decide"][f]["det"], round(rec["decide"][f]["ratio"], 3), round(rec["decide"][f]["zb"], 2)) for f in FAMS[1:] if rec["decide"][f]},
              flush=True)
    if out:
        json.dump(res, open(out, "w"), indent=1)
    return res


if __name__ == "__main__" and True:
    _a = argparse.ArgumentParser()
    _a.add_argument("cmd")
    _a.add_argument("--windows", default="3.05,3.0625,3.075,3.1,3.125")
    _a.add_argument("--errmodel", default="C")
    _a.add_argument("--Dc", type=float, default=3.04312)
    _a.add_argument("--mutate", default="none")
    _a.add_argument("--inject_s", type=float, default=None)
    _a.add_argument("--inject_fam", default="KJ")
    _a.add_argument("--dmin", type=float, default=0.0)
    _a.add_argument("--out", default=None)
    _k, _ = _a.parse_known_args()
    if _k.cmd == "real_g":
        real_g([float(v) for v in _k.windows.split(",")], _k.mutate, _k.inject_s, _k.inject_fam, _k.out)
    elif _k.cmd == "real_delta":
        real_delta([float(v) for v in _k.windows.split(",")], _k.errmodel, _k.Dc, _k.mutate, _k.inject_s, _k.inject_fam, _k.out, dmin=_k.dmin)
