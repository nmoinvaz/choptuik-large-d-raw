"""#1129 step 2 diagnostic (no pass/fail): the z0 evaluation on hp's equations reports a1's X-equation check at 1e-58.4
(1e-127.1 on the exact ones). a1.cleared forms L X = w D_e X without hp's w D_e 1 term, which the profile now carries
(amendment 2); in the cleared X equation xi L X that term sits at orders 0 and 1 only. This prints, per order k, the
X equation's check value as a1.residuals forms it, and again with xi * (w D_e 1) added at the same scale.
Usage: xcheck.py START.npz AMPL.npz"""
import sys
import os
import math

from flint import fmpz_poly

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402
import a1_step as a1  # noqa: E402
from band1_family import lg_int  # noqa: E402


def main():
    state, ampl = sys.argv[1:3]
    z, mt, M, L, D, N = q.setup(state)
    pr = q.load_hp(ampl, state, M)
    a1.residuals(pr)
    Pa, Ee, a = pr.Pa, pr.Ee, pr.a
    Pl = {f: [fmpz_poly([pr.A0[f][k][i] for k in range(N)]) for i in range(M)] for f in a1.FIELDS}
    K = 6
    cfs, T = a1.cleared(pr, Pl, Pa, K)
    TX = T["X"]
    xi = fmpz_poly([1, a])
    one = 1 << Pa
    for k in range(1, K - 1):
        old = max((lg_int(cfs["X"][i][k]) for i in range(M) if cfs["X"][i][k]), default=-math.inf)
        new = -math.inf
        for i in range(M):
            de1 = sum(pr.ODe[i][j] for j in range(M)) * one
            extra = xi * fmpz_poly([de1]) * (1 << (TX - (Pa - Ee)))
            c = cfs["X"][i][k] + (extra[k] if k <= extra.degree() else 0)
            if c:
                new = max(new, lg_int(c))
        sc = TX * a1.L10_2 + pr.sc[k]
        print(f"X equation, order {k}: as a1 forms it 1e{old - sc:.1f}; with xi w D_e 1 added 1e{new - sc:.1f}",
              flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
