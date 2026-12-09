#!/usr/bin/env python3
"""#1206 Amendment 10 adoption of form P: check that the fits of main's formula_cut_refit (through final_a7.py, a10p/refit_K*.json) reproduce the A10
report (a10/real/real_P.json), then add the A10 fields and write the two main data files.

    python3 a10p_finalize.py --out-dir DIR [--mutate-c]      DIR = <main>/hp/data
--mutate-c moves c_0 of the K 48 refit by 1e-30 before the check: the coefficient check must then fail.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "..", "a10")
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
OUT = arg("--out-dir", None)
LR = [(74.0, 100.0), (100.0, 130.0), (130.0, 170.0), (170.0, 216.0)]
AMEND = ("#1206 Amendment 10: form P refit on 1411 rows; failed the registered leave-one-out bar (105 of 118 within 3, bar 95%); "
         "adopted on Nathan's decision, 2026-12-09")
real = json.load(open(os.path.join(A, "real", "real_P.json")))
loo = real["loo"]
D = np.array([float(x["D"]) for x in loo])
r = np.array([x["r"] for x in loo])
miss = np.abs(np.array([x["pred48"] for x in loo]))
ladder = json.load(open(os.path.join(HERE, "..", "..", "..", "choptuik-1206-a10p", "hp", "data", "ladder_fit_real22.json")))["Delta_inf"]


def stats(k):
    return dict(n=int(k.sum()), rms_r=float(np.sqrt(np.mean(r[k] ** 2))), max_abs_r=float(np.abs(r[k]).max()), max_abs_miss=float(miss[k].max()),
                frac_abs_r_le_3=float((np.abs(r[k]) <= 3).mean()))


loo_by_range = {f"{lo:g}-{hi:g}": stats((D >= lo) & (D < hi)) for lo, hi in LR}
loo_all = stats(np.ones(len(D), bool))
assert sum(v["n"] for v in loo_by_range.values()) == 118 == loo_all["n"]
n3 = int((np.abs(r) <= 3).sum())
assert n3 == 105, n3
RL = ["3.02-3.5", "3.5-8", "8-74", "74-216", "216+", "3.1-3.5"]
cov = {RL[i]: dict(n=x["n"], cover_frac=x["cover_frac"]) for i, x in enumerate(real["K48"]["by_range"])}
bad = []
for K in (48, 56):
    j = json.load(open(os.path.join(HERE, "..", "a10p", f"refit_K{K}.json")))
    ref = real[f"K{K}"]
    if "--mutate-c" in sys.argv and K == 48:
        j["c"][0] = str(float(j["c"][0]) + 1e-30)
    from flint import arb, ctx
    ctx.prec = 256
    cdiff = max(abs(float(arb(a) - arb(b))) for a, b in zip(j["c"], ref["theta"]))
    dml = float(sum((arb(c) * (1 if k % 2 == 0 else -1) for k, c in enumerate(j["c"])), arb(0)) - arb(ladder))   # Delta_inf is stored to 25 digits
    chk = {"coefficients (max |diff|, bar 1e-40)": (cdiff, cdiff < 1e-40),
           "chi2/dof": (j["chi2_per_dof"], abs(j["chi2_per_dof"] - ref["chi2_per_dof"]) < 1e-12),
           "max |r|/sigma": (j["max_abs_residual_over_sigma"], abs(j["max_abs_residual_over_sigma"] - ref["max_abs_r_over_sigma"]) < 1e-12),
           "Delta_inf - ladder": (dml, abs(dml - ref["Delta_inf_minus_ladder"]) < 1e-30),
           "rows": (j["rows"], j["rows"] == ref["rows"] == 1411)}
    for k, (v, ok) in chk.items():
        print(f"K {K}: {k}: {v!r} {'ok' if ok else 'FAIL'}")
        if not ok:
            bad.append((K, k))
    if bad:
        continue
    j["amendment"] = AMEND
    j["produced_by"] = (j["produced_by"] + "; leave-one-out, held-out and low-D fields from raw I1206-dh610/scripts/a10_real.py "
                        "(a10/real/real_P.json), joined by a10p_finalize.py")
    j["loo_by_range"] = dict(note="the 118 direct rows D 74 to 215 left out one at a time; r = (direct - K 48 prediction) / |K 56 - K 48|; "
                                  "ranges half-open [lo, hi); max_abs_miss is |direct - prediction|", all=loo_all, **loo_by_range)
    j["coverage_by_range"] = dict(note="fraction of the rows with |K 48 fit - data| <= 3 |K 56 fit - K 48 fit|, fits on all rows, K 48 side; same in both files",
                                  **cov)
    j["heldout"] = dict(note="max |z| of the held-out fit (rows of role fit) at this K; bar 3.5",
                        H_t=dict(max_abs_z=ref["Ht"]["max_abs_z"], at_D=ref["Ht"]["at_D"]), H_d=dict(max_abs_z=ref["Hd"]["max_abs_z"], at_D=ref["Hd"]["at_D"]))
    j["lowD"] = dict(note="z = (fit - solve) / sqrt(sigma_solve^2 + sd_fit^2) at this K; sigma_solve is the model3x sigma (extrapolated), sd_fit the formal 1 sigma of the normal matrix",
                     rows=[dict(D=x["D"], M=x["M"], sigma_solve=x["sigma_solve"], miss=x["fit"], sd_fit=x["sd_fit"],
                                z=x["fit"] / float(np.hypot(x["sigma_solve"], x["sd_fit"]))) for x in ref["low"]])
    if OUT and not bad:
        json.dump(j, open(os.path.join(OUT, f"formula_cut_refit_ns-18.2_K{K}_allrows.json"), "w"), indent=1)
        print("written", f"K{K}")
print("loo", n3, "of 118 within 3;", {k: round(v["frac_abs_r_le_3"], 3) for k, v in loo_by_range.items()})
if bad:
    sys.exit(f"does not reproduce the A10 report: {bad}")
