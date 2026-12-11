# Order (f): the weak direction of J at the M 384 seed (D 3.0140) and at dh610's M 320 state. Predictions, written 2026-12-11 00:01 UTC, before any computation.

Method: `hpkernel.driver.weak_subspace(s, 4)` (inverse subspace iteration on (J^T J)^-1 with the f64 LU of `newton_step`; this worktree's main 8e42ee38a, the
Rust loop's solvers not needed), Rayleigh-Ritz for sigma_j = 1/sqrt(ev). Each ± below is an estimate by my reasoning, not a bound.

1. Where: at M 384 the weakest direction is a centre-data direction (>= 99% of |x|^2 in the 2M centre unknowns), concentrated at harmonics k >= 0.9 M of the
   two centre blocks, with no Delta component (|x_Delta| < 1e-6). Reason: dz sits 100% in the centre section, and `junk_subspace` calls such directions the near-null
   centre ones that Delta does not feel.
2. sigma_1 at M 384 is 1e-11 to 3e-10 (the smallest pivot 5.9e-11 is the proxy). The exact |J x_1| (double-double) agrees with sigma_1 of the LU to within a factor 3.
3. The step lies in the span of the 4 weakest: |X^T dz|/|dz| >= 0.99, and x_1 alone carries >= 0.9.
4. Overlap of F: |u_1.F|/|F| = |dz.x_1| sigma_1/|F| is fixed by 3 and 2 at 3e-4 to 3e-3 (u = J x/sigma, the left vector).
5. M 320: the same kind of direction (centre harmonics at the band edge, k near 320, not near 384), so the vector itself is not the same: the M 384 vector cut to
   M 320 has overlap < 0.3 with M 320's weakest. sigma_1(320) is larger than sigma_1(384) by about 50 (range 10 to 1000; a guess from a decay exp(-0.06 k) taken
   from k = 1 (sigma 1) to k = 384 (3e-11)). F of the converged M 320 state is ~1e-28, so its overlap with u_1 is below 1e-26: uninformative, reported only.
6. Controls (must be able to fail): (a) |J x_j| exact against sigma_j of the LU; (b) a random unit vector has |J r| >= 100 sigma_1; (c) a planted check: the tool at
   M 48 on a resampled state, where the weak vectors can also be found by a dense SVD of the Jacobian columns (jvp on unit vectors), must agree on sigma_1 within 10%;
   mutate: replace x_1 by x_2 in the check, which must fail.
Stop condition: none needed (no Newton loop); the f64 step at M 384 is 1.0 ks, at M 320 about 0.5 ks.
