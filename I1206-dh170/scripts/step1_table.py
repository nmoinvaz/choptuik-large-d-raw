#!/usr/bin/env python3
"""#1206 step 1 (criteria.md, "Order of work" 1): the tilted points from the I1153 records, their sigma, and the stored formula's
prediction of them.

Reads every converged record (JSON with D, M, converged, Delta_str) under RAW/I1153-*/, groups by (D, M), builds the points the fit
uses (one row per D: the M 384 value with sigma = |Delta(384) - Delta(320)| where both M exist, else the single value with
sigma = 3 m(D), m the log-linear model of the dd table's M 384 x-chart dM at D 3.04315-3.05), writes tilted_table.csv (every record) and
tilted_points.csv (the rows the fit reads), and prints the stored formula_cut.json's residual at each.

Checks (exit 1 on a failure): (1) the converged (D, M) set equals EXPECTED (a new converged record is reported and exits 2, not 1);
(2) duplicates of one (D, M) agree to 1e-12; (3) the model m(D) is within 25% of the measured pair differences at D 3.0425 and 3.0430,
and the control (slope halved) must fail that; (4) the stored formula is within 3.5 sigma of every used row, and the control
(c_0 + 1e-9) must fail that.
    python3 step1_table.py [--raw DIR] [--hp DIR] [--data-commit SHA] [--out DIR]
"""
import csv
import glob
import json
import os
import subprocess
import sys

import mpmath as mp
import numpy as np

arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
RAW = arg("--raw", os.path.expanduser("~/Source/choptuik-large-d-raw-push"))
HP = arg("--hp", os.path.expanduser("~/Source/choptuik-1206/hp"))
COMMIT = arg("--data-commit", "fae52d9b")
OUT = arg("--out", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "step1"))
os.makedirs(OUT, exist_ok=True)
mp.mp.dps = 60

EXPECTED = {(3.031, 320), (3.0325, 320), (3.033, 384), (3.035, 320), (3.036, 384), (3.038, 384), (3.03875, 320), (3.04, 320),
            (3.0425, 320), (3.0425, 384), (3.043, 320), (3.043, 384), (3.04315, 320), (3.04315, 384)}
DUP = 3.04315            # the dd table holds this solve (M 384): not a tilted row
FACTOR, PAIR_TOL, MAXS = 3.0, 0.25, 3.5


def records():
    """{(D, M): [(path, Delta mpf, record)]} of the converged records"""
    out = {}
    for f in sorted(glob.glob(os.path.join(RAW, "I1153-*", "**", "*.json"), recursive=True)):
        try:
            r = json.load(open(f))
        except Exception:
            continue
        if not (isinstance(r, dict) and r.get("converged") is True and "Delta_str" in r and "D" in r and "M" in r):
            continue
        out.setdefault((round(float(r["D"]), 6), int(r["M"])), []).append((os.path.relpath(f, RAW), mp.mpf(r["Delta_str"]), r))
    return out


def dd_dM():
    """(D, dM) of the dd table's M 384 x-chart rows D 3.0431-3.0501 at COMMIT"""
    blob = subprocess.run(["git", "-C", HP, "show", f"{COMMIT}:hp/data/delta_dd.csv"], check=True, capture_output=True, text=True).stdout
    rows = [r for r in csv.DictReader(blob.splitlines()) if r["run"] == "lowD-M384" and 3.0431 <= float(r["D"]) <= 3.0501]
    return [(float(r["D"]), float(r["Delta_err"])) for r in rows]


def stored():
    J = json.load(open(os.path.join(HP, "data", "formula_cut.json")))
    return [mp.mpf(c) for c in J["c"]], mp.mpf(J["n_s"])


def formula(c, ns, D):
    u = (2 * ((mp.mpf(repr(D)) if os.environ.get("D_READER", "exact") == "exact" else mp.mpf(D)) - 2) - (1 + ns)) / (1 - ns)
    r = mp.sqrt(u * u - 1)
    z = u - r if abs(u - r) <= abs(u + r) else u + r
    x = 2 * z - 1
    t0, t1, s = mp.mpf(1), x, c[0] + c[1] * x
    for ck in c[2:]:
        t0, t1 = t1, 2 * x * t1 - t0
        s += ck * t1
    return s


def main():
    rec = records()
    keys = set(rec)
    status = 0
    if keys != EXPECTED:
        print("converged (D, M) set differs from EXPECTED:\n  new:", sorted(keys - EXPECTED), "\n  missing:", sorted(EXPECTED - keys))
        status = 2 if not (EXPECTED - keys) else 1
    for k, v in sorted(rec.items()):
        spread = max(abs(x[1] - v[0][1]) for x in v)
        if spread > mp.mpf("1e-12"):
            print(f"FAIL (2) duplicates of {k} differ by {mp.nstr(spread, 3)}: {[x[0] for x in v]}")
            status = 1
    dm = dd_dM()
    D_, y_ = np.array([d for d, _ in dm]), np.log([e for _, e in dm])
    b, a = np.polyfit(D_, y_, 1)
    pair = {}
    for D in (3.0425, 3.043):
        pair[D] = abs(float(rec[(D, 384)][0][1] - rec[(D, 320)][0][1]))
    ok = lambda b_: all(abs(np.exp(a + b_ * D) / p - 1) <= PAIR_TOL for D, p in pair.items())  # noqa: E731
    print(f"m(D) = exp({a:.4f} + {b:.4f} D) from {len(dm)} rows; slope {b:.1f} per unit D")
    for D, p in pair.items():
        print(f"  D {D}: measured pair difference {p:.4e}, model {np.exp(a + b * D):.4e}, ratio {np.exp(a + b * D) / p:.3f}")
    r3, c3 = ok(b), ok(b / 2)
    print(f"check (3): model within {PAIR_TOL:.0%} of the pairs: {'PASS' if r3 else 'FAIL'}; control (slope halved) {'fires (fails the check)' if not c3 else 'DOES NOT FIRE'}")
    status = max(status, 0 if (r3 and not c3) else 1)

    table, points = [], []
    for (D, M), v in sorted(rec.items()):
        table.append(dict(D=D, M=M, Delta=mp.nstr(v[0][1], 25), n_records=len(v), source=v[0][0], A=v[0][2].get("A"), F=v[0][2].get("F")))
    for D in sorted({k[0] for k in rec}):
        if D == DUP:
            continue
        if (D, 384) in rec and (D, 320) in rec:
            M, val, sig, kind = 384, rec[(D, 384)][0][1], pair[D], "pair"
        else:
            M = 384 if (D, 384) in rec else 320
            val, sig, kind = rec[(D, M)][0][1], FACTOR * float(np.exp(a + b * D)), f"model{FACTOR:g}x"
        points.append(dict(D=D, M=M, Delta=mp.nstr(val, 30), sigma=f"{sig:.6e}", sigma_kind=kind, source=rec[(D, M)][0][0]))
    for name, rows in (("tilted_table.csv", table), ("tilted_points.csv", points)):
        with open(os.path.join(OUT, name), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    c, ns = stored()
    c_bad = list(c)
    c_bad[0] += mp.mpf("1e-9")
    print("\nstored formula_cut.json (n_s %g, K %d) against the rows the fit reads:" % (ns, len(c) - 1))
    print(f"{'D':>9} {'M':>4} {'sigma':>10} {'kind':>9} {'formula - Delta':>16} {'in sigma':>9} {'with c0+1e-9':>13}")
    worst, worst_bad = 0.0, 0.0
    for p in points:
        D, v, s = p["D"], mp.mpf(p["Delta"]), float(p["sigma"])
        r, rb = float((formula(c, ns, D) - v) / s), float((formula(c_bad, ns, D) - v) / s)
        worst, worst_bad = max(worst, abs(r)), max(worst_bad, abs(rb))
        print(f"{D:9.6g} {p['M']:4d} {s:10.3e} {p['sigma_kind']:>9} {float(formula(c, ns, D) - v):16.4e} {r:9.2f} {rb:13.2f}")
    print(f"check (4): max |r| {worst:.2f} {'<=' if worst <= MAXS else '>'} {MAXS}: {'PASS' if worst <= MAXS else 'FAIL'}; "
          f"control max |r| {worst_bad:.2f}: {'fires' if worst_bad > MAXS else 'DOES NOT FIRE'}")
    status = max(status, 0 if (worst <= MAXS and worst_bad > MAXS) else 1)
    print(f"\n(D, M) set: {len(keys)} converged; raw {RAW} at {subprocess.run(['git', '-C', RAW, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()}")
    sys.exit(status)


if __name__ == "__main__":
    main()
