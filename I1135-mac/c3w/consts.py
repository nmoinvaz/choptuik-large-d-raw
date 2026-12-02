"""#1135 item 1: rational bounds of omega, t1, t2, t3 at wf * omega_inf and BHi at X = 1/J, exactly (fractions).
Transcribes DarbouxSigmaB.BHi, IX, loX, gam and Route3Tail.r_sq_le by hand."""
from fractions import Fraction as Fr
import math
import sys

OM0 = Fr(9555341, 2500000)


def rsq(m, OM):
    return ((m + Fr(1, 2)) ** 2 + OM ** 2 / 4) * ((m + 1) ** 2 + OM ** 2 / 4) / Fr((m + 1) ** 2)


def rup(v, den):
    """smallest n/den with (n/den)^2 >= v"""
    n = math.isqrt(int(v * den * den)) - 2
    while Fr(n, den) ** 2 < v:
        n += 1
    return Fr(n, den)


def IX(X, k):
    p = Fr(1)
    for q in range(k + 1):
        p *= 1 if q == 0 else 1 - (q - Fr(1, 2)) * X
    return 1 / p


def gam(t1):
    return 3 * (2 + t1) / 8


def BHi(OM, T1, T2, T3, X):
    g = gam(T1)
    A = (g / 3 * T2 * (2 + OM * X) * IX(X, 3) + g / 4 * (2 + OM * X) * T3 * IX(X, 4)
         + g * (5 + OM) * T2 * (X * X / (1 - 2 * X)) * IX(X, 3) + g * (3 + OM) * T1 * (X / (1 - X)) * IX(X, 2)
         + g * (1 + OM) * IX(X, 1)) * (Fr(1, 2) + OM * X / 4)
    B = g / 3 * T2 * IX(X, 2) + g / 4 * T3 * IX(X, 3) + g * T2 * (X / (1 - X)) * IX(X, 2) + g * T1 * IX(X, 1)
    C = Fr(3, 8) * (2 * T1 * IX(X, 1) + T2 * IX(X, 2))
    return A + B + C


if __name__ == "__main__":
    den = 10 ** 7
    print("check: omega_inf bounds reproduce BHi_800 = %.6f" % float(
        BHi(OM0, Fr(4260711, 1000000), Fr(4260711, 1000000) * Fr(16801147, 5000000),
            Fr(4260711, 1000000) * Fr(16801147, 5000000) * Fr(18655071, 5000000), Fr(1, 800))))
    for wf in (Fr(99, 100), Fr(1), Fr(101, 100)):
        OM = wf * OM0
        R = [rup(rsq(m, OM), den) for m in range(3)]
        T1, T2, T3 = R[0], R[0] * R[1], R[0] * R[1] * R[2]
        print("wf %s  OM %s = %.9f  R0 %s  R1 %s  R2 %s" % (wf, OM, float(OM), R[0], R[1], R[2]))
        for J in (200, 800, 1600):
            print("   J %4d  BHi = %.6f" % (J, float(BHi(OM, T1, T2, T3, Fr(1, J)))))
