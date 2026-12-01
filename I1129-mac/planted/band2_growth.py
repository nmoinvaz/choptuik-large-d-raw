"""#1129 diagnostic (no pass/fail): growth of the t-series of A_0, A_1 (W* and the grade-1 solve) and A_2 (grade-2
solve) at D's state: per field, log10 max_θ |c_m| + m log10 t_J at checkpoints, and the slope of log10 max_θ |c_m|
over the last 100 orders (radius estimate 10^-slope).
Usage: band2_growth.py AMPL.npz STATE.npz [--B=425] [--json=OUT]"""
import sys
import json
import math
import time

import numpy as np
from flint import arb, fmpq, ctx

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import a1_step as a1  # noqa: E402
import band2 as b2  # noqa: E402
from band1_family import FIELDS, opt  # noqa: E402


def prof(rows, tJ):
    """rows[m] = log10 max_θ |c_m| -> checkpoints of rows[m] + m log10 tJ, and the late slope"""
    L = len(rows) - 1
    lt = math.log10(tJ)
    cps = {m: rows[m] + m * lt for m in sorted(set(list(range(0, L + 1, 25)) + [L])) if rows[m] > -math.inf}
    ms = [m for m in range(max(0, L - 100), L + 1) if rows[m] > -math.inf]
    sl = float(np.polyfit(ms, [rows[m] for m in ms], 1)[0]) if len(ms) > 5 else float("nan")
    return cps, sl


def main():
    T0 = time.time()
    path, statep = sys.argv[1], sys.argv[2]
    B = int(opt("B", "425"))
    print(f"band2_growth start {b2.utc()}; {' '.join(sys.argv[3:])}", flush=True)
    pr = a1.load(path, statep, opt("mob", a1.MOBDEF))
    Rq = a1.residuals(pr)
    N, J, M = pr.N, pr.J, pr.M
    L = min(J, N - 2)
    tJ = 1 / (2 + pr.a)
    ops = b2.Ops(pr, Rq, L + 3, B)
    A1 = b2.a1_polys(pr, J + 1)
    frc2 = ops.q2(A1)
    At2, _ = b2.solve(ops, frc2, 2, L, lab="grade 2")
    At1, _ = b2.solve(ops, ops.F1, 1, L, lab="grade 1")
    ctx.prec = B
    out = {"D": pr.D, "N": N, "J": J, "L": L, "B": B, "tJ": tJ, "series": {}}
    sets = {}
    for f in FIELDS:
        sets[("A0", f)] = [max(b2.lg(arb(ops.A0[f][i].coeffs()[m]) if m < len(ops.A0[f][i].coeffs()) else arb(0))
                               for i in range(M)) for m in range(min(N, L + 1))]
        sets[("Wstar", f)] = [max(b2.lg(arb(fmpq(pr.B[f][i][m]) / pr.den)) for i in range(M)) for m in range(L + 1)]
        sets[("A1t", f)] = [b2.lgm(At1[f][m]) for m in range(L + 1)]
        sets[("A2t", f)] = [b2.lgm(At2[f][m]) for m in range(L + 1)]
    for (s, f), rows in sets.items():
        cps, sl = prof(rows, tJ)
        out["series"][f"{s}_{f}"] = {"checkpoints": cps, "slope": sl, "rows": rows}
    for s in ("A0", "Wstar", "A1t", "A2t"):
        print(f"{s}: late slope of log10 max|c_m| (radius 10^-slope) " + ", ".join(
            f"{f} {out['series'][f'{s}_{f}']['slope']:.4f} (rho {10 ** -out['series'][f'{s}_{f}']['slope']:.3f})"
            for f in FIELDS), flush=True)
        for f in FIELDS:
            cps = out["series"][f"{s}_{f}"]["checkpoints"]
            print(f"  {s} {f}: log10 max|c_m| t_J^m: " + " ".join(f"{m}:{v:.1f}" for m, v in cps.items()), flush=True)
    if opt("json"):
        json.dump(out, open(opt("json"), "w"), indent=0, default=str)
    print(f"band2_growth end {b2.utc()}; {time.time() - T0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
