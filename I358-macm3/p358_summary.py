#!/usr/bin/env python3
"""#358 premise probes as CSVs: every number the plan quotes comes from here.

    python3 p358_summary.py PROBES_DIR DELTA_ALL_CSV GAMMA_DD_JSONL OUT_DIR [--mutate=rule]

PROBES_DIR is I358-macm3/probes; DELTA_ALL_CSV and GAMMA_DD_JSONL are hp/data/delta_all.csv and hp/data/gamma_dd.jsonl
of choptuik-large-d (gamma at D 4 is hp/data/delta_dd_lowD.csv's M 64 value, 0.37396071201142594, fixed below).
Writes:
  vacuum.csv       near-vacuum runs (vac_*): status, t, peak mu, the largest |dchi(0)/dt| and that over A
  floor_cfl.csv    the step-floor and Courant reruns (fl_*, cfl_*)
  scans.csv        each scan's bracket and evolutions
  controls.csv     the D 4 and D 14 controls: #1152's rule, rule R, the gamma fit, against the tables
  predictions.csv  tabulated Delta and gamma at the plan's D, and 2/(D - 2)
Exit 1 if a control misses its bar (rule R 0.1, gamma 0.06) or a must-fail control passes. --mutate=rule moves rule R's
upper bound from 0.01 to 0.1, which admits D 14's transient triple 2.65 and D 4's 3.32, and must fail.
"""
import csv
import glob
import json
import os
import sys

import numpy as np

probes, delta_csv, gamma_jsonl, out = sys.argv[1:5]
HI = 0.1 if "--mutate=rule" in sys.argv else 0.01
LO = 5.0
os.makedirs(out, exist_ok=True)

delta = {}
for r in csv.DictReader(line for line in open(delta_csv) if not line.startswith("#")):
    delta[round(float(r["D"]), 6)] = float(r["Delta"])
gamma = {4.0: 0.37396071201142594}
for line in open(gamma_jsonl):
    g = json.loads(line)
    gamma.setdefault(round(float(g["D"]), 6), float(g["gamma"]))


def rows(prefix):
    return [json.loads(x) for x in open(prefix + "_bisect.jsonl")]


def write(name, recs):
    keys = list(dict.fromkeys(k for r in recs for k in r))
    with open(os.path.join(out, name), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys, lineterminator="\n", restval="")
        w.writeheader()
        w.writerows(recs)


def meta(prefix):
    p = prefix + "_result.json"
    if os.path.exists(p):
        return json.load(open(p))
    log = open(prefix + ".log").read()
    return dict(log=log)


# near-vacuum runs; D and dx from the file name (D20, D30, D40, D60 ran at the tables' D below; the probe scripts' n)
EXACT = {"20": 20.043653, "30": 30.068824, "40": 40.020065, "60": 60.001952}
vac = []
for f in sorted(glob.glob(os.path.join(probes, "vac_*_bisect.jsonl"))):
    stem = os.path.basename(f)[:-len("_bisect.jsonl")]
    parts = stem.split("_")
    D = EXACT.get(parts[1][1:], float(parts[1][1:]))
    dx = float(parts[2][2:]) if len(parts) > 2 else 4e-4
    for r in rows(f[:-len("_bisect.jsonl")]):
        vac.append(dict(file=stem, D=D, dx=dx, A=r["A"], status=r["status"], t=f"{r['t']:.4f}",
                        peak_mu=f"{r['peak']:.3e}", dchi_max=f"{r['dchi_max']:.3e}",
                        dchi_over_A=f"{r['dchi_max'] / r['A']:.3e}"))
write("vacuum.csv", vac)

fc = []
for f in sorted(glob.glob(os.path.join(probes, "fl_*_bisect.jsonl")) + glob.glob(os.path.join(probes, "cfl_*_bisect.jsonl"))):
    stem = os.path.basename(f)[:-len("_bisect.jsonl")]
    kind, d, par = stem.split("_")
    for r in rows(f[:-len("_bisect.jsonl")]):
        fc.append(dict(file=stem, D=EXACT.get(d[1:], float(d[1:])), floor=par[1:] if kind == "fl" else "1e-3",
                       cfl=par[1:] if kind == "cfl" else "0.3", A=r["A"], status=r["status"], t=f"{r['t']:.4f}",
                       peak_mu=f"{r['peak']:.4f}"))
write("floor_cfl.csv", fc)

sc = []
for f in sorted(glob.glob(os.path.join(probes, "p358_scan_*_bisect.jsonl"))):
    stem = os.path.basename(f)[:-len("_bisect.jsonl")]
    m = meta(f[:-len("_bisect.jsonl")])
    for r in rows(f[:-len("_bisect.jsonl")]):
        sc.append(dict(file=stem, D=m.get("D"), A=r["A"], status=r["status"], t=f"{r['t']:.4f}",
                       peak_mu=f"{r['peak']:.4f}", run_wall_s=f"{r['run_wall']:.2f}", A_lo=m.get("A_lo"),
                       A_hi=m.get("A_hi")))
write("scans.csv", sc)


def triples(t, chi):
    d = np.diff(chi)
    tk = t[np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0] + 1]
    out_ = []
    for k in range(1, len(tk) - 1):
        a, b = tk[k] - tk[k - 1], tk[k + 1] - tk[k]
        rho = b / a
        if 0 < rho < 1:
            out_.append((tk[k + 1], -2 * np.log(rho), tk[k + 1] + b * rho / (1 - rho)))
    return out_


def rule_r(trip, dx):
    sel = []
    for tc, De, Ts in trip:
        if Ts - tc < LO * dx:
            break
        if Ts - tc <= HI:
            sel.append(De)
    return sel


ok = True
ctl = []
read = {}
for prefix, D in (("p358_D4", 4.0), ("p358_D14", 14.0), ("p358_D14_dx2e-4", 14.0)):
    p = os.path.join(probes, prefix)
    res = json.load(open(p + "_result.json"))
    c = np.load(p + "_central_sub.npy")
    trip = triples(c[:, 0], c[:, 1])
    sel = rule_r(trip, res["dx"])
    R = float(np.mean(sel)) if sel else float("nan")
    old = float(np.mean([x[1] for x in trip[1:3]])) if len(trip) >= 3 else float("nan")
    Astar = 0.5 * (res["A_lo"] + res["A_hi"])
    pts = [(np.log((Astar - r["A"]) / Astar), np.log(r["dchi_max"])) for r in rows(p)
           if r["status"] == 0 and r["A"] < Astar and 1e-8 <= (Astar - r["A"]) / Astar <= 1e-2]
    G = -np.polyfit(*np.array(pts).T, 1)[0] if len(pts) >= 3 else float("nan")
    read[(D, res["dx"])] = (R, G)
    eR, eG = R - delta[D], G - gamma[D]
    passR, passG = abs(eR) < 0.1, abs(eG) < 0.06
    ok &= passR and passG
    ctl.append(dict(run=prefix, D=D, dx=res["dx"], A_lo=repr(res["A_lo"]), rel_bracket=f"{res['rel']:.2e}",
                    triples=" ".join(f"{x[1]:.4f}" for x in trip[:8]),
                    i1152_rule=f"{old:.4f}", ruleR_n=len(sel), ruleR=f"{R:.4f}", Delta_table=f"{delta[D]:.6f}",
                    ruleR_err=f"{eR:+.4f}", ruleR_pass=int(passR), gamma_fit_n=len(pts), gamma_fit=f"{G:.4f}",
                    gamma_table=f"{gamma[D]:.6f}", gamma_err=f"{eG:+.4f}", gamma_pass=int(passG),
                    wall_s=f"{res['wall']:.0f}"))
# must-fail controls: D 14's reading against D 4's table; D 14's gamma against the CSS radius exponent 2/(D - 2)
mf = [("ruleR D14 dx 4e-4 vs Delta(4)", abs(read[(14.0, 4e-4)][0] - delta[4.0]) < 0.1),
      ("gamma D14 dx 4e-4 vs 2/(D-2)", abs(read[(14.0, 4e-4)][1] - 2 / 12) < 0.06)]
for name, passed in mf:
    ok &= not passed
    ctl.append(dict(run="must-fail: " + name, ruleR_pass=int(passed)))
write("controls.csv", ctl)

pred = []
for D in (4.0, 10.0, 14.0, 16.76, 18.175192, 20.043653):
    pred.append(dict(D=D, role="control" if D <= 14 else "test", Delta_table=f"{delta[D]:.6f}",
                     gamma_table=f"{gamma[D]:.6f}", css_radius_exponent_2_over_Dm2=f"{2 / (D - 2):.4f}" if D > 14 else ""))
write("predictions.csv", pred)

for r in ctl:
    print({k: r[k] for k in r if k in ("run", "ruleR", "ruleR_err", "gamma_fit", "gamma_err", "i1152_rule", "ruleR_pass")})
print("controls", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
