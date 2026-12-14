#!/usr/bin/env python3
"""Pass check of one point of the 22-node M 384 --junk walk of #1153 (t5's hc 02:47 and 02:52 UTC 14 Dec 2026). walk_check2.py with a second
reference: the 22-node M 320 row of D, when one is stored.

    walk_check3.py RUN.json D TABLE.csv BAR [ROWS22.csv] | --selftest

TABLE.csv is hp/data/delta_tilted_lowD.csv: the unique row with M 320 and best 1 is the 21-node M 320 row (Delta_hi + Delta_lo).
ROWS22.csv (optional; columns D,Delta, Delta a decimal string; written by hand from t5's word) holds 22-node M 320 rows. A D without a row
there has none yet, and so has a file that does not exist. Pass: the run converged (reason tol) in at most 6 calls with |F| below 1e-12, and
|Delta - 21-node row| <= BAR, or a 22-node row exists and |Delta - 22-node row| <= BAR. Both differences are printed. Exit 0 pass, 1 miss,
2 when the table has no unique 21-node row or ROWS22.csv has two rows of D. --selftest exits 1 if any answer is wrong."""
import csv
import json
import os
import sys
import tempfile
from decimal import Decimal, getcontext

getcontext().prec = 50
BAR_F = 1e-12
MAX_CALLS = 6


def row21(table, D):
    rows = [r for r in csv.DictReader(open(table)) if float(r["D"]) == float(D) and r["M"] == "320" and r["best"] == "1"]
    if len(rows) != 1:
        print(f"D {D}: {len(rows)} best M 320 rows in {table} (need one)")
        sys.exit(2)
    return Decimal(rows[0]["Delta_hi"]) + Decimal(rows[0]["Delta_lo"])


def row22(path, D):
    if not path or not os.path.exists(path):
        return None
    rows = [r for r in csv.DictReader(open(path)) if float(r["D"]) == float(D)]
    if len(rows) > 1:
        print(f"D {D}: {len(rows)} 22-node rows in {path} (need at most one)")
        sys.exit(2)
    return Decimal(rows[0]["Delta"]) if rows else None


def check(run, D, table, bar, rows22=None):
    r21, r22 = row21(table, D), row22(rows22, D)
    delta = Decimal(repr(run["Delta"]))
    d21 = delta - r21
    d22 = None if r22 is None else delta - r22
    base = run["converged"] is True and run["reason"] == "tol" and run["steps_taken"] <= MAX_CALLS and run["F"] < BAR_F
    by21 = abs(d21) <= bar
    by22 = d22 is not None and abs(d22) <= bar
    ok = base and (by21 or by22)
    s22 = "no 22-node row" if d22 is None else f"22-node row {float(r22)!r}, M 384 - M 320 (22) {float(d22):.3e}"
    why = "" if not ok else (" (inside the bar against the 21-node row)" if by21 else " (the 21-node row trips; inside against the 22-node row)")
    print(f"D {D}: converged {run['converged']} (reason {run['reason']}, {run['steps_taken']} steps, |F| {run['F']:.2e}), Delta {run['Delta']!r}, "
          f"21-node M 320 row {float(r21)!r}, M 384 - M 320 (21) {float(d21):.3e}, {s22} (bar {bar:.0e}) -> {'pass' if ok else 'MISS'}{why}")
    return ok


def selftest():
    d = tempfile.mkdtemp()
    t, r = os.path.join(d, "t.csv"), os.path.join(d, "r22.csv")
    with open(t, "w") as f:
        f.write("D,M,chart,Delta_hi,Delta_lo,best\n3.0145,320,half-node,2.1,0.0,1\n3.014,320,half-node,2.2,0.0,1\n3.014,320,half-node,2.2,0.0,1\n3.013,320,half-node,2.4,0.0,1\n")
    with open(r, "w") as f:
        f.write("D,Delta\n3.0145,2.1000100\n3.012,2.5\n")
    base = {"converged": True, "reason": "tol", "steps_taken": 4, "F": 1e-14, "Delta": 2.1 + 3e-6}
    bar = Decimal("5e-6")
    cases = [  # name, run, D, rows file, want
        ("inside the 21-node bar", dict(base, Delta=2.1 + 3e-6), "3.0145", None, True),
        ("trips the 21-node bar, no rows file", dict(base, Delta=2.1 + 8e-6), "3.0145", None, False),
        ("trips the 21-node bar, rows file has no row of D", dict(base, Delta=2.4 + 8e-6), "3.013", r, False),
        ("trips the 21-node bar, the 22-node row catches it", dict(base, Delta=2.1 + 8e-6), "3.0145", r, True),
        ("trips both bars", dict(base, Delta=2.1 + 2e-5), "3.0145", r, False),
        ("inside the 21-node bar, outside the 22-node bar", dict(base, Delta=2.1 + 3e-6), "3.0145", r, True),
        ("not converged, the 22-node row would catch it", dict(base, Delta=2.1 + 1.0e-5, converged=False), "3.0145", r, False),
        ("7 calls, the 22-node row would catch it", dict(base, Delta=2.1 + 1.0e-5, steps_taken=7), "3.0145", r, False),
        ("|F| 1e-11", dict(base, F=1e-11), "3.0145", r, False),
        ("reason line search", dict(base, reason="line search"), "3.0145", r, False),
    ]
    bad = 0
    for name, run, D, rows, want in cases:
        run = dict(run)
        got = check(run, D, t, bar, rows)
        print(f"selftest {name}: {'ok' if got == want else 'WRONG'}")
        bad += got != want
    for name, D, rows, code in (("two 21-node rows", "3.014", None, 2), ("no 21-node row", "3.0135", None, 2)):
        try:
            check(base, D, t, bar, rows)
            print(f"selftest {name}: WRONG")
            bad += 1
        except SystemExit as e:
            print(f"selftest {name}: {'ok' if e.code == code else 'WRONG'}")
            bad += e.code != code
    with open(r, "a") as f:
        f.write("3.0145,2.2\n")
    try:
        check(base, "3.0145", t, bar, r)
        print("selftest two 22-node rows: WRONG")
        bad += 1
    except SystemExit as e:
        print(f"selftest two 22-node rows: {'ok' if e.code == 2 else 'WRONG'}")
        bad += e.code != 2
    print("selftest:", "ok" if not bad else f"{bad} wrong")
    return not bad


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(0 if selftest() else 1)
    run = json.load(open(sys.argv[1]))
    sys.exit(0 if check(run, sys.argv[2], sys.argv[3], Decimal(sys.argv[4]), sys.argv[5] if len(sys.argv) > 5 else None) else 1)
