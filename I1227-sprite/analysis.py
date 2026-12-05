"""Reads planted.json: where the spread is a poor error indicator, K 48 error against spread, ζ_s sensitivity. Writes analysis.md."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(H, "planted.json")))
out = []
f = lambda s: float(s)
for lev in ("0.15", "1.0"):
    a = P["variants"]["R9a"]["noise"][lev]["points"]
    out.append(f"#### noise {lev}σ, ζ_s = 1.000: points with q_max > 10 and a planted error above 1e-14\n")
    bad = [(t["Re"], t["Im"], t["q_max"], max(f(t["err48_max"]), f(t["err56_max"]))) for t in a
           if f(t["q_max"]) > 10 and max(f(t["err48_max"]), f(t["err56_max"])) > 1e-14]
    out.append("; ".join(f"{r}+{i}i: q {q}, max err {e:.2e}" for r, i, q, e in bad) or "none")
    out.append("")
    out.append(f"#### noise {lev}σ, ζ_s = 1.000: median err K 48 / median spread and median err K 56 / median spread at the step-2 points\n")
    out.append("| D | err48 / spread | err56 / spread | median spread |\n|---|---|---|---|")
    for t in a[:7]:
        out.append(f"| {t['Re']} + {t['Im']} i | {f(t['err48_med'])/f(t['spread_med']):.3g} | {f(t['err56_med'])/f(t['spread_med']):.3g} | {f(t['spread_med']):.3g} |")
    out.append("")
out.append("#### sensitivity to ζ_s: max over all step-2 and grid points of |log10(err56_med(1.001) / err56_med(1.000))| and the same for the spread, per noise level\n")
out.append("| noise | err K 48 | err K 56 | spread |\n|---|---|---|---|")
import math
for lev in ("0.0", "0.15", "1.0"):
    A = P["variants"]["R9a"]["noise"][lev]["points"]; B = P["variants"]["R9b"]["noise"][lev]["points"]
    row = [lev + "σ"]
    for k in ("err48_med", "err56_med", "spread_med"):
        row.append(f"{max(abs(math.log10(f(b[k]) / f(a[k]))) for a, b in zip(A, B) if f(a[k]) > 0 and f(b[k]) > 0):.2f}")
    out.append("| " + " | ".join(row) + " |")
open(os.path.join(H, "analysis.md"), "w").write("\n".join(out))
print("\n".join(out))
