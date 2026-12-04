#!/usr/bin/env python3
"""A6: planted truth for la.inv at the condition number of the structure block.

B_n = L_n * H_n, H_n the Hilbert matrix, L_n = lcm(1..2n-1): an integer matrix (exact in float64 while L_n < 2^53), cond(B_n) =
cond(H_n) (n = 10: 1.6e13, 11: 5.2e14, 12: 1.7e16). The exact inverse is closed-form (Cauchy): H^-1[i][j] = (-1)^(i+j) (i+j-1)
C(n+i-1, n-j) C(n+j-1, n-i) C(i+j-2, i-1)^2 for i, j = 1..n, so B^-1 = H^-1 / L_n. Shares nothing with la.py's arb path or the
rational elimination of ref_structure.py.

    python3 planted_inv.py PROOF_DIR [--la=numpy]      (cwd = PROOF_DIR)

For each n: the worst relative entry error of la.inv(B) and of np.linalg.inv(B) against the truth rounded to float64, and the
number of entries la.inv gets bit-for-bit. Exit 0 when la.inv is bit-exact at every n and np.linalg.inv is off by more than
1e-3 in some entry at n = 11 (otherwise the control of A5 would not be a test of this matrix class).
"""
import math
import os
import sys
from fractions import Fraction

proof = sys.argv[1]
sys.path.insert(0, proof)
os.chdir(proof)
import numpy as np  # noqa: E402
import la  # noqa: E402

ok = True
print(f"la.MODE = {la.MODE}")
print(" n   cond(H_n)   L_n                entries   la.inv bit-exact   la.inv worst rel   np.linalg.inv worst rel")
for n in (10, 11, 12):
    L = math.lcm(*range(1, 2 * n))
    assert L < 2 ** 53
    B = np.array([[float(L // (i + j - 1)) for j in range(1, n + 1)] for i in range(1, n + 1)])
    assert all(Fraction(B[i - 1, j - 1]) * (i + j - 1) == L for i in range(1, n + 1) for j in range(1, n + 1))
    truth = [[Fraction((-1) ** (i + j) * (i + j - 1) * math.comb(n + i - 1, n - j) * math.comb(n + j - 1, n - i)
                       * math.comb(i + j - 2, i - 1) ** 2, L) for j in range(1, n + 1)] for i in range(1, n + 1)]
    # the truth really inverts B (exactly), so a typo in the formula cannot pass
    assert all(sum(truth[i][k] * Fraction(B[k, j]) for k in range(n)) == (1 if i == j else 0) for i in range(n) for j in range(n))
    tr = np.array([[float(x) for x in r] for r in truth])
    got_la, got_np = la.inv(B), np.linalg.inv(B)
    exact = int(np.sum(got_la == tr))
    rel = lambda g: float(np.max(np.abs(g - tr) / np.abs(tr)))
    sv = np.linalg.cond(B)
    print("%2d   %.1e   %-17d  %4d      %4d               %.1e            %.1e" % (n, sv, L, n * n, exact, rel(got_la), rel(got_np)))
    if la.MODE == "flint":
        ok &= exact == n * n
        if n == 11:
            ok &= rel(got_np) > 1e-3
print(("PASS" if ok else "FAIL") if la.MODE == "flint" else "numpy mode: no criterion (the control run)")
sys.exit(0 if ok else 1)
