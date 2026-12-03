#!/usr/bin/env python3
"""#1156 stage 2, follow-up (a): does float64 arithmetic or the module move rule R at D 20.043653, dx 2e-4, width 1?

    python3 s2a_check.py selftest [--mutate=bar]
    python3 s2a_check.py S2A_DIR S2_RUNS S2_VERDICT S358_RUNS S358_VERDICT OUT_CSV

Three runs of #358's driver on the same data: double-double (stage 2), #358's float64 (main's ell_collapse.py), and
the double-double module in its float64 mode (S2A_DIR, s2a.sh). Rule R and rule G of the new run come from
i1156_s2_verdict.py's functions, unchanged. The rule, written before the run (#1156):
  arithmetic  |R_f64mode - R_dd| > 0.1: float64 rounding alone, in the same module, moves rule R past the bar;
  module      |R_f64mode - R_dd| <= 0.1 and |R_f64mode - R_main| > 0.1: the module in float64 reads as in
              double-double, so the move comes from the modules' difference;
  neither     otherwise (no kept triple, or within 0.1 of both): reported as it is.
Reported, not gating: A_lo's relative difference from both runs, rule G, and the float64-mode vacuum guard's largest
|dchi(0)/dt| over the double-double and float64 guards'. selftest classifies planted readings (R_main must read
arithmetic, R_dd module, no triple neither); --mutate=bar widens the bar to 1, and the selftest must then fail.
Exit 0 on arithmetic or module (or a passing selftest), 1 otherwise.
"""
import csv
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i1156_s2_verdict import rule_g, rule_r, triples  # noqa: E402

BAR = 1.0 if "--mutate=bar" in sys.argv else 0.1
D, DX, W = 20.043653, 2e-4, 1.0
JOB = "s2_D20.0437_dx0.0002_w1"
NEW = "s2a_f64mode_D20.0437_dx0.0002_w1"
GUARD, NEW_GUARD = "g_D20.0437_dx0.0002", "g_f64mode_D20.0437_dx0.0002"


def classify(R_f, R_dd, R_main, n_kept):
    if n_kept == 0 or not math.isfinite(R_f):
        return "neither"
    if abs(R_f - R_dd) > BAR:
        return "arithmetic"
    if abs(R_f - R_main) > BAR:
        return "module"
    return "neither"


def job_row(path):
    for r in csv.DictReader(open(os.path.join(path, "s2_jobs.csv"))):
        if float(r["D"]) == D and float(r["dx"]) == DX and float(r["width"]) == W:
            return r
    raise SystemExit(f"no D {D} dx {DX} width {W} row in {path}")


if sys.argv[1] == "selftest":
    R_dd, R_main = 2.0739, 1.5443
    cases = [(R_main, 1, "arithmetic"), (R_dd, 1, "module"), (float("nan"), 0, "neither")]
    ok = True
    for R_f, k, want in cases:
        got = classify(R_f, R_dd, R_main, k)
        ok &= got == want
        print(f"planted R {R_f} kept {k}: {got} (want {want})")
    print(f"bar {BAR}: selftest {'PASS' if ok else 'FAIL'}")
    sys.exit(0 if ok else 1)

new_dir, s2_runs, s2_verdict, s358_runs, s358_verdict, out = sys.argv[1:7]
dd, main = job_row(s2_verdict), job_row(s358_verdict)
R_dd, R_main = float(dd["ruleR"]), float(main["ruleR"])
res = json.load(open(os.path.join(new_dir, NEW + "_result.json")))
rows = [json.loads(x) for x in open(os.path.join(new_dir, NEW + "_bisect.jsonl"))]
c = np.load(os.path.join(new_dir, NEW + "_central_sub.npy"))
trip = triples(c[:, 0], c[:, 1])
sel = rule_r(trip, DX)
R_f = float(np.mean(sel)) if sel else float("nan")
G_f, nG = rule_g(rows, res["A_lo"], res["A_hi"])
A_f, A_dd, A_main = res["A_lo"], float(dd["A_lo"]), float(main["A_lo"])
gd = {k: json.loads(open(os.path.join(p, g + "_bisect.jsonl")).readline())["dchi_max"]
      for k, p, g in (("f64mode", new_dir, NEW_GUARD), ("dd", s2_runs, GUARD), ("main", s358_runs, GUARD))}
outcome = classify(R_f, R_dd, R_main, len(sel))
rec = dict(D=D, dx=DX, width=W, n_runs=res["n_runs"], rel_bracket=f"{res['rel']:.2e}", capped=res["capped"],
           A_lo_f64mode=repr(A_f), A_lo_dd=repr(A_dd), A_lo_main=repr(A_main),
           A_lo_rel_diff_vs_dd=f"{(A_f - A_dd) / A_dd:+.3e}", A_lo_rel_diff_vs_main=f"{(A_f - A_main) / A_main:+.3e}",
           A_lo_rel_diff_dd_vs_main=f"{(A_dd - A_main) / A_main:+.3e}",
           triples=" ".join(f"{x[1]:.4f}" for x in trip[:10]), ruleR_kept=" ".join(f"{x:.4f}" for x in sel),
           ruleR_f64mode=f"{R_f:.4f}", ruleR_dd=f"{R_dd:.4f}", ruleR_main=f"{R_main:.4f}",
           ruleR_minus_dd=f"{R_f - R_dd:+.4f}", ruleR_minus_main=f"{R_f - R_main:+.4f}",
           gamma_f64mode=f"{G_f:.4f}", gamma_n=nG, gamma_dd=dd["gamma_fit"], gamma_main=main["gamma_fit"],
           guard_dchi_f64mode=f"{gd['f64mode']:.4e}", guard_over_dd=f"{gd['f64mode'] / gd['dd']:.4f}",
           guard_over_main=f"{gd['f64mode'] / gd['main']:.4f}", bar=BAR, outcome=outcome, wall_s=round(res["wall"]))
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rec), lineterminator="\n")
    w.writeheader()
    w.writerow(rec)
for k, v in rec.items():
    print(f"{k:28s} {v}")
sys.exit(0 if outcome in ("arithmetic", "module") else 1)
