#!/usr/bin/env python3
"""B9 item 2: B0, B1 and B1c of the 56 rows' chained kf 13 -> 17 -> 21 polishes (row_chain.sh), and the rows that take the kf 21 value.

    python3 -I row_check.py HPDIR [DIR] [--csv OUT.csv]   table and bars; exits 1 when a stage that ran fails B0 or a row fails B1
    python3 -I row_check.py HPDIR [DIR] --mutate=shift    the stored Delta shifted by +0.2 c13(D): every row must fail B1 (exit 1)
    python3 -I row_check.py HPDIR [DIR] --mutate=strparts the four parts read as decimal strings: must stop on the Delta column (exit 1)
    python3 -I row_check.py HPDIR --selftest

HPDIR is hp/ of a checkout that holds freezing_cut.py and data/freezing_cut.csv (the pull request of #1184). DIR holds rows_stored.csv, the
56 rows of err_kind kernel of main 85eff963 (Delta in four parts, err 2.4e-23), and the rec_rw<D>_k13, _k17, _k21 records.
dev = Delta(kf 21) - (Delta_stored - c13(D)). B1: |dev| <= err_stored + 0.15 c13(D). Prediction: |dev| <= 3e-4 c13(D). B1c: the shifted
stored Delta must fail B1. A row takes the kf 21 value when 68.0 <= D <= 70.114552 and B0 and B1 hold, with err = err_stored + |c21| + the
route difference (route_check.py), c21 at the measured D nearest.
"""
import csv
import json
import os
import sys

import mpmath as mp

mp.mp.dps = 80
HERE = os.path.dirname(os.path.abspath(__file__))
BAR_B0 = 1e-50
FRAC = mp.mpf("0.15")
PRED = mp.mpf("3e-4")
LO, HI = 68.0, 70.114552


def total(p):
    return sum((mp.mpf(x) for x in p), mp.mpf(0))


def stored(r, strparts=False):
    """the stored Delta: the exact sum of the CSV's four float64 parts, which must equal its Delta column to 1e-60 (a part read as a decimal
    string is not the float64, and is off by 1e-17); strparts reads them as strings, the control"""
    s = total([mp.mpf(r[f"Delta_q{i}"]) if strparts else mp.mpf(float(r[f"Delta_q{i}"])) for i in range(4)])
    if abs(s - mp.mpf(r["Delta"])) > mp.mpf("1e-60"):
        raise SystemExit(f"D {r['D']}: the four parts sum to {mp.nstr(s, 40)}, the Delta column is {r['Delta']}")
    return s


def valid(r):
    return r is not None and bool(r["conv"]) and r["F"] <= BAR_B0


def rec(d, tag):
    f = os.path.join(d, f"rec_{tag}.jsonl")
    return json.loads(open(f).readline()) if os.path.exists(f) else None


def b1(d21, dstored, c, kgap):
    """(ok, dev): |Delta21 - (Delta_stored - c)| <= err_stored + 0.15 c"""
    dev = d21 - (dstored - c)
    return abs(dev) <= kgap + FRAC * c, dev


def main(hp, d, mutate="", out=None):
    sys.path.insert(0, hp)
    import freezing_cut as fc
    cut = fc.load()
    rows = list(csv.DictReader(open(os.path.join(d, "rows_stored.csv"))))
    bad = ran = 0
    res = []
    print(f"{'D':>10} {'kind':6} {'stages':>6} {'sec k13/k17/k21':>16} {'Delta13-stored':>14} {'dev':>11} {'dev/c13':>9} {'B1':>5} {'pred':>5} {'takes':>5}")
    for r in rows:
        D = float(r["D"])
        recs = [rec(d, f"rwD{r['D']}_k{k}") for k in (13, 17, 21)]
        if recs[0] is None:
            continue
        ran += 1
        ds = stored(r, mutate == "strparts")
        stages = "".join("1" if valid(x) else ("0" if x is not None else "-") for x in recs)
        fail = any(x is not None and not valid(x) for x in recs)
        bad += fail
        if not valid(recs[2]):
            d13 = mp.nstr(total(recs[0]["Delta_q"]) - ds, 3) if valid(recs[0]) else "-"
            print(f"{r['D']:>10} {r['kind']:6} {stages:>6}   {'/'.join(str(x['seconds']) if x else '-' for x in recs):>16} {d13:>14} no kf 21 value" + ("  B0 FAIL" if fail else "  (running)"))
            continue
        c = mp.mpf(fc.at(D, rows=cut))
        if mutate == "shift":
            ds += mp.mpf("0.2") * c
        kg = mp.mpf(r["err"])
        ok, dev = b1(total(recs[2]["Delta_q"]), ds, c, kg)
        pred = abs(dev) <= PRED * c
        # B1c: the same check on the stored Delta shifted by 0.2 c must fail, for every row
        ctl = not b1(total(recs[2]["Delta_q"]), ds + mp.mpf("0.2") * c, c, kg)[0]
        takes = LO <= D <= HI and ok
        bad += (not ok) + (not ctl)
        res.append(dict(D=r["D"], kind=r["kind"], stages=stages, d13=total(recs[0]["Delta_q"]) - ds, d21=total(recs[2]["Delta_q"]), dev=dev,
                        c13=c, takes=takes, ok=ok, pred=pred, ctl=ctl, sec=[x["seconds"] for x in recs]))
        print(f"{r['D']:>10} {r['kind']:6} {stages:>6} {'/'.join(str(x['seconds']) for x in recs):>16} {mp.nstr(total(recs[0]['Delta_q']) - ds, 3):>14} "
              f"{mp.nstr(dev, 3):>11} {mp.nstr(dev / c, 3):>9} {'ok' if ok else 'FAIL':>5} {'met' if pred else 'MISS':>5} {'yes' if takes else 'no':>5}"
              + ("" if ctl else "  B1c DOES NOT FIRE"))
    print(f"rows run {ran} of {len(rows)}; B1 ok {sum(x['ok'] for x in res)}, prediction met {sum(x['pred'] for x in res)}, take the kf 21 value "
          f"{sum(x['takes'] for x in res)}, B1c fires {sum(x['ctl'] for x in res)} of {len(res)}")
    if out:
        w = csv.writer(open(out, "w", newline=""))
        w.writerow(["D", "kind", "Delta21", "Delta13_minus_stored", "dev", "c13", "takes", "sec_k13", "sec_k17", "sec_k21"])
        for x in res:
            w.writerow([x["D"], x["kind"], mp.nstr(x["d21"], 30), mp.nstr(x["d13"], 4), mp.nstr(x["dev"], 4), mp.nstr(x["c13"], 8), int(x["takes"]), *x["sec"]])
    return 1 if bad else 0


def selftest():
    c, kg = mp.mpf("1e-15"), mp.mpf("2.4e-23")
    s = mp.mpf("1.7")
    a = b1(s - c, s, c, kg)[0] and b1(s - c + mp.mpf("1e-19"), s, c, kg)[0]
    f = not b1(s - c + mp.mpf("0.2e-15"), s, c, kg)[0] and not b1(s - c - mp.mpf("0.2e-15"), s, c, kg)[0]
    g = not b1(s - c, s + mp.mpf("0.2e-15"), c, kg)[0]
    print(f"control 1 (the stored Delta less c and a 1e-19 offset pass): {a}; control 2 (0.2 c either way fails): {f}; control 3 (the shifted stored Delta fails): {g}")
    return 0 if a and f and g else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        sys.exit(selftest())
    mut = next((x.partition("=")[2] for x in a if x.startswith("--mutate=")), "")
    out = a[a.index("--csv") + 1] if "--csv" in a else None
    pos = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] != "--csv")]
    sys.exit(main(os.path.abspath(pos[0]), os.path.abspath(pos[1]) if len(pos) > 1 else HERE, mut, out))
