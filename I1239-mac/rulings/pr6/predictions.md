# PR 6 after the rulings: predictions, written before the runs (2026-12-10 ~20:50 UTC)

## sigma_diag.py (which engine loses sigma_7, sigma_8 on T81 conv_pin7)

The two bases span the same 8-dimensional subspace to 2e-15 (the projection sine at k 8, `I1239-mac/pr6/subspace_diag.log`),
so exact Ritz values of either basis agree. Predictions:
- rust's `Solver.weak_subspace` sigma_7, sigma_8 match the reference to about 1e-12 or better (they did before, 1e-7
  digits shown);
- the f64 `np.linalg.eigh` of the Gram matrix H = Q^T (J^T J)^-1 Q (the check's `ritz` and driver.junk_subspace(_q)'s
  Python path) reproduces the Python numbers, sigma_8 about 9e-6 off. Its error is about u lambda_max = u / sigma_1^2,
  relative to lambda_8 = 1 / sigma_8^2 that is u (sigma_8 / sigma_1)^2 = 1.3: this is the step that squares the
  condition;
- the same H's eigenvalues in 40 digits (mpmath) match the reference to 1e-10 or better, for both bases: H's f64
  entries are fine (its scaled form D^-1 H D^-1 is near the identity), only the f64 eigensolver loses the small ones;
- an f64 SVD of J^-T Q (no Gram matrix) is off by up to u s_1 / s_8 = u sigma_8 / sigma_1 = 1.2e-8 at sigma_8, and the
  same SVD in 40 digits matches the reference to 1e-10 or better.
If the 40-digit eigensolve does not match, H itself (the f64 products) is the defect, and I report that instead.

## subspace_check.py with the rulings

Measure (accepted): the sine of the largest principal angle between the spans is ||(I - Qa Qa^T) Qb||_2.

Cluster rule: the reference sigma_1..sigma_(w+4) (rust, w + 4 vectors, 3 iters) split into clusters, consecutive values
in one cluster when their relative gap (sigma_(k+1) - sigma_k) / sigma_(k+1) is below 1e-4. Spans are compared only at
a cluster's end k (the k weakest directions are whole clusters), with the bound
    b_k = 10 sqrt(n) (sigma_k / sigma_(w+1))^(2 iters) / g_k + 1e-10,
g_k = min(1, (sigma_(k+1) - sigma_k) / sigma_(k+1)), sigma_(k+1) the next cluster's first value: the cluster's gap to the
rest of the spectrum. Checked: each cluster end k <= w with b_k <= 1e-6, at least one. Singular values are compared one
by one, each sigma_j (j <= k) relative within b_k (a singular value needs no gap).

The Python engine's Ritz values are measured from its basis by the Gram matrix with Python's products, eigenvalues in 40
digits (mpmath), if sigma_diag confirms that the f64 eigensolve is the defect (a measurement fix, as the sine). The f64
eigh's values (the Python engine's own Rayleigh-Ritz, as in junk_subspace) are printed beside them as the reported
defect, not judged. No bound changes.

Predicted lines:
- dd (lowD D 4, M 48; clusters all single, gaps >= 4.6e-2): k checked 1, 2, 3, 4; projection sines 5e-16, 9e-16,
  1.1e-10, 1.1e-10 against bounds 1e-10, 1e-10, 6.1e-8, 1.5e-8. k 1 at 5e-16 and k 2 at 9e-16 pass; k 3 (1.1e-10
  against 6.1e-8) and k 4 (1.1e-10 against 1.5e-8) pass. sigma rel <= 4.1e-15. PASS.
- qd (T81 conv_pin7): clusters {1,2} {3,4} {5,6} {7,8} (gaps 1.35e-12, 2.58e-10, 3.84e-8, 5.03e-6 inside, about 1
  between), k checked 2, 4, 6, 8, bounds all 1.0e-10; sines 1.4e-15, 1.5e-15, 4.9e-12, 2.1e-15; sigma rel (40-digit
  measure) <= 1e-12 at every j. PASS. Printed: the f64 eigh's sigma_7, sigma_8 off by 1.6e-6 and 9.4e-6.
- control --mutate=lu (rust on the LU at Delta + 1e-3): fires in both cases, as before (sines of order 1).
