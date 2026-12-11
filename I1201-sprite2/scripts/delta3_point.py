#!/usr/bin/env python3
"""Supplement (not mm5's rule): what one extra converged point (error 1e-6) at eps_x does to the estimate of Delta(3) inside the finite class.
Plants: the best F and the best L of window 0.05, model C (part2.analyze, double-double), noise sigma_C on the real eps grid, 100 draws (seed 21000 + ...),
the extra point at eps_x with value truth + N(0, 1e-12) and sigma 1e-6 (as part2.planted_with_point).  The whole F and L selection (K by LOO, j by LOO)
is rerun in float64 on each draw.  Reported per (truth, eps_x): the bias and sd of the best-LOO fit's Delta(3), and of the best F's and best L's,
and the rate at which the best-LOO finite family is the truth's.  eps_x = none is the data as they are.
   delta3_point.py TABLE OUT.json [--nreal 100] [--window 0.05]"""
import argparse
import json
import os
import sys

a = argparse.ArgumentParser()
a.add_argument("table")
a.add_argument("out")
a.add_argument("--nreal", type=int, default=100)
a.add_argument("--window", type=float, default=0.05)
a.add_argument("--eps_x", default="none,0.01,0.0075,0.005,0.0025")
o = a.parse_args()
os.environ["LOWD_TABLE"] = o.table
sys.path.insert(0, os.path.expanduser("~/w1201b/solver/lowd_law"))
sys.argv = [sys.argv[0]]
import numpy as np  # noqa: E402
import part2  # noqa: E402

W = o.window
eps, y, sig = part2.load(W, "C")
best = part2.best_by_family(part2.analyze(eps, y, sig, W, "dd", "hat", fams=("F", "L")))
res = dict(window=W, n=len(eps), nreal=o.nreal, truths={}, rows={})
for T in ("F", "L"):
    b = best[T]
    res["truths"][T] = dict(K=b["K"], j=b["j"], loo=b["loo"], delta3=float(part2.predict(b, np.array([0.0]), W)[0]))
    print("truth", T, res["truths"][T], flush=True)
for T in ("F", "L"):
    b = best[T]
    yb = part2.predict(b, eps, W)
    d3 = float(part2.predict(b, np.array([0.0]), W)[0])
    for exs in o.eps_x.split(","):
        ex = None if exs == "none" else float(exs)
        rng = np.random.default_rng(21000 + (0 if ex is None else int(1e6 * ex)) + ord(T))
        e2, s2 = (eps, sig) if ex is None else (np.append(eps, ex), np.append(sig, 1e-6))
        ytx = None if ex is None else float(part2.predict(b, np.array([ex]), W)[0])
        est = {"F": [], "L": [], "best": []}
        pick = 0
        for _ in range(o.nreal):
            yy = yb + sig * rng.standard_normal(len(eps))
            if ex is not None:
                yy = np.append(yy, ytx + 1e-6 * rng.standard_normal())
            bb = part2.best_by_family(part2.analyze(e2, yy, s2, W, "f64", "hat", fams=("F", "L")))
            if "F" not in bb or "L" not in bb:
                continue
            p = {f: float(part2.predict(bb[f], np.array([0.0]), W)[0]) for f in ("F", "L")}
            win = min(("F", "L"), key=lambda f: bb[f]["loo"])
            est["F"].append(p["F"]); est["L"].append(p["L"]); est["best"].append(p[win]); pick += win == T
        n = len(est["F"])
        row = dict(n=n, truth_delta3=d3, rate_best_is_truth=pick / n,
                   **{f"{k}_bias": float(np.mean(v) - d3) for k, v in est.items()}, **{f"{k}_sd": float(np.std(v)) for k, v in est.items()},
                   **{f"{k}_rmse": float(np.sqrt(np.mean((np.array(v) - d3) ** 2))) for k, v in est.items()})
        res["rows"][f"{T}|{exs}"] = row
        print(f"truth {T} eps_x {exs:>7}: n {n}  best-is-truth {row['rate_best_is_truth']:.2f}  Delta(3) bias/sd/rmse  best {row['best_bias']:+.4f}/{row['best_sd']:.4f}/{row['best_rmse']:.4f}"
              f"  F {row['F_bias']:+.4f}/{row['F_sd']:.4f}  L {row['L_bias']:+.4f}/{row['L_sd']:.4f}", flush=True)
json.dump(res, open(o.out, "w"), indent=1)
