"""#1129 diagnostic (no pass/fail): cancellation of W* = A_1 at t_J, as is and reweighted. For s = (1 - t)^-p W*
(exact, orders 0..J), per field: log10 of the largest term max_θ |s_m| t_J^m (and its order) against log10 max_θ
|s(t_J)| (the partial sum to J), for p = 0 (W* itself), N/2, N and 3N/2. A small gap means the sum at t_J loses few
digits; p = 0 gives W*'s own gap.
Usage: band_reweight.py AMPL.npz STATE.npz"""
import sys
import math

from flint import arb, fmpq, fmpq_poly, fmpz_poly, ctx

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import a1_step as a1  # noqa: E402
from band1_family import FIELDS, opt  # noqa: E402


def main():
    pr = a1.load(sys.argv[1], sys.argv[2], opt("mob", a1.MOBDEF))
    N, J, M = pr.N, pr.J, pr.M
    tq = fmpq(1, 2 + pr.a)
    lt = math.log10(1 / (2 + pr.a))
    ctx.prec = 2048
    for p in (0, N // 2, N, 3 * N // 2):
        nb = fmpz_poly([math.comb(p + m - 1, m) if p > 0 else (1 if m == 0 else 0) for m in range(J + 1)])
        row = []
        for f in FIELDS:
            big, bm, val = -math.inf, 0, -math.inf
            for i in range(M):
                w = fmpq_poly([fmpq(pr.B[f][i][j]) / pr.den for j in range(J + 1)])
                s = w.mul_low(fmpq_poly(nb), J + 1)
                cf = s.coeffs()
                for m, c in enumerate(cf):
                    if c != 0:
                        v = a1.lg(arb(c))
                        if v + m * lt > big:
                            big, bm = v + m * lt, m
                val = max(val, a1.lg(arb(s(tq))))
            row.append(f"{f} max term 1e{big:.1f} (order {bm}), sum 1e{val:.1f}, gap {big - val:.1f}")
        print(f"p = {p}: " + "; ".join(row), flush=True)


if __name__ == "__main__":
    main()
