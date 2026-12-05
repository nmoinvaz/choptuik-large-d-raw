"""Predict each top harmonic's Delta shift at a far point from the lower far points (#1223).

    python3 -I predict.py planted [--mutate=sign|wrong]
    python3 -I predict.py hindcast SHIFTS.csv [--mutate=drop_last] [--bar=2.1e-25]
    python3 -I predict.py predict  SHIFTS.csv [--bar=2.1e-25]

SHIFTS.csv is shifts.py's output. The pass rules are in PASS_RULES.md (written first); this file implements them and
changes none. Fit choices F1..F6 are defined there. A "table" is {D: {n: shift}}.
"""
import csv
import math
import statistics
import sys
from fractions import Fraction

import numpy as np

HARMS = (15, 17, 19, 21, 23)
NODES = (4628, 5555, 6666, 8000)
BAR = 2.1e-25
THETA_FRAC = 0.01
CHOICES = ("F1", "F2", "F3", "F4", "F5", "F6")
NAMES = dict(F1="pl_all", F2="pl_last2", F3="node_all", F4="node_last", F5="ratio_chain", F6="floor_max")


def w_node(D):
    """Node polynomial of the patch's interpolation error, x = 1/(D-2), exact in Fraction."""
    x = Fraction(1) / (Fraction(D) - 2)
    out = Fraction(1)
    for Dj in NODES:
        out *= x - Fraction(1) / (Fraction(Dj) - 2)
    return float(out)


def sgn(x):
    return -1.0 if x < 0 else 1.0


def pl_fit(pts):
    """ln|s| = a + p ln D through pts [(D, s)] (least squares; exact for two); returns f(D) -> |s| or None."""
    pts = [(D, s) for D, s in pts if s != 0]
    if len(pts) < 2:
        return None
    x = np.array([math.log(D) for D, _ in pts])
    y = np.array([math.log(abs(s)) for _, s in pts])
    if len(pts) == 2:
        p = (y[1] - y[0]) / (x[1] - x[0])
        a = y[0] - p * x[0]
    else:
        p, a = np.polyfit(x, y, 1)
    return lambda D: math.exp(a + p * math.log(D))


def series(train, n):
    """[(D, s)] of harmonic n over the training D, ascending."""
    return sorted((D, t[n]) for D, t in train.items() if n in t)


def predict(train, Dstar):
    """{choice: {n: signed shift or None}} at Dstar from table train, for n in HARMS."""
    out = {c: {} for c in CHOICES}
    sign = {}
    for n in HARMS:
        sr = series(train, n)
        sign[n] = sgn(sr[-1][1]) if sr else 1.0
        # F1, F2
        f = pl_fit(sr)
        out["F1"][n] = sign[n] * f(Dstar) if f else None
        f2 = pl_fit(sr[-2:])
        out["F2"][n] = sign[n] * f2(Dstar) if f2 else None
        # F3, F4
        if sr:
            ws = [w_node(D) for D, _ in sr]
            A = sum(s * wi for (_, s), wi in zip(sr, ws)) / sum(wi * wi for wi in ws)
            out["F3"][n] = A * w_node(Dstar)
            out["F4"][n] = sr[-1][1] / ws[-1] * w_node(Dstar)
        else:
            out["F3"][n] = out["F4"][n] = None
    # F5: s_15 from F1, then the fall per two harmonics, a power law in D
    prev = out["F1"][15]
    out["F5"][15] = prev
    for n in HARMS[1:]:
        rho = [(D, abs(t[n] / t[n - 2])) for D, t in sorted(train.items()) if n in t and n - 2 in t and t[n - 2] != 0 and t[n] != 0]
        if prev is None or not rho:
            out["F5"][n] = None
            prev = None
            continue
        if len(rho) == 1:
            r_star = rho[0][1]
        else:
            r_star = pl_fit(rho)(Dstar)
        prev = sign[n] * r_star * abs(prev)
        out["F5"][n] = prev
    # F6: late harmonics' floor at the largest training D that has any of them
    late = [n for n in HARMS if n >= 19]
    have = sorted({D for D, t in train.items() if any(m in t for m in late)})
    if have:
        top = max(abs(train[have[-1]][m]) for m in late if m in train[have[-1]])
        for n in late:
            out["F6"][n] = sign[n] * top
    for n in HARMS:
        out["F6"].setdefault(n, None)
    return out


def central(pred, n):
    """Median over the defined choices of |s| (in log), signed by F1's sign (the largest training D's sign)."""
    vals = [pred[c][n] for c in CHOICES if pred[c].get(n) not in (None, 0)]
    if not vals:
        return None
    ref = next((pred[c][n] for c in ("F1", "F3") if pred[c].get(n)), vals[0])
    mag = math.exp(statistics.median(math.log(abs(v)) for v in vals))
    return sgn(ref) * mag


def n_star(shifts_by_n, theta):
    """First n whose |s| < theta (None if there is none)."""
    for n in HARMS:
        v = shifts_by_n.get(n)
        if v is not None and abs(v) < theta:
            return n
    return None


def omitted_ok(n_st, actual, theta):
    """Every harmonic m >= n_st with a measured shift must have |s| < theta."""
    if n_st is None:
        return True, []
    bad = [m for m in HARMS if m >= n_st and m in actual and abs(actual[m]) >= theta]
    return not bad, bad


def verdicts(pred, actual, bar):
    theta = THETA_FRAC * bar
    cen = {n: central(pred, n) for n in HARMS if n in actual}
    miss = {n: abs(cen[n] - actual[n]) / bar for n in cen if cen[n] is not None}
    v1_bad = [n for n in miss if miss[n] >= THETA_FRAC]
    nst = n_star(cen, theta)
    v2_ok, v2_bad = omitted_ok(nst, actual, theta)
    per_choice = {}
    for c in CHOICES:
        pc = {n: pred[c].get(n) for n in HARMS if n in actual}
        ns = n_star(pc, theta)
        ok, bad = omitted_ok(ns, actual, theta)
        per_choice[c] = (ns, ok, bad)
    safe = (not v1_bad) and v2_ok
    return dict(cen=cen, miss=miss, v1_bad=v1_bad, nstar=nst, v2_ok=v2_ok, v2_bad=v2_bad, per_choice=per_choice, safe=safe)


def fmt(v):
    return "      -     " if v is None else f"{v: .3e}"


def print_pred_table(pred, actual, bar, title):
    print(f"\n{title}  (bar B = {bar:.4g}, theta = 0.01 B = {THETA_FRAC * bar:.3g}; shift in Delta units, miss in units of B)")
    print(f"{'n':>3} {'actual':>12} | " + " ".join(f"{c + ':' + NAMES[c]:>20}" for c in CHOICES) + f" | {'central':>12}")
    for n in HARMS:
        act = actual.get(n)
        cen = central(pred, n)
        row = f"{n:>3} {fmt(act):>12} | " + " ".join(f"{fmt(pred[c].get(n)):>20}" for c in CHOICES) + f" | {fmt(cen):>12}"
        print(row)
    if actual:
        print("miss / B (signed difference):")
        for n in HARMS:
            if n in actual:
                row = f"{n:>3} {'':>12} | " + " ".join(
                    f"{('-' if pred[c].get(n) is None else format(abs(pred[c][n] - actual[n]) / bar, '.3e')):>20}" for c in CHOICES)
                cen = central(pred, n)
                row += f" | {('-' if cen is None else format(abs(cen - actual[n]) / bar, '.3e')):>12}"
                print(row)


def load_table(path):
    t = {}
    with open(path) as fh:
        for r in csv.DictReader(fh):
            n = int(r["harm"])
            if n in HARMS and r["outcome"] in ("released", "floor"):
                t.setdefault(int(r["D"]), {})[n] = float(r["shift"])
    return t


# ------------------------------------------------------------------ planted truth

REAL_MASK = {10000: HARMS, 20000: HARMS, 32000: (15, 17), 50000: HARMS, 100000: HARMS}


def truth_P1(D, n, r=0.03, C=-7e-25, D0=50000, p0=1.2, q=0.1):
    j = (n - 15) / 2
    return C * r ** j * (D / D0) ** (p0 + q * j)


def truth_P2(D, n, r=0.03, C=-7e-25, D0=50000):
    return C * r ** ((n - 15) / 2) * w_node(D) / w_node(D0)


def truth_P3(D, n):
    if n <= 17:
        return truth_P1(D, n)
    return 3e-30 * (-1.0) ** ((n - 19) // 2)


def make_table(truth, Ds, mask=REAL_MASK):
    return {D: {n: truth(D, n) for n in mask[D]} for D in Ds}


MATCH = dict(P1=("F1", "F2", "F5"), P2=("F3", "F4"), P3=("F1", "F2", "F5", "F6"))


def matches(name, c, n):
    if name == "P3":
        return c == "F6" if n >= 19 else c in ("F1", "F2", "F5")
    return c in MATCH[name]


def closed_stop(truth, Dstar, theta):
    for n in HARMS:
        if abs(truth(Dstar, n)) < theta:
            return n
    return None


def run_planted(mutate=""):
    ok_all = True
    lines = []

    def check(label, ok, detail=""):
        nonlocal ok_all
        ok_all &= bool(ok)
        print(f"{'PASS' if ok else 'FAIL'}  {label}  {detail}")

    theta = THETA_FRAC * BAR
    truths = dict(P1=truth_P1, P2=truth_P2, P3=truth_P3)
    for name, tr in truths.items():
        for train_D, Dstar in (((10000, 20000, 32000), 50000), ((10000, 20000, 32000, 50000), 100000)):
            train = make_table(tr, train_D)
            if mutate == "sign" and name == "P1":
                train[20000][17] = -train[20000][17]
            # added after the pre-registered `sign` control was seen not to fire (the |s| fits ignore a sign off the last D)
            if mutate == "sign_last" and name == "P1":
                train[train_D[-1]][17] = -train[train_D[-1]][17]
            if mutate == "sign_p2" and name == "P2":
                train[20000][17] = -train[20000][17]
            pred = predict(train, Dstar)
            worst = 0.0
            for c in CHOICES:
                for n in HARMS:
                    if matches(name, c, n) and pred[c].get(n) is not None:
                        t = tr(Dstar, n) * (1.01 if (mutate == "wrong" and name == "P1" and n == 17) else 1.0)
                        worst = max(worst, abs(pred[c][n] / t - 1))
            check(f"{name} noise-free recovery, train D {train_D[-1]} -> D {Dstar}: matching choices, worst relative error {worst:.2e}", worst <= 1e-9)
            # stop harmonic against the closed form
            for c in CHOICES:
                if name != "P3" and c not in MATCH[name]:
                    continue
                if name == "P3" and c not in ("F1", "F2", "F5", "F6"):
                    continue
                pc = {n: pred[c].get(n) for n in HARMS}
                if name == "P3":
                    # F6 is defined only for n >= 19; take the choice that is exact at each n
                    pc = {n: (pred["F6"][n] if n >= 19 else pred["F1"][n]) for n in HARMS}
                    if c != "F6":
                        continue
                ns = n_star(pc, theta)
                cs = closed_stop(tr, Dstar, theta)
                check(f"{name} stop harmonic, {c} at D {Dstar}: {ns} against the closed form {cs}", ns == cs)
    # stop harmonics that differ: the fall per two harmonics r moves the closed-form stop (None: no stop through h23)
    seen = set()
    for name, mk in (("P1", lambda r: (lambda D, n: truth_P1(D, n, r=r))), ("P2", lambda r: (lambda D, n: truth_P2(D, n, r=r)))):
        for r in (0.3, 0.1, 0.03, 0.004, 1e-4):
            tr = mk(r)
            for train_D, Dstar in (((10000, 20000, 32000), 50000), ((10000, 20000, 32000, 50000), 100000)):
                pred = predict(make_table(tr, train_D), Dstar)
                cs = closed_stop(tr, Dstar, theta)
                for c in MATCH[name]:
                    ns = n_star({n: pred[c].get(n) for n in HARMS}, theta)
                    seen.add(cs)
                    check(f"{name} r={r:g} stop harmonic, {c} at D {Dstar}: {ns} against the closed form {cs}", ns == cs)
    check(f"the planted stops are not all the same harmonic: closed forms seen {sorted(seen, key=lambda v: (v is None, v))}", len(seen) >= 3)
    # noise
    rng = np.random.default_rng(20261205)
    for name in ("P1", "P2"):
        tr = truths[name]
        train_D = (10000, 20000, 32000, 50000)
        base = make_table(tr, train_D)
        errs = {}
        for _ in range(200):
            noisy = {D: {n: s * math.exp(0.03 * rng.standard_normal()) for n, s in t.items()} for D, t in base.items()}
            pred = predict(noisy, 100000)
            for c in MATCH[name]:
                for n in HARMS:
                    if pred[c].get(n) is not None:
                        errs.setdefault((c, n), []).append(abs(pred[c][n] / tr(100000, n) - 1))
        p90 = {k: float(np.percentile(v, 90)) for k, v in errs.items()}
        worst = max(p90.values())
        wk = max(p90, key=p90.get)
        check(f"{name} noise 3% (200 seeds): 90th percentile of |pred/truth - 1| at D 100000, worst over matching choices and n = {worst:.3f} at {wk}", worst <= 0.30)
    # P4: an anomalous s_19 at the held-out D only; P5: fast decay. Same hindcast code as the real run.
    train_D, Dstar = (10000, 20000, 32000), 50000
    train = make_table(truth_P1, train_D)
    act = {n: truth_P1(Dstar, n) for n in HARMS}
    act4 = dict(act)
    act4[19] = -0.2 * BAR
    pred = predict(train, Dstar)
    v4 = verdicts(pred, act4, BAR)
    check(f"P4 (anomalous s_19 = -0.2 B at the held-out D) reads NOT SAFE: safe={v4['safe']}, V2 omitted failing {v4['v2_bad']}", not v4["safe"])
    tr5 = lambda D, n: truth_P1(D, n, r=1e-4)
    train5 = make_table(tr5, train_D)
    act5 = {n: tr5(Dstar, n) for n in HARMS}
    pred5 = predict(train5, Dstar)
    v5 = verdicts(pred5, act5, BAR)
    check(f"P5 (fast decay, r = 1e-4) reads SAFE: safe={v5['safe']}, n* = {v5['nstar']}", v5["safe"] and v5["nstar"] == closed_stop(tr5, Dstar, theta))
    print(f"\nplanted: {'all PASS' if ok_all else 'at least one FAIL'}  (mutate={mutate or 'none'})")
    return 0 if ok_all else 1


# ------------------------------------------------------------------ real data

def run_hindcast(path, mutate="", bar=BAR):
    tab = load_table(path)
    train = {D: dict(t) for D, t in tab.items() if D in (10000, 20000, 32000)}
    if mutate == "drop_last":
        base = predict(train, 50000)
        train.pop(32000)
        cut = predict(train, 50000)
        a, b = central(base, 15), central(cut, 15)
        chg = abs(b / a - 1)
        print(f"drop_last: central h15 at D 50000 {a:.4e} -> {b:.4e} without D 32000, change {chg:.3%}")
        ok = chg > 0.01
        print(("PASS" if ok else "FAIL") + "  the check is sensitive to its last point (change > 1%)")
        return 0 if ok else 1
    actual = tab[50000]
    pred = predict(train, 50000)
    print_pred_table(pred, actual, bar, "HINDCAST D 50000 from D 10000, 20000, 32000")
    v = verdicts(pred, actual, bar)
    theta = THETA_FRAC * bar
    print(f"\nV1 (central miss < 0.01 B for every n): fails at {v['v1_bad'] or 'none'}; misses/B: " +
          ", ".join(f"h{n} {m:.3g}" for n, m in sorted(v["miss"].items())))
    print(f"V2 (central stop n* = {v['nstar']}; every omitted m >= n* has |s| < theta {theta:.3g}): {'PASS' if v['v2_ok'] else 'FAIL'}, omitted failing: {v['v2_bad']}")
    for c in CHOICES:
        ns, ok, bad = v["per_choice"][c]
        print(f"V3 {c} {NAMES[c]:>12}: n* = {ns}, omitted all below theta: {ok}, failing {bad}")
    n_ok = sum(1 for c in CHOICES if v["per_choice"][c][1] and v["per_choice"][c][0] is not None)
    print(f"V3 count: {n_ok} of {len(CHOICES)} choices stop somewhere and omit nothing above theta")
    print(f"\nVERDICT: {'SAFE' if v['safe'] else 'NOT SAFE'}  (bar {bar:.4g})")
    # supporting hindcast: D 32000 from 10000, 20000
    tr2 = {D: dict(t) for D, t in tab.items() if D in (10000, 20000)}
    act2 = {n: s for n, s in tab[32000].items() if n in (15, 17)}
    pred2 = predict(tr2, 32000)
    print_pred_table(pred2, act2, bar, "SUPPORTING HINDCAST D 32000 from D 10000, 20000 (h15, h17 only; not in the verdict)")
    # sensitivity to the bar
    print("\nSensitivity of the verdict to the bar:")
    for b in (2.1e-25, 2.1979e-25, 4.5e-25, 4.37e-26):
        vb = verdicts(pred, actual, b)
        print(f"  B = {b:.4g}: {'SAFE' if vb['safe'] else 'NOT SAFE'}, V1 fails {vb['v1_bad'] or 'none'}, central n* {vb['nstar']}, V2 omitted failing {vb['v2_bad']}")
    return 0


def run_predict(path, bar=BAR):
    tab = load_table(path)
    train = {D: dict(t) for D, t in tab.items() if D in (10000, 20000, 32000, 50000)}
    pred = predict(train, 100000)
    print_pred_table(pred, {}, bar, "PREDICTION at D 100000 from D 10000, 20000, 32000, 50000")
    theta = THETA_FRAC * bar
    print(f"\nShift magnitude in units of B (|s| / B); stop = first n with |s| < 0.01 B:")
    print(f"{'n':>3} | " + " ".join(f"{c:>9}" for c in CHOICES) + f" | {'central':>9}")
    for n in HARMS:
        row = f"{n:>3} | " + " ".join(f"{('-' if pred[c].get(n) is None else format(abs(pred[c][n]) / bar, '.2e')):>9}" for c in CHOICES)
        cen = central(pred, n)
        print(row + f" | {('-' if cen is None else format(abs(cen) / bar, '.2e')):>9}")
    cen = {n: central(pred, n) for n in HARMS}
    print(f"\ncentral n* = {n_star(cen, theta)}")
    for c in CHOICES:
        print(f"  {c} {NAMES[c]:>12}: n* = {n_star({n: pred[c].get(n) for n in HARMS}, theta)}")
    # the same prediction without D 50000's h19..h23 (a sensitivity: floor-level training only)
    tr_floor = {D: {n: s for n, s in t.items() if not (D == 50000 and n >= 19)} for D, t in train.items()}
    p2 = predict(tr_floor, 100000)
    print("\nSame prediction with D 50000's h19, h21, h23 withheld (what D 10000 and 20000 alone say about those harmonics):")
    print(f"{'n':>3} | " + " ".join(f"{c:>9}" for c in CHOICES) + f" | {'central':>9}")
    for n in HARMS:
        row = f"{n:>3} | " + " ".join(f"{('-' if p2[c].get(n) is None else format(abs(p2[c][n]) / bar, '.2e')):>9}" for c in CHOICES)
        cn = central(p2, n)
        print(row + f" | {('-' if cn is None else format(abs(cn) / bar, '.2e')):>9}")
    print(f"central n* = {n_star({n: central(p2, n) for n in HARMS}, theta)}")
    return 0


def main(argv):
    mutate, bar, args = "", BAR, []
    for a in argv:
        if a.startswith("--mutate="):
            mutate = a.split("=", 1)[1]
        elif a.startswith("--bar="):
            bar = float(a.split("=", 1)[1])
        else:
            args.append(a)
    cmd = args[0]
    if cmd == "planted":
        return run_planted(mutate)
    if cmd == "hindcast":
        return run_hindcast(args[1], mutate, bar)
    if cmd == "predict":
        return run_predict(args[1], bar)
    raise SystemExit(__doc__)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
