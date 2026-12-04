#!/usr/bin/env python3
"""Apply BAR.md's bars to the records of hp/qd_window.py (pilot.jsonl) against the rows of hp/data/delta_all.csv.

    python3 check_bar.py PILOT.jsonl DELTA_ALL.csv [--selftest]

Records are matched to rows by D; a record with plant != 0 is the planted run of its row. Exit 1 when a bar fails.
--selftest: the controls, which must fail. (1) B1 on the unplanted records with their stored Delta shifted by 10 x err.
(2) B2(b) on a planted record whose polished Delta is replaced by the planted start (a polish that returns its input).
"""
import csv
import json
import sys

import mpmath as mp

mp.mp.dps = 80
TOL_CONV, TOL_STALL, PLANT_REL, PLANT_AGREE = 1e-50, 1e-44, 1e-3, 1e-24


def total(parts):
    return sum((mp.mpf(p) for p in parts), mp.mpf(0))


def load(pilot, table):
    rows = {float(r["D"]): r for r in csv.DictReader(open(table))}
    recs = {}
    for line in open(pilot):
        r = json.loads(line)
        recs[(r["D"], float(r.get("plant") or 0.0) != 0.0)] = r
    return rows, recs


def bars(rows, recs, shift=0.0, return_input=False):
    """a list of (D, name, ok, text); shift moves every stored Delta (control 1), return_input replaces the planted
    polish by its own start (control 2)"""
    out = []
    for (D, planted), r in sorted(recs.items()):
        if planted:
            continue
        row = rows[D]
        stored, err = mp.mpf(row["Delta"]) + shift * mp.mpf(row["err"]), mp.mpf(row["err"])
        pol = total(r["Delta_q"])
        F0, F1 = r["hist"][0]["F"], r["F"]
        ok0 = bool(r["conv"]) or F1 <= TOL_STALL
        out.append((D, "B0", ok0, f"conv {r['conv']}, |F| {F0:.2e} -> {F1:.2e}, {r['steps']} steps, {r['seconds']} s"))
        diff = pol - stored
        out.append((D, "B1", abs(diff) <= err, f"polished - stored {mp.nstr(diff, 4)} against err {row['err']} ({row['err_kind']})"))
        p = recs.get((D, True))
        if p is None:
            out.append((D, "B2", False, "no planted record"))
            continue
        s = mp.mpf(p["plant"])
        first = p["hist"][0]["dDelta"]
        pp = (stored + s) if return_input else total(p["Delta_q"])
        a = abs(first + s) <= PLANT_REL * abs(s)
        b = abs(pp - pol) <= PLANT_AGREE
        c = abs(pp - (stored + s)) > err
        out.append((D, "B2a", a, f"first step dDelta {first:.6e} against -s {-float(s):.6e}"))
        out.append((D, "B2b", b, f"planted polish - unplanted polish {mp.nstr(pp - pol, 4)} (bar {PLANT_AGREE:g})"))
        out.append((D, "B2c", c, f"planted B1 difference {mp.nstr(pp - (stored + s), 4)} against err {row['err']}: must exceed"))
        spread = abs(pp - pol)
        step = abs(r["hist"][-2]["dDelta"]) if len(r["hist"]) > 1 and "dDelta" in r["hist"][-2] else float("nan")
        out.append((D, "info", True, f"err_polished (starts spread, last step) {mp.nstr(max(spread, step), 3)}, last step {step:.2e}"))
    return out


def report(res):
    for D, name, ok, text in res:
        print(f"D {D}: {name} {'ok  ' if ok else 'FAIL'} {text}")
    return all(ok for _, name, ok, _ in res if name != "info")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rows, recs = load(*args)
    if "--selftest" in sys.argv:
        c1 = bars(rows, recs, shift=10.0)
        c2 = bars(rows, recs, return_input=True)
        f1 = any(name == "B1" and not ok for _, name, ok, _ in c1)
        f2 = any(name == "B2b" and not ok for _, name, ok, _ in c2)
        print(f"control 1 (stored Delta shifted by 10 x err) B1 fires: {f1}")
        print(f"control 2 (a polish that returns its input) B2b fires: {f2}")
        return 0 if f1 and f2 else 1
    return 0 if report(bars(rows, recs)) else 1


if __name__ == "__main__":
    sys.exit(main())
