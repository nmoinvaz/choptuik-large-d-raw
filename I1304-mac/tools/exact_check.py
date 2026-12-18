"""Every Y FD and |Y| err entry of review_M2_d2mid.py's exact_matvec at M = 5 against the exact rational product rounded once
(fractions.Fraction, pure Python: no FLINT, no BLAS). Usage: exact_check.py BOX FD (run from solver/proof)."""
import sys
from fractions import Fraction

import numpy as np

sys.argv = [sys.argv[0]] + sys.argv[1:]
src = open("review_M2_d2mid.py").read()
g = {"__file__": "review_M2_d2mid.py", "__name__": "exact_check"}
exec(compile(src[:src.index("rows = {}")], "review_M2_d2mid.py", "exec"), g)
Yn, D2c, err, pairs, exact_matvec, m = g["Yn"], g["D2c"], g["err"], g["pairs"], g["exact_matvec"], g["m"]


def frac(A, x):
    return np.array([float(sum((Fraction(a) * Fraction(b) for a, b in zip(r, x)), Fraction(0))) for r in A])


n_fd = sum(int(np.sum(exact_matvec(Yn, D2c[:, j, k]) != frac(Yn, D2c[:, j, k]))) for j, k in pairs)
n_err = sum(int(np.sum(exact_matvec(np.fabs(Yn), err[:, j, k]) != frac(np.fabs(Yn), err[:, j, k]))) for j, k in pairs)
print(f"exact_matvec against Fraction, {m * len(pairs)} entries each: Y FD {n_fd} differ, |Y| err {n_err} differ")
# control: one ulp moved in one input must change an entry
D2m = D2c.copy()
D2m[2, 1, 5] = np.nextafter(D2m[2, 1, 5], np.inf)
print("control, one ulp of D2c[2, 1, 5] moved: entries that change",
      int(np.sum(exact_matvec(Yn, D2m[:, 1, 5]) != exact_matvec(Yn, D2c[:, 1, 5]))))
sys.exit(1 if n_fd or n_err else 0)
