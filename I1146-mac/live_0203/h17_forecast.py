#!/usr/bin/env python3
"""What D 50000's measured h17 outer 0 means for the stop rule's (b) at h17 (#1146). A forecast, not a verdict.
s_17 = taken + pending_1 - carried = (outer 0 dDelta - carried) + pending_1 = own0 + pending_1, when outer 0's step is the one
taken step. Usage: h17_forecast.py release_ls.jsonl"""
import json, sys
rl = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
h15 = [r for r in rl if r["harm"] == 15][-1]["dDelta_full"]
d0 = [r for r in rl if r["harm"] == 17 and r["outer"] == 0][0]["dDelta_full"]
own0 = d0 - h15
s15 = -7.510260e-25  # far_shifts.csv, D 50000 h15 (taken + pending - carried)
rho_pre = 4.8758e-02  # stop_rule_D10000.log: the largest ratio fitted without s_N, D 20000's h15 -> h17 fall
thr = rho_pre * abs(s15)
print(f"own shift at outer 0 {own0:.4e}; h15 shift {s15:.4e}; (b) needs |s_17| <= {rho_pre} * |s_15| = {thr:.4e}")
print(f"pending_1 that passes (b): s_17 = own0 + pending_1 within +-{thr:.4e}: pending_1 >= {-thr - own0:+.3e} (no outer 1 pending of the predicted sign does)")
print(f"{'pending_1':>11} {'s_17':>11} {'fall |s17/s15|':>15} {'(b)':>5}")
for p in (-8.6e-26, -5e-26, -1.1e-26, 0.0, 1.5e-26):
    s17 = own0 + p
    f = abs(s17) / abs(s15)
    print(f"{p:11.2e} {s17:11.3e} {f:15.4e} {'pass' if f <= rho_pre else 'FAIL':>5}")
