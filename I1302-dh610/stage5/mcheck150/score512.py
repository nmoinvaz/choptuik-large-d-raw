#!/usr/bin/env python3
"""Bar T of README.md: score512.py A256.json A320.json A384.json A512.json [--mutate]. Exits 0 on PASS, 1 otherwise."""
import json
import sys
from decimal import Decimal, getcontext
getcontext().prec = 50
mut = "--mutate" in sys.argv
r = [json.load(open(p)) for p in sys.argv[1:] if not p.startswith("--")]
assert [x["M"] for x in r] == [256, 320, 384, 512], "sizes"
assert len({str(x["D"]) for x in r}) == 1, "one D"
v = [Decimal(x["Delta_str"]) for x in r]
s1 = all(x["converged"] and x["F"] <= 1e-20 for x in r)
d1, d2, d3 = v[1] - v[0], v[2] - v[1], v[3] - (v[0] if mut else v[2])
q = abs(d3 / d2)
t = "PASS" if q <= Decimal("0.1") else "WATCH" if q <= Decimal("0.5") else "FAIL"
print(f"S1 {'ok' if s1 else 'FAIL'}; d1 {d1:.6e}, d2 {d2:.6e}, d3 {d3:.6e}, |d3/d2| {q:.4f}: T {t}; "
      f"Delta(512) - Delta(320) {d2 + d3:.6e}, Delta(512) {v[3]}")
sys.exit(0 if s1 and t == "PASS" else 1)
