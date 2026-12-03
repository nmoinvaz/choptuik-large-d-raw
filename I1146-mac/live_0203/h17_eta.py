#!/usr/bin/env python3
"""#1146: ETA of h17 outer 0's completion line from h15 outer 0's inner phase. Usage: h17_eta.py rls.log"""
import re
import sys
from datetime import datetime, timedelta

t = open(sys.argv[1]).read()
it = lambda tag, n: float(re.search(rf"nk {tag} outer 0 lam 1 inner it {n}: .*?, ([0-9.]+) s", t).group(1))
h15_0, h15_1 = it("h15", 0), it("h15", 1)
h17_0 = it("h17", 0)
jac = float(re.search(r"formed .*kfreeze 15, h17 outer 0 lam 1 inner it 0\): Jacobian ([0-9.]+) s", t).group(1))
r = h15_1 / h15_0
lo, hi = (h17_0 - jac) * r, h17_0 * r
done = datetime(2026, 12, 3, 1, 4, 28)  # rls.log mtime 2026-12-02 17:04:28 PST on mm5, UTC-8
print(f"h15 inner it 0 {h15_0:.0f} s, it 1 {h15_1:.0f} s, ratio {r:.3f}")
print(f"h17 inner it 0 {h17_0:.0f} s, of it the new preconditioner's Jacobian {jac:.0f} s")
print(f"h17 inner it 1 at the h15 ratio: {lo:.0f} s (preconditioner reused) to {hi:.0f} s (rebuilt)")
print(f"inner it 0 ended {done:%Y-%m-%d %H:%M} UTC; completion line {done + timedelta(seconds=lo):%H:%M} to {done + timedelta(seconds=hi):%H:%M} UTC")
pp15, pp17 = 6620.9 / 12, (h17_0 - jac) / 2
print(f"per product, inner it 0: h15 {pp15:.0f} s (12 products), h17 {pp17:.0f} s (2 products, after the Jacobian)")
