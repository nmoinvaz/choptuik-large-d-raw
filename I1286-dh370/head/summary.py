#!/usr/bin/env python3
"""the #1286 benchmark's summary (README.md): per run the solves' seconds, Newton calls (len t_its: one Jacobian
build each; the final refresh for the sensitivities is in every mode), chord trials and taken; then each mode against
base, rep by rep, and Delta against base's, as exact sums of the two parts: the bar at each (D, M)'s value, its last
solve (the second pass of a two-pass solve), and the first passes, which stop at |F| <= 1e-14, listed apart.

    python3 summary.py [DIR]      exit 1 when a bar of README.md fails"""
import json
import os
import sys
from fractions import Fraction

d = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
runs = {}
for mode in ("base", "fixed", "adaptive", "fixedT", "adaptiveT"):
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
    for mode in ("fixed", "adaptive", "fixedT", "adaptiveT"):
        if (mode, rep) in tot:
            m = tot[mode, rep]
            print(f"rep {rep}: {mode}/base seconds {m[0] / b[0]:.3f}, Newton calls {m[1]} vs {b[1]}")
            if mode.startswith("adaptive") and not (m[0] <= 0.9 * b[0] and m[1] < b[1]):
                bad.append(f"rep {rep}: adaptive {m[0]:.1f} s and {m[1]} calls vs base {b[0]:.1f} s and {b[1]} calls")
print()
ref = runs.get(("base", 1))
worst, worst1 = Fraction(0), Fraction(0)
value = lambda r: Fraction(r["Delta"]) + Fraction(r["Delta_lo"])  # noqa: E731
for key, rs in runs.items():
    if ref is None or key == ("base", 1):
        continue
    seq = [(r["D"], r["M"]) for r in rs]
    if seq != [(r["D"], r["M"]) for r in ref]:
        bad.append(f"{key[0]} r{key[1]}: solve sequence {seq} differs from base r1's")
        continue
    for i, (r, q) in enumerate(zip(rs, ref)):
        rel = abs(value(r) - value(q)) / abs(value(q))
        last = i + 1 == len(rs) or seq[i + 1] != seq[i]  # the (D, M)'s value
        if not last:
            worst1 = max(worst1, rel)
            continue
        worst = max(worst, rel)
        if rel > Fraction(1, 10**26):
            bad.append(f"{key[0]} r{key[1]} D {r['D']} M {r['M']}: Delta differs from base r1's by {float(rel):.2e} relative")
print(f"largest relative difference of a (D, M)'s Delta from base r1's: {float(worst):.2e} (bar 1e-26)")
print(f"largest relative difference of a first pass's Delta (|F| <= 1e-14) from base r1's: {float(worst1):.2e}")
print("PASS" if not bad else "FAIL:\n  " + "\n  ".join(bad))
sys.exit(1 if bad else 0)
