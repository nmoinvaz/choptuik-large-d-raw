"""#1129 diagnostic (no pass/fail): where A_2's t-series terms at t_J stop decaying, past A_1's exact orders.
As band2.py join: A_1 = W* (orders 0..J) + the grade-1 recurrence (orders J+1..L+2, at --bext bits), Q_2 from A_0 and
A_1, Ã_2 to order L at --B bits. Prints, at checkpoints every 25 orders, log10 max_θ |c_m| + m log10 t_J of: Ã_2 per
field, Q_2 (Ã form) per equation, A_1 per field, and L_2's coefficient series (max over the series); and the slope of
log10 max_θ |Ã_2,m| over windows of 50 orders.
Usage: band2_prof.py AMPL.npz STATE.npz [--B=425] [--bext=1024] [--L=800] [--json=OUT]"""
import sys
import json
import math
import time

import numpy as np
from flint import ctx

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import a1_step as a1  # noqa: E402
import band2 as b2  # noqa: E402
from band1_family import FIELDS, OUTF, opt  # noqa: E402


def cps(rows, lt, L):
    return {m: round(rows[m] + m * lt, 1) for m in sorted(set(list(range(0, L + 1, 25)) + [L]))
            if m < len(rows) and rows[m] > -math.inf}


def main():
    T0 = time.time()
    path, statep = sys.argv[1], sys.argv[2]
    B, Bx = int(opt("B", "425")), int(opt("bext", "1024"))
    print(f"band2_prof start {b2.utc()}; {' '.join(sys.argv[3:])}", flush=True)
    pr = a1.load(path, statep, opt("mob", a1.MOBDEF))
    Rq = a1.residuals(pr)
    N, J, M = pr.N, pr.J, pr.M
    L = int(opt("L", "800"))
    lt = math.log10(1 / (2 + pr.a))
    ext = None
    if L + 2 > J:
        ops1 = b2.Ops(pr, Rq, L + 6, Bx)
        At1, _ = b2.solve(ops1, ops1.F1, 1, L + 3, lab="A_1 extension")
        ext = {f: At1[f][J + 2: L + 4] for f in FIELDS}
        del ops1
    A1 = b2.a1_polys(pr, J + 1, ext)
    ops = b2.Ops(pr, Rq, L + 3, B)
    frc = ops.q2(A1)
    At2, info = b2.solve(ops, frc, 2, L, lab="grade 2")
    ctx.prec = B
    out = {"D": pr.D, "N": N, "J": J, "L": L, "B": B, "bext": Bx, "solve": info, "rows": {}, "cps": {}}
    rows = {}
    for f in FIELDS:
        rows[f"A2t_{f}"] = [b2.lgm(At2[f][m]) for m in range(L + 1)]
        rows[f"A1_{f}"] = [max(b2.lg(a1.arb(A1[f][i].coeffs()[m])) if m < len(A1[f][i].coeffs()) else -math.inf
                               for i in range(M)) for m in range(L + 1)]
    for e in b2.EQS:
        rows[f"Q2_{e}"] = [b2.lgm(frc[e][m]) for m in range(L + 1)]
    rows["L2coef"] = [max(b2.lgm(ops.K[k][m]) for k in ops.K) for m in range(L + 1)]
    for k, r in rows.items():
        out["rows"][k] = r
        out["cps"][k] = cps(r, lt, L)
        print(f"  {k}: " + " ".join(f"{m}:{v}" for m, v in out["cps"][k].items()), flush=True)
    a2max = [max(rows[f"A2t_{f}"][m] for f in FIELDS) for m in range(L + 1)]
    sl = []
    for m0 in range(0, L - 49, 50):
        ms = list(range(m0, m0 + 50))
        s = float(np.polyfit(ms, [a2max[m] for m in ms], 1)[0])
        sl.append((m0, round(s, 3), round(s + lt, 3)))
    out["A2_slopes"] = sl
    print("Ã_2 slope of log10 max|c_m| per 50-order window (window start: slope, slope + log10 t_J): "
          + " ".join(f"{m0}:{s}/{st}" for m0, s, st in sl), flush=True)
    if opt("json"):
        json.dump(out, open(opt("json"), "w"), indent=0, default=str)
    print(f"band2_prof end {b2.utc()}; {time.time() - T0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
