#!/usr/bin/env python3
"""RB0 to RB3 of BAR.md B9 item 1 and B11 item 6: the kf 21 Delta of one system from two routes must agree to 1e-24.

    python3 -I route_check.py [DIR] [--Ds 73,68,70,71.5]   the bars at the given D (default all four); exits 1 when one fails
    python3 -I route_check.py [DIR] --mutate=route    route 2's Delta moved by +2e-24: must exit 1
    python3 -I route_check.py --selftest              controls on synthetic records

Pairs (D 68 and D 70: kf 21 straight from P against kf 21 from the kf 17 polish of P; D 73: kf 21 from the kf 17 polish of P against
kf 21 from a kf 17 polish reached through the kf 15 polish, or through the stored state when that failed B0):
    D68  kf21_D68   rt21_D68        D70  kf21_D70   rt21_D70        D73  kf21_D73c   rt21b_D73 (else rt21s_D73)
    D71.5  rwD71.5_k21 (kf 13 -> 17 -> 21)   rt21b_D71.5 (kf 13 -> 15 -> 17 -> 21, from the same kf 13 polish)
RB2 applies the same check to kf 17 against kf 21 of the same D, whose Delta differ by 5.9e-20 or more: it must fail.
Delta is the exact sum of the four parts.
"""
import json
import os
import sys

import mpmath as mp

mp.mp.dps = 80
HERE = os.path.dirname(os.path.abspath(__file__))
BAR_ROUTE = mp.mpf("1e-24")
BAR_B0 = 1e-50
PRED = {"D68": mp.mpf("1e-26"), "D70": mp.mpf("1e-26"), "D73": mp.mpf("1e-25"), "D71.5": mp.mpf("1e-25")}
PAIRS = {"D68": ("kf21_D68", ["rt21_D68"], "kf17_D68"),
         "D70": ("kf21_D70", ["rt21_D70"], "kf17_D70"),
         "D73": ("kf21_D73c", ["rt21b_D73", "rt21s_D73"], "kf17_D73"),
         "D71.5": ("rwD71.5_k21", ["rt21b_D71.5"], "rwD71.5_k17")}


def delta(r):
    return sum((mp.mpf(x) for x in r["Delta_q"]), mp.mpf(0))


def valid(r):
    """RB0"""
    return bool(r["conv"]) and r["F"] <= BAR_B0


def agree(r1, r2):
    """RB0 on both and RB1: (ok, |difference| or None when a record is no measurement)"""
    if not (valid(r1) and valid(r2)):
        return False, None
    d = abs(delta(r1) - delta(r2))
    return d <= BAR_ROUTE, d


def rec(d, tag):
    f = os.path.join(d, f"rec_{tag}.jsonl")
    return json.loads(open(f).readline()) if os.path.exists(f) else None


def main(d, Ds, mutate=""):
    bad = 0
    for D in Ds:
        t1, t2s, t17 = PAIRS[f"D{D}"]
        r1 = rec(d, t1)
        t2 = next((t for t in t2s if rec(d, t) is not None), None)
        r2 = rec(d, t2) if t2 else None
        if r1 is None or r2 is None:
            print(f"D {D}: no record of {t1 if r1 is None else '/'.join(t2s)}: not met")
            bad += 1
            continue
        if mutate == "route":
            r2 = dict(r2, Delta_q=list(r2["Delta_q"][:1]) + [r2["Delta_q"][1] + 2e-24] + list(r2["Delta_q"][2:]))
            print(f"mutated: {t2}'s Delta moved by +2e-24")
        ok, diff = agree(r1, r2)
        pred = PRED[f"D{D}"]
        print(f"D {D}: {t1} (conv {r1['conv']}, |F| {r1['F']:.1e}, {r1['seconds']} s) against {t2} (conv {r2['conv']}, |F| {r2['F']:.1e}, "
              f"{r2['seconds']} s): " + (f"|difference| {mp.nstr(diff, 4)} (bar {BAR_ROUTE}, prediction <= {pred}): "
                                         f"{'ok' if ok else 'FAIL'}" if diff is not None else "no measurement: FAIL"))
        if diff is not None and diff > pred:
            print(f"    prediction missed: {mp.nstr(diff, 4)} > {pred}")
        bad += not ok
        # RB2: the check must fire on kf 17 against kf 21
        r17 = rec(d, t17)
        if r17 is not None:
            ok2, diff2 = agree(r17, r1)
            print(f"    RB2 control, {t17} against {t1}: |difference| {mp.nstr(diff2, 4) if diff2 is not None else '-'}: "
                  f"{'FIRES' if not ok2 else 'DOES NOT FIRE'}")
            bad += ok2
    return 1 if bad else 0


def selftest():
    mk = lambda v, conv=True, F=1e-53: dict(Delta_q=[1.0, v, 0.0, 0.0], conv=conv, F=F)
    a = mk(0.0)
    c1 = agree(a, mk(0.5e-24))[0] and not agree(a, mk(2e-24))[0] and not agree(a, mk(-2e-24))[0]
    c2 = not agree(a, mk(0.0, conv=False))[0] and not agree(a, mk(0.0, F=1e-17))[0] and agree(a, mk(0.0))[0]
    c3 = not agree(mk(5.9e-20), a)[0]
    print(f"control 1 (+0.5e-24 passes, +-2e-24 fail): {c1}; control 2 (no convergence and |F| 1e-17 fail RB0): {c2}; control 3 (a 5.9e-20 pair fails): {c3}")
    return 0 if c1 and c2 and c3 else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        sys.exit(selftest())
    mut = next((x.partition("=")[2] for x in a if x.startswith("--mutate=")), "")
    Ds = ["68", "70", "73", "71.5"]
    if "--Ds" in a:
        Ds = a[a.index("--Ds") + 1].split(",")
    pos = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] != "--Ds")]
    sys.exit(main(pos[0] if pos else HERE, Ds, mut))
