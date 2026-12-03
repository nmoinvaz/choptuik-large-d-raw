#!/usr/bin/env python3
"""#1156 stage 2: #358's stage-2 verdict (raw I358-macm3/stage2/code/p358_verdict.py, sha256 0bbc97c7) with the jobs of
#1156 stage 2's gate, run on the double-double evolution (solver/matter/ell_collapse_dd.py as ell_collapse.py). Changed
from p358_verdict.py: TESTS, JOBS (the width-0.5 control and the tests' width-0.5 jobs at dx 2e-4; dx 1e-4 at D
30.068824 only), CAP, DELTA0 (the selftest's table) and the output names (s2_*). Everything else is p358_verdict.py's.
The text below is p358_verdict.py's.

#358 stage 2: the plan posted on #358 (comment 7359183518, approved by t5), its jobs, guards, checks and verdict.

    python3 p358_verdict.py jobs                     # the 18 bisections, longest first: n dx width cap prefix
    python3 p358_verdict.py guard_jobs               # the vacuum guards, one per (D, dx): n dx prefix
    python3 p358_verdict.py guards RUN_DIR           # the guards' verdict; prints the jobs that are not void
    python3 p358_verdict.py selftest [--mutate=rule] # planted CSS and DSS through rule R (--mutate=rule: rule R's
                                                     # 0.01 bound becomes 0.1; must exit 1)
    python3 p358_verdict.py RUN_DIR DELTA_ALL_CSV GAMMA_DD_JSONL HELD_OUT_DIR OUT_DIR

The bisections are I358-macm3/probes/p358_evolve_v4.py unchanged (--tol=1e-13, a cap per job). DELTA_ALL_CSV and
GAMMA_DD_JSONL are hp/data/delta_all.csv and hp/data/gamma_dd.jsonl of choptuik-large-d (gamma at D 4 is
hp/data/delta_dd_lowD.csv's M 64 value, fixed below, as p358_summary.py has it). HELD_OUT_DIR holds #1152's stage-1
central fields at D 3.05 and 3.1 (raw I1152-mm5/runs/s1_D3.05_* and s1_D3.1_*_central_sub.npy), read by rule R as
held-out checks of the rule (reported, not gating).
Rule R and rule G are p358_summary.py's (raw I358-macm3), copied unchanged. The guard: A = 1e-10 at width 1, at each
job's D and dx; its largest |dchi(0)/dt| over the run must lie within 10% of the dx 4e-4 guard's at the same D, and
the run must disperse, or that D and dx are void.
Criteria, in order: 1 guards; 2 controls D 4, 10, 14 (rule R within 0.1 of the tabulated Delta, rule G within 0.06 of
the tabulated gamma, at every control job); 3 must-fail controls (R at D 10 against Delta(14) and R at D 14 against
Delta(10), G at each control against 2/(D - 2), and the planted CSS and DSS signals); 4 each tested D: DSS, CSS or
reported as it is.
Amendment (posted on #358 before any run's Delta was read, t5's decision B): the planted DSS check as planned, Delta to
1e-3, fails and is reported as failing: the runs store chi(0) every step, 0.3 dx, so rule R places an extremum to one
sample. The decision uses a resolution bar of 0.05 instead, set from what the hypotheses need (DSS against CSS differ
by the presence of echoes and by gamma 0.47 against 0.11), not from the measured error. A planted DSS signal that gives
no reading (rule R's window narrower than a half-period: D 4 at dx 4e-4) is reported; it gates only at the tested D,
where the CSS reading "no triple" relies on rule R always reading a DSS signal. Writes s2_jobs.csv, s2_guards.csv, s2_heldout.csv, s2_planted.csv and s2_verdict.csv into OUT_DIR.
Exit 0 when a verdict is made, 1 when the selftest fails, 2 when a control job is missing or void.
"""
import csv
import glob
import json
import math
import os
import re
import sys

import numpy as np

HI = 0.1 if "--mutate=rule" in sys.argv else 0.01
LO = 5.0
BAR_R, BAR_G, BAR_PLANT, BAR_RES, BAR_GUARD = 0.1, 0.06, 1e-3, 0.05, 0.1  # BAR_PLANT as planned; BAR_RES decides
CONTROLS = (4.0, 10.0, 14.0)
TESTS = (20.043653, 24.07972, 30.068824)
JOBS = ([(D, dx, 1.0) for D in CONTROLS for dx in (4e-4, 2e-4)] + [(14.0, 2e-4, 0.5)]
        + [(D, dx, w) for D in TESTS for dx, w in ((4e-4, 1.0), (2e-4, 0.5), (2e-4, 1.0))]
        + [(30.068824, 1e-4, 1.0)])
CAP = {4e-4: 36000, 2e-4: 43200, 1e-4: 86400}  # seconds: about twice the gate's cost estimate
GUARDS = sorted({(D, dx) for D, dx, _ in JOBS})
T_STAR, CFL = 3.943, 0.3  # D 14's collapse time near threshold (premise 2) and the runs' Courant factor


def name(D, dx, w):
    return f"s2_D{D:g}_dx{dx:g}_w{w:g}"


def gname(D, dx):
    return f"g_D{D:g}_dx{dx:g}"


def rows(prefix):
    return [json.loads(x) for x in open(prefix + "_bisect.jsonl")]


def triples(t, chi):  # p358_summary.py's, unchanged
    d = np.diff(chi)
    tk = t[np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0] + 1]
    out_ = []
    for k in range(1, len(tk) - 1):
        a, b = tk[k] - tk[k - 1], tk[k + 1] - tk[k]
        rho = b / a
        if 0 < rho < 1:
            out_.append((tk[k + 1], -2 * np.log(rho), tk[k + 1] + b * rho / (1 - rho)))
    return out_


def rule_r(trip, dx):  # p358_summary.py's, unchanged
    sel = []
    for tc, De, Ts in trip:
        if Ts - tc < LO * dx:
            break
        if Ts - tc <= HI:
            sel.append(De)
    return sel


def rule_g(brows, A_lo, A_hi):  # p358_summary.py's fit, unchanged
    Astar = 0.5 * (A_lo + A_hi)
    pts = [(np.log((Astar - r["A"]) / Astar), np.log(r["dchi_max"])) for r in brows
           if r["status"] == 0 and r["A"] < Astar and 1e-8 <= (Astar - r["A"]) / Astar <= 1e-2]
    return (-np.polyfit(*np.array(pts).T, 1)[0] if len(pts) >= 3 else float("nan")), len(pts)


def planted(Delta, dx, phase=0.0, css=False):
    """Central field sampled as the runs sample it: every step, CFL dx in central proper time, to T*. DSS of period
    Delta in tau = -ln(T* - t) from 1.05 periods before rule R's window, a transient of period 0.6 Delta before. CSS:
    three wiggles of the transient to T* - t = 0.05, then c0 - k ln(T* - t), continuous there."""
    t = np.arange(0.0, T_STAR - 0.5 * CFL * dx, CFL * dx)
    tau = -np.log(T_STAR - t)
    if css:
        tau0 = -np.log(0.05)
        ph = 2 * np.pi * (tau - tau0) / (0.6 * Delta)
        chi = np.where(ph > -6 * np.pi, np.sin(ph), 0.0)
        return t, np.where(tau < tau0, chi, 0.3 * (tau - tau0))
    tau0 = -np.log(0.01) - 1.05 * Delta
    ph = np.where(tau < tau0, 2 * np.pi * (tau - tau0) / (0.6 * Delta), 2 * np.pi * (tau - tau0) / Delta)
    return t, np.sin(ph + phase)


def planted_checks(delta):
    out = []
    for D in CONTROLS + TESTS:
        for dx in (4e-4, 2e-4, 1e-4):
            for phase in (0.0, 0.7, 1.4, 2.1):
                sel = rule_r(triples(*planted(delta[D], dx, phase)), dx)
                got = float(np.mean(sel)) if sel else float("nan")
                err = got - delta[D]
                miss = not sel
                out.append(dict(signal="DSS", D=D, dx=dx, phase=phase, Delta=f"{delta[D]:.6f}", n_kept=len(sel),
                                reading=f"{got:.6f}", err=f"{err:+.2e}", bar_planned=BAR_PLANT,
                                passed_planned=int(abs(err) < BAR_PLANT), bar=BAR_RES, window_miss=int(miss),
                                passed=int(abs(err) < BAR_RES) if not miss else int(D not in TESTS)))
        for dx in (4e-4, 2e-4, 1e-4):
            sel = rule_r(triples(*planted(delta[D], dx, css=True)), dx)
            out.append(dict(signal="CSS", D=D, dx=dx, Delta="", n_kept=len(sel), reading="", err="", bar="no triple",
                            passed_planned=int(not sel), passed=int(not sel)))
    return out


DELTA0 = {4.0: 3.445452402227821, 10.0: 2.52108, 14.0: 2.29245, 20.043653: 2.11114, 24.07972: 2.03816,
          30.068824: 1.96427}  # selftest only: the gate's table, rounded; the verdict reads the files


def selftest():
    pc = planted_checks(DELTA0)
    for D in CONTROLS + TESTS:
        for dx in (4e-4, 2e-4, 1e-4):
            r = [x for x in pc if x["D"] == D and x["dx"] == dx]
            print(f"D {D:g} dx {dx:g}: DSS errs " + " ".join(x["err"] for x in r if x["signal"] == "DSS")
                  + f"; CSS kept {[x['n_kept'] for x in r if x['signal'] == 'CSS']}")
    ok = all(x["passed"] for x in pc)
    d = [x for x in pc if x["signal"] == "DSS"]
    print(f"as planned (DSS bar {BAR_PLANT:g}): {sum(x['passed_planned'] for x in pc)} of {len(pc)} planted checks pass"
          f" -> {'PASS' if all(x['passed_planned'] for x in pc) else 'FAIL'}")
    print(f"DSS max |err| {max(abs(float(x['err'])) for x in d if not x['window_miss']):.2e} over"
          f" {sum(1 for x in d if not x['window_miss'])} signals with a reading; window misses: "
          + (", ".join(f"D {x['D']:g} dx {x['dx']:g} phase {x['phase']}" for x in d if x["window_miss"]) or "none"))
    print(f"selftest at the resolution bar {BAR_RES:g}:", "PASS" if ok else "FAIL",
          f"({sum(x['passed'] for x in pc)} of {len(pc)} planted checks pass)")
    return ok, pc


def write(path, recs):
    keys = list(dict.fromkeys(k for r in recs for k in r))
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys, lineterminator="\n", restval="")
        w.writeheader()
        w.writerows(recs)


def guard_table(run_dir):
    g = {}
    for D, dx in GUARDS:
        p = os.path.join(run_dir, gname(D, dx))
        r = rows(p)[0] if os.path.exists(p + "_bisect.jsonl") and os.path.getsize(p + "_bisect.jsonl") else None
        g[(D, dx)] = r
    out, void = [], set()
    for D, dx in GUARDS:
        r, ref = g[(D, dx)], g.get((D, 4e-4))
        if r is None or ref is None:
            void.add((D, dx))
            out.append(dict(D=D, dx=dx, status="missing", passed=0))
            continue
        ratio = r["dchi_max"] / ref["dchi_max"]
        ok = r["status"] == 0 and abs(ratio - 1) <= BAR_GUARD
        if not ok:
            void.add((D, dx))
        out.append(dict(D=D, dx=dx, status=r["status"], t=f"{r['t']:.4f}", dchi_max=f"{r['dchi_max']:.3e}",
                        ratio_to_dx4e4=f"{ratio:.4f}", bar=BAR_GUARD, passed=int(ok)))
    return out, void


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "selftest":
        sys.exit(0 if selftest()[0] else 1)
    if mode == "jobs":
        for D, dx, w in sorted(JOBS, key=lambda j: j[1]):
            print(f"{D - 2:.6f} {dx:g} {w:g} {CAP[dx]} {name(D, dx, w)}")
        sys.exit(0)
    if mode == "guard_jobs":
        for D, dx in sorted(GUARDS, key=lambda j: j[1]):
            print(f"{D - 2:.6f} {dx:g} {gname(D, dx)}")
        sys.exit(0)
    if mode == "guards":
        gt, void = guard_table(sys.argv[2])
        for r in gt:
            print("#", r)
        for D, dx, w in sorted(JOBS, key=lambda j: j[1]):
            if (D, dx) not in void:
                print(f"{D - 2:.6f} {dx:g} {w:g} {CAP[dx]} {name(D, dx, w)}")
        sys.exit(0)
    run_dir, delta_csv, gamma_jsonl, held_dir, out = sys.argv[1:6]
    os.makedirs(out, exist_ok=True)
    delta = {}
    for r in csv.DictReader(line for line in open(delta_csv) if not line.startswith("#")):
        delta[round(float(r["D"]), 6)] = float(r["Delta"])
    gamma = {4.0: 0.37396071201142594}
    for line in open(gamma_jsonl):
        g = json.loads(line)
        gamma.setdefault(round(float(g["D"]), 6), float(g["gamma"]))
    vrows = []

    def vr(crit, job, value, bar, result):
        vrows.append(dict(criterion=crit, job=job, value=value, bar=bar, result=result))

    # 1 guards
    gt, void = guard_table(run_dir)
    write(os.path.join(out, "s2_guards.csv"), gt)
    for r in gt:
        vr("1 vacuum guard", gname(r["D"], r["dx"]), r.get("ratio_to_dx4e4", r["status"]), BAR_GUARD,
           "PASS" if r["passed"] else "VOID")
    # the jobs
    J, jrows = {}, []
    for D, dx, w in JOBS:
        p = os.path.join(run_dir, name(D, dx, w))
        if (D, dx) in void or not os.path.exists(p + "_result.json"):
            J[(D, dx, w)] = None
            jrows.append(dict(D=D, dx=dx, width=w, status="void" if (D, dx) in void else "missing"))
            continue
        res = json.load(open(p + "_result.json"))
        c = np.load(p + "_central_sub.npy")
        trip = triples(c[:, 0], c[:, 1])
        sel = rule_r(trip, dx)
        R = float(np.mean(sel)) if sel else float("nan")
        G, nG = rule_g(rows(p), res["A_lo"], res["A_hi"])
        J[(D, dx, w)] = dict(R=R, G=G, n_kept=len(sel), capped=res["capped"])
        jrows.append(dict(D=D, dx=dx, width=w, status="capped" if res["capped"] else "done", A_lo=repr(res["A_lo"]),
                          A_hi=repr(res["A_hi"]), rel_bracket=f"{res['rel']:.2e}", n_runs=res["n_runs"],
                          triples=" ".join(f"{x[1]:.4f}" for x in trip[:10]),
                          Tstar_minus_tc=" ".join(f"{x[2] - x[0]:.4g}" for x in trip[:10]),
                          ruleR_kept=" ".join(f"{x:.4f}" for x in sel), ruleR=f"{R:.4f}",
                          Delta_table=f"{delta[D]:.6f}", ruleR_err=f"{R - delta[D]:+.4f}", gamma_fit=f"{G:.4f}",
                          gamma_fit_n=nG, gamma_table=f"{gamma[D]:.6f}", gamma_err=f"{G - gamma[D]:+.4f}",
                          css_2_over_Dm2=f"{2 / (D - 2):.4f}", wall_s=f"{res['wall']:.0f}",
                          host=res.get("host", ""), ell_collapse_sha256=res.get("ell_collapse_sha256", "")))
    write(os.path.join(out, "s2_jobs.csv"), jrows)
    verdict = None
    # 2 controls
    cj = [k for k in JOBS if k[0] in CONTROLS]
    if any(J[k] is None for k in cj):
        verdict = "not decisive: a control job is missing or void"
        for k in cj:
            if J[k] is None:
                vr("2 control", name(*k), "", "", "MISSING/VOID")
    else:
        c2 = True
        for k in cj:
            eR, eG = J[k]["R"] - delta[k[0]], J[k]["G"] - gamma[k[0]]
            okR, okG = abs(eR) < BAR_R, abs(eG) < BAR_G
            c2 &= okR and okG
            vr("2 control rule R", name(*k), f"{eR:+.4f}", BAR_R, "PASS" if okR else "FAIL")
            vr("2 control rule G", name(*k), f"{eG:+.4f}", BAR_G, "PASS" if okG else "FAIL")
        if not c2:
            verdict = "stop: a control misses its bar (criterion 2)"
    # 3 must-fail controls
    if verdict is None:
        mf = True
        for k in cj:
            other = {10.0: 14.0, 14.0: 10.0}.get(k[0])
            if other is not None:
                d = abs(J[k]["R"] - delta[other])
                hit = d < BAR_R
                mf &= not hit
                vr(f"3 must fail: R at D {k[0]:g} vs Delta({other:g})", name(*k), f"{d:.4f}", BAR_R,
                   "PASSED (void)" if hit else "fails, as it must")
            d = abs(J[k]["G"] - 2 / (k[0] - 2))
            hit = d < BAR_G
            mf &= not hit
            vr("3 must fail: G vs 2/(D-2)", name(*k), f"{d:.4f}", BAR_G,
               "PASSED (void)" if hit else "fails, as it must")
        pc = planted_checks({D: delta[D] for D in CONTROLS + TESTS})
        write(os.path.join(out, "s2_planted.csv"), pc)
        for x in pc:
            mf &= bool(x["passed"])
        npd = [x for x in pc if x["signal"] == "DSS"]
        rd = [x for x in npd if not x["window_miss"]]
        vr("3 planted DSS, as planned (reported)", f"{len(npd)} signals", f"max |err| "
           f"{max(abs(float(x['err'])) for x in rd):.2e} over {len(rd)}", BAR_PLANT,
           f"{sum(x['passed_planned'] for x in npd)} of {len(npd)} pass: "
           + ("PASS" if all(x["passed_planned"] for x in npd) else "FAIL (chi(0) stored every 0.3 dx)"))
        vr("3 planted DSS window misses (reported)", f"{len(npd) - len(rd)} signals",
           ", ".join(f"D {x['D']:g} dx {x['dx']:g} phase {x['phase']}" for x in npd if x["window_miss"]) or "none",
           "", "gates only at the tested D")
        vr("3 planted DSS, resolution bar", f"{len(npd)} signals", "", BAR_RES,
           f"{sum(x['passed'] for x in npd)} of {len(npd)} pass")
        npc = [x for x in pc if x["signal"] == "CSS"]
        vr("3 planted CSS through rule R", f"{len(npc)} signals", f"kept {sum(x['n_kept'] for x in npc)}",
           "no triple", f"{sum(x['passed'] for x in npc)} of {len(npc)} pass")
        if not mf:
            verdict = "void: a must-fail control passes or a planted signal misreads (criterion 3)"
    # held-out: #1152's stage-1 fields at D 3.05 and 3.1 (reported, not gating)
    hrows = []
    for f in sorted(glob.glob(os.path.join(held_dir, "s1_D3.*_central_sub.npy"))):
        m = re.match(r"s1_D([\d.]+)_dx([\de.-]+)_w([\d.]+)_central_sub\.npy", os.path.basename(f))
        D, dx, w = float(m[1]), float(m[2]), float(m[3])
        c = np.load(f)
        sel = rule_r(triples(c[:, 0], c[:, 1]), dx)
        R = float(np.mean(sel)) if sel else float("nan")
        hrows.append(dict(field=os.path.basename(f), D=D, dx=dx, width=w, n_kept=len(sel),
                          ruleR_kept=" ".join(f"{x:.4f}" for x in sel), ruleR=f"{R:.4f}",
                          Delta_table=f"{delta[D]:.6f}", err=f"{R - delta[D]:+.4f}", bar=BAR_R,
                          passed=int(abs(R - delta[D]) < BAR_R)))
        vr("held-out rule R (#1152 stage 1)", os.path.basename(f)[:-16], f"{R - delta[D]:+.4f}", BAR_R,
           "pass" if abs(R - delta[D]) < BAR_R else "miss")
    write(os.path.join(out, "s2_heldout.csv"), hrows)
    # 4 tests
    per_D = {}
    if verdict is None:
        for D in TESTS:
            ks = [k for k in JOBS if k[0] == D]
            if any(J[k] is None for k in ks):
                per_D[D] = "incomplete: " + ", ".join(name(*k) for k in ks if J[k] is None) + " void or missing"
                vr("4 test", f"D {D:g}", "", "", per_D[D])
                continue
            dss = all(J[k]["n_kept"] and abs(J[k]["R"] - delta[D]) < BAR_R and abs(J[k]["G"] - gamma[D]) < BAR_G
                      for k in ks)
            w1 = sorted((k for k in ks if k[2] == 1.0), key=lambda k: -k[1])
            pairs = [(abs(J[a]["R"] - J[b]["R"]), a, b) for a, b in zip(w1, w1[1:])]
            dss &= all(d < BAR_R for d, _, _ in pairs)
            css = all(J[k]["n_kept"] == 0 and abs(J[k]["G"] - gamma[D]) > BAR_G for k in ks)
            for k in ks:
                vr("4 test rule R", name(*k), f"{J[k]['R'] - delta[D]:+.4f}" if J[k]["n_kept"] else "no triple",
                   BAR_R, f"kept {J[k]['n_kept']}")
                vr("4 test rule G", name(*k), f"{J[k]['G'] - gamma[D]:+.4f}", BAR_G,
                   f"CSS form {J[k]['G'] - 2 / (D - 2):+.4f}")
            for d, a, b in pairs:
                vr("4 test dx pair", f"{name(*a)} - {name(*b)}", f"{d:.4f}", BAR_R, "PASS" if d < BAR_R else "FAIL")
            per_D[D] = "DSS" if dss else "CSS" if css else "neither: reported as it is"
            vr("4 test", f"D {D:g}", "", "", per_D[D])
        verdict = "; ".join(f"D {D:g}: {v}" for D, v in per_D.items())
    vr("verdict", "", "", "", verdict)
    write(os.path.join(out, "s2_verdict.csv"), vrows)
    for r in vrows:
        print(f"{r['criterion']:40s} {str(r['job']):34s} {str(r['value']):>12s}  bar {r['bar']}  {r['result']}")
    print("VERDICT:", verdict)
    sys.exit(2 if verdict.startswith("not decisive") else 0)
