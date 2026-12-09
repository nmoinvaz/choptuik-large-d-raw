# I1236-dh370: criteria, written before any data of the stage they cover

## S1 (2026-12-09 07:00 UTC): stage 1, the doubled residual `DssC`, pilot P1

What is built: hp `DssC` (Equations with NF 8, NL 4, NR 4, NG 2, the doubled real system of notes/COMPLEX_D_PORT.md), the complex twin
of `taylor_coeffs_fields`, the centre and horizon series, two phase rows, `residual_c`. Every complex product is four real `cs`
(re = cs(xr,yr) - cs(xi,yi), im = cs(xr,yi) + cs(xi,yr)), no Gauss trick. The real functions are not edited. Stage 1 has no complex LU in
multishoot: the horizon solve for value lanes (DV) uses a dense double-double LU of the 2M x 2M doubled matrix built in hp. Derivative
lanes (jets, duals, the mode matrix, jvp) return an error in stage 1.

### Fixtures
- F1: `synth_b::<12>` of qd_residual.rs (M 96, five nodes, n = 1.7, Delta 3.4645583951137432; a state integrated by the real code, not a solution).
- F2: stored converged real states with hp/dump_ctx.py (ctx.bin): `data/lowD_states/lowDhm_D3.5000_M96.npz` (M 96, D 3.5),
  `lowDhm_D3.2500_M96.npz` (M 96, D 3.25), and `lowDhm_x0.000313-0.95_D3.1000_M160.npz` (M 160, D 3.1).
  Departure from the issue text: there is no stored M 96 state at D 3.1 (the lowest M 96 state is D 3.25); the nearest at D 3.1 is M 160.
  The identity of P1 holds for any z, so the state need not be a solution; the stored states test near-singular horizon matrices.
- The complex input is the real input with every imaginary entry +0 and D_im = +0.

### P1 pass (all must hold, on F1 and each F2 state)
- P1a: every real row of `residual_c` equals the real `residual` row by ==, all 4M(K+1)+1 rows (+0 and -0 identified: A - (-0) = +0 for A = -0).
  The residual of the real function is read from the same build.
- P1b: every imaginary row (4M(K+1) and the imaginary phase row) is exactly 0.0.
- P1c: the real `residual` of this build equals the real `residual` of main (the unpatched worktree at origin/main 62116e91), bit for bit, on F1 and F2:
  `p1_ref` stores the main build's rows, hashed (sha256 of the f64 bytes), the check compares the hashes.

### P1 controls (each must FAIL on the stated check; run before the pass is claimed)
- C1 (CX_MUT=1): the imaginary part of one `cs` product dropped (the p-equation's coupling term). Invisible at real D (all imaginary parts are 0), so it is checked by P1d.
- C2 (CX_MUT=2): `n` conjugated in one coupling term: also P1d.
- C3 (CX_MUT=3): the real part of one product moved by 1 ulp: P1a must fail.
- C4: one imaginary entry of the state set to 1e-300: P1b must fail.
The controls are compiled-in switches of the complex twin only (`DssC.mutate`), default 0, with no effect on the real functions.

### P1d: Cauchy-Riemann at complex D (the check that C1 and C2 need)
At a state z with D = D0 + ih the doubled residual is the analytic F(z, D). Im F(z, D0 + ih)/h -> dF/dD at D0 as h -> 0, with dF/dD the
real code's `residual_jet` (order 1) at the real state. Pass: for h = 1e-3 and 5e-4 the max-norm difference falls by 4 +- 0.5 (O(h^2)) and is below
1e-5 of max|dF/dD|. Controls C1 and C2 must not fall (above 1e-2 of max|dF/dD|). Run on F1 and F2 (D 3.5).
At complex D the horizon solve uses the doubled 2M x 2M LU; the centre series has no solve.

### Open items settled by P1's data, reported not fixed quietly
- the bits of the 2M x 2M dense LU against the M x M LU at real omega, kappa (expected equal; P1a decides, and a row that differs is reported with its row index).

### Reporting
After P1 passes, stop and post the diff's hash to t5; stage 2 starts only after t5's review.
