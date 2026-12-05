#!/usr/bin/env python3
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fitlib as L  # noqa: E402

rows = L.load_a7_rows()
sel = sorted((r for r in rows if 40 <= r.D <= 700), key=lambda r: r.D)
print(f"{len(sel)} rows with D in [40, 700] of {len(rows)}")
print("D group sigma tag(first 50)")
for r in sel:
    print(f"{r.Ds:>20} {r.group:7s} {r.role:4s} {r.sigma:.2e} {r.tag[:60]}")
