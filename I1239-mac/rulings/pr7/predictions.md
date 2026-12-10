# PR 7 after the ruling: predictions, written before the runs (2026-12-10 ~20:52 UTC)

predict_check.py's tangent_q case compares dF/dD, not the tangent (accepted ruling): e(h) = max |g(h) - g_jet| / max
|g_jet| with g(h) the central difference of residual_q that driver.tangent_q's Python path forms, g_jet the order-1
coefficient of residual_jet_q, at h = 1e-11 and 5e-12; pass when the ratio e(1e-11) / e(5e-12) is 4 within 2.5% and
e(1e-11) <= 1e-6. Added: Solver.tangent_q equals -qlu_solve(g_jet) bit for bit (both are the stored quad-double LU's
solve of the same vector; negation is exact).

From pr7/tangent_q_diag.log (rel diffs 8.9e-7, 8.9e-9, 8.8e-11 at h 1e-10, 1e-11, 1e-12):
- tangent_q: e(1e-11) about 8.9e-9, e(5e-12) about 2.2e-9, ratio 4.00 within 0.5%; tangent_q = -qlu_solve(g_jet).
  PASS. If the bit-for-bit part fails, the two solves differ in their routine, and I report it before changing anything.
- tangent (dd, D 4): unchanged, ratio 4.0002 as before. lagrange, hermite, lagrange_q: as before. PASS.
- --mutate=kappa --cases=tangent,tangent_q: the jet's dF/dD misses its horizon terms, e(h) of order 1e-3 or more at
  both h, ratio about 1: FAIL (fires) in both.
- --mutate=ulp --cases=lagrange,hermite,lagrange_q: as before, fires.
