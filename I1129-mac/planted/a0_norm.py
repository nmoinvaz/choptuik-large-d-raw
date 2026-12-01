"""#1129: side numbers for a0_loss.py's normalization (not a criterion). Per field, log10 max over theta at t_J of
|A_0,ref|, |W*| and |Y| = |A_0 + W*| of the reference, with W* from the reference's stored orders N..K.
    a0_norm.py REF.npz STATE"""
import sys
from fractions import Fraction

from flint import fmpq

import a1_step as A


def main():
    ref, state = sys.argv[1], sys.argv[2]
    pr = A.load(ref, state, A.MOBDEF)
    tJ = Fraction(1, 2 + pr.a)
    tq = fmpq(tJ.numerator, tJ.denominator)
    cp = 2 * pr.prec + 256
    A0r = A.a0_at(ref, pr, tq, cp)
    ws = A.wstar_at(pr, tq, cp)
    print(f"D {pr.D:g}, N {pr.N}, a {pr.a}; log10 max_theta at t_J = 1/{2 + pr.a}: field |A_0| |W*| |Y|")
    for f in A.OUTF:
        print(f"{f}: {A.lgmax(A0r[f]):.2f} {A.lgmax(ws[f]):.2f} {A.lgmax(A0r[f] + ws[f]):.2f}")


main()
