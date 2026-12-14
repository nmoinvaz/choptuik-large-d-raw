#!/usr/bin/env python3
"""Pass check of one point of the M 384 --junk walk of #1153 (t5's hc 16:12 UTC 13 Dec 2026), with the bar of the Delta difference as an
argument (t5's extension below D 3.015, hc 00:35 UTC 14 Dec). Copy of walk_check.py, which the running walk keeps using.

    walk_check2.py RUN.json D TABLE.csv [BAR] | --selftest

Pass: the run converged (reason tol) in at most 6 calls with |F| below 1e-12, and its Delta is within 1e-6 of the M 320 row of D in
the table (hp/data/delta_tilted_lowD.csv, the unique row with M 320 and best 1; its Delta is Delta_hi + Delta_lo). The difference
M 384 - M 320 is printed whether or not it passes. Exit 0 on a pass, 1 on a miss, 2 when the table has no unique row.
--selftest feeds a synthetic pass, which must pass, and each way of missing, which must fail, and exits 1 if any answer is wrong."""
import csv
import json
import os
import sys
import tempfile
from decimal import Decimal, getcontext

getcontext().prec = 50
BAR_DELTA = Decimal("1e-6")
BAR_F = 1e-12
MAX_CALLS = 6


def m320(table, D):
    rows = [r for r in csv.DictReader(open(table)) if float(r["D"]) == float(D) and r["M"] == "320" and r["best"] == "1"]
    if len(rows) != 1:
        print(f"D {D}: {len(rows)} best M 320 rows in {table} (need one)")
        sys.exit(2)
    return Decimal(rows[0]["Delta_hi"]) + Decimal(rows[0]["Delta_lo"])


def check(run, D, table, bar=BAR_DELTA):
    ref = m320(table, D)
    diff = Decimal(repr(run["Delta"])) - ref
    ok = (run["converged"] is True and run["reason"] == "tol" and run["steps_taken"] <= MAX_CALLS and run["F"] < BAR_F
          and abs(diff) <= bar)
    print(f"D {D}: converged {run['converged']} (reason {run['reason']}, {run['steps_taken']} steps, |F| {run['F']:.2e}), "
          f"Delta {run['Delta']!r}, M 320 row {float(ref)!r}, M 384 - M 320 {float(diff):.3e} (bar {bar:.0e}) -> "
          f"{'pass' if ok else 'MISS'}")
    return ok


def selftest():
    d = tempfile.mkdtemp()
    t = os.path.join(d, "t.csv")
    with open(t, "w") as f:
        f.write("D,M,chart,Delta_hi,Delta_lo,best\n3.018,320,half-node,2.1783780060146865,-5.5e-17,1\n"
                "3.018,384,half-node,2.5,0.0,1\n3.017,320,half-node,2.1654596408605538,6.6e-17,1\n"
                "3.017,320,half-node,2.1654596408605538,6.6e-17,1\n")
    good = {"converged": True, "reason": "tol", "steps_taken": 3, "F": 1e-16, "Delta": 2.1783780060146865 + 3e-9}
    cases = [("pass", good, True), ("not converged", dict(good, converged=False), False),
             ("reason line search", dict(good, reason="line search"), False), ("7 calls", dict(good, steps_taken=7), False),
             ("F 1e-11", dict(good, F=1e-11), False), ("Delta 2e-6 above", dict(good, Delta=2.1783780060146865 + 2e-6), False),
             ("Delta 2e-6 below", dict(good, Delta=2.1783780060146865 - 2e-6), False)]
    bad = 0
    bar5 = Decimal("5e-6")
    cases5 = [("bar 5e-6, Delta 4e-6 above", dict(good, Delta=2.1783780060146865 + 4e-6), True),
              ("bar 5e-6, Delta 4e-6 below", dict(good, Delta=2.1783780060146865 - 4e-6), True),
              ("bar 5e-6, Delta 6e-6 above", dict(good, Delta=2.1783780060146865 + 6e-6), False),
              ("bar 5e-6, Delta 6e-6 below", dict(good, Delta=2.1783780060146865 - 6e-6), False),
              ("bar 5e-6, 7 calls", dict(good, steps_taken=7), False)]
    for name, run, want in cases5:
        got = check(run, "3.018", t, bar5)
        print(f"selftest {name}: {'ok' if got == want else 'WRONG'}")
        bad += got != want
    for name, run, want in cases:
        got = check(run, "3.018", t)
        print(f"selftest {name}: {'ok' if got == want else 'WRONG'}")
        bad += got != want
    for D in ("3.017", "3.016"):  # a duplicate row and an absent one must stop the walk
        try:
            check(good, D, t)
            print(f"selftest D {D} without a unique row: WRONG")
            bad += 1
        except SystemExit as e:
            print(f"selftest D {D} without a unique row: {'ok' if e.code == 2 else 'WRONG'}")
            bad += e.code != 2
    print("selftest:", "ok" if not bad else f"{bad} wrong")
    return not bad


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(0 if selftest() else 1)
    run = json.load(open(sys.argv[1]))
    bar = Decimal(sys.argv[4]) if len(sys.argv) > 4 else BAR_DELTA
    sys.exit(0 if check(run, sys.argv[2], sys.argv[3], bar) else 1)
