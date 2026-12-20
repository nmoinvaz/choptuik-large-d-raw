#!/usr/bin/env python3
"""#1302 stage 4: the re-noded W102's solve against its bars (README.md here). score4.py REC.json W102.json
S4a converged, |F| <= 1e-20; S4b margin_min >= 4e-4; S4c |Delta - Delta(W102)| <= 1e-9. Its control is W101's record
in place of W102's, whose Delta differs by 5.4e-4: S4c must fail."""
import json
import sys
from decimal import Decimal

r, w = (json.load(open(p)) for p in sys.argv[1:3])
bar_c = Decimal("1e-9")
d = abs(Decimal(r["Delta_str"]) - Decimal(w["Delta_str"]))
bars = [("S4a", bool(r["converged"]) and r["F"] is not None and r["F"] <= 1e-20,
         f"converged {r['converged']}, |F| {r['F']}, {r['newton_calls']} Newton calls"),
        ("S4b", r["margin_min"] is not None and r["margin_min"] >= 4e-4, f"margin_min {r['margin_min']} (bar 4e-4)"),
        ("S4c", d <= bar_c, f"|Delta - Delta(W102)| {d:.3e} (bar {bar_c}), Delta {r['Delta_str']}")]
for n, ok, msg in bars:
    print(f"{'ok  ' if ok else 'FAIL'} {n}: {msg}")
ok = all(b[1] for b in bars)
print("seed", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
