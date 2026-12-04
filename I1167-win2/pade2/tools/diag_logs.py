"""diag_logs.py WIN_PEAK.TXT MAC_PEAK.TXT: per optimization of two `pade_twin_peak.py peak` logs, whether the Newton step counts, the rank,
the stage count and the dual's stage and threshold agree, and the per-stage largest relative difference of tau (the central point), over the
36 optimizations. A branch decision that differs (a stop test, a centring flag) would show as a different step count."""
import collections
import math
import re
import sys


def parse(p):
    recs, cur = [], []
    for l in open(p, encoding="utf-8", errors="replace"):
        m = re.search(r"stage (\d+): t ([\d.e+]+), tau ([\d.]+), Newton decrement ([\d.e+-]+), steps (\d+)", l)
        if m:
            cur.append(dict(k=int(m[1]), t=float(m[2]), tau=float(m[3]), dec=float(m[4]), steps=int(m[5])))
            continue
        m = re.search(r"P in \[([\d.]+), ([\d.]+)\] \(gap ([\d.e+-]+); dual from t ([\d.e+]+), thr ([\d.e+-]+)\).*?(\d+) stages, (\d+) Newton steps, rank (\d+)", l)
        if m:
            recs.append(dict(stages=cur, lo=float(m[1]), hi=float(m[2]), gap=float(m[3]), t=float(m[4]), thr=m[5], nst=int(m[6]), newton=int(m[7]), rank=int(m[8])))
            cur = []
    return recs


W, M = parse(sys.argv[1]), parse(sys.argv[2])
print(len(W), "and", len(M), "optimizations")
print("different rank:", sum(a["rank"] != b["rank"] for a, b in zip(W, M)), "| different Newton steps:", sum(a["newton"] != b["newton"] for a, b in zip(W, M)),
      "| different stage count:", sum(a["nst"] != b["nst"] for a, b in zip(W, M)), "| different dual stage (dual from t):", sum(a["t"] != b["t"] for a, b in zip(W, M)),
      "| different threshold:", sum(a["thr"] != b["thr"] for a, b in zip(W, M)))
print("records whose per-stage step counts differ:", sum(any(s["steps"] != u["steps"] for s, u in zip(a["stages"], b["stages"])) for a, b in zip(W, M)))
print("largest relative difference of tau over the records, per stage:")
for k in range(max(len(a["stages"]) for a in W)):
    d = max(abs(a["stages"][k]["tau"] - b["stages"][k]["tau"]) / a["stages"][k]["tau"] for a, b in zip(W, M) if k < len(a["stages"]) and k < len(b["stages"]))
    print(f"  stage {k + 1}: {d:.1e}")
