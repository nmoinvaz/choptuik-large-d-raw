#!/usr/bin/env python3
"""Pass checks of the --junk runs of #1153 (README.md here), written before the runs.
  C: call 1 of the control run (--junk_keep) equals the failed walk's call 1 at D 3.0184: lam equal, max|dz| and |F| after to
     a relative 1e-4, and dz_full equal to dz (the step kept whole).
  A: the run converged and its Delta equals the stored converged Delta of D 3.0193 to 1e-12.
    junk_check.py C <run jsonl> | A <run json> | --selftest
Exit 0 on a pass, 1 on a miss. --selftest feeds both checks a synthetic pass, which must pass, and each way of missing, which
must fail; it exits 1 if any check answers wrong."""
import json
import os
import sys
from decimal import Decimal, getcontext

getcontext().prec = 50
RAW = os.path.expanduser("~/Source/choptuik-large-d-raw/I1153-dh610/nh")
WALK = RAW + "/cont384/D3.0184/run/nh_D3.0184_M384.jsonl"
STORED = Decimal("2.1947123741127874216282729989795030861071471994253")


def walk_row():
    return [json.loads(x) for x in open(WALK) if x.strip()][1]


def check_c(new, old):
    rd = abs(new["dz"] / old["dz"] - 1)
    rf = abs(new["F"] / old["F"] - 1)
    ok = new["lam"] == old["lam"] and rd <= 1e-4 and rf <= 1e-4 and new.get("dz_full") == new["dz"]
    print(f"C: lam {new['lam']} (walk {old['lam']}), max|dz| {new['dz']:.10g} (walk {old['dz']:.10g}, rel {rd:.1e}), "
          f"|F| after {new['F']:.10g} (walk {old['F']:.10g}, rel {rf:.1e}), dz_full {new.get('dz_full')} -> "
          f"{'pass' if ok else 'MISS'}")
    return ok


def check_a(r):
    err = abs(Decimal(r["Delta_str"]) - STORED)
    ok = bool(r["converged"]) and err <= Decimal("1e-12")
    print(f"A: converged {r['converged']} (reason {r['reason']}, {r['steps_taken']} steps, |F| {r['F']:.2e}), "
          f"|Delta - stored| {float(err):.2e} -> {'pass' if ok else 'MISS'}")
    return ok


def selftest():
    old = walk_row()
    good = dict(old, dz_full=old["dz"])
    a0 = dict(converged=True, reason="tol", steps_taken=5, F=1e-14, Delta_str=str(STORED))
    cases = [("C pass", check_c(good, old), True),
             ("C dz x1.01", check_c(dict(good, dz=good["dz"] * 1.01), old), False),
             ("C |F| x1.01", check_c(dict(good, F=good["F"] * 1.01), old), False),
             ("C lam 1/32", check_c(dict(good, lam=0.03125), old), False),
             ("C dz_full differs", check_c(dict(good, dz_full=good["dz"] * 2), old), False),
             ("A pass", check_a(a0), True),
             ("A Delta +1e-11", check_a(dict(a0, Delta_str=str(STORED + Decimal("1e-11")))), False),
             ("A not converged", check_a(dict(a0, converged=False)), False)]
    bad = [n for n, got, want in cases if got != want]
    print("selftest:", "ok" if not bad else f"WRONG on {bad}")
    return not bad


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        sys.exit(0 if selftest() else 1)
    if sys.argv[1] == "C":
        rows = [json.loads(x) for x in open(sys.argv[2]) if x.strip()]
        sys.exit(0 if len(rows) > 1 and check_c(rows[1], walk_row()) else 1)
    sys.exit(0 if check_a(json.load(open(sys.argv[2]))) else 1)
