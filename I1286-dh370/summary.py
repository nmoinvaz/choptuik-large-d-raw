#!/usr/bin/env python3
"""the #1286 benchmark's summary (README.md): per run the solves' seconds, Newton calls (len t_its: one Jacobian
build each; the final refresh for the sensitivities is in every mode), chord trials and taken; then each mode against
base, rep by rep, and Delta at every solve against base's, as exact sums of the two parts.

    python3 summary.py [DIR]      exit 1 when a bar of README.md fails"""
import json
import os
import sys
from fractions import Fraction

d = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
runs = {}
for mode in ("base", "fixed", "adaptive"):
    for rep in (1, 2):
        p = os.path.join(d, f"{mode}_r{rep}_points.jsonl")
        if os.path.exists(p):
            runs[mode, rep] = [json.loads(ln) for ln in open(p) if ln.strip()]
bad = []
print(f"{'run':12} {'solves':>6} {'conv':>5} {'seconds':>9} {'newton':>7} {'trials':>7} {'taken':>6} {'chord s':>8}")
tot = {}
for (mode, rep), rs in runs.items():
    sec = sum(r["seconds"] for r in rs)
    calls = sum(len(r.get("t_its", [])) for r in rs)
    tr = sum(r.get("chord_trials", 0) for r in rs)
    tk = sum(r.get("chord_taken", 0) for r in rs)
    cs = sum(r.get("chord_seconds", 0.0) for r in rs)
    conv = sum(bool(r.get("converged")) for r in rs)
    tot[mode, rep] = (sec, calls)
    print(f"{mode + ' r' + str(rep):12} {len(rs):6d} {conv:5d} {sec:9.1f} {calls:7d} {tr:7d} {tk:6d} {cs:8.1f}")
    if conv != len(rs):
        bad.append(f"{mode} r{rep}: {len(rs) - conv} solves not converged")
print()
for rep in (1, 2):
    if ("base", rep) not in tot:
        continue
    b = tot["base", rep]
    for mode in ("fixed", "adaptive"):
        if (mode, rep) in tot:
            m = tot[mode, rep]
            print(f"rep {rep}: {mode}/base seconds {m[0] / b[0]:.3f}, Newton calls {m[1]} vs {b[1]}")
            if mode == "adaptive" and not (m[0] <= 0.9 * b[0] and m[1] < b[1]):
                bad.append(f"rep {rep}: adaptive {m[0]:.1f} s and {m[1]} calls vs base {b[0]:.1f} s and {b[1]} calls")
print()
ref = runs.get(("base", 1))
worst = Fraction(0)
for key, rs in runs.items():
    if ref is None or key == ("base", 1):
        continue
    seq = [(r["D"], r["M"]) for r in rs]
    if seq != [(r["D"], r["M"]) for r in ref]:
        bad.append(f"{key[0]} r{key[1]}: solve sequence {seq} differs from base r1's")
        continue
    for r, q in zip(rs, ref):
        a = Fraction(r["Delta"]) + Fraction(r["Delta_lo"])
        b = Fraction(q["Delta"]) + Fraction(q["Delta_lo"])
        rel = abs(a - b) / abs(b)
        worst = max(worst, rel)
        if rel > Fraction(1, 10**26):
            bad.append(f"{key[0]} r{key[1]} D {r['D']} M {r['M']}: Delta differs from base r1's by {float(rel):.2e} relative")
print(f"largest relative Delta difference from base r1: {float(worst):.2e} (bar 1e-26)")
print("PASS" if not bad else "FAIL:\n  " + "\n  ".join(bad))
sys.exit(1 if bad else 0)
