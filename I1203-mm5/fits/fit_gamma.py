#!/usr/bin/env python3
"""#1203 step 4: fits of gamma(eps), eps = D - 3, by a power law (PL) and by gamma0 + b eps^q (OFF). Rules: ../criteria_fits.md.

    python3 -I fit_gamma.py table  OUT.csv --grid=grid_gamma.csv --tau=gamma_tau_lowD.csv --lowd=delta_dd_lowD.csv [--mutate=gamma]
    python3 -I fit_gamma.py selftest
    python3 -I fit_gamma.py planted TABLE.csv OUT.json [--procs=2] [--draws=100] [--mutate=tau0|noneg]
    python3 -I fit_gamma.py real    TABLE.csv OUT.json [--planted=PLANTED.json] [--mutate=swap] [--compare=REAL.json]

table:   the nine points (gamma at the finer M' of each D) from the three CSVs, with the inputs' sha256 and the checks of
         ../criteria_fits.md; exits 1 when a check fails (--mutate=gamma adds 1e-9 to one gamma read: must fail).
selftest: PL and OFF recover exact synthetic laws (made-up numbers, not the planted truths): exits 1 on a miss.
planted: the planted truths T0 (A eps^p (1 + c eps)), T1 (gamma0 > 0), T2 (gamma0 < 0), each anchored at the real gamma of eps 0.044375
         and 0.3, with Gaussian noise sd 1e-7 and 1e-5, `draws` draws each; prints the verdict counts, wrong calls, power and the
         spread coverage; exits 1 when the pass rule fails.
real:    the real table, the 16 variants of each law, the verdict. Quotes a verdict only if --planted passed.
Spreads are ranges over the 16 fit choices: not enclosures, not standard errors."""
import csv
import hashlib
import json
import math
import os
import sys
from multiprocessing import Pool

import numpy as np
from scipy.optimize import least_squares, minimize_scalar

EMAX = (1.0, 0.5, 0.3, 0.2)
EMIN = (0.044375, 0.05)
SPACES = ("g", "lng")
QLO, QHI = 0.01, 5.0
TAU = 0.02
RES_BAR = 1.4e-6          # 100 x the largest resolution change in gamma (1.4e-8)
NPTS = 9
EXPECT_EPS = (0.044375, 0.05, 0.0625, 0.075, 0.1, 0.2, 0.3, 0.5, 1.0)
ANCHORS = (0.044375, 0.3)
SDS = (1e-7, 1e-5)
T0_C = (0.0, -0.1, -0.25)     # T0 curvature: the first two are at or below the data's, the last is a stress
T1_G0 = (0.03, 0.05, 0.10)
T2_G0 = (-0.03, -0.05)
POWER_BAR = 0.5

argv = sys.argv[1:]
pos = [a for a in argv if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
mut = opt.get("mutate", "")
if mut == "tau0":
    TAU = 0.0


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


# ---------------------------------------------------------------- fits
def _grid_q(f, lo=QLO, hi=QHI, n=600):
    """Global search of a 1-D objective on a log grid, then a bounded refinement around the best node."""
    qs = np.geomspace(lo, hi, n)
    v = np.array([f(q) for q in qs])
    i = int(np.argmin(v))
    a, b = qs[max(i - 1, 0)], qs[min(i + 1, n - 1)]
    r = minimize_scalar(f, bounds=(a, b), method="bounded", options={"xatol": 1e-13})
    q = r.x if r.fun <= v[i] else qs[i]
    return q, (i == 0 or i == n - 1)


def pl_fit(x, y, space):
    if space == "lng":
        p, lnA = np.polyfit(np.log(x), np.log(y), 1)
        A, atb = math.exp(lnA), False
    else:
        def f(p):
            xp = x ** p
            return float(y @ y - (y @ xp) ** 2 / (xp @ xp))
        p, atb = _grid_q(f)
        xp = x ** p
        A = float(y @ xp / (xp @ xp))
    res = y - A * x ** p
    return dict(A=A, p=float(p), at_bound=bool(atb), rms=float(np.sqrt(np.mean(res ** 2))), maxres=float(np.max(np.abs(res))))


def _off_lin(x, y, q):
    X = np.column_stack([np.ones_like(x), x ** q])
    c, *_ = np.linalg.lstsq(X, y, rcond=None)
    return c, y - X @ c


def off_fit(x, y, space):
    if space == "g":
        def f(q):
            return float(np.sum(_off_lin(x, y, q)[1] ** 2))
        q, atb = _grid_q(f)
        (g0, b), res = _off_lin(x, y, q)
        return dict(gamma0=float(g0), b=float(b), q=float(q), at_bound=bool(atb), rms=float(np.sqrt(np.mean(res ** 2))),
                    maxres=float(np.max(np.abs(res))))
    ly = np.log(y)

    def fun(t):
        m = t[0] + math.exp(t[1]) * x ** t[2]
        if np.any(m <= 0):
            return np.full(len(x), 1e3)
        return ly - np.log(m)
    best = None
    for q0 in (0.1, 0.25, 0.5, 1.0, 2.0):
        for g00 in (-0.1, -0.03, 0.0, 0.03, 0.1):
            xq = x ** q0
            b0 = float((y - g00) @ xq / (xq @ xq))
            if b0 <= 0:
                continue
            try:
                r = least_squares(fun, [g00, math.log(b0), q0], bounds=([-1, -20, QLO], [1, 5, QHI]), xtol=1e-14, ftol=1e-14,
                                  gtol=1e-14, max_nfev=300)
            except Exception:
                continue
            if best is None or r.cost < best.cost:
                best = r
    if best is None:
        return dict(gamma0=float("nan"), b=float("nan"), q=float("nan"), at_bound=True, rms=float("nan"), maxres=float("nan"))
    g0, lb, q = best.x
    res = y - (g0 + math.exp(lb) * x ** q)
    atb = q < QLO * 1.1 or q > QHI * 0.99 or abs(g0) > 0.99
    return dict(gamma0=float(g0), b=float(math.exp(lb)), q=float(q), at_bound=bool(atb), rms=float(np.sqrt(np.mean(res ** 2))),
                maxres=float(np.max(np.abs(res))))


def variants():
    return [(s, em, en) for s in SPACES for em in EMAX for en in EMIN]


def all_fits(eps, gam):
    """PL and OFF over the 16 variants of the criteria: space x eps_max x eps_min, at least 5 points."""
    out = dict(pl=[], off=[])
    for s, em, en in variants():
        k = (eps >= en - 1e-12) & (eps <= em + 1e-12)
        x, y = eps[k], gam[k]
        meta = dict(space=s, emax=em, emin=en, n=int(k.sum()))
        assert k.sum() >= 5, meta
        out["pl"].append({**meta, **pl_fit(x, y, s)})
        out["off"].append({**meta, **off_fit(x, y, s)})
    return out


def counted(v):
    """True when the law describes its window: max gamma-residual at most RES_BAR. Reported only; the verdict uses every variant."""
    return bool(math.isfinite(v["maxres"]) and v["maxres"] <= RES_BAR)


def verdict(off, tau=None, noneg=False):
    """ZERO / POSITIVE / NEGATIVE / OPEN from the gamma0 of the 16 OFF variants (criteria: section 3)."""
    tau = TAU if tau is None else tau
    g = [v["gamma0"] for v in off]
    lo, hi = min(g), max(g)
    if any(v["at_bound"] or not math.isfinite(v["gamma0"]) for v in off):
        return "OPEN", lo, hi, "a variant sits at a bound or did not converge"
    if lo >= -tau and hi <= tau:
        return "ZERO", lo, hi, ""
    if lo >= tau:
        return "POSITIVE", lo, hi, ""
    if hi <= -tau:
        return ("ZERO" if noneg else "NEGATIVE"), lo, hi, ""
    return "OPEN", lo, hi, ""


# ---------------------------------------------------------------- planted truths
def truths(g1, g2, e1=ANCHORS[0], e2=ANCHORS[1]):
    """Each truth passes through (e1, g1) and (e2, g2): the real gamma at eps 0.044375 and 0.3."""
    T = []
    for c in T0_C:
        p = (math.log(g2 / g1) - math.log((1 + c * e2) / (1 + c * e1))) / math.log(e2 / e1)
        A = g1 / (e1 ** p * (1 + c * e1))
        T.append(dict(name=f"T0_c{c:g}", cls="T0", want="ZERO", p=p, c=c, f=lambda e, A=A, p=p, c=c: A * e ** p * (1 + c * e)))
    for kind, lst in (("T1", T1_G0), ("T2", T2_G0)):
        for g0 in lst:
            q = math.log((g2 - g0) / (g1 - g0)) / math.log(e2 / e1)
            b = (g1 - g0) / e1 ** q
            T.append(dict(name=f"{kind}_g{g0:g}", cls=kind, want="POSITIVE" if kind == "T1" else "NEGATIVE", q=q, g0=g0,
                          f=lambda e, g0=g0, b=b, q=q: g0 + b * e ** q))
    return T


def wrong_calls(cls):
    return {"T0": ("POSITIVE", "NEGATIVE"), "T1": ("ZERO", "NEGATIVE"), "T2": ("ZERO", "POSITIVE")}[cls]


def cell(args):
    ti, si, eps, g1, g2, draws, tau, noneg = args
    t = truths(g1, g2)[ti]
    sd = SDS[si]
    rng = np.random.default_rng(np.random.SeedSequence([20261206, ti, si]))
    base = np.array([t["f"](e) for e in eps])
    cnt = dict(ZERO=0, POSITIVE=0, NEGATIVE=0, OPEN=0)
    cov_p, cov_q, n_cov = 0, 0, 0
    g0s = []
    for _ in range(draws):
        y = base + rng.normal(0, sd, len(eps))
        f = all_fits(eps, y)
        v, lo, hi, why = verdict(f["off"], tau, noneg)
        cnt[v] += 1
        if math.isfinite(lo):
            g0s.append((lo, hi))
        pp = [x["p"] for x in f["pl"] if math.isfinite(x["p"])]
        qq = [x["q"] for x in f["off"] if math.isfinite(x["q"])]
        if t["cls"] == "T0" and pp:
            n_cov += 1
            cov_p += min(pp) <= t["p"] <= max(pp)
        elif t["cls"] != "T0" and qq:
            n_cov += 1
            cov_q += min(qq) <= t["q"] <= max(qq)
    wc = sum(cnt[k] for k in wrong_calls(t["cls"]))
    return dict(name=t["name"], cls=t["cls"], want=t["want"], sd=sd, draws=draws, counts=cnt, wrong=wc, power=cnt[t["want"]] / draws,
                cover_p=cov_p / n_cov if t["cls"] == "T0" and n_cov else None, cover_q=cov_q / n_cov if t["cls"] != "T0" and n_cov else None,
                n_cov=n_cov,
                gamma0_range_median=[float(np.median([a for a, _ in g0s])), float(np.median([b for _, b in g0s]))] if g0s else [float("nan")] * 2,
                truth={k: v for k, v in t.items() if k in ("p", "q", "c", "g0")})


# ---------------------------------------------------------------- table
def read_table(p):
    rows = [r for r in csv.DictReader(open(p)) if not r["eps"].startswith("#")]     # `table` appends '#sha256' rows
    eps = np.array([float(r["eps"]) for r in rows])
    if len(eps) != len(EXPECT_EPS) or np.max(abs(eps - np.array(EXPECT_EPS))) > 1e-12:
        sys.exit(f"read_table {p}: eps {eps.tolist()} are not the nine of the criteria {list(EXPECT_EPS)}")
    return eps, np.array([float(r["gamma"]) for r in rows]), rows


def cmd_table():
    out = pos[1]
    grid, tau_csv, lowd = opt["grid"], opt["tau"], opt["lowd"]
    rows, bad = [], []
    G = list(csv.DictReader(open(grid)))
    for D in (3.05, 3.0625, 3.075, 3.1, 3.2, 3.3):
        r = [x for x in G if abs(float(x["D"]) - D) < 1e-12 and x["Mprime"] == "128"]
        if len(r) != 1:
            bad.append(f"grid has {len(r)} M' 128 rows at D {D}")
            continue
        r = r[0]
        rows.append(dict(D=D, Mprime=128, gamma=float(r["gamma"]), lam=float(r["lam"]), change=r["gamma_change"],
                         source=os.path.basename(grid) + ":" + r["source"]))
    T = list(csv.DictReader(open(tau_csv)))
    r = [x for x in T if abs(float(x["D"]) - 3.044375) < 1e-12 and x["Mp"] == "160"]
    if len(r) != 1:
        bad.append("gamma_tau_lowD has no unique D 3.044375 M' 160 row")
    else:
        r = r[0]
        rows.append(dict(D=3.044375, Mprime=160, gamma=float(r["gamma"]), lam=float(r["lam"]), change=r["gamma_change_from_lower_Mp"],
                         source=os.path.basename(tau_csv) + ":" + r["source"]))
    L = list(csv.DictReader(open(lowd)))
    for D in (3.5, 4.0):
        c = [x for x in L if abs(float(x["D"]) - D) < 1e-12 and x["status"] == "clean" and x["gamma"] != ""]
        if not c:
            bad.append(f"delta_dd_lowD has no clean gamma at D {D}")
            continue
        fin = max(c, key=lambda x: int(x["M"]))
        lower = [x for x in c if int(x["M"]) < int(fin["M"])]
        low = max(lower, key=lambda x: int(x["M"])) if lower else None
        ch = float(fin["gamma"]) - float(low["gamma"]) if low else float("nan")
        rows.append(dict(D=D, Mprime=int(fin["M"]), gamma=float(fin["gamma"]), lam=None, change=repr(ch),
                         source=os.path.basename(lowd) + ":" + fin["source"]))
    rows.sort(key=lambda r: r["D"])
    if mut == "gamma":
        rows[3]["gamma"] += 1e-9
    for r in rows:
        if r["lam"] is not None and abs(r["gamma"] * r["lam"] - 1) > 1e-15:
            bad.append(f"D {r['D']}: gamma != 1/lam to 1e-15 ({r['gamma'] * r['lam'] - 1:.2e})")
    eps = tuple(round(r["D"] - 3, 9) for r in rows)
    if len(rows) != NPTS or any(abs(a - b) > 1e-9 for a, b in zip(eps, EXPECT_EPS)):
        bad.append(f"eps {eps} != {EXPECT_EPS}")
    ch = [abs(float(r["change"])) for r in rows if r["change"] not in ("", "nan") and math.isfinite(float(r["change"]))]
    if ch and max(ch) > 1e-7:
        bad.append(f"a resolution change {max(ch):.2e} above 1e-7")
    for b in bad:
        print("FAIL", b)
    if bad:
        sys.exit(1)
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["eps", "gamma", "D", "Mprime", "gamma_change_to_lower_Mprime", "source"])
        for r in rows:
            w.writerow([repr(round(r["D"] - 3, 9)), repr(r["gamma"]), r["D"], r["Mprime"], r["change"], r["source"]])
        w.writerow([])
        for k, p in (("grid", grid), ("tau", tau_csv), ("lowd", lowd)):
            w.writerow(["#sha256", k, sha(p)])
    print(f"table: {len(rows)} points, max resolution change {max(ch):.2e}; inputs sha256:", *(sha(p)[:12] for p in (grid, tau_csv, lowd)))
    for r in rows:
        print(f"  eps {r['D'] - 3:.6f}  gamma {r['gamma']:.15f}  M' {r['Mprime']}  change {r['change']}")


# ---------------------------------------------------------------- commands
def cmd_selftest():
    x = np.array(EXPECT_EPS)
    bad = []
    for name, y, want in (("PL", 0.4 * x ** 0.3, dict(p=0.3, A=0.4)), ("OFF", 0.07 + 0.3 * x ** 0.5, dict(q=0.5, gamma0=0.07, b=0.3))):
        for s in SPACES:
            f = (pl_fit if name == "PL" else off_fit)(x, y, s)
            for k, v in want.items():
                if abs(f[k] - v) > 1e-7:
                    bad.append(f"{name} {s} {k} {f[k]} != {v}")
    f = all_fits(x, 0.4 * x ** 0.3)
    v = verdict(f["off"])[0]
    if v != "ZERO":
        bad.append(f"exact power law gives {v}, not ZERO")
    v = verdict(all_fits(x, 0.07 + 0.3 * x ** 0.5)["off"])[0]
    if v != "POSITIVE":
        bad.append(f"exact gamma0 = 0.07 gives {v}, not POSITIVE")
    v = verdict(all_fits(x, -0.07 + 0.5 * x ** 0.3)["off"], noneg=(mut == "noneg"))[0]
    if v != "NEGATIVE":
        bad.append(f"exact gamma0 = -0.07 gives {v}, not NEGATIVE")
    for b in bad:
        print("FAIL", b)
    print("selftest:", "FAIL" if bad else "ok")
    sys.exit(1 if bad else 0)


def cmd_planted():
    eps, gam, _ = read_table(pos[1])
    g1 = float(gam[np.argmin(abs(eps - ANCHORS[0]))])
    g2 = float(gam[np.argmin(abs(eps - ANCHORS[1]))])
    draws = int(opt.get("draws", 100))
    jobs = [(ti, si, eps, g1, g2, draws, TAU, mut == "noneg") for ti in range(len(truths(g1, g2))) for si in range(len(SDS))]
    with Pool(int(opt.get("procs", 2))) as P:
        cells = P.map(cell, jobs, chunksize=1)
    print(f"planted truths, tau {TAU}, mutate '{mut or '-'}', draws {draws}; anchors gamma({ANCHORS[0]}) {g1:.10f}, gamma({ANCHORS[1]}) {g2:.10f}")
    print("truth        sd     ZERO POS NEG OPEN | wrong  power | coverage of true p / q | median gamma0 range")
    fail_wrong, power = [], {}
    for c in cells:
        n = c["counts"]
        cov = c["cover_p"] if c["cls"] == "T0" else c["cover_q"]
        cov = float("nan") if cov is None else cov
        print(f"{c['name']:13s}{c['sd']:6.0e} {n['ZERO']:5d}{n['POSITIVE']:4d}{n['NEGATIVE']:4d}{n['OPEN']:5d} | {c['wrong']:5d} {c['power']:6.2f} | {cov:.2f} (of {c['n_cov']}) | "
              f"[{c['gamma0_range_median'][0]:+.4f}, {c['gamma0_range_median'][1]:+.4f}]")
        if c["sd"] == SDS[0]:
            if c["wrong"] > 0:
                fail_wrong.append((c["name"], c["wrong"]))
            if c["name"] != "T0_c-0.25":
                power.setdefault(c["want"], []).append((c["name"], c["power"]))
    ok_cls = {k: all(p >= POWER_BAR for _, p in v) for k, v in power.items()}
    print("\nwrong calls at sd 1e-7:", "none" if not fail_wrong else fail_wrong)
    print("power (>= 0.5 on every truth of the class at sd 1e-7, T0 c -0.25 excluded):", ok_cls)
    passed = not fail_wrong
    print("PASS RULE (no wrong call at sd 1e-7):", "PASS" if passed else "FAIL")
    json.dump(dict(tau=TAU, mutate=mut, draws=draws, cells=cells, wrong_at_sd1em7=fail_wrong, quotable=ok_cls, passed=passed),
              open(pos[2], "w"), indent=1)
    sys.exit(0 if passed else 1)


def cmd_real():
    if "planted" not in opt:
        sys.exit("real: --planted=PLANTED.json is required (the planted truths run before the real data)")
    eps, gam, rows = read_table(pos[1])
    if mut == "swap":
        i, j = [int(np.argmin(abs(eps - e))) for e in (0.1, 0.2)]
        gam = gam.copy()
        gam[i], gam[j] = gam[j], gam[i]
    f = all_fits(eps, gam)
    v, lo, hi, why = verdict(f["off"])
    print(f"real table: {len(eps)} points; mutate '{mut or '-'}'; tau {TAU}")
    print("PL (gamma = A eps^p):")
    for s in SPACES:
        pp = [x for x in f["pl"] if x["space"] == s]
        print(f"  {s:3s}: p in [{min(x['p'] for x in pp):.4f}, {max(x['p'] for x in pp):.4f}]; max residual over windows "
              f"{min(x['maxres'] for x in pp):.2e} to {max(x['maxres'] for x in pp):.2e}")
    print("OFF (gamma = gamma0 + b eps^q):")
    for s in SPACES:
        oo = [x for x in f["off"] if x["space"] == s]
        print(f"  {s:3s}: gamma0 in [{min(x['gamma0'] for x in oo):+.4f}, {max(x['gamma0'] for x in oo):+.4f}]  q in [{min(x['q'] for x in oo):.4f}, "
              f"{max(x['q'] for x in oo):.4f}]; max residual {min(x['maxres'] for x in oo):.2e} to {max(x['maxres'] for x in oo):.2e}; at a bound: "
              f"{sum(x['at_bound'] for x in oo)}")
    print("per variant (space emax emin n | PL p maxres | OFF gamma0 q maxres):")
    for a, b in zip(f["pl"], f["off"]):
        print(f"  {a['space']:3s} {a['emax']:3.1f} {a['emin']:.6f} {a['n']} | {a['p']:.4f} {a['maxres']:.2e} | {b['gamma0']:+.4f} {b['q']:.4f} {b['maxres']:.2e}"
              + (" AT-BOUND" if b["at_bound"] else ""))
    descr = {law: [bool(counted(x)) for x in f[law]] for law in ("pl", "off")}
    print(f"a law describes a window if its max residual <= {RES_BAR:.1e}: PL {sum(descr['pl'])} of 16 windows, OFF {sum(descr['off'])} of 16")
    for lab, sel in (("all 16 windows", lambda x: True), ("the windows each law describes", counted)):
        pp = [x["p"] for x in f["pl"] if sel(x)]
        qq = [x["q"] for x in f["off"] if sel(x)]
        print(f"exponents over {lab} (a spread over fit choices, not an enclosure, not a standard error): PL p "
              + (f"[{min(pp):.4f}, {max(pp):.4f}]" if pp else "none") + "; OFF q " + (f"[{min(qq):.4f}, {max(qq):.4f}]" if qq else "none"))
    quotable = None
    if "planted" in opt:
        pj = json.load(open(opt["planted"]))
        quotable = pj["passed"] and pj["quotable"].get(v, v == "OPEN")
        print(f"planted: passed {pj['passed']}, classes quotable {pj['quotable']}")
    print(f"verdict on gamma0 (OFF, 16 variants): {v}  [lo {lo:+.4f}, hi {hi:+.4f}] {why}")
    if "planted" in opt and not quotable and v != "OPEN":
        print(f"  not quotable: the planted truths did not support the call {v}; report OPEN")
    json.dump(dict(mutate=mut, tau=TAU, verdict=v, lo=lo, hi=hi, quotable=quotable, fits=f, desc=descr,
                   maxres_off_widest=[x["maxres"] for x in f["off"] if x["emax"] == 1.0 and x["emin"] == 0.044375]),
              open(pos[2], "w"), indent=1)
    if mut == "swap":
        if "compare" not in opt:
            sys.exit("swap: --compare=REAL.json (the unmutated real run) is required")
        ref = json.load(open(opt["compare"]))
        r0 = max(ref["maxres_off_widest"])
        r1 = max(x["maxres"] for x in f["off"] if x["emax"] == 1.0 and x["emin"] == 0.044375)
        d0, d1 = sum(ref["desc"]["off"]), sum(descr["off"])
        print(f"swap check: widest-window OFF max residual {r1:.2e} against the real run's {r0:.2e} (ratio {r1 / r0:.1f}); "
              f"windows OFF describes {d1} against {d0}")
        if r1 >= 10 * r0 or d1 < d0:
            print("swap detected: the control fired")
            sys.exit(1)
        print("swap NOT detected: the control did not fire (reported as such, not as a pass)")


if __name__ == "__main__":
    cmd = pos[0] if pos else ""
    {"table": cmd_table, "selftest": cmd_selftest, "planted": cmd_planted, "real": cmd_real}.get(cmd, lambda: sys.exit(__doc__))()
