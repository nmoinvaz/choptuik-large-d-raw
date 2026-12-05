#!/usr/bin/env python3
"""B9 item 2 and B11: B0, B1 and B1c of the 56 rows' chained kf 13 -> 17 -> 21 polishes (row_chain.sh; row_probe.sh for D 72.0 and 73.1,
kf 17 -> 21), the rows that take the kf 21 value, and the cut measured at each row's D (row_check_b9.py is the B9 version, in range only).

    python3 -I row_check.py HPDIR [DIR] [--csv OUT.csv] [--c13 OUT.csv] [--compare delta_kf21.csv]
                                                          table and bars; exits 1 when a stage that ran fails B0 (a probe row's failure is listed, not an exit: t5 (c)), a row fails B1 or
                                                          B1c does not fire; --compare checks that hp/data/delta_kf21.csv holds exactly
                                                          the rows that take the value, with the same Delta (a second implementation)
    python3 -I row_check.py HPDIR [DIR] --mutate=shift    the stored Delta shifted by +0.2 c13(D): every row must fail B1 (exit 1)
    python3 -I row_check.py HPDIR [DIR] --mutate=strparts the four parts read as decimal strings: must stop on the Delta column (exit 1)
    python3 -I row_check.py HPDIR [DIR] --mutate=compare --compare delta_kf21.csv   one Delta moved by an ulp: must exit 1
    python3 -I row_check.py HPDIR --selftest

HPDIR is hp/ of a checkout that holds freezing_cut.py and data/freezing_cut.csv (the pull request of #1184). DIR holds rows_stored.csv, the
56 rows of err_kind kernel of main 85eff963 (Delta in four parts, err 2.4e-23), and the rec_rw<D>_k13, _k17, _k21 records.
dev = Delta(kf 21) - (Delta_stored - c13(D)). B1: |dev| <= err_stored + 0.15 c13(D). Prediction: |dev| <= 3e-4 c13(D). B1c: the shifted
stored Delta must fail B1 (and, past D 70.114552, the prediction). A row takes the kf 21 value when B0 holds at every stage and, for 68.0 <= D <=
70.114552, B1 holds, with err = err_stored + |c21| + the route difference (route_check.py), c21 at the measured D nearest; at any other D
when |dev| <= 3e-4 c13(D) (BAR.md B11, gate 2), with err = max(3e-4 c13(D), |dev|). c13m = Delta(kf 13) - Delta(kf 21) + c21, the cut measured
at the row's D (not where the kf 13 stage did not run), against the table's c13(D).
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
PROBE = (72.0, 73.1)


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


def stage_list(D):
    """the kf stages of a row's chain: a probe row (stored one-step state whose kf 13 stage stalls) runs kf 17 straight from it"""
    return (17, 21) if float(D) in PROBE else (13, 17, 21)


def nearest(D, table):
    return table[min(table, key=lambda x: abs(x - D))]


def main(hp, d, mutate="", out=None, c13out=None, compare=None):
    sys.path.insert(0, hp)
    import freezing_cut as fc
    cut = fc.load()
    c21 = {float(x["D"]): mp.mpf(x["c21"]) for x in cut}
    rows = list(csv.DictReader(open(os.path.join(d, "rows_stored.csv"))))
    bad = ran = 0
    res = []
    print(f"{'D':>10} {'kind':6} {'stages':>6} {'sec k13/k17/k21':>16} {'Delta13-stored':>14} {'dev':>11} {'dev/c13':>9} {'B1':>5} {'pred':>5} {'takes':>5}")
    for r in rows:
        D = float(r["D"])
        ks = stage_list(r["D"])
        recs = [rec(d, f"rwD{r['D']}_k{k}") for k in ks]
        if recs[0] is None:
            continue
        ran += 1
        ds = stored(r, mutate == "strparts")
        stages = "".join("1" if valid(x) else ("0" if x is not None else "-") for x in recs)
        fail = any(x is not None and not valid(x) for x in recs)
        bad += fail and D not in PROBE   # a probe row failing B0 is the listed outcome: it keeps its value and err (t5 (c))
        if not valid(recs[-1]):
            d13 = mp.nstr(total(recs[0]["Delta_q"]) - ds, 3) if ks[0] == 13 and valid(recs[0]) else "-"
            print(f"{r['D']:>10} {r['kind']:6} {stages:>6}   {'/'.join(str(x['seconds']) if x else '-' for x in recs):>16} {d13:>14} no kf 21 value" + (("  B0 FAIL, listed (probe row keeps its value)" if D in PROBE else "  B0 FAIL") if fail else "  (running)"))
            continue
        d21 = total(recs[-1]["Delta_q"])
        c = mp.mpf(fc.at(D, rows=cut))
        if mutate == "shift":
            ds += mp.mpf("0.2") * c
        kg = mp.mpf(r["err"])
        ok, dev = b1(d21, ds, c, kg)
        pred = abs(dev) <= PRED * c
        # B1c: the same check on the stored Delta shifted by 0.2 c must fail, for every row (past D 70.114552 the prediction as well)
        ctl = not b1(d21, ds + mp.mpf("0.2") * c, c, kg)[0] and abs(dev - mp.mpf("0.2") * c) > PRED * c
        inside = LO <= D <= HI
        takes = all(valid(x) for x in recs) and (ok if inside else pred)
        # a measured cut needs the kf 13 stage, whose polish is the stored state's own at this D
        c13m = total(recs[0]["Delta_q"]) - d21 + nearest(D, c21) if ks[0] == 13 else None
        bad += (not takes) + (not ctl)
        res.append(dict(D=r["D"], kind=r["kind"], stages=stages, d13=(total(recs[0]["Delta_q"]) - ds) if ks[0] == 13 else None, d21=d21, recs=recs, dev=dev,
                        c13=c, c13m=c13m, takes=takes, ok=ok, pred=pred, ctl=ctl, inside=inside, sec=[x["seconds"] for x in recs]))
        d13 = mp.nstr(total(recs[0]["Delta_q"]) - ds, 3) if ks[0] == 13 else "-"
        print(f"{r['D']:>10} {r['kind']:6} {stages:>6} {'/'.join(str(x['seconds']) for x in recs):>16} {d13:>14} "
              f"{mp.nstr(dev, 3):>11} {mp.nstr(dev / c, 3):>9} {'ok' if ok else 'FAIL':>5} {'met' if pred else 'MISS':>5} {'yes' if takes else 'no':>5}"
              + ("" if ctl else "  B1c DOES NOT FIRE"))
    miss2 = [x["D"] for x in res if abs(x["dev"]) > mp.mpf("2e-4") * x["c13"] and not x["inside"]]
    print(f"rows run {ran} of {len(rows)}; B1 ok {sum(x['ok'] for x in res)}, prediction (3e-4 c13) met {sum(x['pred'] for x in res)}, take the kf 21 value "
          f"{sum(x['takes'] for x in res)}, B1c fires {sum(x['ctl'] for x in res)} of {len(res)}; above the written 2e-4 c13 past D 70.114552: {len(miss2)} {' '.join(miss2)}")
    if out:
        w = csv.writer(open(out, "w", newline=""))
        w.writerow(["D", "kind", "Delta21", "Delta13_minus_stored", "dev", "c13", "takes", "sec_k13", "sec_k17", "sec_k21"])
        for x in res:
            w.writerow([x["D"], x["kind"], mp.nstr(x["d21"], 30), "" if x["d13"] is None else mp.nstr(x["d13"], 4), mp.nstr(x["dev"], 4), mp.nstr(x["c13"], 8),
                        int(x["takes"]), *(["" if len(x["sec"]) == 2 else x["sec"][0]] + x["sec"][-2:])])
    if c13out:
        w = csv.writer(open(c13out, "w", newline=""))
        w.writerow(["D", "c13_measured", "c13_table", "table_minus_measured", "relative"])
        for x in res:
            if x["c13m"] is not None:
                w.writerow([x["D"], mp.nstr(x["c13m"], 10), mp.nstr(x["c13"], 10), mp.nstr(x["c13"] - x["c13m"], 5), mp.nstr((x["c13"] - x["c13m"]) / x["c13"], 4)])
    if compare:
        bad += check_csv(res, compare, mutate == "compare")
    return 1 if bad else 0


def check_csv(res, path, mutate=False):
    """data/delta_kf21.csv against the rows that take the value here: the same rows (D 70.114552 has no stored row here), the same Delta,
    and past D 70.114552 the err max(3e-4 c13, |dev|) to its two printed digits and the kind; the mutation moves the first row's Delta_q0"""
    have = {x["D"]: x for x in csv.DictReader(open(path)) if x["use"] == "kf21" and x["D"] != "70.114552"}
    if mutate:
        k = next(iter(have))
        have[k] = dict(have[k], Delta_q0=repr(float(have[k]["Delta_q0"]) + 2.0 ** -52))
    want = {x["D"]: x for x in res if x["takes"]}
    n = 0
    for D in sorted(set(have) | set(want), key=float):
        h, w = have.get(D), want.get(D)
        if h is None or w is None:
            print(f"  compare: D {D} in the {'table' if h else 'check'} only")
            n += 1
            continue
        dh = total([float(h[f"Delta_q{i}"]) for i in range(4)])
        if dh != w["d21"]:
            print(f"  compare: D {D}: Delta differs by {mp.nstr(dh - w['d21'], 3)}")
            n += 1
        if not w["inside"]:
            e = f"{float(max(PRED * w['c13'], abs(w['dev']))):.1e}"
            if h["err"] != e or h["err_kind"] != "kf21 vs cut":
                print(f"  compare: D {D}: err {h['err']} {h['err_kind']!r}, here {e} 'kf21 vs cut'")
                n += 1
    print(f"compare: {len(have)} rows in the table, {len(want)} here: {'agree' if not n else str(n) + ' differ'}")
    return n


def selftest():
    c, kg = mp.mpf("1e-15"), mp.mpf("2.4e-23")
    s = mp.mpf("1.7")
    a = b1(s - c, s, c, kg)[0] and b1(s - c + mp.mpf("1e-19"), s, c, kg)[0]
    f = not b1(s - c + mp.mpf("0.2e-15"), s, c, kg)[0] and not b1(s - c - mp.mpf("0.2e-15"), s, c, kg)[0]
    g = not b1(s - c, s + mp.mpf("0.2e-15"), c, kg)[0]
    h = stage_list("72.0") == (17, 21) and stage_list("71.5") == (13, 17, 21) and stage_list("73.1") == (17, 21)
    print(f"control 1 (the stored Delta less c and a 1e-19 offset pass): {a}; control 2 (0.2 c either way fails): {f}; control 3 (the shifted stored Delta fails): {g}; "
          f"probe rows run kf 17 and 21: {h}")
    return 0 if a and f and g and h else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        sys.exit(selftest())
    mut = next((x.partition("=")[2] for x in a if x.startswith("--mutate=")), "")
    opt = lambda k: a[a.index(k) + 1] if k in a else None
    pos = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] not in ("--csv", "--c13", "--compare"))]
    sys.exit(main(os.path.abspath(pos[0]), os.path.abspath(pos[1]) if len(pos) > 1 else HERE, mut, opt("--csv"), opt("--c13"), opt("--compare")))
