#!/usr/bin/env python3
"""#1152 stage 1's verdict: the pass criteria of notes/LOW_D_BELOW.md 4.2 and the predictions of 4.3, applied in order.

    python3 s1_verdict.py RUN_DIR DELTA_ALL_CSV SERIES_CSV OUT_DIR      # the run's s1_*_result.json files
    python3 s1_verdict.py jobs                                          # the 14 jobs: n dx width cap prefix
    python3 s1_verdict.py selftest [--mutate=bar]                       # planted readings with known verdicts
                                                                        # (--mutate=bar: bar 0.4; must exit 1)

DELTA_ALL_CSV is hp/data/delta_all.csv of choptuik-large-d (true Delta at the controls 3.05 and 3.1); SERIES_CSV is
I1152-mac/series_3p02.csv (prediction (a): the M 512, k <= 8 sum at 3.02 and 3.03). Bland's 2.083 is his Table 4.4
(I1152-mac/bland_vs_ours.csv). Bar 0.04 throughout, as 4.2 fixes it.
Order: missing or capped jobs; the control that must fail (the 3.05 bar on the 3.1 runs; if it passes, void); the CSS
signature (fewer than two valid triples in every target run); criterion 1 (controls within the bar of the true Delta at
each dx); a target with fewer than three valid triples has no reading; criteria 2 (dx 4e-4 against 2e-4 at 3.02 and
3.03) and 3 (widths 1 and 0.5 at dx 4e-4, every D), whose failure is (d)'s signature; then 4: the 3.02 reading at the
finest dx (1e-4), minus the 3.05 control's error at that dx, within the bar of (a)'s 2.2033 or of Bland's 2.083, else
(c). The 3.03 - 3.02 difference (0.110 under (a)) and the dx 1e-4 against 2e-4 difference are printed; 4.2 fixes no
bar for them.
Writes stage1_readings.csv, stage1_triples.csv and stage1_verdict.csv into OUT_DIR. Exit 0 when the verdict is made
(whatever it is), 1 when the selftest fails, 2 when jobs are missing.
"""
import csv
import json
import math
import os
import sys

import numpy as np

BAR = 0.4 if "--mutate=bar" in sys.argv else 0.04
BLAND = 2.083
JOBS = [(3.02, 1e-4, 1.0), (3.05, 1e-4, 1.0),
        (3.02, 2e-4, 1.0), (3.03, 2e-4, 1.0), (3.05, 2e-4, 1.0), (3.1, 2e-4, 1.0),
        (3.02, 4e-4, 1.0), (3.03, 4e-4, 1.0), (3.05, 4e-4, 1.0), (3.1, 4e-4, 1.0),
        (3.02, 4e-4, 0.5), (3.03, 4e-4, 0.5), (3.05, 4e-4, 0.5), (3.1, 4e-4, 0.5)]
TARGETS, CONTROLS = (3.02, 3.03), (3.05, 3.1)
CAP = {1e-4: 9000, 2e-4: 2400, 4e-4: 900}  # wall seconds per job: about 3x the pilot's estimate on mm5


def name(D, dx, w):
    return f"s1_D{D:g}_dx{dx:g}_w{w:g}"


def verdict(res, true, pred_a):
    """res: {(D, dx, w): result dict or None}. Returns (verdict, rows), rows = (criterion, job, value, bar, result)."""
    rows = []
    R = {k: (v["reading"] if v else math.nan) for k, v in res.items()}
    missing = [name(*k) for k, v in res.items() if v is None]
    capped = [name(*k) for k, v in res.items() if v and v.get("capped")]
    for m in missing:
        rows.append(("missing", m, "", "", "FAIL"))
    if missing:
        return "incomplete: jobs missing", rows
    void = False
    for k in res:
        if k[0] == 3.1:
            d = abs(R[k] - true[3.05])
            hit = d < BAR
            void |= hit
            rows.append(("must-fail: 3.05 bar on the 3.1 run", name(*k), f"{d:.4f}", BAR,
                         "PASSED (void)" if hit else "fails, as it must"))
    if void:
        return "void: the 3.05 bar accepts the 3.1 run", rows
    nv = {k: res[k]["n_valid"] for k in res if k[0] in TARGETS}
    for k, v in nv.items():
        rows.append(("valid triples", name(*k), v, ">= 3 for a reading", "ok" if v >= 3 else "no reading"))
    if all(v < 2 for v in nv.values()):
        return "(b): fewer than two valid triples in every target run", rows
    c1 = True
    for k in res:
        if k[0] in CONTROLS:
            d = R[k] - true[k[0]]
            ok = abs(d) < BAR
            c1 &= ok
            rows.append(("1 control", name(*k), f"{d:+.4f}", BAR, "PASS" if ok else "FAIL"))
    if not c1:
        return "not decisive: a control misses the true Delta (criterion 1); stage 2", rows
    if any(math.isnan(R[k]) for k in res if k[0] in TARGETS):
        return "not decisive: a target run has fewer than three valid triples", rows
    c23 = True
    for D in TARGETS:
        d = R[(D, 4e-4, 1.0)] - R[(D, 2e-4, 1.0)]
        ok = abs(d) < BAR
        c23 &= ok
        rows.append(("2 convergence dx 4e-4 - 2e-4", f"D {D:g}", f"{d:+.4f}", BAR, "PASS" if ok else "FAIL"))
    for D in TARGETS + CONTROLS:
        d = R[(D, 4e-4, 1.0)] - R[(D, 4e-4, 0.5)]
        ok = abs(d) < BAR
        c23 &= ok
        rows.append(("3 universality w 1 - w 0.5", f"D {D:g}", f"{d:+.4f}", BAR, "PASS" if ok else "FAIL"))
    d = R[(3.02, 2e-4, 1.0)] - R[(3.02, 1e-4, 1.0)]
    rows.append(("info dx 2e-4 - 1e-4", "D 3.02", f"{d:+.4f}", "none fixed", "info"))
    for dx in (4e-4, 2e-4):
        d = R[(3.03, dx, 1.0)] - R[(3.02, dx, 1.0)]
        rows.append(("info 3.03 - 3.02", f"dx {dx:g}", f"{d:+.4f}", f"(a) {pred_a[3.03] - pred_a[3.02]:.4f}", "info"))
    corr = {}
    for dx, w in ((1e-4, 1.0), (2e-4, 1.0), (4e-4, 1.0), (4e-4, 0.5)):
        e = R[(3.05, dx, w)] - true[3.05]
        corr[(dx, w)] = R[(3.02, dx, w)] - e
        rows.append(("4 corrected 3.02 reading", f"dx {dx:g} w {w:g}", f"{corr[(dx, w)]:.4f}",
                     f"(a) {pred_a[3.02]:.4f}, Bland {BLAND}",
                     f"(a) {corr[(dx, w)] - pred_a[3.02]:+.4f}, Bland {corr[(dx, w)] - BLAND:+.4f}"))
    if not c23:
        return "(d)'s signature: readings differ in dx or between families (criteria 2-3)", rows
    c = corr[(1e-4, 1.0)]
    near_a, near_b = abs(c - pred_a[3.02]) < BAR, abs(c - BLAND) < BAR
    v = ("ambiguous" if near_a and near_b else "(a): the continued family" if near_a
         else "Bland's point" if near_b else "(c): a converged, universal reading away from both")
    return v + (f" (capped jobs: {', '.join(capped)})" if capped else ""), rows


def selftest():
    true = {3.05: 2.484927163788103, 3.1: 2.773310704082209}
    pred_a = {3.02: 2.203344858646, 3.03: 2.313268307356}
    bias = -0.027

    def planted(t302, t303, nvalid=5, w05=0.0, ctrl=0.0):
        res = {}
        for D, dx, w in JOBS:
            base = {3.02: t302, 3.03: t303, 3.05: true[3.05] + ctrl, 3.1: true[3.1]}[D] + bias
            base += w05 if (w == 0.5 and D in TARGETS) else 0.0
            nv = nvalid if D in TARGETS else 5
            res[(D, dx, w)] = dict(reading=base if nv >= 3 else math.nan, n_valid=nv, capped=False)
        return res

    cases = [("(a)", planted(pred_a[3.02], pred_a[3.03]), "(a)"),
             ("Bland", planted(BLAND, 2.20), "Bland"),
             ("(c)", planted(2.32, 2.42), "(c)"),
             ("(b)", planted(0, 0, nvalid=1), "(b)"),
             ("controls off", planted(pred_a[3.02], pred_a[3.03], ctrl=0.08), "not decisive"),
             ("families differ", planted(pred_a[3.02], pred_a[3.03], w05=0.06), "(d)"),
             ("missing", {**planted(pred_a[3.02], pred_a[3.03]), (3.02, 1e-4, 1.0): None}, "incomplete")]
    if BAR > 0.1:  # --mutate=bar: the must-fail control then passes, so this case must FAIL
        cases = [("(a) under the widened bar", planted(pred_a[3.02], pred_a[3.03]), "(a)")]
    ok = True
    for label, res, want in cases:
        v, _ = verdict(res, true, pred_a)
        good = v.startswith(want)
        ok &= good
        print(f"planted {label}: verdict '{v}' -> {'PASS' if good else 'FAIL'} (want {want})")
    print("selftest", "PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    if sys.argv[1] == "selftest":
        sys.exit(0 if selftest() else 1)
    if sys.argv[1] == "jobs":
        for D, dx, w in JOBS:
            print(f"{round(D - 2, 6):g} {dx:g} {w:g} {CAP[dx]} {name(D, dx, w)}")
        sys.exit(0)
    run_dir, delta_csv, series_csv, out_dir = sys.argv[1:5]
    true = {}
    for r in csv.DictReader(line for line in open(delta_csv) if not line.startswith("#")):
        true[round(float(r["D"]), 6)] = float(r["Delta"])
    pred_a = {}
    for r in csv.DictReader(open(series_csv)):
        if r["series"] == "M512" and r["kmax"] == "8":
            pred_a[round(float(r["D"]), 6)] = float(r["sum"])
    res, rrows, trows = {}, [], []
    for D, dx, w in JOBS:
        p = os.path.join(run_dir, name(D, dx, w))
        res[(D, dx, w)] = json.load(open(p + "_result.json")) if os.path.exists(p + "_result.json") else None
        v = res[(D, dx, w)]
        if v is None or "reading" not in v:
            res[(D, dx, w)] = None
            rrows.append(dict(D=D, dx=dx, width=w, status="missing"))
            continue
        tD = true.get(D)
        rrows.append(dict(D=D, dx=dx, width=w, status="capped" if v["capped"] else "done", A_lo=repr(v["A_lo"]),
                          rel_bracket=f"{v['rel']:.2e}", n_runs=v["n_runs"], n_extrema=v["n_extrema"],
                          n_valid=v["n_valid"], triple2=f"{v['delta_triples'][1]:.4f}" if v["n_valid"] > 1 else "",
                          triple3=f"{v['delta_triples'][2]:.4f}" if v["n_valid"] > 2 else "",
                          reading=f"{v['reading']:.4f}", Delta_true=f"{tD:.6f}" if tD else "",
                          err=f"{v['reading'] - tD:+.4f}" if tD else "", wall_s=f"{v['wall']:.0f}",
                          host=v["host"], ell_collapse_sha256=v["ell_collapse_sha256"],
                          s1_evolve_sha256=v["s1_evolve_sha256"]))
        c = np.load(p + "_central_sub.npy")
        t, chi = c[:, 0], c[:, 1]
        d = np.diff(chi)
        tk = t[np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0] + 1]
        j = 0
        for k in range(1, len(tk) - 1):
            a, b = tk[k] - tk[k - 1], tk[k + 1] - tk[k]
            rho = b / a
            if not 0 < rho < 1:
                continue
            j += 1
            Ts = tk[k + 1] + b * rho / (1 - rho)
            trows.append(dict(D=D, dx=dx, width=w, triple=j, t_a=f"{tk[k - 1]:.6f}", t_b=f"{tk[k]:.6f}",
                              t_c=f"{tk[k + 1]:.6f}", Delta_est=f"{-2 * np.log(rho):.4f}", Tstar_est=f"{Ts:.6f}",
                              Tstar_minus_tc_over_dx=f"{(Ts - tk[k + 1]) / dx:.1f}", in_rule=int(j in (2, 3))))
    v, vrows = verdict(res, true, pred_a)
    os.makedirs(out_dir, exist_ok=True)
    for fn, rows, fields in (("stage1_readings.csv", rrows, list(max(rrows, key=len))),
                             ("stage1_triples.csv", trows, list(trows[0]) if trows else ["D"]),
                             ("stage1_verdict.csv", [dict(criterion=a, job=b, value=c, bar=d, result=e)
                                                     for a, b, c, d, e in vrows] +
                              [dict(criterion="verdict", job="", value="", bar=BAR, result=v)],
                              ["criterion", "job", "value", "bar", "result"])):
        with open(os.path.join(out_dir, fn), "w", newline="") as fh:
            wr = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n", restval="")
            wr.writeheader()
            wr.writerows(rows)
    for a, b, c, d, e in vrows:
        print(f"{a:34s} {str(b):26s} {str(c):>8s}  bar {d}  {e}")
    print("VERDICT:", v)
    sys.exit(2 if v.startswith("incomplete") else 0)
