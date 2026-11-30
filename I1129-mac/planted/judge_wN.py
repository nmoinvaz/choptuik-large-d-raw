"""#1129, route (b), t5's measurement 1: the N-scaling of beta_N's loss in w (a -> infinity), judged by the rule of
../README.md (written before the D 2000 w runs).
    judge_wN.py CMP499.json CMP999.json [CMP1999.json] [--out=OUT.json]
    judge_wN.py --selftest [--mutate=tol]
CMP*.json: ampl.py cmp, 106 against 326 bits, w series, K = N. L(N) = log10(eps_N / 2^-106), eps_N = rel(N) the largest
over U, V, X, c, G; G, R, W from judge_qd.analyse; s_late = slope of log10 rel over orders N/2..N (reported).
Forms through N 499 and 999, each exact: log (alpha + beta log10 N), power (c N^p), line (L1 + beta (N - 499)).
Prediction at D 2e4, 1e5, 2.5e5, 1e6: log10 eps_qd = log10 2^-212 + L(N), N = (D - 2)/2; bar 2.3e-25 (L <= 39.18;
hp's qd at about 2^-209 gives L <= 38.27, reported). Per D: PASS if every kept form is at or under the bar, FAIL if
every kept form is above it, OPEN otherwise. D 4000 is due iff some D is OPEN with two points. With CMP1999, a form is
kept iff its two-point fit predicts L(1999) within TOL = 0.3 decades of the measurement, and kept forms are refitted by
least squares through the three points; no kept form: no verdict. Saturation (rel > 1e-3 at some order) makes L a lower
bound: only FAIL verdicts stand. Exit 0 always on data (verdicts printed); --selftest exits 0 iff the planted cases are
recovered, and --mutate=tol (TOL 30) must make it exit 1."""
import sys
import json
import math

sys.argv, ARGV = sys.argv[:1], sys.argv
import judge_qd  # noqa: E402

TOL = 30.0 if "--mutate=tol" in ARGV else 0.3
BAR = 2.3e-25
LQD = math.log10(BAR) - math.log10(2.0 ** -212)
LQD209 = math.log10(BAR) - math.log10(2.0 ** -209)
DS = (2e4, 1e5, 2.5e5, 1e6)
FORMS = ("log", "power", "line")


def fit(form, Ns, Ls):
    """least squares in the form's own linear coordinates (exact through two points); returns L(N) as a function"""
    if form == "log":
        xs, ys = [math.log10(n) for n in Ns], list(Ls)
    elif form == "power":
        if min(Ls) <= 0:
            return None
        xs, ys = [math.log(n) for n in Ns], [math.log(v) for v in Ls]
    else:
        xs, ys = list(Ns), list(Ls)
    xm, ym = sum(xs) / len(xs), sum(ys) / len(ys)
    b = sum((x - xm) * (y - ym) for x, y in zip(xs, ys)) / sum((x - xm) ** 2 for x in xs)
    a = ym - b * xm
    if form == "log":
        return lambda n: a + b * math.log10(n)
    if form == "power":
        return lambda n: math.exp(a + b * math.log(n))
    return lambda n: a + b * n


def judge(Ns, Ls, sat=False):
    kept = list(FORMS)
    pred1999 = {}
    if len(Ns) == 3:
        kept = []
        for f in FORMS:
            g = fit(f, Ns[:2], Ls[:2])
            pred1999[f] = None if g is None else g(Ns[2])
            if g is not None and abs(g(Ns[2]) - Ls[2]) <= TOL:
                kept.append(f)
    fits = {f: fit(f, Ns, Ls) for f in kept}
    fits = {f: g for f, g in fits.items() if g is not None}
    rows = []
    for D in DS:
        N = (D - 2) / 2
        Lp = {f: g(N) for f, g in fits.items()}
        if not Lp:
            v = "NO VERDICT"
        elif all(x <= LQD for x in Lp.values()):
            v = "PASS" if not sat else "NO VERDICT (saturated)"
        elif all(x > LQD for x in Lp.values()):
            v = "FAIL"
        else:
            v = "OPEN"
        rows.append(dict(D=D, N=N, L=Lp, log10_eps_qd={f: x + math.log10(2.0 ** -212) for f, x in Lp.items()},
                         verdict=v))
    return dict(kept=kept, pred1999=pred1999, rows=rows, d4000_due=(len(Ns) == 2 and any(r["verdict"] == "OPEN"
                                                                                      for r in rows)))


def selftest():
    ok = True
    cases = [("log", lambda n: 7 + 3 * math.log10(n / 499), {"log", "power"}, ["PASS"] * 4),
             ("line", lambda n: 7 + 0.004 * (n - 499), {"line"}, ["FAIL"] * 4),
             ("power", lambda n: 7 * (n / 499) ** 0.5, {"power"}, ["PASS", "FAIL", "FAIL", "FAIL"])]
    for name, Lf, want_kept, want_v in cases:
        Ns = [499, 999, 1999]
        r = judge(Ns, [Lf(n) for n in Ns])
        got_v = [x["verdict"] for x in r["rows"]]
        truth = ["PASS" if Lf((D - 2) / 2) <= LQD else "FAIL" for D in DS]
        good = set(r["kept"]) == want_kept and got_v == want_v == truth
        ok &= good
        print(f"planted {name}: kept {r['kept']} (want {sorted(want_kept)}), verdicts {got_v} (truth {truth}): "
              f"{'PASS' if good else 'FAIL'}")
    r2 = judge([499, 999], [7.0, 7.0 + 3 * math.log10(999 / 499)])
    good = r2["d4000_due"] and any(x["verdict"] == "OPEN" for x in r2["rows"])
    ok &= good
    print(f"two points of the planted log: D 4000 due {r2['d4000_due']}: {'PASS' if good else 'FAIL'}")
    print("selftest:", "PASS" if ok else "FAIL", f"(TOL {TOL})")
    return ok


def late_slope(cj):
    N = int(cj["K"])
    ks = list(range(N // 2, N + 1))
    ys = [math.log10(max(max(cj["rel"][nm][k] for nm in judge_qd.FIELDS), 1e-300)) for k in ks]
    xm, ym = sum(ks) / len(ks), sum(ys) / len(ys)
    return sum((x - xm) * (y - ym) for x, y in zip(ks, ys)) / sum((x - xm) ** 2 for x in ks)


def main():
    if "--selftest" in ARGV:
        sys.exit(0 if selftest() else 1)
    files = [x for x in ARGV[1:] if not x.startswith("--")]
    an, Ns, Ls, sat = [], [], [], False
    for f in files:
        cj = json.load(open(f))
        a = judge_qd.analyse(cj)
        assert a["bits"] == 106, f"{f}: bits {a['bits']}"
        L = math.log10(a["eps_N"] / 2.0 ** -106)
        sl = late_slope(cj)
        an.append(dict(file=f, N=a["N"], eps_N=a["eps_N"], L=L, G=a["G"], R=a["R"], W=a["W_runs"], sat=a["sat"],
                       s_late=sl))
        Ns.append(a["N"])
        Ls.append(L)
        sat |= a["sat"]
        print(f"{f}: N {a['N']}, eps_N {a['eps_N']:.3e}, L {L:.2f} decades (G {a['G']:.2f}, R {a['R']:.2f}, W "
              f"{a['W_runs']}){', SATURATED' if a['sat'] else ''}; s_late {sl:+.2e} decades/order over orders "
              f"{a['N'] // 2}..{a['N']}", flush=True)
    r = judge(Ns, Ls, sat)
    if r["pred1999"]:
        print("two-point predictions of L(1999): " + ", ".join(f"{f} {v:.2f}" for f, v in r["pred1999"].items()
                                                               if v is not None) + f"; kept (TOL {TOL}): {r['kept']}")
    print(f"bar: L <= {LQD:.2f} for qd at 2^-212 ({LQD209:.2f} at hp's 2^-209)")
    for x in r["rows"]:
        print(f"  D {x['D']:.3g} (N {x['N']:.0f}): " + ", ".join(f"{f} L {v:.2f}" for f, v in x["L"].items())
              + f": {x['verdict']}")
    print(f"D 4000 due: {r['d4000_due']}")
    o = next((x.split("=", 1)[1] for x in ARGV if x.startswith("--out=")), None)
    if o:
        json.dump(dict(runs=an, **{k: v for k, v in r.items()}), open(o, "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
