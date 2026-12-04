"""P1: p_min (pivots[0] of the record of the step from each state) against D, #603's four chains and the
order-293 chain (ks_chain3b, I966-dh370). Reads stored records only. Usage: p1_pmin.py RAWDIR"""
import json, sys, math, os
import numpy as np
RAW = sys.argv[1]
def recs(rel):
    out = []
    for line in open(os.path.join(RAW, rel)):
        line = line.strip()
        if line:
            r = json.loads(line)
            if r.get("pivots"):
                out.append((r["D0"], r["pivots"][0], r["pivots"][1], r.get("a_max"), rel))
    return out
c603 = []
for f in ["I603-win2/chain/anm_run.jsonl", "I603-win2/chain_ns/anm_run.jsonl", "I603-win2/chain_nat/anm_run.jsonl",
          "I603-win2/chain_nsr/anm_run.jsonl"]:
    c603 += recs(f)
c603.sort()
k293 = recs("I1087-mac/chain/ks_chain3b_legs_anm_run.jsonl")
k293.sort()
print("order-130 (#603): %d records with pivots, D %.4f..%.4f" % (len(c603), c603[0][0], c603[-1][0]))
print("order-293 (ks_chain3b): %d records with pivots, D %.4f..%.4f" % (len(k293), k293[0][0], k293[-1][0]))
def slope(rs, lo, hi):
    x = np.array([r[0] for r in rs if lo <= r[0] <= hi]); y = np.log([r[1] for r in rs if lo <= r[0] <= hi])
    if len(x) < 3: return None
    A = np.vstack([x, np.ones_like(x)]).T
    m, c = np.linalg.lstsq(A, y, rcond=None)[0]
    return m, len(x), float(np.max(np.abs(A @ [m, c] - y)))
print("\nlocal slope d ln p_min/dD (order 130), windows of 3 in D (n states, max |resid| in ln):")
for lo in np.arange(240, 259, 3.0):
    s = slope(c603, lo, lo + 3)
    if s: print("  D %.0f-%.0f: slope %+.3f  n=%d  maxres %.3f" % (lo, lo + 3, *s))
s = slope(c603, 246, 253.5); print("  246-253.5: slope %+.3f n=%d maxres %.3f (note quotes -1.44)" % s)
s = slope(c603, 253.5, 259.9); print("  253.5-259.9: slope %+.3f n=%d maxres %.3f" % s)
print("\nselected order-130 states (D, p_min, p_max, a_max):")
sel = [r for r in c603 if abs(r[0] - round(r[0])) < 0.3 and r[0] > 225][::1]
for D in [225.13, 230, 235.13, 240, 245.64, 250.17, 253.0, 255.05, 257.0, 258.0, 259.0, 259.5, 259.8, 259.8997]:
    r = min(c603, key=lambda t: abs(t[0] - D)); print("  D %.4f p_min %.3e p_max %.3e" % (r[0], r[1], r[2]))
print("\norder-293 (ks_chain3b) p_min:")
for D in [237.7, 240, 245.56, 250.1, 254.59, 255.8, 258.2, 260.25, 262.38, 263.6]:
    r = min(k293, key=lambda t: abs(t[0] - D)); print("  D %.4f p_min %.3e p_max %.3e" % (r[0], r[1], r[2]))
s = slope(k293, 240, 263.7); print("  slope 240-263.7: %+.3f n=%d maxres %.3f" % s)
# the ratio at matched D
print("\nratio p_min(293)/p_min(130) at the order-130 states D>=250 within 0.05 of an order-293 state:")
for r in c603:
    if r[0] >= 250:
        q = min(k293, key=lambda t: abs(t[0] - r[0]))
        if abs(q[0] - r[0]) < 0.06: print("  D %.4f  p130 %.2e  p293(D %.4f) %.2e  ratio %.1e" % (r[0], r[1], q[0], q[1], q[1] / r[1]))
# table for report
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "p1_pmin.csv"), "w") as f:
    f.write("order,D,pivot_min,pivot_max\n")
    for r in c603: f.write("130,%.10f,%.6e,%.6e\n" % (r[0], r[1], r[2]))
    for r in k293: f.write("293,%.10f,%.6e,%.6e\n" % (r[0], r[1], r[2]))
