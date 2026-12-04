#!/usr/bin/env python3
"""B7 item 3 of BAR.md: the kf 13 cut c(D) = Delta(kf 13) - Delta(no cut) at the two measured D, and the stored err of the rows of
delta_all.csv that were solved at kf 13 against it.

    python3 -I err_vs_cut.py DELTA_ALL.csv [DIR]     table; exits 1 when a check fails
    python3 -I err_vs_cut.py --selftest              the verdicts must flip on planted rows

The no-cut Delta is the chained polish (from the kf 21 polish; BAR.md B7b, B7c), the kf 13 Delta is P's own. c(D) between the two
measured D is the straight line; outside it is held at the nearest measured value (an estimate: nothing is measured above D 70.1).
Kept as the 22:26 UTC report's script, run on delta_all.csv before the cut was in its err. The three-point c(D) (D 73 measured, B8c)
and the rows' new err are hp/freezing_cut.py's of the pull request.
Rows: err_kind 'kernel' (the qd rows) and source T73 or T75 (the pinned rows).
"""
import csv
import glob
import json
import os
import sys

import mpmath as mp

mp.mp.dps = 80
HERE = os.path.dirname(os.path.abspath(__file__))
D68, D70 = 68.0, 70.114552
BINS = [(67.0, 68.5), (68.5, 69.5), (69.5, 70.5), (70.5, 71.5), (71.5, 72.5), (72.5, 73.5)]
MARGIN = 0.15  # about 3 x the 4.4% that c(13) changes between the measured D, for the part held beyond D 70.1


def delta(r):
    return sum((mp.mpf(x) for x in r["Delta_q"]), mp.mpf(0))


def rec(d, tag):
    return json.loads(open(os.path.join(d, f"rec_{tag}.jsonl")).readline())


def cut_at_measured(d):
    c70 = delta(rec(d, "D70")) - delta(rec(d, "kfn_D70c"))
    c68 = delta(rec(d, "kf13_D68")) - delta(rec(d, "kfn_D68c"))
    return float(c68), float(c70)


def c_of_D(D, c68, c70):
    if D <= D68:
        return c68
    if D >= D70:
        return c70
    return c68 + (c70 - c68) * (D - D68) / (D70 - D68)


def verdict(err, c):
    return "understates" if err < c else "covers"


def load_rows(path):
    rows = list(csv.DictReader(open(path)))
    qd = [r for r in rows if r["err_kind"] == "kernel"]
    pin = [r for r in rows if r["source"][:3] in ("T73", "T75")]
    return qd, pin


def report(name, rows, c68, c70):
    print(f"\n{name}: {len(rows)} rows; c(13) {c68:.4e} at D {D68}, {c70:.4e} at D {D70}")
    print("  D bin           n   err min     median      max      c(D) mid   err < c   err < 0.15 c   ratio c/median err")
    for lo, hi in BINS:
        s = [r for r in rows if lo <= float(r["D"]) < hi]
        if not s:
            continue
        e = sorted(float(r["err"]) for r in s)
        mid = c_of_D((lo + hi) / 2, c68, c70)
        under = sum(x < mid for x in e)
        under15 = sum(x < MARGIN * mid for x in e)
        print(f"  {lo:5.1f}-{hi:5.1f} {len(s):5d}  {e[0]:.1e}  {e[len(e) // 2]:.1e}  {e[-1]:.1e}  {mid:.3e}  {under:4d}/{len(s):<4d}  {under15:4d}/{len(s):<4d}  {mid / e[len(e) // 2]:.3g}")
    allc = [c_of_D(float(r["D"]), c68, c70) for r in rows]
    under = sum(float(r["err"]) < c for r, c in zip(rows, allc))
    print(f"  all: err < c(13) in {under} of {len(rows)} rows")
    return under


def main(csv_path, d):
    c68, c70 = cut_at_measured(d)
    qd, pin = load_rows(csv_path)
    ok = True
    report("qd rows (err_kind kernel, kfreeze 13 in the state meta)", qd, c68, c70)
    report("pinned rows (T73, T75)", pin, c68, c70)
    if not (qd and pin and c68 > 0 and c70 > 0):
        ok = False
    # the line through the two measured D must reproduce them and the held values must not jump
    if abs(c_of_D(D68, c68, c70) - c68) > 0 or abs(c_of_D(D70, c68, c70) - c70) > 0 or abs(c_of_D(D70 + 1e-9, c68, c70) - c70) > 0:
        print("interpolation check FAILED")
        ok = False
    print(f"\nproposal (an estimate; c(D) held beyond D {D70}): err_new = err + c(D) or, correcting Delta by -c(D), err_new = err + {MARGIN} c(D)")
    return 0 if ok else 1


def selftest():
    c68, c70 = 1.037e-15, 9.913e-16
    f1 = verdict(2.4e-23, c68) == "understates" and verdict(2e-15, c68) == "covers"
    f2 = abs(c_of_D(69.0, c68, c70) - (c68 + (c70 - c68) * (69.0 - D68) / (D70 - D68))) < 1e-30 and c_of_D(67.0, c68, c70) == c68
    f3 = c_of_D(73.0, c68, c70) == c70
    print(f"control 1 (a row under c reads understates, over reads covers): {f1}; control 2 (line and holds): {f2}; control 3 (held above): {f3}")
    return 0 if f1 and f2 and f3 else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        sys.exit(selftest())
    sys.exit(main(a[0], a[1] if len(a) > 1 else HERE))
