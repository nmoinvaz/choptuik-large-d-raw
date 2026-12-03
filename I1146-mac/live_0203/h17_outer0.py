#!/usr/bin/env python3
"""h17 outer 0 against the pre-registered prediction (#1146, comment 7349713087). Usage: h17_outer0.py nk.jsonl rls.jsonl"""
import json, sys
nk = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
rl = [json.loads(l) for l in open(sys.argv[2]) if l.strip()]
# consistency: h15 outer 0's target solve dDelta against its release_ls record
h15 = [r for r in rl if r.get("harm") == 15]
t15 = [r for r in nk if r.get("event") == "solve" and r.get("tag") == "h15 outer 0 target"]
print("h15 outer 0 nk target dDelta  ", t15[0]["dDelta"], " release_ls dDelta_full", h15[0]["dDelta_full"],
      " equal:", t15[0]["dDelta"] == h15[0]["dDelta_full"])
pend15 = h15[-1]["dDelta_full"]
t17 = [r for r in nk if r.get("event") == "solve" and r.get("tag") == "h17 outer 0 target"][0]
d17 = t17["dDelta"]
own = d17 - pend15
pred_d, pred_own = -2.37e-25, -3.76e-26
print(f"h17 outer 0 dDelta (nk target solve) {d17:.4e}  predicted {pred_d:.3e}  ratio {d17/pred_d:.3f}")
print(f"h15 untaken pending                  {pend15:.4e}")
print(f"h17 own shift = dDelta - pending     {own:.4e}  predicted {pred_own:.3e}  ratio {own/pred_own:.3f}")
lo, hi = -4.13e-26, -3.38e-26
r = own / pred_own
v = "OK" if lo <= own <= hi else ("WATCH" if 0.5 <= r <= 2 else "BAD")
print("verdict on own shift:", v, "(OK band", lo, "to", hi, ")")
print("taken step:", abs(d17) > 1e-25)
