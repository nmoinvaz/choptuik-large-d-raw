#!/usr/bin/env python3
"""#1152 stage 1b's verdict: the terms posted on #1152 before the runs, applied in order.

    python3 s1b_verdict.py RUN_DIR DELTA_ALL_CSV SERIES_CSV OUT_DIR    # the runs' s1b_*_result.json files
    python3 s1b_verdict.py jobs                                        # the 15 jobs: n dx width cap prefix;
                                                                       # the first 4 are phase 1, with the pilot
    python3 s1b_verdict.py selftest [--mutate=rule]                    # planted fields and planted readings
                                                                       # (--mutate=rule: rule R's 0.01 bound
                                                                       #  becomes 0.1; must exit 1)

DELTA_ALL_CSV is hp/data/delta_all.csv of choptuik-large-d (true Delta at the controls 3.05, 3.1 and 4); SERIES_CSV is
I1152-mac/series_3p02.csv (prediction (a): the M 512, k <= 8 sum at 3.02 and 3.03). Bland's 2.083 is his Table 4.4.
The reading of each run is rule R (s1b_evolve.py; fixed on #358's runs, raw I358-macm3). Band 0.04 throughout.
Order: jobs missing; the control that must fail (the 3.05 band on the 3.1 runs; passing voids 1b); criterion 1
(controls D 3.05, 3.1 and 4 within the band at each dx and width); (b)'s signature as 4.3 states it (fewer than two
valid triples, all of them counted, in every target run); the triple term (each target run has at least three valid
triples before rule R's stop and rule R keeps at least one); criterion 2 (width 0.75: dx 2e-4 against 1e-4 at 3.02
and 3.03); criterion 3 (widths 0.75 and 1.25 at dx 2e-4, every D); then 4: the 3.02 reading at dx 1e-4, width 0.75,
minus the 3.05 control's error there, within the band of (a)'s 2.2033 or Bland's 2.083, else (c).
Writes stage1b_readings.csv and stage1b_verdict.csv into OUT_DIR. Exit 0 when a verdict is made, 1 when the selftest
fails, 2 when jobs are missing.

    python3 s1b_verdict.py pilot RUN_DIR       # the pilot's term: exit 0 if D 3.02, dx 2e-4, width 0.75 has at least
                                               # three valid triples before rule R's stop and a kept one, else 1
"""
import csv
import json
import math
import os
import sys

import numpy as np

BAND = 0.04
BLAND = 2.083
RULE_HI = 0.1 if "--mutate=rule" in sys.argv else 0.01
RULE_LO = 5.0
DS = (3.02, 3.03, 3.05, 3.1, 4.0)
TARGETS, CONTROLS = (3.02, 3.03), (3.05, 3.1, 4.0)
JOBS = [(D, 1e-4, 0.75) for D in DS] + [(D, 2e-4, w) for w in (0.75, 1.25) for D in DS]
CAP = {1e-4: 7200, 2e-4: 2400}
PILOT = (3.02, 2e-4, 0.75)


def name(D, dx, w):
    return f"s1b_D{D:g}_dx{dx:g}_w{w:g}"


def rule_r(t, chi, dx):
    """The same rule as s1b_evolve.py: (kept Delta estimates, valid triples before the stop)."""
    d = np.diff(chi)
    tk = t[np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0] + 1]
    kept, nvalid = [], 0
    for k in range(1, len(tk) - 1):
        a, b = tk[k] - tk[k - 1], tk[k + 1] - tk[k]
        rho = b / a
        if not 0 < rho < 1:
            continue
        Ts = tk[k + 1] + b * rho / (1 - rho)
        if Ts - tk[k + 1] < RULE_LO * dx:
            break
        nvalid += 1
        if Ts - tk[k + 1] <= RULE_HI:
            kept.append(float(-2 * np.log(rho)))
    return kept, nvalid


def verdict(res, true, pred_a):
    """res: {(D, dx, w): dict(reading, n_valid_before_stop, n_kept) or None}. Returns (verdict, rows)."""
    rows = []
    R = {k: (v["reading"] if v else math.nan) for k, v in res.items()}
    missing = [name(*k) for k, v in res.items() if v is None]
    for m in missing:
        rows.append(("missing", m, "", "", "FAIL"))
    if missing:
        return "incomplete: jobs missing", rows
    capped = [name(*k) for k, v in res.items() if v.get("capped")]
    void = False
    for k in res:
        if k[0] == 3.1:
            d = abs(R[k] - true[3.05])
            hit = d < BAND
            void |= hit
            rows.append(("must-fail: 3.05 band on the 3.1 run", name(*k), f"{d:.4f}", BAND,
                         "PASSED (void)" if hit else "fails, as it must"))
    if void:
        return "void: the 3.05 band accepts a 3.1 run", rows
    c1 = True
    for k in res:
        if k[0] in CONTROLS:
            d = R[k] - true[k[0]]
            ok = abs(d) < BAND
            c1 &= ok
            rows.append(("1 control", name(*k), f"{d:+.4f}", BAND, "PASS" if ok else "FAIL"))
    if not c1:
        return "not decisive: a control misses its tabulated Delta (criterion 1)", rows
    for k in res:
        if k[0] in TARGETS:
            rows.append(("valid triples, all (b) / before the stop", name(*k),
                         f"{res[k]['n_valid']} / {res[k]['n_valid_before_stop']}", ">= 3 before the stop",
                         "ok" if res[k]["n_valid_before_stop"] >= 3 else "short"))
    if all(res[k]["n_valid"] < 2 for k in res if k[0] in TARGETS):
        return "(b): fewer than two valid triples in every target run, at every dx", rows
    nv = {k: res[k]["n_valid_before_stop"] for k in res if k[0] in TARGETS}
    short = [name(*k) for k in res if k[0] in TARGETS and (nv[k] < 3 or math.isnan(R[k]))]
    if short:
        return f"not decisive: target runs short of three valid triples or of a kept triple ({', '.join(short)})", rows
    c23 = True
    for D in TARGETS:
        d = R[(D, 2e-4, 0.75)] - R[(D, 1e-4, 0.75)]
        ok = abs(d) < BAND
        c23 &= ok
        rows.append(("2 convergence dx 2e-4 - 1e-4", f"D {D:g}", f"{d:+.4f}", BAND, "PASS" if ok else "FAIL"))
    for D in DS:
        d = R[(D, 2e-4, 0.75)] - R[(D, 2e-4, 1.25)]
        ok = abs(d) < BAND
        c23 &= ok
        rows.append(("3 universality w 0.75 - w 1.25", f"D {D:g}", f"{d:+.4f}", BAND, "PASS" if ok else "FAIL"))
    for dx, w in ((1e-4, 0.75), (2e-4, 0.75), (2e-4, 1.25)):
        d = R[(3.03, dx, w)] - R[(3.02, dx, w)]
        rows.append(("info 3.03 - 3.02", f"dx {dx:g} w {w:g}", f"{d:+.4f}",
                     f"(a) {pred_a[3.03] - pred_a[3.02]:.4f}", "info"))
    corr = {}
    for dx, w in ((1e-4, 0.75), (2e-4, 0.75), (2e-4, 1.25)):
        corr[(dx, w)] = R[(3.02, dx, w)] - (R[(3.05, dx, w)] - true[3.05])
        rows.append(("4 corrected 3.02 reading", f"dx {dx:g} w {w:g}", f"{corr[(dx, w)]:.4f}",
                     f"(a) {pred_a[3.02]:.4f}, Bland {BLAND}",
                     f"(a) {corr[(dx, w)] - pred_a[3.02]:+.4f}, Bland {corr[(dx, w)] - BLAND:+.4f}"))
    if not c23:
        return "(d)'s signature: readings differ in dx or between widths (criteria 2-3)", rows
    c = corr[(1e-4, 0.75)]
    near_a, near_b = abs(c - pred_a[3.02]) < BAND, abs(c - BLAND) < BAND
    v = ("ambiguous" if near_a and near_b else "(a): the continued family" if near_a
         else "Bland's point" if near_b else "(c): a converged, universal reading away from both")
    return v + (f" (capped jobs: {', '.join(capped)})" if capped else ""), rows


def planted_field(Delta, css=False, tau0=None, Ts=3.9, dx=2e-4):
    """Central field sampled densely in tau = -ln(T* - t): a transient of period 0.6 Delta in tau before tau0, then
    DSS of period Delta (or, css=True, monotone in tau), to T* - t = dx. tau0 defaults to 1.05 periods before rule
    R's window, -ln 0.01 - 1.05 Delta, so the window's triples are DSS and a window ten times wider meets the
    transient (the mutation's case)."""
    tau = np.arange(-np.log(Ts), -np.log(dx), 1e-4)
    t = Ts - np.exp(-tau)
    tau0 = -np.log(0.01) - 1.05 * Delta if tau0 is None else tau0
    ph = np.where(tau < tau0, 2 * np.pi * (tau - tau0) / (0.6 * Delta), 2 * np.pi * (tau - tau0) / Delta)
    chi = np.sin(ph) if not css else np.where(tau < tau0, np.sin(ph), 0.3 * (tau - tau0))
    return t, chi


def selftest():
    ok = True
    for Delta in (2.2033, 2.4849, 3.4454):
        kept, nv = rule_r(*planted_field(Delta), 2e-4)
        got = float(np.mean(kept)) if kept else float("nan")
        good = abs(got - Delta) < 0.01
        ok &= good
        print(f"planted DSS Delta {Delta}: kept {[round(x, 4) for x in kept]}, valid before stop {nv}, "
              f"reading {got:.4f} -> {'PASS' if good else 'FAIL'}")
    kept, nv = rule_r(*planted_field(2.2, css=True, tau0=-np.log(0.05)), 2e-4)
    good = not kept
    ok &= good
    print(f"planted CSS: kept {kept}, valid before stop {nv} -> {'PASS' if good else 'FAIL'} (no reading)")
    true = {3.05: 2.484927163788103, 3.1: 2.773310704082209, 4.0: 3.445452402227821}
    pred_a = {3.02: 2.203344858646, 3.03: 2.313268307356}
    bias = -0.02

    def planted(t302, t303, nv=4, w125=0.0, ctrl=0.0):
        res = {}
        for D, dx, w in JOBS:
            base = {3.02: t302, 3.03: t303, 3.05: true[3.05] + ctrl, 3.1: true[3.1], 4.0: true[4.0]}[D] + bias
            base += w125 if (w == 1.25 and D in TARGETS) else 0.0
            n = nv if D in TARGETS else 4
            res[(D, dx, w)] = dict(reading=base if n >= 1 else math.nan, n_valid=n, n_valid_before_stop=n,
                                   capped=False)
        return res

    cases = [("(a)", planted(pred_a[3.02], pred_a[3.03]), "(a)"),
             ("Bland", planted(BLAND, 2.20), "Bland"),
             ("(c)", planted(2.32, 2.42), "(c)"),
             ("(b)", planted(0, 0, nv=1), "(b)"),
             ("short of three triples", planted(pred_a[3.02], pred_a[3.03], nv=2), "not decisive: target"),
             ("controls off", planted(pred_a[3.02], pred_a[3.03], ctrl=0.08), "not decisive: a control"),
             ("widths differ", planted(pred_a[3.02], pred_a[3.03], w125=0.06), "(d)"),
             ("missing", {**planted(pred_a[3.02], pred_a[3.03]), (3.02, 1e-4, 0.75): None}, "incomplete")]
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
    if sys.argv[1] == "pilot":
        p = os.path.join(sys.argv[2], name(*PILOT))
        v = json.load(open(p + "_result.json")) if os.path.exists(p + "_result.json") else {}
        good = v.get("n_valid_before_stop", 0) >= 3 and bool(v.get("ruleR_kept"))
        print(f"pilot {name(*PILOT)}: valid triples {v.get('n_valid')}, before the stop {v.get('n_valid_before_stop')},"
              f" kept {v.get('ruleR_kept')}, capped {v.get('capped')} -> {'PASS' if good else 'FAIL'}")
        sys.exit(0 if good else 1)
    if sys.argv[1] == "jobs":  # phase 1 (the pilot and the other D at its dx and width, but D 4), then phase 2,
        ph1 = [(D, 2e-4, 0.75) for D in DS[:4]]  # longest first
        for D, dx, w in ph1 + sorted((j for j in JOBS if j not in ph1), key=lambda j: j[1]):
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
    res, rrows = {}, []
    for D, dx, w in JOBS:
        p = os.path.join(run_dir, name(D, dx, w))
        v = json.load(open(p + "_result.json")) if os.path.exists(p + "_result.json") else None
        if v is None or "reading" not in v:
            res[(D, dx, w)] = None
            rrows.append(dict(D=D, dx=dx, width=w, status="missing"))
            continue
        c = np.load(p + "_central_sub.npy")
        kept, nvb = rule_r(c[:, 0], c[:, 1], dx)  # recomputed from the stored field: must match the run's own
        assert kept == v["ruleR_kept"] and nvb == v["n_valid_before_stop"], f"rule R mismatch in {p}"
        res[(D, dx, w)] = v
        tD = true.get(D)
        rrows.append(dict(D=D, dx=dx, width=w, status="capped" if v["capped"] else "done", A_lo=repr(v["A_lo"]),
                          rel_bracket=f"{v['rel']:.2e}", n_runs=v["n_runs"], n_extrema=v["n_extrema"],
                          n_valid=v["n_valid"], n_valid_before_stop=nvb,
                          ruleR_kept=" ".join(f"{x:.4f}" for x in kept),
                          reading=f"{v['reading']:.4f}", Delta_true=f"{tD:.6f}" if D in CONTROLS else "",
                          err=f"{v['reading'] - tD:+.4f}" if D in CONTROLS else "", wall_s=f"{v['wall']:.0f}",
                          ell_collapse_sha256=v["ell_collapse_sha256"], s1b_evolve_sha256=v["s1b_evolve_sha256"]))
    vd, vrows = verdict(res, true, pred_a)
    os.makedirs(out_dir, exist_ok=True)
    fields = list(max(rrows, key=len))
    for fn, rows, fl in (("stage1b_readings.csv", rrows, fields),
                         ("stage1b_verdict.csv", [dict(criterion=a, job=b, value=c, band=d, result=e)
                                                  for a, b, c, d, e in vrows] +
                          [dict(criterion="verdict", job="", value="", band=BAND, result=vd)],
                          ["criterion", "job", "value", "band", "result"])):
        with open(os.path.join(out_dir, fn), "w", newline="") as fh:
            wr = csv.DictWriter(fh, fieldnames=fl, lineterminator="\n", restval="")
            wr.writeheader()
            wr.writerows(rows)
    for a, b, c, d, e in vrows:
        print(f"{a:34s} {str(b):26s} {str(c):>8s}  band {d}  {e}")
    print("VERDICT:", vd)
    sys.exit(2 if vd.startswith("incomplete") else 0)
