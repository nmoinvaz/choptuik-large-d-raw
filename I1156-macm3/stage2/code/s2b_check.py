#!/usr/bin/env python3
"""#1156 stage 2, follow-up (b): the width-0.5 jobs at dx 1e-4 at D 24.07972 and 30.068824, read as stage 2's
width-0.5 control was (the gate, #1156 comment 7363126475): the guard at the job's D and dx within 10% of the dx 4e-4
guard and dispersing (else void), rule R within 0.1 of Delta(D), rule G within 0.06 of gamma(D).

    python3 s2b_check.py selftest S2_RUNS S2_VERDICT [--mutate=bar]
    python3 s2b_check.py S2B_DIR S2_RUNS S2_VERDICT OUT_CSV

Rule R, rule G and the guard rule are i1156_s2_verdict.py's, unchanged; Delta(D) and gamma(D) are the values stage 2's
verdict tabulated (S2_VERDICT/s2_jobs.csv). Reported beside each job: the same D's width-0.5 job at dx 2e-4, and rule G
against the CSS form 2/(D - 2). Stage 2's verdict stands as posted; these jobs do not change it. selftest reads stage
2's width-0.5 jobs at dx 2e-4 through the same path: D 20.043653 must pass, D 24.07972 must miss rule R. --mutate=bar
widens rule R's bar to 1, and the selftest must then fail. Exit 0 when every job is read (passing or not), 1 when a job
is missing or void, or the selftest misreads.
"""
import csv
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i1156_s2_verdict import BAR_G, BAR_GUARD, rule_g, rule_r, triples  # noqa: E402

BAR_R = 1.0 if "--mutate=bar" in sys.argv else 0.1
args = [a for a in sys.argv[1:] if not a.startswith("--")]
TESTS = (24.07972, 30.068824)


def tables(vdir):
    out = {}
    for r in csv.DictReader(open(os.path.join(vdir, "s2_jobs.csv"))):
        out[(float(r["D"]), float(r["dx"]), float(r["width"]))] = r
    return out


def read_job(prefix, dx, D, tab):
    res = json.load(open(prefix + "_result.json"))
    rows = [json.loads(x) for x in open(prefix + "_bisect.jsonl")]
    c = np.load(prefix + "_central_sub.npy")
    trip = triples(c[:, 0], c[:, 1])
    sel = rule_r(trip, dx)
    R = float(np.mean(sel)) if sel else float("nan")
    G, nG = rule_g(rows, res["A_lo"], res["A_hi"])
    row = next(v for k, v in tab.items() if k[0] == D)
    Delta, gamma = float(row["Delta_table"]), float(row["gamma_table"])
    okR = bool(sel) and abs(R - Delta) < BAR_R
    okG = math.isfinite(G) and abs(G - gamma) < BAR_G
    return dict(A_lo=repr(res["A_lo"]), rel_bracket=f"{res['rel']:.2e}", n_runs=res["n_runs"], capped=res["capped"],
                triples=" ".join(f"{x[1]:.4f}" for x in trip[:10]), ruleR_kept=" ".join(f"{x:.4f}" for x in sel),
                ruleR=f"{R:.4f}", Delta_table=f"{Delta:.6f}", ruleR_err=f"{R - Delta:+.4f}", bar_R=BAR_R,
                ruleR_pass=int(okR), gamma_fit=f"{G:.4f}", gamma_fit_n=nG, gamma_table=f"{gamma:.6f}",
                gamma_err=f"{G - gamma:+.4f}", bar_G=BAR_G, gamma_pass=int(okG),
                css_form_err=f"{G - 2 / (D - 2):+.4f}", wall_s=round(res["wall"]), host=res.get("host", ""))


def guard(path, ref):
    r = json.loads(open(path + "_bisect.jsonl").readline())
    q = json.loads(open(ref + "_bisect.jsonl").readline())
    ratio = r["dchi_max"] / q["dchi_max"]
    return ratio, int(r["status"] == 0 and abs(ratio - 1) <= BAR_GUARD)


if args[0] == "selftest":
    s2_runs, s2_verdict = args[1:3]
    tab = tables(s2_verdict)
    ok = True
    for D, want in ((20.043653, 1), (24.07972, 0)):
        j = read_job(os.path.join(s2_runs, f"s2_D{D:g}_dx0.0002_w0.5"), 2e-4, D, tab)
        got = j["ruleR_pass"] * j["gamma_pass"]
        ok &= got == want
        print(f"stage 2 D {D:g} dx 2e-4 w0.5: rule R {j['ruleR_err']} (bar {BAR_R:g}), rule G {j['gamma_err']}: "
              f"{'pass' if got else 'miss'} (want {'pass' if want else 'miss'})")
    print(f"selftest {'PASS' if ok else 'FAIL'}")
    sys.exit(0 if ok else 1)

s2b, s2_runs, s2_verdict, out = args[:4]
tab = tables(s2_verdict)
recs, bad = [], False
for D in TESTS:
    p = os.path.join(s2b, f"s2b_D{D:g}_dx0.0001_w0.5")
    g = f"g_D{D:g}_dx0.0001"
    gpath = os.path.join(s2b, g) if os.path.exists(os.path.join(s2b, g + "_bisect.jsonl")) else os.path.join(s2_runs, g)
    ratio, gpass = guard(gpath, os.path.join(s2_runs, f"g_D{D:g}_dx0.0004"))
    if not os.path.exists(p + "_result.json"):
        recs.append(dict(D=D, dx=1e-4, width=0.5, guard_ratio=f"{ratio:.4f}", guard_pass=gpass, reading="missing"))
        bad = True
        continue
    j = read_job(p, 1e-4, D, tab)
    prev = tab[(D, 2e-4, 0.5)]
    reading = ("void (guard)" if not gpass else
               "pass" if j["ruleR_pass"] and j["gamma_pass"] else "miss")
    bad |= not gpass
    recs.append(dict(D=D, dx=1e-4, width=0.5, guard=os.path.relpath(gpath, os.path.dirname(s2b)),
                     guard_ratio=f"{ratio:.4f}", guard_pass=gpass, **j, ruleR_dx2e4_w05=prev["ruleR"],
                     ruleR_err_dx2e4_w05=prev["ruleR_err"], gamma_err_dx2e4_w05=prev["gamma_err"], reading=reading))
keys = list(dict.fromkeys(k for r in recs for k in r))
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=keys, lineterminator="\n")
    w.writeheader()
    w.writerows(recs)
for r in recs:
    print(r)
sys.exit(1 if bad else 0)
