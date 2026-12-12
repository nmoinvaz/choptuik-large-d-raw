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

## Revision 1, 2026-12-09 16:40 UTC, before the data it concerns

Data seen so far (dev-o1 and release-dev builds of hp/src/model_c.rs, F1 only): P1a, P1b hold, C3 and C4 fire; the 2M
`DDLu` reproduces the M `DDLu` bits at real omega and kappa. P1d (D) passes in the max norm (ratio 4.000), P1e (Delta)
passes (ratio 3.999) and C5 fires. **C1 did not fire** under the P1d text above: its max-norm difference equals the clean
run's to four digits (4.379e7 against max |dF/dD| 2.4e16), for two reasons.
- The max norm is set by rows near 2.4e16 that the mutation does not touch.
- The mutation acted at Taylor order k = 3 only.

Changes (a stricter check, not a looser threshold; the numeric bounds are unchanged):
- P1d, P1e: the norm is the worst over the blocks of 4M real rows of max|a - g| / max|g| within the block (a block with
  g exactly 0 must have a exactly 0). The pass bound is 1e-5, the control bound 1e-2, the ratio window 4 +- 0.5.
- C1, C2 act at every Taylor order k, not at k = 3.
- P1e and C5 (omega's imaginary sign flipped, `CX_MUT=4`) are added: they exercise complex omega and the complex 2M LU,
  which P1 and P1d (Delta_im = 0) do not.

## Revision 2, 2026-12-09 17:18 UTC, after the C1 data of Revision 1 and before any C2 data

Per-block norm, F1, C1 at every order: clean P1d 1.3e-7 (h 1e-3) and 3.3e-8 (5e-4), ratio 4.000; C1 2.4e-3 at both h
(ratio 1.000), the error in blocks 1-4 (2.2e-4 .. 2.4e-3). C1 is far outside P1d's pass condition (ratio window and
bound 1e-5) but under the control bound of 1e-2 written in S1, which was an arbitrary number.

Change: a control passes (fires) when the check's own pass condition is violated, i.e. ratio outside 4 +- 0.5 or the
smaller error above 1e-5. The 1e-2 bound is dropped; the values are reported. This is a change of a control's
definition made after seeing one control's data, so it is flagged to the coordinator in the report.

## Revision 3, 2026-12-09 17:36 UTC, after the F2 data and before the rerun it asks for

F2 results so far (per-block norm): P1a, P1b hold on D 3.5 and D 3.25 (M 96) and on D 3.1 (M 160); C3, C4 fire on all
three; P1d, P1e and C1, C2, C5 as required on the two M 96 states. On M 160 at D 3.1, P1d at h = 1e-3 and 5e-4 gives
1.081e-4 and 2.696e-5: ratio 4.011 (the O(h^2) signature), but the smaller one is above the bound 1e-5. The cause is
truncation (the third derivative of F in D is larger near the cut), not a wrong twin: the ratio is 4.

Change: the h pair is an input (`P1_H`, h and h/2). M 160 at D 3.1 is rerun at h = 2e-4 and 1e-4, where a pure h^2 error
gives 2.7e-5 / 25 = 1.1e-6 at 1e-4. The bound 1e-5 and the ratio window are unchanged. If the rerun misses the bound or
the window, P1d fails on that state and the work stops there.

## S3, 2026-12-10 04:38 UTC, stage 3 (complex series on `PeriodicLuC`), written before any stage 3 data

Scope: `horizon_lus_c` / `solve2` (hp-built 2M x 2M `DDLu`, value lanes only) are replaced by multishoot 5.4.0's
`series_lus_c` / `PeriodicLuC::solve`, with omega and kappa passed as lane pairs, so the jets and the Jacobian of the
doubled system come from the engine. The stage stops at P2's result for the coordinator's review.

Reference before the rewrite (taken first, on the previous implementation): the FNV-1a hash of `residual_c` at the complex
state of `synth_b::<12>` (`p2a_hash`, n_im = 1/4, every imaginary entry moved, Delta_im = 1/20), the real `p1_ref` bytes
(sha256 prefix 3f984b67366ea8a4), and P1 / P1d / P1e on F1.

- P2a, same bits: after the rewrite `p2a_hash` equals the stored hash, `p1_ref` bytes equal, P1 / P1d / P1e unchanged.
  Control: one ulp of Delta_im changes the hash (in the test). A different hash stops the work and is reported with the
  max relative difference; no tolerance is substituted for the equality.
- P2b, Cauchy-Riemann in D with jets: the Im-direction response (n tangent seeded i) equals i times the Re-direction
  response, per block of 4M real rows, relative to the block's max, bound 1e-5 at h and h/2 with ratio 4 +- 0.5 for the
  finite-difference comparison, and bit-level equality of the tangent pair (Re, Im) lanes for the exact seeds
  (bound 1e-25 relative, double-double). Same for Delta and a_h seeds.
- P2c, controls, each must violate its own pass condition: n conjugated in one coupling term (`CX_MUT_CONJ_N`),
  multishoot `ComplexConjugate`, `ComplexBlockSign`, `ComplexKappaImag`, `PeriodicCoupling`. A control that does not
  fire stops the work.
- No cut value, and no step count, is quoted from stage 3.

Reference taken 2026-12-10 04:44 UTC on the previous implementation (hp-built `DDLu`), `p2a_hash` at commit-to-be of the
test: `6018afc4328ea36e` (log `p2a_hash_before.log`). P2a passes when the rewrite gives `P2A_EXPECT=6018afc4328ea36e`.

## S3 Revision 1, 2026-12-10 06:01 UTC, after the first P2 data and before the P2d data

Data (run 1, `p2_all_run1.log`): P2a hash equals the stored one; P2b (exact Cauchy-Riemann in D, order-1 jets) 1.154e-29;
C2 (n conjugated) 2.7 and C1 4.5e-3 both fire; P2b' (jet against the central difference of `residual_c` in n_im) 1.255e-7
at h = 1e-3 and 3.138e-8 at 5e-4, ratio 4.000. The control `ComplexConjugate` (omega's imaginary part read with its sign
flipped in the solves) changes none of the hash, P2b and P2b'.

Cause (before any change of the check): the control acts where omega carries a tangent or a jet coefficient, or in the
refinement residual of the quad- and octo-double lanes. P2a reads value lanes in double-double, where the solve is the
factors alone, and P2b's jets have a constant Delta, so omega's imaginary part is never read there.

Change: P2d is added to P2, Cauchy-Riemann in Delta by exact jets (z_1 = unit vector of Delta_im against that of
Delta_re; the Delta_im response must be i times the Delta_re one, same bound 1e-25), with the control C5 (omega's
imaginary sign, `CX_MUT_OMEGA_IM`) which must fire, and P2c's pass condition becomes "seen by P2a, P2b, P2b' or P2d".
The bound is unchanged. If `ComplexConjugate` or any other control is still seen by none, the work stops there.

## S3 Revision 2, 2026-12-10 06:35 UTC, a fault in P2d's own definition, before its corrected data

Run 2 (`p2_all_run2.log`): P2d as defined in Revision 1 fails with 1.178 on the clean path and for all four controls
alike (`p2d_diag.log`, `p2d_grid.log`: jet against the central difference in Delta is 1.2-2.7 for every combination of
imaginary state parts, Delta_im and n_im, including the all-real state; `p2d_real.log`: the complex jet along Delta_re at
the lifted real state equals the real code's jet exactly, real rows 0 difference, imaginary rows 0).

Cause: the jets run in D, so order 1 with z_1 = e_Delta is J e_Delta + dF/dD, and the dF/dD term is the same in both
directions, so it does not satisfy i times. A fault of the check, not of the code (the real-limit run is exact).

Change: P2d subtracts the order-1 coefficient of the jet with z_1 = 0 from both before comparing (J e_Delta alone).
The bound 1e-25, the controls and the P2c pass condition are unchanged. The earlier Revision 1 data stay in the folder.

## S3 result, 2026-12-10 06:55 UTC, code wip/i1236 16616a20 (`p2_all_run4.log`)

Run 3 (`p2_all_run3.log`): P2d clean 1.319e-16, the f64 floor of a hi/lo difference taken part by part. The check's own
arithmetic, fixed to an error-free double-double difference in run 4; bound unchanged.

| check                                       | result                      | pass bound / window        |
|---------------------------------------------|-----------------------------|----------------------------|
| P2a hash of `residual_c` after the rewrite  | 6018afc4328ea36e            | equals the old path's      |
| P2b CR in D, exact jets                     | 1.154e-29                   | < 1e-25                    |
| P2b' jet vs central difference in Im D      | 1.255e-7 / 3.138e-8, ratio 4.000 | ratio 4 +- 0.5        |
| P2d CR in Delta, exact jets                 | 4.502e-31                   | < 1e-25                    |

Controls (each must fail a check):

| control                    | hash changed | P2b       | P2b'                 | P2d       | seen by       |
|----------------------------|--------------|-----------|----------------------|-----------|---------------|
| P2b C1, C2 (hp mutations)  | -            | 4.5e-3, 2.7 | -                  | -         | P2b           |
| P2d C5 (omega's Im sign)   | -            | -         | -                    | 2.0       | P2d           |
| ComplexConjugate           | no           | 1.2e-29   | window passes        | 3.101e-4  | P2d           |
| ComplexBlockSign           | yes          | 5.0e-30   | 5.038e-4, fails      | 4.5e-31   | hash, P2b'    |
| ComplexKappaImag           | yes          | 4.0e-30   | 2.531e-4, fails      | 4.5e-31   | hash, P2b'    |
| PeriodicCoupling           | no           | 4.0e-30   | 2.535e-4, fails      | 4.5e-31   | P2b'          |

Every control fires on at least one check. ComplexBlockSign, ComplexKappaImag and PeriodicCoupling do not fire in P2d
(4.5e-31 equals the clean value); why is not established. P2b' and the hash carry them, and P2d is claimed for
ComplexConjugate and C5 only.
Step 4 (5.3.2 -> 5.4.0 bit identity): `br_lu` 31 outputs identical, `br_lu_control` 16 of 20 differ (fires).

## D1 desk work, 2026-12-10 07:00 UTC: why P2d does not see three of the four multishoot controls (t5's order, 07:05 message)

Written before any measurement.

What P2d computes. R = order 1 of the doubled residual along z_1 = e_(Delta re) minus the zero-seed order 1, I = the same
along e_(Delta im), X = i R per 8M block. P2d is the worst per-block max|I - X| / max|X|. It tests that the Delta response
is complex-linear: the doubled map J is the matrix of multiplication by i, and the check is I = J R.

What each mutation changes (multishoot `series_c.rs`).

| control          | acts in            | what it makes of A = [[P, -Q], [Q, P]] or of the tangent right-hand side                  |
|------------------|--------------------|---------------------------------------------------------------------------------------------|
| ComplexBlockSign | factors            | [[P, Q], [-Q, P]] = P I - Q J, again of the form a I + b J: the factors of conj(omega D + kappa) |
| ComplexKappaImag | factors            | kappa_i dropped from the off-diagonal blocks: [[P, -omega_i D], [omega_i D, P]], again a I + b J |
| PeriodicCoupling | tangent solves     | the term -(omega_d D f_v + kappa_d f_v) of the right-hand side is dropped; what is left is r_d |
| ComplexConjugate | tangent solves     | omega_d (and omega) read with the imaginary part negated: antilinear in the seed             |

Prediction. A matrix a I + b J commutes with J, so A^-1 (J x) = J A^-1 x for any x: ComplexBlockSign and ComplexKappaImag
replace the complex-linear map by another complex-linear map, and P2d cannot see them. Under PeriodicCoupling the horizon
Delta response (it enters only through omega_d) is dropped from both directions alike: 0 = i 0 and the rest of the
system's explicit Delta dependence is holomorphic, so P2d cannot see it either. ComplexConjugate makes the Im seed's
omega_d conj(i w') = -i conj(w') instead of i w': antilinear, so P2d sees it (measured 3.1e-4).

Predicted measurements (norms of the pieces, mutated against clean, each per 8M block):
 1. R and I change by O(1) relative under ComplexBlockSign, ComplexKappaImag and PeriodicCoupling in the blocks fed by the
    horizon (the factors or the dropped term are in them), and the zero-seed D term P0 changes under all three (kappa_d
    of n goes through the same factors or the same dropped term). Under ComplexConjugate R and I change in the horizon
    blocks only, and P0 does not (omega_d = 0 along D).
 2. The defect E = I - J R stays at its clean value (4.5e-31 relative) under the three, and is O(1e-4) under ComplexConjugate.
 3. Verdict (a) for ComplexBlockSign, ComplexKappaImag and PeriodicCoupling: blind by construction, the hash (the first
    two) and P2b' (all three) are the detectors. A consequence to test: no check of P2 compares the Delta jet (omega_d's
    coupling) with an independent route. P2b' differentiates in Im D, which goes through kappa_d, not omega_d. So the Delta
    half of PeriodicCoupling is seen by no P2 check. Prediction: the Delta jet R against the central difference of
    `residual_c` in Re Delta has an O(1) error in the horizon blocks under PeriodicCoupling and ~1e-8 (h = 1e-5, second
    order) clean. If so the fix is a new check (P2e), proposed, not written until t5 answers.

## D1 result, 2026-12-10 07:12 UTC, code wip/i1236 (`d1_pieces.log`, test `p2d_pieces`, a diagnostic and not a check)

Per 8M block (0-4 are the node blocks, 5 the right block that the horizon feeds). Every mutation leaves blocks 0-4 of
P0, R and I bit-identical to the clean run (change 0.0); the changes are in block 5. "Change" is max|mutated - clean| over
the block's max|clean|, and block 5's max (1.7e18 in R, 2.2e16 in P0) sits in rows other than the horizon's, so the
changes are small against it and are not a per-row measure.

| control          | P0 change | R change | I change | defect I - iR | R vs central difference in Re Delta, h 1e-4 / 5e-5 | verdict |
|------------------|-----------|----------|----------|---------------|------------------------------------------------------|---------|
| clean            | -         | -        | -        | 3.9e-31       | 1.3e-7 / 3.2e-8 (ratio 4.0)                          | -       |
| ComplexConjugate | 0         | 8.9e-6   | 3.1e-4   | 3.1e-4        | 8.9e-6 / 8.9e-6                                      | P2d sees it: antilinear |
| ComplexBlockSign | 6.0e-4    | 1.3e-4   | 1.3e-4   | 3.3e-31       | 8.7e-6 / 8.7e-6                                      | (a) |
| ComplexKappaImag | 7.5e-5    | 6.3e-6   | 6.3e-6   | 4.1e-31       | 1.3e-7 / 3.2e-8                                      | (a) |
| PeriodicCoupling | 2.5e-4    | 1.5e-4   | 1.5e-4   | 3.2e-31       | 1.5e-4 / 1.5e-4                                      | (a) |

Verdict, (a) for the three: P2d is blind by construction. Each of them changes the Delta response (R and I move) into
another complex-linear map, and the defect stays at the clean 4e-31. None is (b): no fault in P2d or in a mutation.

Scorecard of the predictions above: the place (block 5 only), P0 changing under the three and not under ComplexConjugate,
the defect at the clean level under the three and 3.1e-4 under ComplexConjugate, and the verdicts are as predicted. The
size is not: R and I change by 6e-6 to 6e-4 of the block's max, not O(1), and PeriodicCoupling's error against the central
difference is 1.5e-4, not O(1), and the clean error is 1.3e-7 at h 1e-4, not the 1e-8 I wrote (it is second order, ratio
4.0). Unpredicted: the Delta jet against the central difference does not see ComplexKappaImag (kappa does not depend on
Delta, so the mutated value route and the mutated jet agree in this direction), and it does see ComplexBlockSign.

The gap: P2's only Delta-direction check (P2d) is blind to the Delta half of PeriodicCoupling, and P2b' sees that control
through kappa_d (n). Proposed P2e, not yet coded: the Delta jet R (and I) against the central difference of `residual_c`
in Re and Im Delta, h 1e-4 and 5e-5. Pass: error ratio 4 +- 0.5 in every block, and block 5 below 1e-6 at h 5e-5
(clean 3.2e-8). Controls ComplexConjugate, ComplexBlockSign, PeriodicCoupling must fail it (their errors do not fall with
h, 8.7e-6 to 1.5e-4). Seen then by: ComplexConjugate P2d and P2e; ComplexBlockSign hash, P2b' and P2e; ComplexKappaImag
hash and P2b'; PeriodicCoupling P2b' and P2e.

## S4 criteria, 2026-12-10 07:20 UTC, written before the code: rho log, gate and the Div lane test (t5's review items 2-4)

rho = max |im| / |re| per slot (slot 0 w at the first node, 1 v there, 2 z_c in the horizon series), over the points of an
evaluation, from the hi parts; NaN once an operand is 0/0 (sticky, as `MinRe`), infinity at re = 0 with im != 0.

Gate `rho_gate(rho, order, tol)`: bound = (max over slots of rho)^order * 1e-32, passes when bound < tol, fails on NaN.
Order 0 is a value, 1 a Jacobian, N a jet of order N.

| check                      | pass rule                                                                                     | control (must fail)                                        |
|----------------------------|-----------------------------------------------------------------------------------------------|------------------------------------------------------------|
| rho at the lifted real state | rho = 0 in all three slots, for par and serial                                              | `CX_MUT_LOG_IM` reads im as re: rho is inf, not 0           |
| rho grows with Im D        | rho(n_im 0.125) < rho(0.25) < rho(0.5), all finite and > 0 at the complex state                | `CX_MUT_LOG_IM` swaps the operand: the order breaks or inf  |
| `Rho` keeps max and NaN    | planted slots, as the `MinRe` test                                                            | a slot fed a smaller value after a larger one must not drop |
| gate                       | passes (rho 1e4, order 3, tol 1e-12); fails (same, tol 1e-22); fails on NaN                    | the three cases are each other's controls                   |
| Div lane test              | Smith on `Series<4>` (double-double) at rho 1, 1e2, 1e4: the error of coefficient k against the conj form x conj(y)/\|y\|^2 on `OSeries<4>` (octo-double, an error of 1e-110 at rho^3 1e12), relative to the largest \|coefficient k\|, is at most 1e3 * rho^k * 1e-32, k = 0..3 | a planted relative operand error of 1e-24 in y re c0 (double-double side only) must exceed the bound at rho 1, k 0 |

The operands: coefficients of x uniform in (-1, 1), of y likewise, but y re c0 = u / rho and y im c0 in (0.5, 2), u in
(0.5, 2); a fixed xorshift seed; 40 draws per rho, all full double-double (hi and lo). The bound's constant 1e3 is set from
t5's f64 table (worst 870 ulps per rho^k, at |re/im| = 1e-2, k = 2) and is not tuned afterwards.

## S5 criteria, P2e (t5's order 2026-12-10, written before the code and the data)

P2e: the Delta jet against a central difference in Re Delta. At the complex state of the P2 fixtures (`synth_b::<12>`,
n_im 0.25, `complex_state`), the Re-Delta column from the jets is order 1 of the jet with z_1 = e_Delta_re minus order 1 of
the zero-seed jet (the D term; `pair_minus`, as P2d). The value route is (F(Delta_re + h) - F(Delta_re - h)) / (2h) of
`residual_c`, the state's Delta_re moved in double-double by a two-sum so that the step is h to 1e-32, all else fixed. The
two routes share only the equations, not the series code (the jet's route) or the factors' refresh (the value route
re-forms the horizon factors at Delta +- h; the jet holds them at Delta and differentiates through omega's tangent).

Metric: `cblock_rel`, the worst of the 8M-row blocks of max|jet - fd| / max|fd| (the two phase rows left out), with h
from `hpair()` (1e-3, 5e-4; `P1_H` overrides, as P2b').

Pass rule, clean: ratio of the defect at h to the one at h/2 in [3.5, 4.5], and the defect at h/2 below 1e-5. The bound is
that of P2b' and is written before the run; the truncation error is C h^2 with C the third derivative's relative size, which
is not known, so a clean run that fails it is reported with its ratio and not loosened.

Controls (each runnable: `p2e_synth` loops over them), through the P2c mutation codes:

| control            | code                  | expected                                                                          |
|--------------------|-----------------------|-----------------------------------------------------------------------------------|
| PeriodicCoupling   | CX_MUT_SOLVE_COUPLING | fails: the tangent of omega is dropped from the solve, jet and fd differ by O(1) |
| ComplexBlockSign   | CX_MUT_FACTOR_SIGN    | fails: the factors' off-diagonal signs are wrong, the jet differentiates the right system, the fd the wrong one |
| ComplexConjugate   | CX_MUT_SOLVE_CONJ     | fails: the solve is antilinear, no complex tangent equals its fd                  |
| ComplexKappaImag   | CX_MUT_FACTOR_KAPPA   | not expected to fire: kappa does not depend on Delta, so the jet's tangent and the re-formed factors' derivative are both omega_d D f (P2e's stated blind spot; kept with the hash and P2b') |

A control "fails" when the clean pass rule is violated; the three that are expected to fail are further required to have a
ratio below 2 (a defect flat in h, a defect from the model and not the step). Each result is recorded whichever way it
goes. If KappaImag fires, the blind spot sentence is wrong and I report that; if one of the three does not, I stop and
report (it is a case (b) for that control).

## S4 and S5 results, 2026-12-10 07:40 UTC (`s4_rho_run1.log`, `s5_p2e_run1.log`, code `wip/i1236`, tests as written above)

S4 (rho log, gate, `Div` lane): 4 of 4 pass.

| check                         | result                                                                                                  |
|-------------------------------|---------------------------------------------------------------------------------------------------------|
| rho at the lifted real state  | [0, 0, 0] with par on and off; control `CX_MUT_LOG_IM` gives all slots > 0                               |
| rho against Im D (n_im)       | 0.125: [2.10e-5, 1.53e-5, 0]; 0.25: [4.20e-5, 3.05e-5, 0]; 0.5: [8.34e-5, 6.05e-5, 0]; linear in Im D |
| `Rho` keeps max and NaN       | passes                                                                                                  |
| gate                          | passes at (1e4, 3, 1e-12), fails at 1e-22 and on NaN and inf                                            |
| `Div` lane error, k = 0..3    | rho 1: 1.2e-32 .. 6.5e-32; rho 1e2: 2.4e-32, 2.8e-30, 2.9e-28, 1.7e-26; rho 1e4: 2.6e-32, 5.9e-28, 1.9e-24, 5.1e-20 |
| the bound 1e3 rho^k 1e-32     | held in all 12 cells (largest ratio to the bound: 5.1e-3, rho 1e4, k 3)                                   |
| control (1e-24 operand error) | 1.1e-24 .. 3.1e-24 at rho 1, k = 0..3, above the bound 1e-29 at k = 0: fires                             |

Slot 2 (the horizon series' z_c operand) has rho exactly 0 at complex n_im: its operand is real there. Slots 0 and 1 are
about 4e-5 * Im D / 0.25 = 1.7e-4 Im D, so the gate at order 3 is (1.7e-4 Im D)^3 * 1e-32, far below any tolerance here.

S5 (P2e), h = 1e-3 and 5e-4:

| run                | defect at h | defect at h/2 | ratio | pass rule |
|--------------------|-------------|---------------|-------|-----------|
| clean              | 1.276e-5    | 3.189e-6      | 4.000 | pass      |
| PeriodicCoupling   | 1.525e-4    | 1.526e-4      | 1.000 | fails     |
| ComplexBlockSign   | 1.305e-5    | 8.748e-6      | 1.492 | fails     |
| ComplexConjugate   | 1.256e-5    | 8.877e-6      | 1.415 | fails     |
| ComplexKappaImag   | 1.276e-5    | 3.189e-6      | 4.000 | passes (the stated blind spot, as predicted) |

The clean run met its rule (ratio in [3.5, 4.5], defect at h/2 below 1e-5, with 3.2e-6 as margin 3). The three controls fail,
each with a ratio below 2. Caveat on how: BlockSign and Conjugate fail by the ratio only. Their defects at h/2 (8.7e-6,
8.9e-6) are below the 1e-5 bound and of the clean defect's size at h, so the defect's size does not separate them from a
clean run at these h; the h^2 falloff does. Coupling fails by both (1.5e-4, flat). A smaller h would separate them by size
as well, at a cost in the truncation floor of the value route (not run). KappaImag's identity with the clean run to four
digits is the prediction (kappa does not depend on Delta).

## S5 revision 1, P2e at small h (t5's order 2026-12-10 07:42 UTC, written before the run)

Reason: at h = 1e-3 the value route's own truncation error (1.276e-5) is larger than the BlockSign and Conjugate defects
(about 5.7e-6, flat in h), so only the ratio separated them. In double-double the step can be much smaller.

Change: h = 2^-27 = 7.45e-9 and 2^-28 = 3.73e-9, not 1e-8 and 5e-9. A power of two makes the division by 2h exact in the
value route (1e-8 would put an f64 rounding of 1e-16 into it, on a quantity predicted at 7e-16). Nothing else changes.

Prediction. Truncation C h^2 with C = 1.276e-5 / (1e-3)^2 = 12.8 from the first run: 7.1e-16 at 2^-27 and 1.8e-16 at 2^-28,
ratio 4.00. Rounding of the dd difference over 2h: about 1e-32 / h relative, 1.3e-24 at 2^-27 and 2.7e-24 at 2^-28, so
three orders below the truncation and not visible in the ratio.

Pass rule, clean: defect at both h below the size bound 1e-12, and the ratio of the two in [3.5, 4.5]. The bound is t5's.

Controls: PeriodicCoupling (about 1.5e-4), ComplexBlockSign and ComplexConjugate (about 5.7e-6, flat in h) must fail by
size: defect above 1e-12 at both h, with a ratio below 2. KappaImag stays the stated blind spot: its result is recorded and
expected equal to the clean one.

If the clean ratio is not 4 at these h (rounding dominates), it is reported and h is not moved further.

## S6 criteria, the doubled Jacobian and Newton step (stage 3, entry points), written before the code runs

Entry points `jacobian_c` and `newton_c` in `model_c.rs`: multishoot's generic `Shooting::jacobian::<Double>` and
`newton_step::<Double>` on `ctx.shooting_c(n_im, mutate)`, exactly as `model::jacobian_in` and `newton_in` on `ctx.shooting()`.
No new numerics: what they must show is that the series' tangent lanes and the horizon factors give a Jacobian of the
doubled residual that is the derivative of it, and holomorphic in D.

Fixture: `synth_b::<12>`, `complex_state`, n_im 0.25 (P2's).

| id | check | pass rule | control (must fail) |
|----|-------|-----------|---------------------|
| J1 | every column of the Jacobian against the central difference of `residual_c` in that unknown (a dd two-sum step of 2^-27 and 2^-28; a sample: columns of the centre, the first, middle and last node, the right block, a_h re and im, Delta re and im) | worst column's relative defect below 1e-12 at both h and the ratio in [3.5, 4.5] | `CX_MUT_SOLVE_COUPLING`: the Delta columns (P2e saw 1.5e-4) and the a_h columns fail by size |
| J2 | Cauchy-Riemann of the whole Jacobian: column (im part of unknown u) = i x column (re part of u), in every row but the two phase rows, for every complex unknown including Delta | `cblock_rel` below 1e-25 for every column pair (the P2b bound) | `CX_MUT_SOLVE_CONJ` and `CX_MUT_CONJ_N` fail it |
| J3 | the real limit: at the lifted real state with n_im 0 the doubled Jacobian's real-real block equals the real `jacobian`'s, entry for entry in the columns and rows the two share (the real layout inside the doubled one), and its imaginary-real block is 0 | worst |difference| / the column's max below 1e-25, imaginary block exactly 0 | `CX_MUT_DROP_IM`: breaks the 0 imaginary block or the real-real equality |
| N1 | `newton_c` at the complex state: F + J dz has relative size below 1e-25 of |F| (the step solves its system, in the doubled LU), and a second step from z + dz has a residual smaller than the first by a factor below 1e-3 on this fixture (the fixture is a state near the solution of nothing, so the factor is measured, not predicted, and it is a record, not a pass rule) | the first part passes | a Jacobian with a dropped column (`CX_MUT_SOLVE_COUPLING` here) does not solve its own system after the step is formed from the mutated residual; its F + J dz is still small, so this control is not expected to fire on the first part. Recorded as a blind spot. |

Predictions: J1 at 2^-27 and 2^-28 about 7e-16 and 1.8e-16 (as P2e); J2 about 1e-31; J3 about 1e-31 (the real code's bits
differ from the doubled LU's pivoting); N1's first part about 1e-30.
If J3's real-real block differs from the real Jacobian's by more than 1e-25, I report it and stop (a case where the doubled
system at real D is not the real system to the precision P1 gave).

## S5 revision 1 result, 2026-12-10 07:50 UTC (`s5_p2e_run2.log`)

| run              | defect at 2^-27 | defect at 2^-28 | ratio | pass rule (size < 1e-12, ratio 4 +- 0.5) |
|------------------|-----------------|-----------------|-------|------------------------------------------|
| clean            | 7.082e-16       | 1.770e-16       | 4.000 | passes (predicted 7.1e-16, 1.8e-16)      |
| PeriodicCoupling | 1.526e-4        | 1.526e-4        | 1.000 | fails by size, flat                      |
| ComplexBlockSign | 8.743e-6        | 8.743e-6        | 1.000 | fails by size, flat                      |
| ComplexConjugate | 8.882e-6        | 8.882e-6        | 1.000 | fails by size, flat                      |
| ComplexKappaImag | 7.082e-16       | 1.770e-16       | 4.000 | passes: the stated blind spot            |

The prediction held to the digits quoted. The BlockSign and Conjugate defects are 8.7e-6 and 8.9e-6, not the 5.7e-6 of the
ratio-only reading at h = 1e-3 (which mixed in the truncation error); they are flat in h to four digits.

## S6 interim, 2026-12-10 08:30 UTC (`s6_jac.log`, first run): one prediction wrong, written down before any change

J1 passes: worst column defect 7.082e-16 at 2^-27 and 1.770e-16 at 2^-28, ratio 4.000 (the Delta Re column dominates the
sample, as in P2e); control PeriodicCoupling 9.411e-4 flat in h, fails by size. J2 passes clean (1.527e-30, bound 1e-25),
the control ComplexConjugate fires (3.101e-4), and the control `CX_MUT_CONJ_N` (C2) does NOT: 1.469e-30.

My table listed C2 as a J2 control. That was wrong, and the reason is general: C2 conjugates n, a constant of the
equations, not an unknown of the state. F(z; conj n) is as holomorphic in z as F(z; n), so the columns along the state's
unknowns satisfy Cauchy-Riemann with it too. C2 is seen by checks along D (P2b, jets in n), as P1/P2 already record.
J2 does not see it by construction, not by luck. Revision before the rerun: J2's second control is `CX_MUT_DROP_IM`, which
removes the imaginary parts from the equations (P2b sees it). If DROP_IM also fails to fire J2, I report that and stop.

## S6 result of the first run and revision 1 (written before the rerun)

First run (`s6_jac_run1.log`, 36 min, 3 of 4 tests failed on my predictions and rules, not on the code's values):

| id | clean result | control result | verdict |
|----|--------------|----------------|---------|
| J1 | 7.082e-16, 1.770e-16, ratio 4.000 | Coupling 9.411e-4 flat | passes |
| J2 | 1.527e-30 | SOLVE_CONJ 3.101e-4 fires; CONJ_N 1.469e-30 does not (see the interim above) | passes; control revised |
| J3 | real-real defect 0 (bit for bit), imaginary-real block exactly 0 | DROP_IM: also 0 and 0, does not fire | clean passes; control wrong |
| N1 | \|F + J dz\| / \|F\| = 1.231e-25 at \|F\| = 2.06e17 | not run | fails its rule (1e-25), prediction 1e-30 was wrong |

J3's control: DROP_IM replaces one imaginary-part cross term by a smaller one, which is 0 at a real state with n_im 0 (P1
recorded that this control is invisible at real D; I did not carry it over). The control that moves a real quantity is
`CX_MUT_ULP` (C3, one product moved by an ulp: P1a's control). Revision: J3's control is ULP, expected defect > 1e-25.

N1: the rule was relative to \|F\| = 2e17, the state being far from a solution, so what it measures is the dd solve's
backward error times \|J\|\|dz\| / \|F\|, which can be far above 1e-30 with no fault of the LU. My prediction ignored the
conditioning. Revision, pre-registered, with the original rule kept as a recorded failure and not loosened:
 * backward error be = max\|F + J dz\| / (max\|F\| + max_i sum_j \|J_ij\| \|dz_j\|), formed in double-double;
 * N1a: be at the complex state below 1e-27 (predicted about 1e-31);
 * N1b: at the lifted real state with n_im 0, be of the doubled step at most 10 times the real system's be from
   `model::newton_in::<Double>` and `model::jacobian` (the same metric, the real code as the calibration);
 * control: dz scaled by 1 + 1e-20 in one entry must make be exceed the N1a bound by size (1e-20 x |J||dz| entry vs the
   bound), shown by the same function.
Speed: J1 forms the Jacobian once per mutation and reuses it for both h.

## S6 run 2 (09:39 UTC), written before run 3

Run 2 (`s6_jac_run2.log`, 1786 s): J1 clean 7.082e-16 / 1.770e-16 ratio 4.000, Coupling control 9.411e-4 flat; J2 clean 1.527e-30,
ComplexConjugate 3.101e-4, DROP_IM 7.755e-3 (both fire); J3 clean 0 and 0, ULP control 2.962e-20 (fires); N1a 3.690e-32 (< 1e-27, pass).
The N1 dz-scaling control did not fire: `dz[j] *= 1 + 1e-20` rounds to the same f64, so the control moved nothing. A fault of mine in
the control, not of the check. Revision 2: the move goes into the low part, `lo += hi * 1e-20`. Prediction: backward error about
1e-20 / (number of terms in the row sum) >= 1e-24, above the 1e-27 bound. N1b then runs for the first time.

## S6 run 3 result and revision 3 (09:54 UTC), written before run 4

Run 3 (`s6_n1_run3.log`, 384 s): the control with the move 1e-20 (in the low part) gave backward error 1.275e-28, 3500 times the clean
3.69e-32 and still below the 1e-27 bound. The assert stopped the test before N1b ran. My prediction of 1e-24 or more ignored the
denominator (max|F| 2e17 and the row sums). The failure of that rule stays recorded. Backward error is linear in the move, so
revision 3 moves the entry by 1e-14 (relative, low part), predicting 1.3e-22, above the unchanged 1e-27 bound. The control's
assert goes after N1b so that N1b is measured in either case.

## S6 result (10:12 UTC)

| check | result | rule | verdict |
|---|---|---|---|
| J1 columns vs dd central difference, h 2^-27, 2^-28 | 7.082e-16, 1.770e-16, ratio 4.000 | < 1e-12, ratio 4 +- 0.5 | pass |
| J1 control PeriodicCoupling | 9.411e-4 at both h | fails by size | fires |
| J2 Cauchy-Riemann of the Jacobian | 1.527e-30 | < 1e-25 | pass |
| J2 controls ComplexConjugate, DROP_IM | 3.101e-4, 7.755e-3 | fail by size | both fire |
| J3 doubled real-real block vs real Jacobian | 0 (bit for bit); imaginary-real block 0 | exact | pass |
| J3 control ULP | 2.962e-20 | > 1e-25 | fires |
| N1a backward error, complex state | 3.690e-32 (|F| 2.062e17) | < 1e-27 | pass |
| N1 control, dz entry moved 1e-14 | 1.275e-22 (predicted 1.3e-22) | > 1e-27 | fires |
| N1b lifted real state, doubled / real | 1.852e-32 / 2.025e-32, ratio 0.914 | <= 10 | pass |

Rules that failed on the way and stay recorded: N1's first rule (residual / |F| < 1e-25: 1.231e-25), J2's CONJ_N control, J3's DROP_IM
control, N1's 1e-20 control (1.275e-28, below the 1e-27 bound). The two first control failures are predictions of mine that were
wrong (n is a constant of the equations, so F stays holomorphic in the unknowns; DROP_IM's cross term is 0 at n_im 0).
Recorded only: one full Newton step from this synthetic state raises |F| from 2.062e17 to 3.586e22 (factor 1.7e5). The state is not
near a solution; the check is the step's backward error, not its progress. The real system at the lifted state was not stepped.

## t5's points of 10:18 UTC (answered 10:19 UTC, before the code)

1. **Rules chosen after seeing the data.** N1a/N1b's backward-error rule (be = max|F + J dz| / (max|F| + max_i sum_j |J_ij||dz_j|),
   N1a < 1e-27, N1b <= 10 x the real system's) was chosen AFTER the first N1 rule (residual/|F| < 1e-25) failed at 1.231e-25. What
   makes it a fair rule is its calibration: the real system's own backward error at the lifted state, 2.025e-32, against the doubled
   system's 1.852e-32 (ratio 0.914), with the 1e-14 control at 1.275e-22. The same holds for the control moves of J2 (DROP_IM for
   CONJ_N), J3 (ULP for DROP_IM) and N1 (1e-14 for 1e-20): all chosen after a run. Any later rule that changes after a run is marked
   here the same way, with the run that changed it.

2. **KappaImag's coverage.** What exists: ComplexKappaImag fires in the hash and in P2b' (central difference in n, at n_im 0.25:
   2.531e-4 against 4.5e-31 clean), both seen in the S2 table. It is blind in the Delta direction (P2d, P2e) only, because kappa does
   not depend on Delta. What is missing: a check in the a_h direction, where kappa_d = -2 a_h (n - 1)(kk + 1) a_h,d has an imaginary
   part when a_h is complex. Named checks, in this order:
   * K1: J1 (Jacobian columns of Re a_h and Im a_h against the dd central difference) with `CX_MUT_FACTOR_KAPPA`. Prediction: fires,
     defect above 1e-12 at both h, flat in h (kappa_i dropped from the factors changes the value route at shifted a_h but not the
     tangent lane's kappa_d). Written before the run; if it does not fire, K1 is recorded as blind and K2 is required.
   * K2 (second implementation, only if K1 does not fire, or before any result that depends on a complex kappa in a run where
     K1 has not fired): the 2M x 2M doubled matrix A_kk of one order built in mpmath at 60 digits from c1 = (n - 1)(1 - a_h^2) with
     complex n, a_h, Delta, against the entries `horizon_lus_c` solves with, by the residual of a solve at 1e-28.
   No P3 or P5 result depends on a complex kappa before K1 (or K2) has run.

## S7 criteria, 2026-12-10 10:25 UTC, written before the run: the driver's complex layer (`hp/complexd.py`, `hp/complexd_check.py`)

Fixture: D = 4, M = 32, nodes 0.02 ... 0.6, seeded from `solver/data/neB_kc39_D4.0000.npy`, real Newton to 1e-29 (`modecount_lowD.py`'s
recipe). Build: `maturin build --profile dev-o1` (opt level 1, portable ISA, not the release module), venv `venv-1236c`.
Dense double-double LU of the doubled system; the size at M = 32 is `complex_len()`, logged. No run is longer than 10 minutes; if one
would be, it is stopped and sent to t5 first.

| check | what | pass rule | control (must fire) |
|---|---|---|---|
| rot | i z by `rotate` against numpy complex product; i^4 = 1 and i^2 = -1 bitwise | all exact | a rotation that returns its argument |
| real | n_im = 0 at the lifted state: doubled series coefficients z_1..z_6 along D against the real driver's, lifted | relative difference < 1e-25 (predicted about 1e-29: J3 gave a bit-identical real block) | the imaginary-direction series against the lift of z_1: > 1e-3 |
| cr | at the complex state D = 4 + 0.0625 i: z_k along D + i h equals i^k z_k along D + h, k = 1..5 | worst relative difference < 1e-25 (predicted 1e-28) | unrotated comparison > 1e-3; CX_MUT_CONJ_N > 1e-6 |
| pred | F(z_pred(a), n_im + a) - F(z_0) at a = 2^-6 and 2^-7, orders N = 5 | log2 of the ratio within 0.5 of N + 1 = 6 | the series cut at order 4: log2 ratio within 0.5 of 5 |
| newton | Newton at n_im = 0.01 and 0.0625 from the lifted real state | last step |dz|/|z| < 1e-28 within 10 steps | the doubled Newton's J3-checked Jacobian is the control; no separate one (stated) |

Predictions: `real` 1e-29 to 1e-26 (dense double-double LU of two different matrices with the same entries: the pivot order may
differ); the CONJ_N control fires along D only (J2's finding: it is invisible along the unknowns), so I expect `cr` to see it; `pred`
ratios 64 and 32; `newton` 3 to 5 steps. Stated blind spots: `pred` does not test the series at a non-converged base (F_0 is
about 1e-29 here); `rot` and `cr` share `complexd.blocks` for the layout, and `rot`'s complex-product reading is a second reading of it.

## S7 first run, 2026-12-10 11:40 UTC: build, timings, and the plan for the long tests (written before them)

Build of the module with the bindings (`maturin build --profile dev-o1`): four attempts died by SIGKILL at about 22 GB of rustc memory
(23 GB free; swap full from other sessions): default, jobs 2 + 16 codegen units, and opt-level 0 for hpkernel. Cause: the `Api`
impl of the Solver is instantiated for 15 sizes, the jets at three orders each. A feature `lowmem` builds four sizes (M 16, 32, 48,
96): peak 16.5 GB, 22 min (commit 94222608). Logs in `s7/` (`maturin_c*.log`, `mem_c*.log`). The full module (15 sizes) is not built here.

First run (`complexd_check.py --M=32 --tests=rot,real`, capped at 600 s): `rot` PASS (i^4 = 1 bitwise, i^2 = -1, i z = complex
product exactly, control fires). `real` did not finish in 600 s (exit 124): cause is cost, not a failure (`s7/run1.log`).
Timings at M 32 (doubled length 2562), 8 threads, opt level 1 (`s7/probe.log`): `factor_c` 114 s (dense double-double LU), jet of 2
orders 6.4 s, real Newton 16 s, `lu_solve` < 0.1 s. So every doubled Newton step costs about 2 min, the jets grow with order.

Plan for the rest, to run only after t5's word (each exceeds 10 minutes): `real` N = 6 about 10-15 min; `cr` (Newton at eta 0.0625,
4-5 steps = 8-10 min, two series of N = 5) about 25 min; `pred` reuses the `cr` state, about 10 min; `newton` at eta 0.01 about
10 min (0.0625 is cached). Total about 1 h 10 min, one process, `nice -n 10`. Stop rules: any test over 25 min; `real` or `cr` above 1e-25;
a control that does not fire; Newton above 10 steps or a first |dz|/|z| above 1e-3 at eta 0.01.
Not covered by this layer: M 256 needs a block (staircase) LU of the doubled Jacobian (dense doubled length 8M(K+1) is 20000+);
the dense `factor_c` is for M up to about 64 here. Raised to t5 in the pre-run message.

## S7 newton control, 2026-12-10 11:41 UTC, written before the run (t5's addition of 11:40 UTC)

t5's rule: Newton at eta 0.0625 with `DROP_IM`, capped at 4 steps; pass if the mutated contraction is not quadratic (ratio of
successive |dz|/|z| above 1e-3 at every step) where the true Jacobian's is (smallest ratio below 1e-3).

Prediction, contrary to the rule's premise: `DROP_IM` does NOT fire under it. It changes the p equation inside the series
(model_c.rs, `d.mutate == CX_MUT_DROP_IM`), which the residual and the exact Jacobian share, so the mutated system is
differentiated exactly and its Newton is quadratic to a different root. It was caught in J2 and P1 because those compare against the
unmutated system or against Cauchy-Riemann, not against its own residual. A mutation that changes the Jacobian only is
`PeriodicCoupling` (`CX_MUT_SOLVE_COUPLING`, 9; caught by J1's finite differences). Prediction for it: linear contraction, every ratio above 1e-3.

Both are run (4 steps each, about 8 min each; the state at eta 0.0625 is the cached one of `cr`):
- gate (the control that must fire): `PeriodicCoupling`, all three ratios above 1e-3, and the true run's smallest ratio below 1e-3;
- `DROP_IM`, t5's choice, reported by its own rule; predicted not to fire by the ratio. Its own discriminating reading, predicted
  to hold: the mutated run's final state has |F| of the unmutated system above 1e-20 (the true solve ends at 1e-28).
If `DROP_IM` fires by the ratio, the prediction is wrong and is recorded as one more of mine. Per-test wall cap 25 min (SIGALRM, FAIL).
Amendment 11:41 UTC, before the run: the per-test cap is 40 min (2400 s), not 25: `newton` itself is about 26 min (eta 0.01 solve
about 10 min, 8 control steps about 16 min). The cap acts when a Rust call returns (SIGALRM is a Python signal).

## S8 (2026-12-10 11:50 UTC, written before any code ran): the f64 tangent lanes of DssC against the double-double Jacobian

t5's order of 11:43: after the S7 run, same rules (predictions first, a control, word from t5 before anything over 10 minutes).
Test `model_c::tests::s8_synth` (code written 11:50, not built: the S7 run is on the machine and a build would take its memory).

What it does: on `synth_b::<12>` lifted to a complex state (`complex_state`, as J1), form `jacobian_c` (double-double, exact) and
`Shooting::jacobian_f64::<Fu>` and `::<Dtn<4>>` (f64 tangents; the horizon block's `csolve` takes its `TAN_F64` branch), at
n_im 0.25 and 0. Per column the worst 8M-block relative defect (as J1's `cblock_rel`, the f64 column against the dd column's
hi + lo); reported over all columns and over the four horizon columns (Re/Im a_h, Re/Im Delta).

| quantity | pass rule (fixed now) | prediction |
|---|---|---|
| Fu, all columns, n_im 0.25 and 0 | < 1e-12 | 1e-15 to 1e-13 (f64 tangents over series of length ks; the real mixed_check has the same chain) |
| Dtn<4>, all columns, same | < 1e-12 | the same, to within a factor 3 |
| control: `ctx.mutate = F64_MUT_COUPLING` (the horizon solve's f64 tangents without the derivative of their system), n_im 0.25 | horizon columns > 1e-9 on both lanes | a_h and Delta columns wrong at order 1e-3 to 1; centre and node columns unchanged |

The control reads `ctx.mutate`, not the `mutate` argument of `jacobian_c`, since `csolve` reads it on `TAN_F64` lanes only. If the
control does not fire the check proves nothing and the work stops. If the clean defect is above 1e-12, that is a discrepancy to
report, not a threshold to loosen. K1 (J1's a_h columns under `CX_MUT_FACTOR_KAPPA`) goes in the same build; it is predicted to fire.
Cost: one incremental test build (10 to 35 min, 16 GB peak at hp's test profile, to be confirmed), the test itself under 5 min.
Not started: waiting for S7's end and t5's word for a build over 10 minutes.

## S7 result of run 2 and the Newton failure at eta 0.0625 (2026-12-10 12:10 UTC)

Run 2 (`--tests=rot,real,cr,pred,newton`, 11:41 UTC): `rot` PASS; `real` PASS (worst 5.236e-33 at order 2, bound 1e-25, control 1.0, 221 s);
`cr` stopped in its set-up: the Newton from the lifted real state to D = 4 + 0.0625 i raised "singular or non-finite pivot at column 768 (NaN)"
(`s7/run2.log`). The stop rule (Newton fails) was applied: nothing else was run. `pred` and `newton` did not start.

Stepwise probe (`s7/nan_probe3.py`, one process, 115 s per step, unmutated, no damping), logs `s7/nan3_*.log`:

| eta | step | \|F\| before | \|dz\|/\|z\| |
|---|---|---|---|
| 0.0625 | 0 | 3.462e-02 | 1.104e-01 |
| 0.0625 | 1 | 6.214e-03 | 2.787 |
| 0.0625 | 2 | NaN pivot | |
| 0.01 | 0 | 5.522e-03 | 1.552e-02 |
| 0.01 | 1 | 1.064e-04 | 1.183e-03 |
| 0.01 | 2 | 5.894e-07 | 5.025e-06 |
| 0.01 | 3 | 1.287e-12 | 8.309e-11 |

The residual and the Jacobian at the lifted state are finite at both eta (`s7/nan_probe.py`, `nan_probe2.py`), so the NaN is the third step
of a diverging Newton, not a defect of the residual at the lifted state. At eta 0.01 Newton converges quadratically (ratios
|dz_{k+1}| / |dz_k|^2 = 4.9, 3.6, 3.3).

Misprediction (mine, written 10:25): "`newton` 3 to 5 steps" at eta 0.0625 from the lifted real state. Observed: plain Newton from the
lift does not converge at 0.0625 (it does at 0.01, in 5 steps counting the last |dz| below 1e-10 and one more to 1e-28, expected).
The basin of the real state at D = 4 is smaller than 0.0625 in Im D at M 32. This is not a bug found: the control experiments
(J1-J3, N1) passed on the same Jacobian. It decides how P3 is run: continuation in eta (0.01 -> 0.03 -> 0.0625, which the P3 plan
has anyway) with the Taylor predictor along D + i h as the start of each Newton.
Not done: `cr`, `pred`, `newton` at any eta. Proposal to t5 in the hc of the same time.

## S7 run 3 at Im D 0.01, and step 2 (continuation), 2026-12-10 12:20 UTC, written before either runs (t5's go of 12:11)

Order (t5): 1. `cr`, `pred`, `newton` and their controls at Im D = 0.01 (about 50 min); 2. continuation 0.01 -> 0.03 -> 0.0625 with the
D-series predictor; 3. S8's build only after step 2 ends (peak 16.5 GB; not beside the tests). One process, `nice -n 10`.

Why the 0.0625 prediction was wrong (run 2): I predicted "3 to 5 steps" for Newton from the lifted real state to D = 4 + 0.0625 i. The
first step has |F| 3.5e-2 and |dz|/|z| 0.11, the second 2.8, the third a NaN pivot. The distance 0.0625 in Im D is outside the basin of
the real state at M 32. I had checked only that the Jacobian is right (J1-J3, N1), and a right Jacobian does not give a basin. At
0.01 the same run converges in 4 steps to 1e-12 (|dz|/|z| 1.6e-2, 1.2e-3, 5.0e-6, 8.3e-11, quadratic by 4.9, 3.6, 3.3).

Step 1 changes (code: `--eta=0.01`, default 0.01; the state is cached on disk, `complexd_cstate_eta<eta>.npz`):
- `cr`, `pred`, `newton` run at eta 0.01. `newton`'s plain solve at 0.0625 is not run (the continuation replaces it); its controls run at 0.01.

| check | pass rule (unchanged) | prediction at 0.01 |
|---|---|---|
| cr | worst < 1e-25; unrotated control > 1e-3; CONJ_N control > 1e-6 | worst 1e-29 to 1e-27; unrotated about 1; CONJ_N control 1e-4 to 1e-2 (the mutated term is proportional to n_im, so smaller than at 0.0625) |
| pred | log2 ratio within 0.5 of 6 (order 5 at a = 2^-6, 2^-7) and of 5 (order 4) | 6.0 and 5.0 within 0.1 (the radius of convergence in D along Im is at least 0.05, assumed, not measured here) |
| newton (true) | last \|dz\|/\|z\| < 1e-28 in at most 10 steps; smallest successive ratio < 1e-3 | 6 steps (1.6e-2, 1.2e-3, 5.0e-6, 8.3e-11, about 2e-20, about 1e-39); smallest ratio about 1.7e-5 |
| newton control PeriodicCoupling (gate) | all three successive ratios > 1e-3 | linear contraction, ratios 0.01 to 0.5; the Jacobian error is in the horizon columns, whose share of dz is small at 0.01, so this is the least sure prediction. If it does not fire at 0.01 (a ratio below 1e-3) the gate is rerun at 0.0625 from the continuation's state, which exists by then. |
| newton control DROP_IM | reported; the ratio rule is predicted not to fire (consistent, quadratic to another root) | ratios below 1e-3 somewhere; \|F\| of the unmutated system at its end above 1e-20, probably 1e-3 to 1e-2 |
| time | each test under 40 min | `cr` about 15 min, `pred` 5, `newton` about 25 (the true state is cached, 8 control steps 16 min) |

Step 2, `cont` (`--tests=cont`, from the cached 0.01 state): for each of 0.01 -> 0.03 (a = 0.02) and 0.03 -> 0.0625 (a = 0.0325): factor at the
base, series along D + i h to order N = 6 (norms n_k = |z_k|), predicted state z_0 + sum z_k a^k, then Newton at the target (tol 1e-28).
Prediction made before each step, from the base's own norms (printed before the Newton starts): truncation after order 6 is about
z_7 a^7, z_7 estimated as n_6 (n_6 / n_5) from the ratio of the last two norms, so the first |dz|/|z| is predicted as
(n_6 / n_5) n_6 a^7 / (n_0 (1 - a n_6 / n_5)); the criterion is only that the observed first |dz|/|z| is within a factor 100 of it (the Newton
step also removes the part of the error the next orders carry, and the estimate assumes geometric growth of the norms). Convergence rule
(t5): Newton from the predicted state must reach |dz|/|z| < 1e-28 in 6 steps; if not, the step is halved once (the base state is kept,
the target becomes the midpoint, then the series at the midpoint's solution goes on to the original target); a second failure stops the
run and is reported. Time: factor 2 min + series about 2 min + Newton 3 to 6 steps at 2 min per step, about 12 min per leg, 30 min in all.
Predicted steps per leg: 3 to 4 (first |dz|/|z| about 1e-9 to 1e-6 if the radius is 0.1 or more, 1e-4 if it is near 0.05).

## S7 run 3 results at Im D 0.01 (2026-12-10 12:12-13:02 UTC): cr FAILS its bound; newton fails its rule at a floor; cont not run

Logs `s7/run3a.log`, `s7/run3b.log` (cont gated on `cr` and `pred` passing: "not run"), diagnostics `s7/cr_diag.py`, `cr_diag.log`, `cr_diag2.py`. Code `wip/i1236` 9f86a372.

| check | rule | prediction | observed |
|---|---|---|---|
| cr, worst over k = 1..5 | < 1e-25 | 1e-29..1e-27 | **1.158e-20 (k = 5): FAIL** |
| cr, unrotated control | > 1e-3 | about 1 | 1.027 (fires) |
| cr, CONJ_N control | > 1e-6 | 1e-4..1e-2 | 1.4e4 (fires; prediction wrong by six orders) |
| pred, log2 ratios | within 0.5 of 6 and 5 | 6.0 and 5.0 within 0.1 | 6.01 and 5.00 (ratios 64.23, 32.06): PASS |
| newton, true, last \|dz\|/\|z\| | < 1e-28 within 10 steps | 6 steps | **FAIL: 10 steps, last 3.05e-28** |
| newton, PeriodicCoupling gate | all ratios > 1e-3 | 0.01..0.5 (least sure) | 0.98, 0.17, 0.79: fires; \|F\| of the true system at its end 1.05e-3 |
| newton, DROP_IM | ratio rule not to fire; \|F\| above 1e-20 | not fire; 1e-3..1e-2 | ratios 0.28, 3.0e-3, 1.9e-5, not fired; \|F\| 3.01e-3 |

Newton history at 0.01 (|dz|/|z|): 1.55e-2, 1.18e-3, 5.02e-6, 8.31e-11, 3.59e-21, 6.29e-28, 3.48e-28, 3.09e-28, 2.09e-28, 3.05e-28.
|F| 5.5e-3, 1.1e-4, 5.9e-7, 1.3e-12, 3.3e-23, 2.4e-30, 1.1e-30, 1.8e-30, 1.5e-30, 1.3e-30. So it is quadratic to step 5 (the predicted 2e-20 at
the fifth step came out 3.6e-21) and then sits at a floor, |dz|/|z| about 3e-28 and |F| about 1.5e-30. My rule "< 1e-28" was below the floor of the
dense double-double solve (the floor is the f64 hi-part rounding of the doubled Jacobian's conditioning, as in N1, which used the backward error for the
same reason). The prediction "ratio smallest 1.7e-5 and 6 steps" is wrong at the end: the later ratios are 1 (stagnation).

Misses of mine, all recorded: the floor of Newton (above); CONJ_N's size; `cr` itself (below).

cr at 1.2e-20: the defect is not a property of eta. At the real state (eta 0, `cr_diag2.py`) the same comparison (series along D + i h against
i^k times the series along D + h, both from the doubled system) gives k = 1..5: 4.3e-26, 1.3e-24, 1.0e-23, 1.2e-22, 2.9e-21. At 0.01
(`cr_diag.py`): 1.4e-25, 3.9e-24, 5.1e-23, 9.0e-22, 1.2e-20, a growth of 13 to 27 per order while |z_k| grows by 1.1 to 1.4. The largest entry is in
block 0 (the centre) at every k. The control separation is 20 orders (1.4e4 against 1.2e-20), so the check can fail and discriminates; the
bound 1e-25 was set from `real`'s 5e-33, which compares two real-direction computations. What this does NOT show: whether it is rounding of the imaginary
tangent through the horizon solves (a tangent costs one refinement more; `COMPLEX_D_TANGENTS.md` sec 4) or a small inconsistency of the
imaginary-direction jets. Two diagnostics I wrote were unsound and are not evidence: the F_1 comparison used the state's block layout for residual rows
(1.4 is the layout, not a difference), and the LU perturbation of 1e-32 relative on a hi part is below f64 resolution (0.0 change).
What `pred` says meanwhile: the D-series is correct as a predictor at its own order (error ratio 64.23 against 64): a defect of 1e-20 in the coefficients
changes nothing at a = 2^-6 against defects of 2e-10.
Stop rule applied (cr above 1e-25): `cont` was not run. Not tried, needs a decision of t5: (1) the refinement-count experiment on the imaginary tangent
(needs a change in hp's `series_lus_c` caller, or multishoot's `Refine`); (2) a planted-noise run (perturb the base state by 1e-30 and see whether the
defect scales); (3) proceed with `cont` anyway, with the floor-aware rule below, since the predictor's accuracy at 1e-20 is not what `cont` tests.
Proposed rule for `cont` convergence: |dz|/|z| < 1e-26 (about 100 times the floor measured above) in 6 steps; a halving as t5 said.

## S7 cr cause (2026-12-10 13:20 UTC), t5's ruling of 13:05: right-hand sides first, then backward errors

Scripts `s7/rhs_diag.py` (log `rhs_diag.log`) and `s7/rhs_diag2.py`; stated before reading them: t5's reading, rhs at about 1e-32 means the solve, at about 1e-26 the imaginary tangent.
- Order-1 right-hand sides, i dF/dD against dF/d(iD) (residual layout, `rot_res`), relative to |dF/dD| = 0.5522 and per 8M block: at Im D 0
  1.09e-31 whole (blocks 8.7e-33 .. 1.6e-31); at 0.01 1.65e-31 (1.7e-32 .. 1.6e-31); the phase rows 0 exactly. The tangent is fine at dd rounding.
- Backward error |J x - b| / (|J||x| + |b|) of the four k = 1 solves (J the dd Jacobian, A x formed in dd by `dd_matvec`): Im D 0 re 3.3e-33, im 5.8e-33;
  0.01 re 9.1e-34, im 1.9e-33. The solves are backward stable at dd.
- Same LU, exact rotated right-hand side (`rhs_diag2.py`, 0.01): solve(i b) against i solve(b) = 1.441e-25; the jets' own im-direction solve against
  i solve(b_re) = 1.442e-25. Equal to three digits: the jets contribute nothing; the whole k = 1 defect is the solve. (The doubled J is not symmetric
  under the halves' swap in its pivot order.)
- Forward over backward error gives cond(J) of order 1e8 (1.4e-25 / 1e-33; not measured separately). The dd LU solve of a vector of size 20 with
  cond 1e8 has a relative forward error of 1e-25, and refinement with a dd residual cannot lower it (the residual is as noisy as the solve).
  Newton's floor (3e-28) is not in conflict: it is the size of dz relative to z, and dz's own forward error is 1e-25 of dz.
- Planted noise on b (relative 1e-31, 1e-32, 1e-33 added in the lo part) -> solution relative change 9.9e-28, 5.0e-28, 6.0e-28: a floor of about
  5e-28, so single-RHS noise at the level of the jets' 1e-31 contributes at most 1e-27, 100 times below the 1.4e-25 of the solve.
- Why `real` was blind: it compares two real-direction runs with identical roundings, so a forward error of 1e-25 cancels (5e-33).
- Growth with k (13 to 27 per order): z_k's error feeds F_{k+1}; not separated here.
Conclusion: cr's defect is the forward error of the dense double-double solve of the doubled Jacobian (cond about 1e8), not the imaginary tangent. My bound
1e-25 assumed a solve accurate to 1e-32, which is wrong at this conditioning (a wrong prediction: both `cr`'s 1e-28 and the bound). `cr` stays FAILED
as recorded. A clean `cr` needs a solve with a higher-precision residual (quad-double refinement) or a bound derived from cond x eps, which t5 decides.

## S7 cont, written before it runs (2026-12-10 13:22 UTC); rule changes from t5's ruling

Acceptance (t5, 13:05): Newton from the predicted state ends at its floor, a step that cuts |dz| by less than 10x, with |dz|/|z| below 1e-26, within 6 steps;
halving once as before, a second failure stops. Code 3 commits on `wip/i1236` (hash in the post); `t_cont` loop as stated.
Predictions (extending the 12:20 entry): leg 0.01 -> 0.03 (a = 0.02) and 0.03 -> 0.0625 (a = 0.0325): the first |dz|/|z| of the Newton from the predicted state is
predicted by (n6/n5) n6 a^7 / (n0 (1 - a n6/n5)), printed before the Newton; from `cr_diag.log` n5 = 42.2, n4 = 42.15 (ratio 1.001), n0 about 21: for a = 0.02 the
formula gives about 1.0 x 42 x 1.3e-12 / (21 x 0.98) = 2.6e-12, for a = 0.0325 about 42 x 6.4e-11 / (21 x 0.97) = 1.3e-10 (the radius of convergence in D along Im
is read as about 1, which is optimistic; the norms are of the 0.01 state, the 0.03 state's will differ). Steps per leg: 4 (2.6e-12, about 1e-22, floor 3e-28, floor 3e-28)
or 3 if the second already sits at the floor. Time per leg: factor 2 min + series 3 min + 4 steps at 2 min = 13 min, about 26 min in all.

## S7 cont result (run3c, 13:17 to 13:58 UTC, 2451 s), code wip/i1236 6d2ff5a6

Rule as written at 13:22. Predicted first |dz|/|z| printed before each Newton; observed:
| leg | predicted first | observed first | steps | floor |dz|/|z| (|F|) | verdict |
| 0.01 -> 0.03 | 4.66e-12 | 4.70e-12 | 4 | 1.2e-27 (1.5e-30) | accepted |
| 0.03 -> 0.0625 | 1.39e-10 | 1.37e-10 | 6 | 1.4e-26 to 3.1e-26 (1e-30) | not accepted (floor above 1e-26), halved |
| 0.03 -> 0.04625 | 1.07e-12 | 1.07e-12 | 4 | 1.9e-27 to 5.0e-27 (5e-31) | accepted |
| 0.04625 -> 0.0625 | 1.04e-12 | not run | - | - | TEST_CAP 2400 s stopped it before its Newton |
Wrong predictions: (1) my written 2.6e-12 and 1.3e-10 for the first |dz|/|z| came from an optimistic norm (n5 = 42, 1 - a n6/n5 factors); the formula
with the printed norms gives 4.66e-12, and it is the printed prediction that the observed values meet to 1 to 2 percent. (2) "floor at 3e-28 or 3 steps" for the legs: the floor
rises with Im D, 3e-28 (0.01), 1.2e-27 (0.03), 2e-27 to 5e-27 (0.04625), 1.4e-26 to 3e-26 (0.0625), about 2x per step in Im D times 1.6; |F| stays at
1e-30. By the 1e-26 rule the leg to 0.0625 would fail; the halving rule routed it through 0.04625 and the second half was not run because of my own per-test cap of 2400 s,
which is a stop rule I wrote in the code and did not size for a halved leg (cap, not a physics failure). The state at 0.04625 is saved in `complexd_cstate_M32_eta0.04625.npz`.
The floor trend is the same mechanism as cr: forward error of the dense dd solve grows with cond J.
Open: a rerun of the last leg (0.04625 -> 0.0625) from the saved state, about 8 to 11 min; it needs t5's word, and t5 decides whether 1e-26 applies at 0.0625 given the trend.

## S7 cont last leg, written before the run (2026-12-10 14:05 UTC), t5's 13:59 ruling

1e-26 was a target below dd's floor at 0.0625 (my reading of t5's note: t5's number). Acceptance of every leg: Newton reaches its floor (a step that cuts |dz| by less than 10x)
within 6 steps with |F| at most 1e-29. The 0.03 -> 0.0625 leg already made (floor at step 4, |dz| 2.06e-26 then 3.08e-26; |F| 3.5e-31) is accepted under this rule without a rerun.
Code `t_cont` changed to this rule and `--legs=e0:e1` added; run `--tests=cont --legs=0.04625:0.0625` from the saved 0.04625 state.
Predictions for 0.04625 -> 0.0625 (a = 0.01625): first |dz|/|z| 1.04e-12 (printed by the code from the 0.04625 norms, the observed ratios of earlier legs 0.98 to 1.01);
second about 1e-21 (square plus the series error, as 4.79e-21 and 1.35e-21); floor at step 4 or 5 at 1e-26 to 3e-26 (the 0.0625 floor of the halved leg), |F| at 1e-30 (under the 1e-29 bound).
Time: factor 2 min, series 3 min, 4 to 5 steps of 2 min = 13 to 15 min (above t5's "about 10"; one process, nice 10). Fails if no floor within 6 steps or |F| above 1e-29 at it.
Table to fill (floor |dz|/|z| against Im D, from run3c and this run): 0.01 3e-28, 0.03 1.2e-27, 0.04625 1.9e-27..5.0e-27, 0.0625 1.4e-26..3.1e-26.

## S7 cont last leg result (14:09 UTC, 614 s, code 0dc7cd63): PASS

0.04625 -> 0.0625: 4 steps, |dz|/|z| 1.03e-12, 2.07e-20, 3.88e-26, 2.24e-26; |F| 8.8e-12, 3.2e-23, 3.0e-31, 1.2e-30. First/predicted 0.99. Floor at step 4 (3.9e-26 -> 2.2e-26,
cut less than 10x), |F| 1.2e-30 <= 1e-29: accepted. Wrong prediction: second step 2.07e-20 against my written about 1e-21 (20x; the earlier legs gave 4.8e-21 and 1.4e-21 at smaller a;
the second step scales as the first squared times the Jacobian's variation, about 20 here).
Floor table for P3 (|dz|/|z| at the floor, |F| at the floor), M 32, dd:
| Im D | floor |dz|/|z| | \|F\| |
| 0.01 | 3e-28 | 1.5e-30 |
| 0.03 | 1.1e-27 | 1.5e-30 |
| 0.04625 | 1.9e-27 to 5.0e-27 | 5e-31 |
| 0.0625 | 2.2e-26 to 3.9e-26 (halved route: 1.4e-26 to 3.1e-26) | 1e-30 |
Rise: x100 from 0.01 to 0.0625, about as eta^2.4; |F| flat. P3 (D = 3.1 + i eta, eta up to 0.0625, M 256) will see |dz| floors above 1e-25 if cond keeps rising: quad-double would be needed for
a 1e-28 target there. cont closes: every leg accepted under the 13:59 rule.

## S8 result (2026-12-10 14:47 UTC): `model_c::tests::s8_synth`, binary from wip/i1236 6d2ff5a6-era source (test build 21.5 min, dev-o1 lowmem, `build_s8.log`), run 889 s, log `s8/s8_run1.log`

| n_im | lane | worst defect, all columns | worst defect, the four horizon columns |
|---|---|---|---|
| 0.25 | Fu | 2.960e-13 | 2.277e-13 |
| 0.25 | Dtn<4> | 1.220e-14 | 2.759e-15 |
| 0 | Fu | 2.986e-13 | 2.291e-13 |
| 0 | Dtn<4> | 1.300e-14 | 2.373e-15 |
| control `F64_MUT_COUPLING`, 0.25 | Fu | 6.271e-2 | 9.411e-4 |
| control `F64_MUT_COUPLING`, 0.25 | Dtn<4> | 6.271e-2 | 9.411e-4 |
Pass rule fixed at 11:50: clean < 1e-12 on both lanes, both n_im: PASS. Control: horizon columns above 1e-9 on both lanes: FIRES (9.4e-4). Test result: ok.
Wrong predictions, recorded: (1) Fu all-columns 2.96e-13 is above my range 1e-15 to 1e-13 (3x above its top; the pass rule 1e-12 holds, nothing changed); (2) "Dtn<4> the same as Fu to within a factor 3"
is wrong: Dtn<4> is 24x below Fu on all columns (1.2e-14 against 2.96e-13) and 80x below on the horizon columns; (3) "centre and node columns unchanged under the control" is wrong: the all-column defect
under F64_MUT_COUPLING is 6.3e-2, two orders above the horizon columns' 9.4e-4, so the broken tangent solve reaches other columns (not explained here; a likely route is that the horizon solve's output
feeds every residual block, which I did not check). The Fu all-column worst is in non-horizon columns (2.96e-13 against 2.28e-13 on the horizon). The two lanes' controls are identical to every printed digit.
K1: not in this binary. `k1_synth` was added to `model_c.rs` (aa8f4e77) after this build had started (a second build is needed, about 22 min); not run.

## K1 result (2026-12-10 15:15 UTC): `model_c::tests::k1_synth`, wip/i1236 aa8f4e77, build 20.6 min, run 393 s, log `s8/k1_run1.log`

| case | h = 2^-27 | h = 2^-28 | ratio |
|---|---|---|---|
| clean | 2.458e-16 | 6.145e-17 | 4.000 |
| control `CX_MUT_FACTOR_KAPPA` (ComplexKappaImag) | 8.610e-4 | 8.610e-4 | 1.000 |
Clean passes (< 1e-12, ratio 4.0) and the control fires (> 1e-12, flat in h at 8.6e-4, inside my 1e-6 to 1e-2). K1 is not blind in the a_h direction, so K2 is not required.
Wrong prediction: the clean size 2.5e-16 is below my 1e-15 to 1e-13 range (the rule is unaffected).
Answer to t5's question on the 6e-2 of the S8 control on non-horizon columns: expected from the code, my "unchanged" prediction was wrong. `horizon_series_c` forms kappa from the series' own
`c1 = cc[1]/sigma` (model_c.rs:709-710) and calls `csolve` at every order (line 714); under `F64_MUT_COUPLING` the f64 tangent lanes drop `omega_d D f + kappa_d f` there. `cc[1]` depends on every state unknown that
reaches the horizon fields, so every column that moves `cc[1]` has `kappa_d != 0` and loses that term, not only a_h and Delta. Why the other columns' defect is 70x larger than the horizon's is not explained
(no run made; the columns of the worst defect were not printed).

## S9 (2026-12-10 15:18 UTC, desk, written before any code): the doubled system on the staircase storage

Waits for t5's hash (hp bumped to multidouble 7.3.0 and multishoot 7.1.0), then a rebase of wip/i1236. No build before it.

**1. ng and the extra rows of the doubled system (from `model_c.rs`).**
- `DssC`: NF 8, NL 4, NR 4, **NG 2**. The globals are (Re Delta, Im Delta), the last two entries of the state (`l - 2`, `l - 1`). Delta enters every residual block through omega
  (`taylor_coeffs_c`, `left_state`, `right_state`: `self.omega(g)`), so the staircase carries one copy of each global per residual block and two link rows per step (p_{s-1} - p_s for Re and for Im).
  The real system has one of each (`Dss::NG = 1`).
- a_h is not a global: (m_h, a_h) re and im are the right block's four fields (NR 4), in the last step only.
- **Extra rows: 2** (`shooting_cd`): row 0 = sum_i phase_i x unknown i (indices 0..M of the centre block, its re part), row 1 = the same phase vector on indices 2M..3M (its im part), both rhs 0.
  Both act on step 0's unknowns only, as the real system's one. So `NG == extra.len()` holds (2 == 2) and the extra rows' terms lie in the first block (the shape multishoot's new test
  and `StaircaseLu::factor_params` with P = 2 take: P parameters, P rows at step 0).
- Counts: unknowns and residual rows 8M(K+1) + 2: centre 4M, K node blocks of 8M, right 4M, then 2 globals; residual rows are K+1 blocks of 8M, then the two phase rows. K + 1 = 10 on the M 32 fixture (2562);
  M 48 follows from its dump (3842 if K is the same); M 256 with K + 1 = 10 is 20482 (a dense dd matrix of 6.7 GB; its dd LU at the n^3 scaling of the 115 s per step at M 32 is about 16 h:
  the reason for P3 on the staircase).

**2. A premise to settle with t5 before the bounds: the staircase LU is f64.** `newton_mixed` (block storage, default above M 128) factors an f64 Jacobian (`Fu`, `Fun<4>`, `Dtn<4>` tangent lanes) and iterates with the dd residual;
it converges "linearly, with a contraction factor of about the f64 Jacobian's relative error times the condition number" (python.rs, notes/MIXED_PRECISION.md). A single staircase solve then agrees with the dense dd solve only to
about cond x (the lane's Jacobian defect), not to the 1.4e-25 forward error of two dd solves. S8 measured those defects (Fu 3.0e-13, Dtn<4> 1.2e-14 worst block). With cond J about 1e8 (inferred, not measured: forward 1.4e-25
over backward 1e-33), I set the checks on three objects, each with its own bound:

| check | what is compared | bound (fixed now) | prediction |
|---|---|---|---|
| A. one solve | f64 staircase solve of b against the dense dd solve, b = -dF/dD of the 0.01 state (and the same b rotated by i), M 32 and M 48, lanes Dtn<4> and Fu | Dtn<4> 1e-5, Fu 3e-4 (10x S8's defect x cond 1e8), per whole-vector relative norm and per 8M block | Dtn<4> 1e-8 to 1e-6, Fu 1e-7 to 1e-5; M 48 within 10x of M 32 |
| B. refined | x_k = x_{k-1} + staircase_solve(b - J_dd x_{k-1}) with J_dd x formed in dd from the dense matrix (M 32, 48 only), against the dense dd solve | after k <= 5 refinements the difference is below 3 x the dense solve's own cr-style forward error, measured in the same run at that M (solve(i b) against i solve(b), same LU: 1.44e-25 at M 32 and Im D 0.01), i.e. 4.3e-25 at M 32; the rule at M 48 is 3 x its own measure | the difference falls by 1e-8 to 1e-5 per refinement (A's size), reaching the bound at k = 3 to 5 |
| C. Newton | the mixed Newton on the staircase (f64 J rebuilt each step, dd residual) from the lifted real state to Im D 0.01 at M 32, against the dense dd Newton's recorded sequence (1.55e-2, 1.18e-3, 5.02e-6, 8.31e-11, 3.59e-21, floor 3e-28, \|F\| 1.5e-30) | final state relative difference <= 1e-26, floor reached with \|F\| <= 1e-29 within 10 steps; each early step's \|dz\| agrees with the dense one to 1e-4 relative while \|dz\|/\|z\| > 1e-18 | 6 to 8 steps; final state difference 3e-28 to 1e-27 (the dense floor's size, since both zero the same F to 1e-30); early \|dz\| agree to 1e-8 to 1e-6 |
The "same \|dz\| sequence to 1.4e-25" is not asked of C: a mixed step's \|dz\| carries the f64 J's relative error (1e-14 x cond), so only the converged state is compared at the dd level (B and C's end).
If t5 wants an all-dd staircase solve (multidouble's `StaircaseLu` in dd) instead, the check is the one t5 wrote (bound 4.3e-25 on a single solve) and needs code that does not exist in hp; say so and I redo this section.

**3. Controls (each must fire; written now).**
- S1 `Control::StaircaseLink` through the doubled `jacobian_block` (the global copies untied): A's difference above 1e-3 by size. Prediction 1e-2 to 1.
- S2 one extra row dropped (`extra.pop()`): the new `NG == extra.len()` test must refuse with an error (a different kind of fire, recorded as such), not a wrong answer.
- S3 the second phase row's terms put on the wrong indices (m + i instead of 2m + i) in the staircase side only: A above 1e-3 by size (the tail entry of b nonzero), and Newton C does not converge (stop at 10 steps).
- S4 a pivot of the middle step scaled by 1 + 1e-6 (`Control::StaircasePivot`): A rises by about 1e-6 (the scale), B still converges with a contraction near 1e-6, C takes more steps; fires if A for Dtn<4> exceeds 1e-5.
- An invisible one, written as such: scaling a phase row by 1 + 1e-6 (rhs 0) changes no solution; it is not a control.

**4. What S9 delivers for P3.** M 32 and M 48 timings and memory of the staircase fill, factorization and one solve (one process, nice 10, at most 8 threads), n and the block counts above, and the extrapolation of both to M 256 (per
step: factor time ~ blocks x (8M)^3, memory ~ blocks x (8M)^2 x 8 B x the augmentation of 2 copies); the numbers come from the runs, none guessed now.
No code before the hash: `jacobian_block_c` (model_c.rs), its binding, and the harness are written after the rebase. Raw folder `I1236-dh370/`.

S9 addendum (2026-12-10 15:20 UTC, t5's 15:19 ruling): A, B, C and S1-S4 stand as written; the staircase solve is f64 refined by dd residuals, not a dd staircase solve. B reports one more number:
the count of refinement steps to its bound at M 32 and at M 48 (predicted 3 to 5 at M 32, M 48 within 1 step of it; written before any run). B and C carry the claim: the refined staircase reaches the dense dd answer; the f64 factor sets only the step count.

## bump213: the x86 Linux bit checks of 213ce8e13 (hp on multidouble 7.3.0, multishoot 7.1.0), written 2026-12-10 15:21 before the build ends

t5's order of 15:20 UTC. Worktree `~/Source/choptuik-bump213` (detached at 213ce8e13), venv `venv-bump213`, low-memory recipe (same bits as fat LTO, AGENTS.md #600, #604), `hp/build.sh` under `nice -n 10` and `/usr/bin/time -v`.
Stored references, from raw main d439e4905 (`git archive`, since the raw clone `choptuik-large-d-raw` is 5646 commits behind and has no I1238-mac): I1169-dh370/ref_md690, T81/scaled_main, I1169-dh170/jets_md680, I1238-mac/lu/lu_md720.
Runs (one process, nice 10, `run_bump213.sh`), exit codes in `bump213/exit_codes.txt`, logs beside them:
| name | command | expected |
|---|---|---|
| ref | `highm_check.py ref --compare=ref_md690.json --Ms=8,16,32,48,64,80,96,128` | exit 0, every hash identical |
| scaled | `scaled --compare=scaled_main.json` | exit 0, identical |
| lu | `lu --inputs=jets_md680.json --compare=lu_md720.json` | exit 0, identical |
| lu control | same with `--mutate=norefine --Ms=32` | exit 1 (fires) |
| jets | `jets --compare=jets_md680.json` | exit 0, identical |
| jets control | with `--mutate=kappa` | exit 1 (fires) |
| block | `block` | exit 0 |
| block pivot | `block --mutate=pivot --expect_fail` | exit 0 (the check failed as it must) |
| block link | `block --mutate=link --expect_fail` | exit 0 |
Predictions (t5's): every compare bit for bit (P = 1 and ng = 1 take the old path), every control fires. Mine in addition: times about those of the 5.4.0 bump (ref 1170 s, scaled 730 s, lu 2300 s, lu control 2100 s, jets 170 s, jets control 165 s;
block, pivot, link not timed before: 10 to 30 min each, to be recorded); build 33 min and peak RSS about 24 GB (the recipe's number in #935, #961). A differing hash stops everything: report, do not rebase.
Risk I name now: the references come from a main of md 6.9.0/6.10.0 and the bump is md 7.3.0; ref_md690 was already crossed to 6.10.0 bit for bit (#1236 04:40), so 7.x is the first change of the arithmetic's major version.

### bump213 result (2026-12-10 17:20 UTC; stopped on t5's order of 17:19 UTC, see bump213/README.md)
| check | exit | time | result | predicted |
|---|---|---|---|---|
| ref (192 outputs) | 0 | 860 s | 192 bit-identical | exit 0, identical; time 1170 s (faster) |
| scaled | 0 | 596 s | PASS, its control fires | identical; 730 s |
| jets | 0 | 140 s | 28 bit-identical | identical; 170 s |
| jets control (kappa) | 1 | 140 s | 28 of 28 differ (fires) | fires; 165 s |
| lu | 0 | 2118 s | 31 bit-identical | identical; 2300 s |
| lu control (norefine, M 32) | 1 | 1901 s | 16 of 20 differ (fires) | fires; 2100 s |
| block | 0 | 317 s | PASS (M 128 f64x4 dz 6.5e-13, limit 3e-11) | exit 0; 10 to 30 min (wrong: 5 min) |
| block pivot, block link | | | not run (stopped) | |
Build 14.5 min, peak 4.9 GB: the predicted 33 min and 24 GB were wrong (both are lower). No hash differed.

## S9 code (written 2026-12-10 17:21 UTC, after the rebase of wip/i1236 on main daa89a61, before the build)

`wip/i1236` rebased on origin/main daa89a61 (my multishoot 5.4.0 bump commit skipped: main's bump supersedes it; hp/src and Cargo files of main equal 213ce8e13's, so the bump213 build is main's kernel). cargo check passes on multidouble 7.3.0 / multishoot 7.1.0.
Code to write: `model_c::jacobian_block_c<T>` (the doubled system's staircase: `shooting_c` then multishoot's `jacobian_staircase`, NG 2 = 2 extra rows), with the block controls MUT_PIVOT (S4), MUT_LINK (S1) and two of mine, `BMUT_DROP_ROW` (S2, `extra.pop()`) and `BMUT_PHASE_INDEX` (S3, the second phase row's terms on indices M + i); the binding `Solver.factor_block_c` (stores the staircase as the LU `lu_solve` uses, so A and B's solves are the existing `lu_solve`); `hp/s9_check.py` for A, B, C at M 32 and 48.
Rust test `model_c::tests::s9_synth` at the synthetic M 12 state (mechanics only; the claims are A, B, C on the real states): the f64 staircase solve (lane Dtn<4>) of b = -F against the dense double-double solve; the clean difference below 1e-3 (prediction 1e-10 to 1e-6, cond unknown at this state), S1 and S3 above 1e-3 and 100 times the clean one, S2 refused with the `jacobian_staircase` message naming 2 globals and 1 row.
Pivot control (S4) is not asserted in the Rust test (1e-6 scale on a clean difference of unknown size); it is S4 in the Python run at the real states.

## S9 results at M 32 (2026-12-10 18:49 UTC; `s9/s9_M32_run3.log`, code wip/i1236 d8962a4b4)

Builds: release (venv-s9, low-memory recipe) 17.0 min, peak 6.0 GB (largest process); test build (dev-o1 lowmem) 25.6 min. `s9_synth` passed in 2542 s (a 600 s cap killed the first try): clean 1.574e-6 (< 1e-3 as predicted, 1e-10 to 1e-6 predicted: just above), S1 3.1e5, S3 5.7 (both above 1e-3 and 100x clean), S2 refused with the message naming 2 globals and 1 rows, S4 1.574e-6 = clean (blind there, as written).

| check | result | rule as written | predicted |
|---|---|---|---|
| cr of the dense dd LU (fixed: i b is the n_dir 1 jet, not a rotation of b) | 1.442e-25 | measure | 1.44e-25 |
| A Dtn<4> whole / i b / worst block | 4.08e-10 / 4.58e-10 / 4.58e-10 | < 1e-5 | 1e-8 to 1e-6 (wrong: better) |
| A Fu | 6.49e-10 / 6.04e-10 / 6.49e-10 | < 3e-4 | 1e-7 to 1e-5 (wrong: better) |
| A S1 link | 1.50 | > 1e-3 fires | 1e-2 to 1 (above) |
| A S3 phase row | 2.92e3 | > 1e-3 fires | fires |
| A S2 dropped row | refused, message names 2 globals and 1 rows | refusal | refusal |
| **A S4 pivot x (1 + 1e-6)** | **6.61e-8** | **> 1e-5 fires: DOES NOT FIRE** | about 1e-6 (wrong) |
| B refinements to 3 x cr = 4.33e-25 | Dtn<4> 2, Fu 2 (diffs 4.1e-10, 3.7e-21, 8.2e-28) | <= 5 | 3 to 5 (wrong: fewer) |
| B S4 (extra, not a written rule) | 3 (6.6e-8, 6.6e-14, 6.6e-20, 6.6e-26) | none | contraction near 1e-6 (wrong: 1e-6 per step of the error) |
| C Dtn<4> Newton | 7 steps, final |F| 2.2e-30, state vs dense 2.59e-28 | <= 1e-26, <= 10 steps, |F| <= 1e-29 | 6 to 8 steps, 3e-28 to 1e-27 |
| C early |dz| vs dense (4 steps with |dz|/|z| > 1e-18) | 4e-11, 9e-10, 4e-8, 6e-6 | <= 1e-4 | 1e-8 to 1e-6 (last above) |
| C S3 | factorization refused at step 3 (NaN pivot, column 132) | does not converge | fires |
| C S4 | 8 steps vs 7 | more steps | fires |

A FAILS on the written S4 rule alone (everything else in A passes). I did not change the threshold. S4's effect is visible at 160x the clean error and in B (3 refinements against 2), but the scale 1e-6 acts on one pivot and moves the solution by 6.6e-8, not 1e-6. A revised rule (A_S4 > 100 x A_clean, or B's count rising) is t5's to set.

Timings and memory at M 32 (n = 2562, K + 1 = 10 blocks of 8M = 256, f64 staircase, 12 612 128 bytes = 12.0 MiB, pivots 3.6e-3 to 8.7):
| step | Dtn<4> | Fu |
|---|---|---|
| columns (the Jacobian's f64 evaluation) | 2.19 s | 1.59 s |
| staircase fill | 7 ms | 7 ms |
| staircase factorization | 25 ms | 32 ms |
| one solve | 2.8 ms | 3.0 ms |
Dense dd at the same state: Jacobian 8.2 s, `factor_c` 8.2 s (its LU 4.95 s), one solve 10 ms. My earlier figure of 115 s per dense step is not reproduced here (no other job was running now; the earlier runs shared the machine with builds): the premise that M 48 dense costs about 75 min is withdrawn until measured. Not run: M 48 (the real D 4 fixture is built first, then dense A and B at n = 3842), no M 256 extrapolation from a second size yet.

### S9 rulings and corrections (2026-12-10 18:50 UTC, t5's order of 18:50 UTC)
- S4: A's threshold (1e-5) stands, not tightened after seeing the clean value. A is a usability bar for the f64 staircase factor as a preconditioner, not a precision bar, and a pivot scaled by 1e-6 leaves the factor usable. **A is blind to S4 by design; S4's detection rests on C** (registered rule, more steps: 8 against 7, fired) **and on B** (3 refinements against 2). S1 and S3 show A itself can fail. The "A fails" line above is therefore the S4 rule's reading of a control A cannot see, not a defect of the staircase.
- The 115 s per dense step at M 32 is not reproduced: now Jacobian 8.2 s plus LU 4.95 s (8.2 s for `factor_c`). The machine load at the time of the 115 s was not recorded; the S7/S8 runs shared the machine with the release and test builds, and I did not log the load, so the cause (contention, a different build, 1 thread) is not established.

## S9 at M 48, predictions (2026-12-10 18:50 UTC, written before the run; t5's word of 18:50 UTC, cap 900 s, one process, nice 10)
`s9_check.py --M=48 --tests=A,B,C` from the venv-s9 build, the real D 4 fixture at M 48 built first (dense dd real Newton), then the M 48 state at Im D 0.01 by the staircase Newton from the lifted state (no dense cstate at M 48, so C has no dense sequence to compare: its rule is <= 10 steps and \|F\| <= 1e-29), then dense A and B at that state. n = 8 x 48 x 10 + 2 = 3842 if K + 1 = 10 (to be confirmed from `complex_len`).
| quantity | M 32 measured | M 48 prediction |
|---|---|---|
| columns, Dtn<4> / Fu | 2.19 / 1.59 s | 4 to 9 s / 3 to 7 s (about x2.8) |
| staircase fill | 7 ms | 10 to 25 ms |
| staircase factor | 25 / 32 ms | 60 to 150 ms (x3.4, blocks x (8M)^3) |
| one staircase solve | 2.8 ms | 5 to 10 ms |
| staircase memory | 12.0 MiB | 25 to 30 MiB (x2.25) |
| dense Jacobian / LU / solve | 8.2 s / 4.95 s / 10 ms | 25 to 45 s / 15 to 20 s / 25 ms |
| cr of the dense LU | 1.44e-25 | 1e-25 to 1e-24 |
| A Dtn<4> / Fu | 4.6e-10 / 6.5e-10 | 1e-10 to 1e-8 / 2e-10 to 3e-8 (bounds 1e-5, 3e-4) |
| B refinements | 2 | 1 to 3 (within 1 of M 32) |
| C steps, final \|F\| | 7, 2.2e-30 | 6 to 8, <= 1e-29 |
Controls: S1 and S3 fire in A (> 1e-3); S2 refused with the 2 globals and 1 rows message; S4 in A below 1e-5 (blind by design, 3e-8 to 3e-7), S4 in B one or more refinements over clean, S4 and S3 in C as at M 32 (S4 more steps, S3 refused or not converged).
Stop rule: 900 s total, or any control not behaving as above (stop, report).

### S9 at M 48: result (2026-12-10 19:09 UTC) — blocked before A, B, C
The M 48 predictions above stand unmeasured. The real D 4 state at M 48 does not exist: the dense double-double Newton of the fixture stalls (|F| 1.4e-5 after 14 steps, 4.8e-6 after 50; from the M 32 state resampled, 1.5e-4 after 14), with damping 1/64 to 1. The staircase checks need a state at each M, so none ran. Pilot cost: 2:00 wall at 8 cores for the first attempt, 240 MB. Not a staircase failure; the cause of the M 48 stall is not established (candidates: the plan or nodes NL at M 48, the f64 seed's resolution, a stall region of the real system at D 4 that M 32 does not show). Details in `s9/m48_fixture_failure.txt`.

### M 48 stall: open (t5's ruling 2026-12-10 19:09 UTC)
The stall is in the fixture's own state preparation (the M 32 plan and nodes reused at M 48), not in the production solver or the staircase; production states at M 96 and up converge routinely. Not debugged now; noted as open.

## S9 at M 96, predictions (2026-12-10 19:12 UTC, written before the run; t5's order of 19:09 UTC: option (a), 8 threads by taskset, nice 10, cap 30 min)
State: `data/lowD_states/lowDhm_D3.5000_M96.npz` (real D 3.5, M 96, 15 nodes so K + 1 = 16 blocks, kt 36, kc 100, ks 250, its stored plan). The doubled system has n = 8 M (K + 1) + 2 = 12290 unknowns (real state 6145). Its solution at real D is the real state lifted (imaginary parts 0); R checks that first. The state at Im D = 0.01 (the M 32 eta) comes from the staircase Newton from the lifted state, saved by C. There is no dense Newton at M 96 (a dense step costs the figures below), so C has no dense sequence to compare with, and A, B, D use C's state: the staircase's own end state is checked as a solution by D, a dense step.
Runs (each one process, `taskset -c 0-7`, `nice -n 10`, `timeout 1800`, `make_solver(threads=8)`), in this order: (1) `--tests=R,C`; (2) `--tests=D` (the dense LU, cached); (3) `--tests=A`; (4) `--tests=B`. The split is only for the cap: runs 3 and 4 read the dense solves cached by run 2.
New checks beyond M 32 (written now, with their controls):
- R: the doubled residual of the lifted real state at Im D = 0: |F_c - lift(F_real)| <= 1e-3 |F_real|; norms agree. Control: the same at Im D = 0.01 must differ by more than 1e-6. Prediction: bit-identical (difference exactly 0), since the real functions keep their bits.
- D: the dense dd Newton step at C's state, |dz|/|z| <= 1e-25 (prediction 1e-28 to 1e-26); the same LU applied at the state offset by e, |e| = 1e-10 |z|/sqrt(n) from a seeded random vector, must return -e: |dz|/|e| within 1% of 1 (prediction 1 +/- 1e-6). The control is the offset: a dz that did not see e would be 0 or far from 1.
| quantity | M 32 measured | M 96 prediction |
|---|---|---|
| n | 2562 | 12290 |
| columns, Dtn<4> / Fu | 2.19 / 1.59 s | 30 to 120 s / 20 to 90 s (blocks x (8M)^2 = x14, with kc 100, ks 250 against 60, 100 at M 32) |
| staircase fill | 7 ms | 50 to 200 ms |
| staircase factor | 25 / 32 ms | 0.5 to 2 s (blocks x (8M)^3) |
| one staircase solve | 2.8 ms | 30 to 100 ms |
| staircase memory (bytes of the factor) | 12.0 MiB | 150 to 220 MiB |
| dense Jacobian (run 4) | 8.2 s | 190 to 450 s (n^2 x23, orders x1 to 2) |
| dense LU (in `factor_c`) | 4.95 s | 300 to 800 s (n^3 x110, partly threaded) |
| dense `factor_c` (run 2) | 8.2 s | 500 to 1250 s |
| one dense solve | 10 ms | 0.2 to 0.6 s |
| dense run's peak RSS | n/a | 6 to 12 GiB (Jacobian hi and lo 2.4 GB, LU 2.4 GB, temporaries) |
| cr of the dense LU | 1.44e-25 | 1e-25 to 1e-22 (cond J grows with n) |
| A Dtn<4> / Fu | 4.6e-10 / 6.5e-10 | 1e-9 to 1e-6 / 2e-9 to 1e-5 (bounds 1e-5, 3e-4) |
| B refinements | 2 | 2 to 3 (rule: <= 5) |
| C steps, final \|F\| | 7, 2.2e-30 | 6 to 9, 3e-30 to 3e-29 |
The C rule (final \|F\| <= 1e-29) was written for M 32. At M 96 the floor of \|F\| may sit above it because the residual has 4.8 times more entries and larger operators; I predict a 40% chance that it fails by size alone. If it does, I report it as a failure of the written rule with the floor's value, change no threshold, and leave the ruling to t5.
Controls as at M 32: S1 and S3 fire in A (> 1e-3); S2 refused with the 2 globals and 1 rows message; S4 in A below 1e-5 (blind by design: 1e-8 to 1e-6); S4 in B one or more refinements over clean; in C, S4 takes strictly more steps and S3 does not converge (refused or NaN).
Stop rule: any run stops at its 1800 s cap, or when a control does not behave as above (stop, report). If run 2 (dense) is over 1800 s, I stop there and report the measured time, and the dense cross-checks (A, B, D) are then not done at M 96.

### S9 at M 96, run 1 result: R passes, C fails at step 3 (2026-12-10 19:24 UTC), cause found, rule added before the rerun
R: PASS. |F_real| of the stored state 8.474e-31; the doubled residual of the lifted state at Im D = 0 equals the real one exactly (difference 0); the control at Im D = 0.01 differs by 1.6e-2. Prediction (bit-identical) held.
C (plain staircase Newton from the lift at Im D 0.01, full steps): steps 1 and 2 pass (|F| 1.6e-2, 1.1e-3; |dz|/|z| 3.2e-2, 3.5e-3; columns 123 s per step with 8 threads, 11 min for 2 steps and the failed third), then the third factorization is refused: "singular or non-finite pivot at column 388 (NaN)". Wrong predictions: columns 123 s (predicted 30 to 120 s, at the top); C did not converge.
Cause (diag_m96.py, diag2-4 in the work dir): the state after step 2 (the full Newton step) makes the doubled residual non-finite in rows 3072 to 3839 (the residual block 4, one segment's integration); the same at Im D 0, so not the imaginary part of D. Along the line from the lifted state to that state the residual is 1.9e-3 at t = 0.75 and 1.7e203 at t = 0.80936083 (overflow, then NaN beyond): the segment's integration of an off-solution state blows up. The factorization's NaN is this state's, not the staircase's: the dense residual is NaN there too.
New rule for C (written before the rerun): each Newton step is halved (down to 1/32) until the residual at the trial state is finite and smaller than at the current one; at |F| <= 1e-25 the step is taken whole if finite (the floor's residual only fluctuates). A rejected step is printed. The count of steps includes them. The M 32 history must be unchanged by the rule (regression: same 7 steps, every step whole). C's other rules are as written (<= 10 steps, final |F| <= 1e-29, S3 does not converge, S4 strictly more steps). A step count above 10 with damping fails the written rule; I report it then and do not move the bound.
Predictions for the rerun: step 2 (or 3) is rejected at least once; 8 to 11 steps; final |F| 1e-30 to 3e-30 (the stored real state's own |F| is 8.5e-31).

### S9 at M 96, run 2 result: C main passes with one halved step (2026-12-10 19:56 UTC)
`--tests=R,C --cpart=main`: 10 steps, final |F| 1.27e-30, 1238 s, 8 threads (CPU 786%), peak RSS 0.79 GB. Step 2 was halved (the full step is the NaN state above); the other nine were whole. |F| 1.6e-2, 1.1e-3, 5.6e-4, 3.7e-5, 1.1e-5, 9.6e-8, 1.8e-13, 2.2e-22, 3.5e-29, 1.2e-29; |dz|/|z| 3.2e-2, 3.5e-3, 1.8e-3, 8.3e-4, 1.0e-4, 1.6e-7, 8.2e-13, 4.9e-18, 2.0e-23, 3.0e-24. Predictions: step rejected at least once held; 8 to 11 steps held (10, at the written bound of 10); final |F| 1e-30 to 3e-30 held. Columns 124 s per step (predicted 30 to 120 s: wrong at the top).
The |dz|/|z| floor is 3e-24 (3e-28 at M 32) at |F| 1e-29 to 1e-30, so the Jacobian's inverse is about 1e6 larger than at M 32. Written now, before D runs: D's bound |dz|/|z| <= 1e-25 (prediction 1e-28 to 1e-26, written with the M 32 floor in mind) will probably fail by size at 3e-24; I will report that as a failure of the bound and change nothing.
Rest of the plan, one chained script, runs in order each under `timeout 1800`: D (dense LU, cached), A, B, C's S3 control, C's S4 control (`--cpart=S3`, `S4`: the step counts compare with this run's 10).

### S9 at M 96: dense path guard (2026-12-10 19:57 UTC)
The first chain's D, A and B runs stopped at once: `factor_c` refuses the doubled dense path above M = 64 ("HP_DENSE_M_MAX / 2"; default 128, a memory guard, documented as raisable). The logs are in `s9/m96/failed_guard/`. The runs now set `HP_DENSE_M_MAX=192` (M 96 doubled is 192). The dense matrix is 12290 x 12290 double-double (hi and lo 1.2 GB each), so the dense run's peak RSS is measured; prediction as above (6 to 12 GiB). The S3 control ran meanwhile (it needs no dense path); the S4 control follows the dense runs.

### S9 at M 96: D2, a linear-range offset check (2026-12-10 20:52 UTC, written before the run)
D's offset control (|e| = 1e-10 |z|/sqrt(n)) gave |dz|/|e| 0.766, so the offset is outside the linear range at M 96 (the quadratic term of F times a J inverse about 3e6 larger than at M 32). That is a flaw of D's fixture, not of the LU. D2 repeats the offset at r = 1e-10, 1e-12, 1e-13, 1e-14, same direction, and applies the dense LU of the state to F(z + e). Rule: |dz + e|/|e| falls with r at each step and is below 1e-2 at r = 1e-14. Control: the r = 1e-10 row must fail the 1e-2 line (it did in D: 0.78). Prediction: the error scales with r, 0.78 at 1e-10, 8e-3 at 1e-12, 8e-4 at 1e-13, 8e-5 at 1e-14, until the dd noise (cr 4.6e-19 x cond) takes over. D's own bound stands as written and its failure stands as reported.

### S9 at M 96: results of A, B, C controls, D, D2 (2026-12-10 20:59 UTC; M 96, n = 12290, 8 threads by taskset, nice 10, each run under timeout 1800)
Logs, time files and json in `s9/m96/`. Code wip/i1236 (s9_check.py, D2 added after run 7).

| run | what | wall | CPU | peak RSS | result |
|---|---|---|---|---|---|
| 2 | C main (staircase Newton, 10 steps) | 1238 s | 786% | 0.79 GB | PASS, final \|F\| 1.27e-30 |
| 6 | C control S3 | 377 s | - | - | PASS: step 3 refused (NaN pivot), not converged |
| 7 | C control S4 | 1238 s | 786% | 0.76 GB | FAIL: 10 steps = clean 10 (rule: strictly more), final \|F\| 1.86e-30 |
| 3 | D dense dd step | 384 s | 778% | 2.74 GB | FAIL by size: \|dz\|/\|z\| 4.5e-24 vs bound 1e-25; offset control 0.766 vs 1 +- 1% |
| 4 | A | 569 s | - | 0.76 GB | FAIL by size: Dtn4 6.3e-4 (bound 1e-5), Fu 1.6e-3 (bound 3e-4) |
| 5 | B | 728 s | 744% | 5.14 GB | PASS: 3, 3 refinements (rule <= 5) |
| 8 | D2 (offset in the linear range) | 369 s | 778% | 2.59 GB | PASS: 7.8e-1, 7.8e-3, 7.8e-4, 7.8e-5 at r 1e-10..1e-14 |

Facts. R (run 1) passes: the doubled residual of the lift at Im D 0 equals the real one exactly.
- Dense (dd): `jacobian_c` 362 s, `factor_c` (Jacobian + LU) 370 s, so the LU is about 8 s; one solve 0.21 s; forward error cr 4.6e-19.
- Staircase Dtn4: fill 0.049 s, factor 0.43 s, columns 124 s, solve 0.034 s, 0.170 GiB; Fu columns 73 s, same size. Pivots 6.8e-4 to 12.6.
- A controls: S1 3.0 and S3 3.6e3 fire (> 1e-3); S2 refused with the 2 globals and 1 rows message. S4 gives 6.298e-4, the same as the clean value to four digits: the control does not change A's number at all at M 96 (the script prints "fires: True" because 6.3e-4 > 1e-5; that print is wrong for a control equal to the clean value).
- B: Dtn4 differences 6.30e-4, 3.48e-9, 1.96e-14, 1.14e-19 against the bound 3 cr = 1.38e-18; Fu 1.63e-3, 6.90e-9, 3.07e-14, 1.37e-19. B's S4 control: 3.46e-9, 1.95e-14, 1.13e-19, also 3 refinements.
- D2: |dz + e|/|e| is 0.781 at r = 1e-10 and falls linearly with r (7.8e-3, 7.8e-4, 7.8e-5): D's offset control failed because r = 1e-10 is outside the linear range at M 96 (quadratic term), not because the LU is wrong.

Predicted against measured (rows where I was wrong are marked):
| quantity | predicted | measured |
|---|---|---|
| staircase factor | 0.5-2 s | 0.43 s (WRONG, low) |
| solve | 30-100 ms | 34 ms |
| staircase memory | 150-220 MiB | 170 MiB |
| columns | 30-120 s | 124 s (WRONG, at the top) |
| dense Jacobian | 190-450 s | 362 s |
| dense LU | 300-800 s | about 8 s (WRONG, far low) |
| factor_c total | 500-1250 s | 370 s (WRONG, low) |
| dense solve | 0.2-0.6 s | 0.21 s |
| dense RSS | 6-12 GiB | 2.74 GB (WRONG; one n x n dd matrix is 2.25 GiB) |
| cr | 1e-25 to 1e-22 | 4.6e-19 (WRONG by 3 orders) |
| A Dtn4 / Fu | 1e-9..1e-6 / 2e-9..1e-5 | 6.3e-4 / 1.6e-3 (WRONG by 3 orders; bounds fail) |
| B refinements | 2-3 | 3, 3 |
| C steps, final \|F\| | 8-11, 1e-30..3e-30 | 10, 1.27e-30 |
| D | 1e-28 to 1e-26 | 4.5e-24 (WRONG; I had flagged the bound as likely to fail) |
| S4 in C | strictly more steps | 10 = 10 (WRONG) |

M 32 against M 96 (cond growth): cr 1.44e-25 to 4.6e-19 (x 3.2e6); A Dtn4 4.1e-10 to 6.3e-4 (x 1.5e6); D's \|dz\|/\|z\| 2.6e-28 to 4.5e-24 (x 1.7e4). A and cr rise together, so A's size looks like the growth of the Jacobian's conditioning, not a staircase fault; I have not shown that by a separate computation. B's bound is relative to cr and passes at both sizes.
S4 (one pivot x 1 + 1e-6) is below the clean factorization's own error at M 96 (6.3e-4), so A, B and C cannot see it. Bounds and the S4 scale are unchanged; both are t5's to rule on. Candidates for t5: A's bound as a multiple of the measured cr, S4 scaled to 1 + 1e-2 at this size.
M 48 stays open (fixture's state preparation, not the solver, t5's ruling of 19:09 UTC).

## S10 (t5's rulings of 2026-12-10 21:00 and 21:02 UTC; written 2026-12-10 21:05 UTC, before any run of the items below)

### 1. A and D at M 96 stand as FAIL
A (Dtn4 6.3e-4 against 1e-5, Fu 1.6e-3 against 3e-4) and D (|dz|/|z| 4.5e-24 against 1e-25) are recorded FAIL under their written bounds. Cause: conditioning. The dense solve's forward error cr (1.44e-25 to 4.6e-19), A (4.1e-10 to 6.3e-4) and D's |dz|/|z| (2.6e-28 to 4.5e-24) grow together from M 32 to M 96. No new bound is set for M 96 after seeing them. A's absolute 1e-5 is retired for larger sizes. What decides whether the staircase works is that C converges (1.27e-30 in 10 steps) and B contracts (3 refinements): both pass.

### 2. S4 moves from multidouble's StaircaseControl::Pivot to an input fault in hp
Why: at M 96 the pivot control (multidouble 7.3.0 linalg.rs:2063, `w[k*ld+k] *= 1.0 + 1e-6`, a constant in the crate) left A at 6.298e-4 (the clean value to four digits), B at 3 refinements (clean 3) and C at 10 steps (clean 10), because the clean factor's own error (A 6.3e-4, a contraction of 5.5e-6 per refinement) hides a 1e-6 change of one pivot. A control that the clean error hides is not a control.
New control: `BMUT_ROW_SCALE` (5) in `model_c::jacobian_block_c`, option `fault` = s of `Solver.factor_block_c`: row `NF*M/2` of the middle block (`k/2`), every entry of the row including its diagonal, is multiplied by 1 + s in the filled matrix before it is factored, through multishoot's `row_scale` set on the `Shooting` that only the factorization uses. The residual, the right-hand sides and the solves stay unscaled, so the factored matrix is wrong by s in one row. s = 1e-2 (t5's value). Why a row and not one diagonal entry: hp cannot reach the filled block between the fill and the factorization (the fill closure is inside multishoot's `jacobian_staircase`); a row of the block is the nearest input hp reaches without a change to multishoot or multidouble, so (a) is not needed. It stays reproducible from released crates (multishoot 7.1.0, multidouble 7.3.0).
Prediction at M 96: A's S4 value 6e-4 to 1e-1 (above 10 x clean = 6.3e-3 more likely than not); the contraction per refinement is of the order of s times the row's sensitivity, 1e-3 to 1e-2, so at least 100 x the clean 5.5e-6; the pass rule of K below is violated (7 or more refinements to the floor); C in 11 steps does not reach |F| <= 1e-29 (final |F| 1e-17 to 1e-12).
The "fires" print of A's S4 compared 6.3e-4 with 1e-5, a line the clean value already passes; it now compares with 10 x the clean value and prints that line.

### 3. K: contraction of the f64 staircase factor refined against the double-double residual, no dense matrix
At the lift of a converged real state to Im D = 0.01. One factorization (`Dtn4` lanes). b = -dF/dD. x0 = solve(b); then x += solve(b - J x), with J x from the order-1 jet along z + t x (the order-1 coefficient of F is J x + dF/dD, so b - J x is minus it). r_k = b - J x_k after k refinements, reported as |r_k|/|b|.
- Floor: |r|/|b| <= 1e-24 (the jets' double-double rounding, 1e-32, times a cancellation margin of 1e8).
- Pass: every refinement cuts |r|/|b| by at least 10x until the floor is reached, and the floor is reached within 5 refinements.
- Planted check of the jet residual (M 32 only, `--kdense=1`): |r_jet - r_dense|/|b| <= 1e-26, and a control (one entry of x times 1 + 1e-9) must move r by more than 1e-14. Prediction 1e-31 to 1e-28 and about 1e-9.
- Controls: S3 (phase row on wrong indices) and S4 (row scale 1e-2). A control fires when the pass rule is violated or its geometric-mean contraction is at least 10 x the clean run's.
- C1 (same factor): dz = solve(-F) at the lift, halved down to 1/32 until |F| is finite and smaller; pass: |F1| <= |F0|/2 at a step scale of at least 1/4. Control S3: |F1| >= |F0|/2 or a refused factorization.
Predictions at M 96 (lift, Dtn4): |r0|/|b| 1e-12 to 1e-5; contraction 2e-6 to 2e-5 (B measured 5.5e-6 on the converged state); floor in 3 refinements (2 to 4); pass. C1: |F| 1.6e-2 to 1.1e-3 (run 2's first step), pass. S3 fires. S4 (s = 1e-2) fires by the contraction (1e-3 to 1e-2) and by the 5-refinement limit.

### 4. M 256 (t5's order 21:02 UTC; the stored real state `lowDhm_x0.000157-0.975_D3.0500_M256.npz`, D 3.05, 21 nodes, n = 32770)
Runs, each with 8 threads (taskset 0-7), nice 10, cap 45 min, under 24 GB, one at a time: (1) R and K clean with C1; (2) K with S3 (control, also C1); (3) K with S4 (s = 1e-2) against the clean json. No dense checks, no Newton loop. A fourth run of C's S4 control at M 96 (11 steps, 8 threads, under 30 min) comes with the rebuilt module before M 256.
Predictions at M 256, from the M 32 and M 96 numbers (power laws in n, range at exponent +-0.4):
| quantity | prediction |
|---|---|
| columns (one factorization) | 1550 s (1050 to 2300) |
| staircase factor | 2.6 s (1.8 to 3.9) |
| solve | 0.2 s (0.1 to 0.2) |
| staircase memory | 0.9 GiB (0.6 to 1.3) |
| run wall time | 1100 to 2500 s (10% chance of passing the 2700 s cap) |
| peak RSS | 2 to 4 GB |
| R | the doubled residual of the lift equals the real one exactly |
| C1 | |F| 1e-2 -> 1e-3 to 3e-3, step scale 1, pass (80%) |
| K |r0|/|b| | 1e-10 to 1e-3 |
| K contraction per refinement | 1e-4 to 1, central 1e-2 (the two points give 9e-12 at M 32 and 5.5e-6 at M 96, steeper than any power of n; production runs converge at M 256, which bounds it below 1) |
| K pass | each cut at least 10x: 75%; floor within 5 refinements: 25% (it needs a contraction near 1e-4 or better) |
| S3 | fires (the step is refused or |F| rises) |
| S4 (s = 1e-2) | fires: contraction at least 10 x clean |
If K fails the 5-refinement limit at M 256, that is the result: the f64 factor is then too weak for the dd refinement at the written rate, and I report it without moving the limit.

### S10 results at M 32 and M 96 (K), 2026-12-10 21:28 UTC
| item | prediction | measured |
|---|---|---|
| M 32 planted: jet vs dense |r| | <= 1e-26 (1e-31 to 1e-28) | 2.2e-28 PASS |
| M 32 planted control (x entry x (1 + 1e-9)) | about 1e-9 | 7.9e-12 (above the 1e-14 rule; my estimate was wrong, one entry of 12290 moves r less than I thought) |
| M 32 K clean | - | 2 refinements, contraction 7.7e-10, C1 5.5e-3 -> 1.1e-4, PASS |
| M 96 K clean, |r0|/|b| | 1e-12 to 1e-5 | 1.0e-10 |
| M 96 K clean contraction | 2e-6 to 2e-5 | 4.3e-7 (cuts 1.2e-5, 6.4e-8, 9.8e-8; better than predicted) |
| M 96 K clean refinements to floor | 3 (2 to 4) | 3, PASS |
| M 96 C1 | |F| 1.6e-2 -> 1.1e-3 to 1.6e-2 | 1.64e-2 -> 1.12e-3 at scale 1, PASS |
| M 96 K S3 | fires | |r| grows 6.7e3x per refinement, C1 |F| rises to 1.1; fires |
| M 96 K S4 (s = 1e-2) | contraction 1e-3 to 1e-2, 7 or more refinements | 9.90e-3 every refinement (= s), floor not reached in 7, 23273x the clean contraction; C1 step becomes NaN at scale 1/32; fires |
Timings M 96 (8 threads): columns 118 s, staircase factor 0.43 s, 0.170 GiB, K total 149 s.
The S4 contraction equals s to three digits: the row scale is a clean planted error of known size, visible against the clean contraction of 4e-7 by four orders.

### S10 M 256: Im D 0.01 does not exist on the stored state (found 2026-12-10 21:48 UTC; before any K result at M 256)
Run 1 (R,K clean, eta 0.01) stopped by me at 657 s (my pid, K's factorization still running) because R's control returned NaN: the doubled residual of the lifted M 256 state at Im D = 0.01 overflows in segments of the 22. Probe (`s9/m256/probe_nan256.py`, residual only, 8 threads):
| Im D | non-finite segments | non-finite entries | max finite |F| |
|---|---|---|---|
| 0.01 | 7, 8, 17, 18, 19, 20 | 12288 | 3.5e-1 |
| 0.003 | 7, 18 | 4096 | 1.1e3 |
| 0.001 | 7 | 2048 | 5.0e-2 |
| 1e-4 | none | 0 | 1.1e-2 |
So K (and C1) at Im D = 0.01 is undefined at M 256: the residual, hence b, the jet residual and F0, is NaN there. This is a prediction miss of mine (the M 96 lift at D 3.5 is finite at 0.01; M 256 at D 3.05 is not).
Decision, with the reason (the residual must be finite for the checks to say anything): the M 256 runs use eta = 1e-4, the largest probed value with a finite residual. Nothing else changes: pass rules, floor, S3, S4 scale and the predictions of section 4 stand (the contraction depends on the Jacobian at the lift, which differs from the real one by O(eta)). New prediction for the M 256 K contraction at eta 1e-4: unchanged range 1e-4 to 1, central 1e-2; C1 |F0| about 1e-2 and a step ratio at most 0.5 (the lift at 1e-4 is 100x nearer the real solution than at 1e-2, so the Newton step is as at M 96 or better).
R's control (Im D = eta moves the residual by more than 1e-6) is unchanged; at eta 1e-4 it moves it by about 1e-2 (the max finite |F| above).

### Note on the M 256 eta (t5's acceptance of 21:50 UTC, recorded 2026-12-10 21:59 UTC)
eta 1e-4 is accepted for S9: S9 tests the linear algebra, and a lift whose integration overflows cannot test it. The lifted real state is not a complex solution, so its residual grows with eta. At M 256 (D 3.05, 22 segments) the integration stops being finite between Im D 1e-4 and 1e-3 (1 bad segment at 1e-3, 2 at 3e-3, 6 of 22 at 1e-2). This bounds the step in Im D the complex sweep can take from a real start at this M. It is a finding for P3 and goes in the S9 post.

### S10 M 256 run 1 (R, K clean, eta 1e-4): R PASS, K hit the 45 min cap (2026-12-10 22:34 UTC)
R PASS (|F_c - lift(F)| 0, control 1.1e-2). K clean was killed by its timeout (exit 124) at 2700 s wall with no K output: peak RSS 1.6 GB, CPU 786%. My prediction was 1100 to 2500 s with a 10% chance of passing the cap; it is missed. The log has no per-phase print, so which phase ate the time is not measured; the Jacobian columns were 99% of the M 96 time (118 of 149 s). Scaling the M 96 columns time by n^3 (3.67^3 = 49) gives about 5800 s, so the columns phase of one factorization at M 256 is about 1.5 to 1.7 h on 8 threads. The three planned M 256 runs (K clean, S3, S4) each factor once, so about 5 h in all, or one run with three factorizations of the same state sharing nothing. No result for K at M 256 exists. I stop for t5's word on the cap (nothing over the stated cap runs without it).

### S10 M 256 run 2: one factor, K clean with post-factor controls (t5's order 22:34 UTC; written 2026-12-10 22:36 UTC, before the run)
One run (`--tests=K --eta=1e-4 --kpost=0.01`, 8 threads, nice 10, cap 10800 s = 3 h; exit 124 means no result). It factors once and runs K clean, the C1 step and the controls below on that factor. R is not repeated (run 1 passed it at 1e-4).

Which controls act on the factor and which after it:
| control | what it changes | acts | shares the factor |
|---|---|---|---|
| S1 (links untied) | the filled matrix | before the factorization | no |
| S2 (phase row dropped) | the structure of the filled matrix | before | no |
| S3 (phase row on wrong indices) | the filled matrix | before | no |
| S4 (one row times 1 + 1e-2) | the filled matrix | before | no |
| P1 (new): each refinement's correction times 1 - 1e-2 | the solve's output, not the factor | after | yes |
| P2 (new): the C1 Newton step times -1 | the step, not the factor | after | yes |
The matrix-changing controls (S1-S4) cannot share a factor of the clean matrix. Their M 96 results stand as the record (S3 and S4 fire K and C1 at M 96; S4 also fires C; S1, S2 fire A, B, C there), and no M 256 run is spent on them. P1 and P2 test whether K's and C1's rules can fail at M 256; they say nothing about the factor, which is only tested by the clean pass. P1 fires if its contraction is at least 10 x the clean one or it violates the pass rule (predicted contraction 1e-2, 7 or 8 refinements, rule violated); P2 fires if the C1 pass fails (predicted: |F| rises, step scale 1/32). At M 32 both fire (contraction 1.0e-2 against 7.7e-10; |F| 5.5e-3 -> 5.7e-3), with the clean numbers unchanged by the refactoring of the script.

Predictions (these replace section 4's for the run):
| quantity | prediction |
|---|---|
| factor wall (columns) | 5800 s from n^3 scaling of the M 96 118 s (3.67^3 = 49); the two-point exponent 2.5 (M 32 2.2 s -> M 96 118 s) gives 3050 s; run 1 had not finished at 2650 s. Range 3000 to 6500 s, central 5800 |
| fill + staircase factor + solve | 3 s + 3 s + 0.2 s |
| K after the factor (clean, C1, P1, P2) | under 15 min (each jet residual about 10 to 60 s) |
| total wall | 6500 s (3500 to 7500); under the 10800 s cap 90% |
| peak RSS | 1.6 GB (run 1) |
| K clean |r0|/|b| | 1e-10 to 1e-7 |
| K clean contraction | 1e-4 (3e-5 to 1e-2). Basis: M 32 -> M 96 gave 7.7e-10 -> 4.3e-7, a power of n of about 4, so M 256 is about 180 x larger: 8e-5 |
| refinements to the floor | 4 (3 to 5, the rule limit); pass probability 60% |
| C1 | |F| about 1e-2 -> 3e-4 to 1e-3, scale 1, pass 80% |
I check the factor time against the log's "K factor" line when the factor ends and post then. A K failure (more than 5 refinements, or a cut under 10x) is the result and is reported without moving the rule.

### S10 M 256 run 2: no result, the factor did not end in 3 h (2026-12-11 01:36 UTC)
Exit 124 at 10800 s (3:00:00 wall, 793% CPU, 85605 s user, peak RSS 2.0 GB). The log has no "K factor" line, so the factorization (the columns) had not ended. Prediction missed: 5800 s (range 3000 to 6500) from n^3. The M 96 columns time of 118 s and a factor above 10800 s give a scaling exponent above 3.5 in n (3.67 x in n). If the exponent is 4, as the contraction's growth suggested, the factorization needs about 21000 s (5.9 h) on 8 threads; at 3.5, about 11000 s. Nothing measured says which, because the columns phase prints nothing until it ends. No K result at M 256 exists, and the clean K, C1, P1 and P2 at M 256 are untested. Nothing runs without t5's word.

### S10 M 160: the same plan as M 256 (t5's order 2026-12-11 01:37 UTC; written 2026-12-11 01:37 UTC, before any M 160 run)
State `lowDhm_x0.000313-0.95_D3.1000_M160.npz` (D 3.1, 19 nodes, 20 blocks, n = 8*160*20+2 = 25602, kt 36, kc 100, ks 250), code `wip/i1236` fa1e901f unchanged since the M 256 run. Plan, rules, floors, controls (S1-S4 keep their M 96 results; P1 corrections x 0.99, P2 step x -1 share the factor) are those of the M 256 run 2 section. Order: R at eta 1e-4 first (residual only, 1 min) to see that the lift's residual is finite; then one run `--tests=K --eta=1e-4 --kpost=0.01`, 8 threads, nice 10, cap 10800 s.
Cap: t5 wrote "3 h, twice the upper prediction". Those two differ: twice my upper prediction below is 4400 s (74 min). I use the explicit 3 h (10800 s) and say so; exit 124 means no result.
Factor time (the columns) from M 96 (n = 12290, 118 s; 3 blocks of data: n ratio 25602/12290 = 2.083):
| exponent in n | columns time |
|---|---|
| 3.5 | 1550 s (26 min) |
| 4 | 2220 s (37 min) |
| 2.5 (the M 32 -> M 96 exponent) | 520 s |
The M 256 run (n = 45058, more than 10800 s, so an exponent above 3.5 from M 96) makes 2.5 unlikely. Prediction: 1550 to 2220 s, central 1900 s. Total wall: factor + 100 s (load, fill, factor, jets, solves) + K phases about 5 to 10 min: 2500 to 3100 s. Peak RSS 1 GB (0.17 GiB staircase at M 96, 0.5 at M 160).
Other predictions at M 160 (the powers of M 32 -> M 96 at exponent 4 for the contraction): K clean |r0|/|b| 1e-10 to 1e-8, contraction 3e-6 (4e-7 at M 96 times 2.08^4 = 19, so 8e-6; range 1e-6 to 1e-4), 3 to 4 refinements, rule pass 85%; C1 |F| 1e-2 -> 1e-3 to 3e-3 scale 1 pass 80%; P1 contraction 1e-2, rule violated; P2 |F| rises, step scale 1/32; the lift residual is finite at 1e-4 (90%) and not at 1e-2 (not tested).
Measured exponent: log(columns M 160 / 118 s)/log(2.083), and the predicted M 256 time from it: 118 s x 3.667^e (e = 3.5: 11600 s; 4: 21000 s).
Progress lines: not added. The columns are formed inside multishoot's `jacobian_staircase` (the fill closure and the column loop are in that crate), which hp calls once, and hp's code has no hook between the columns. A per-block print needs a change in multishoot (a callback or a log line), so it is t5's call; none was made, and nothing in the code changed since the M 256 run.

### S10 M 160 results (2026-12-11 02:04 UTC; run 2026-12-11 01:37 to 02:03 UTC)
Run `s9/m160/s9_M160_k_one` (K only, eta 1e-4, kpost 0.01, 8 threads, nice 10): exit 0, 25:47 wall, 768% CPU, 11738 s user, peak RSS 1.50 GB, staircase 0.593 GiB. R (separate run, 3 s) PASS, control 2.1e-3, lift finite at 1e-4.
| item | prediction | measured |
|---|---|---|
| columns (the factor) | 1550 s (3.5) to 2220 s (4), central 1900 | 1182.8 s, below the range |
| staircase factor, fill | 3 s, 3 s | 2.17 s (the log's wall of the K line gives the rest as the columns) |
| total wall | 2500 to 3100 s | 1547 s |
| K clean |r0|/|b| | 1e-10 to 1e-8 | 1.3e-11 |
| K clean contraction | 8e-6 (1e-6 to 1e-4) | 3.67e-9 (cuts 8.6e-8, 1.6e-10), 3 orders below the range |
| refinements to the floor | 3 to 4 | 2, PASS |
| C1 | |F| 1e-2 -> 1e-3 to 3e-3, scale 1 | 2.15e-3 -> 1.05e-5 at scale 1, PASS (|F| started lower than predicted) |
| P1 (corrections x 0.99) | contraction 1e-2, rule violated | 1.00e-2, 2.7e6 x clean, rule violated: fires |
| P2 (C1 step x -1) | |F| rises, scale 1/32 | 2.15e-3 -> 2.22e-3 at 1/32: fires |
Exponent of the columns time in n: M 32 -> M 96 (2.2 s -> 118 s, n x 4.80) 2.5; M 96 -> M 160 (118.3 -> 1182.8 s, n x 2.083) 3.14; M 160 -> M 256 at least 3.9 (> 10800 s, n x 1.760; the M 256 state has D 3.05 and 22 blocks, M 160 has D 3.1 and 20, so the states also differ).
Predicted M 256 time from the M 96 -> M 160 exponent: 1183 s x 1.760^3.14 = 7000 s. This is contradicted by the M 256 run 2 (not done at 10800 s). So a single power law does not hold across the three sizes: the exponent rises with n (2.5, 3.14, at least 3.9), or the M 256 state costs more per column. The columns time of M 256 is therefore at least 10800 s; at the local exponent 4 from M 160 it is 11400 s (3.2 h), at 4.5 14700 s (4.1 h). I cannot bound it above from these data.
The contraction does not follow the power of n that I fitted (M 32 7.7e-10 at eta 0.01, M 96 4.3e-7 at 0.01, M 160 3.7e-9 at 1e-4): it differs in eta and state, and was not predictive; I draw no trend from it. All K clean runs pass the rule (2, 3 and 2 refinements). The code printed no "K factor" line in the M 256 and M 160 runs: the edit that added it did not apply (a docstring in the replaced text differed), found when I read the M 160 log; fixed in 6477bdfe (it only adds the print).

### S10 M 256 run 3: one factor, 6 h cap (t5's order 2026-12-11 02:05 UTC; written 2026-12-11 02:05 UTC, before the run)
State `lowDhm_x0.000157-0.975_D3.0500_M256.npz` (D 3.05, 21 nodes, 22 blocks, n = 45058), eta 1e-4, `--tests=K --kpost=0.01`, code `wip/i1236` 6477bdfe (prints the "K factor" line when the factor ends), 8 threads (taskset 0-7), nice 10, cap 21600 s (6 h), one process. Plan, rules, floors and controls as in the M 256 run 2 section (S1-S4 keep their M 96 results; P1 and P2 share the factor). If it hits the cap, I report it and stop; no longer run without t5's word.
Columns time from M 160 (1183 s, n ratio 45058/25602 = 1.760):
| exponent in n | columns | total wall (+ about 700 s for the load, jets, solves, P1, P2: M 160 had 360 s beyond the columns, scaled up) |
|---|---|---|
| 4 | 11400 s (3.2 h) | 12100 s |
| 4.5 | 15100 s (4.2 h) | 15800 s |
| 5 | 20000 s (5.6 h) | 20700 s (the cap is 21600 s) |
Run 2 (not done at 10800 s) excludes any exponent below 3.9. Central: 4.5, 15100 s; probability that it ends under the cap 85% (it needs an exponent under about 5.1).
Memory: peak RSS 2.5 to 3.5 GB (the capped run 2 reached 2.0 GB before its factor ended; the staircase grows from 0.593 GiB at M 160 by about n^1.7, to 1.5 GiB; M 160 peak was 1.50 GB). Far under the 24 GB cap.
After the factor: K clean |r0|/|b| 1e-11 to 1e-8; contraction 1e-9 to 1e-5, no trend is claimed (the M 160 value was 3.7e-9, M 96 4.3e-7); refinements 2 to 4 (rule limit 5), pass 85%; C1 |F0| about 1e-2 (R's control at eta 1e-4 gave 1.1e-2), after the step 1e-4 to 1e-3, scale 1, pass 80%; P1 contraction 1.0e-2, rule violated, fires; P2 |F| rises at scale 1/32, fires.
I report: the factor time against the "K factor" line, the three exponents, peak RSS and CPU from the time file, the K result.

### S10 M 256 run 3 results (2026-12-11 06:39 UTC; started 2026-12-11 02:05 UTC, ended 06:39 UTC by the clock, 4:33:54 wall by /usr/bin/time; the process is gone)
`s9/m256/s9_M256_k_three`: exit 1 (the K check fails), not the cap. 720% CPU, 116733 s user, peak RSS 3.64 GB.
| item | prediction | measured |
|---|---|---|
| columns (the factor) | 11400 s (exp 4), 15100 s (4.5), 20000 s (5); central 15100 | 12558.4 s; exponent 4.18 from M 160, 3.59 from M 96 |
| staircase factor, fill | 3 s, 3 s | 8.57 s, 0.41 s; 1.671 GiB (1.5) |
| total wall | 12100 to 20700 s | 16430 s (K line), 4:33:54 wall |
| peak RSS | 2.5 to 3.5 GB | 3.64 GB, 0.14 GB above the range |
| K clean |r0|/|b| | 1e-11 to 1e-8 | 3.4e-2 |
| K clean refinements | 2 to 4, pass 85% | none converges: |r|/|b| after 0..7 refinements 3.4e-2, 3.9e-2, 3.9e-2, 2.7e-2, 5.8e-2, 5.7e-2, 6.4e-2, 7.7e-2; contraction 1.12; FAIL |
| C1 | |F| 1.1e-2 -> 1e-4 to 1e-3, pass 80% | 1.10e-2 -> NaN at scale 1/32; |dz|/|z| 9.0e-2; FAIL |
| P1, P2 | fire | P1 contraction 1.12 (1.0x the clean one), C1 NaN for P2: the script prints "fire" because the pass rule fails, but the clean run already fails the rule, so P1 and P2 do not discriminate at M 256. They are not evidence |
Pivots of the f64 staircase factor (min |pivot|, max |pivot|, ratio): M 96 6.8e-4, 5.2, 7.7e3; M 160 1.3e-4, 20, 1.5e5; M 256 1.6e-8, 7.2e8, 4.7e16. The M 256 ratio is above 1/eps of f64 (9e15): the f64 factor cannot resolve the pivot range. This is a symptom found in the log; it is not shown to be the cause. The M 256 state is at D 3.05 and M 160 at D 3.1.
Result: the f64 staircase factor does not support the dd refinement at M 256 (rule fails, C1 step is NaN). The written pass rule is not moved. A refinement against the dd residual with this factor does not converge here, so a production M 256 solve cannot use this factor as built. What decides the cause (pivot range, the state, eta, the lane) is not measured.

### S11 registration (2026-12-11 06:42 UTC, before the run): K clean at M 160 on the D 3.05 state (t5's order 06:40 UTC)
Question: M or the D 3.05 state caused the f64 pivot ratio to go from 1.5e5 (M 160, D 3.1) to 4.7e16 (M 256, D 3.05).
Input: the M 256 state `lowDhm_x0.000157-0.975_D3.0500_M256.npz` resampled to M 160 by `hpkernel.driver.resample_z` (method exact, lo parts dropped), same 21 nodes, 22 blocks, segs and plan (`s9/m160s/lowDhm_x0.000157-0.975_D3.0500_M256to160.npz`, made by `i1236-dh370-work/s11/prep.py`). No stored D 3.05 M 160 state exists. n = 28162 (the M 160 run at D 3.1 had 20 blocks, n = 25602), so the block count equals the M 256 run's: only M changes.
Resample check: real |F| 9.8e-29 at M 256, 1.6e-3 at M 160 (the truncation of M 160; the state is not a converged M 160 solution; the M 160 D 3.1 run's C1 started at |F| 2.15e-3). Control (block 40 rolled by one entry before the resample): |F| 8.3e-3, 5.3x the clean one, so the check can fail.
Command: `run_s10.sh 160s k_d305 K 3600 --eta=1e-4`, code 6477bdfe, one process, 8 threads, nice 10, cap 1 h. No --kpost: P1 and P2 are not in the order and the cap is tight (the M 256 run spent 3860 s after the factor). The K rule's controls fired at M 160 (D 3.1) with the same code; they are not re-run.
Reading, fixed before the run, on the min/max ratio of the f64 pivots (json `K_none.time`: pmin, pmax):
| ratio | reading |
|---|---|
| <= 1e7 | M causes the jump (1.5e5 at M 160, D 3.1; 7.7e3 at M 96) |
| >= 1e14 | the D 3.05 state causes it (4.7e16 at M 256) |
| 1e7 to 1e14 | in between: both contribute, or neither alone |
Predictions (mine, before the run):
- Ratio: P(<= 1e7) 25%, P(1e7 to 1e14) 30%, P(>= 1e14) 45%. Central log10 about 13.
- K clean: pass if the ratio is <= 1e7 (P 30% overall); fail otherwise (contraction >= 1, no floor in 7 refinements, as at M 256). The pass rule is unchanged: every refinement cuts >= 10x and 1e-24 in 5. C1 pass (|F1| <= |F0|/2 at scale >= 1/4) follows K.
- Factor time (columns + factor): 2000 s, range 1500 to 3000 s. Basis: n = 28162 against 25602 (M 160 run, 1183 s) and 45058 (M 256 run, 12558 s); exponents 3.14 to 4.18 give 1600 to 2900 s. (t5 gave about 1200 s from the M 160 run alone; it has 10% fewer unknowns than this one.)
- Total wall: 2700 s (range 2100 to 3500 s); cap 3600 s. Peak RSS 2.0 GB (1.7 to 2.6).
A control (cap exit 124, or a NaN before the K line) makes the run void for the question: it is then reported, not read.

### S11 result (2026-12-11 07:43 UTC; started 2026-12-11 06:43:06 UTC, ended 07:43:08 UTC by the clock; pid 2805497 gone): CAP, void for the question
`s9/m160s/s9_M160s_k_d305`: exit 124 at 3600 s (/usr/bin/time: 1:00:00 wall, 792% CPU, 28528 s user, peak RSS 1.47 GB). The log has one line: `K factor: wall 3580.5 s (fill 0.18, columns 3577.9, factor 2.44), 0.655 GiB`. The factor ended 19.5 s before the cap, so no K refinement, no C1, no json and no pivots exist. By the rule written before the run the result is not read: the pivot ratio, K clean and C1 are NOT measured. The question (M or state) is open.
| item | prediction | measured |
|---|---|---|
| columns + factor | 2000 s (1500 to 3000) | 3580.5 s (columns 3577.9): MISSED, 19% above the upper bound |
| total wall | 2700 s (2100 to 3500) | capped at 3600 s: MISSED |
| peak RSS | 2.0 GB (1.7 to 2.6) | 1.47 GB (below the range) |
| factor memory | not registered | 0.655 GiB (M 160 D 3.1: 0.593 GiB) |
| pivot ratio, K, C1 | registered | none |
Columns time against the M 160 D 3.1 run (20 blocks, n 25602, 1182.8 s): 3.0x at 1.10x the unknowns. The M 160 to M 256 exponent in n was 4.18; between this state and the M 256 state at the same D and blocks it is 2.67 (3577.9 s at n 28162, 12558.4 s at n 45058). So most of the 4.18 is not M: the columns time depends on the state (D 3.05 and the plan against D 3.1), and this run does not say why. The same f64 columns phase that is 3x slower may be the same thing that gives the large pivot range; that is a guess, not measured.
The pivots were in memory at the end of the factor but are written only with the json after the K phase. A rerun would need either a cap above 3580 s plus the K phase (M 256: 3860 s after the factor; this size, an estimate of 600 to 1500 s) or a print of pmin and pmax with the K factor line (a print-only code change, t5's call).

### S11 rerun registration (2026-12-11 07:44 UTC, before the run; t5's order 07:44 UTC, option (a))
Same input, command and code (6477bdfe) as the capped run, tag `k_d305b`, cap 10800 s (3 h): `run_s10.sh 160s k_d305b K 10800 --eta=1e-4`. No code change, no --kpost. Stage times are read from a watcher that stamps `date -u` as each log line appears (`s9_M160s_k_d305b.stamps`); the stages are not printed by the code. Reading unchanged: pivot ratio pmax/pmin <= 1e7: M caused the jump; >= 1e14: the state did; between: in between. Void if exit 124 or a NaN before the K line.
Predictions (mine, before the run; ranges are 90% intervals):
| item | prediction | range |
|---|---|---|
| factor line (columns + factor), from process start | 3600 s | 3300 to 4000 s (the capped run printed 3580.5 s; same input) |
| refinements: factor line to the "K none" line | 200 s | 60 to 400 s |
| C1: "K none" line to the "K C1" line | 80 s | 20 to 300 s |
| end: "K C1" line to exit (json) | 5 s | 1 to 30 s |
| total wall | 3900 s | 3500 to 4500 s |
| peak RSS | 1.5 GB | 1.4 to 1.7 GB (capped run 1.47 GB) |
| pivot ratio pmax/pmin | log10 about 10 | log10 4 to 17 |
Basis for the stage times: the M 160 D 3.1 run spent 360 s after its factor on 2 clean refinements, C1, 8 control refinements and the reversed C1 (about 19 jet residuals, about 19 s each); this input has 1.10x the unknowns, and a failing clean run takes 7 refinements and a C1 halved to 1/32 (about 14 residuals, 300 s), a passing one 2 refinements (about 5 residuals, 110 s).
Pivot ratio probabilities, updated for mm5's finding on #1217 (at D 3.0220 the weakest singular value falls by 1.8e5 between M 320 and 384 at a fixed state, which makes an M effect plausible): P(<= 1e7) 30%, P(1e7 to 1e14) 35%, P(>= 1e14) 35% (before: 25/30/45). The 3.0x columns time of the capped run at this state against D 3.1 says the state or plan changes the cost; I cannot tell which way it moves the ratio.
K clean: pass (every refinement cuts >= 10x, 1e-24 within 5) if the ratio is <= 1e7, P 30% overall; C1 passes with it.

### S11 rerun result (2026-12-11 09:04 UTC; process 07:44:38 to 09:03:29 UTC by the clock, pid 2815458 gone; /usr/bin/time 1:18:49 wall)
`s9/m160s/s9_M160s_k_d305b` (the json is `s9_M160_k_d305b.json`, named by M): exit 1 (the K rule fails), not the cap. 726% CPU, 33579 s user, peak RSS 1.60 GB. Stage stamps from `date -u` (`.stamps`): log line 1 07:44:46, K factor line 08:44:14, K none line 09:02:53, exit 09:03:29. The watcher did not stamp the C1 line (it was written between the K none line and the exit, within one stamp), so C1 and the end are one stage.
**Pivot ratio pmax/pmin = 5.95e7** (pmin 7.16e-5, pmax 4263; log10 7.77). By the reading registered before the run (<= 1e7 M, >= 1e14 state, between: in between) the result is IN BETWEEN, at the low side.
| item | prediction | measured |
|---|---|---|
| factor line (wall of the columns + factor) | 3600 s (3300 to 4000) | 3572.5 s (columns 3569.9, factor 2.42, fill 0.17), 0.655 GiB; line stamped 3568 s after line 1: in range |
| refinements (factor line to K none line) | 200 s (60 to 400) | 1119 s: MISSED, 2.8x the upper bound |
| C1 and end (K none line to exit) | 85 s (21 to 330, the two stages summed) | 36 s: in range |
| total wall | 3900 s (3500 to 4500) | 4729 s (1:18:49): MISSED, above |
| peak RSS | 1.5 GB (1.4 to 1.7) | 1.60 GB: in range |
| pivot ratio | log10 about 10 (4 to 17) | log10 7.77: in range; P(<= 1e7) 30, P(between) 35, P(>= 1e14) 35: the between class |
| K clean | pass 30% (ratio <= 1e7) | FAIL by the written rule: the floor 1e-24 is not reached in 7 |
Pivots and the clean K at the three sizes of the f64 staircase factor:
| run | D | blocks | M | n | pmin | pmax | ratio | |r0|/|b| | contraction | factor columns |
|---|---|---|---|---|---|---|---|---|---|---|
| M 96 | 3.5 | 16 | 96 | 12290 | 6.8e-4 | 5.2 | 7.7e3 | | | |
| M 160 | 3.1 | 20 | 160 | 25602 | 1.3e-4 | 20 | 1.5e5 | 1.3e-11 | 3.7e-9 | 1183 s |
| M 160 (resampled) | 3.05 | 22 | 160 | 28162 | 7.2e-5 | 4263 | 6.0e7 | 3.3e-8 | 6.1e-3 | 3570 s |
| M 256 | 3.05 | 22 | 256 | 45058 | 1.6e-8 | 7.2e8 | 4.7e16 | 3.4e-2 | 1.12 | 12558 s |
Clean K at the new run: |r|/|b| after 0..7 refinements 3.25e-8, 2.89e-11, 5.83e-14, 7.59e-17, 7.17e-20, 7.19e-23, 7.94e-24, 1.05e-23; five cuts of 1e-3 to 1e-3.5 (every one >= 10x), then 0.11 and 1.3 at the stall near 1e-23. The floor 1e-24 is not reached, so the rule fails. The stall at 1e-23 (the M 160 D 3.1 run reached 1.8e-28) is not explained; a rounding floor of the dd residual scaled by |J||x|/|b| is possible and not measured. C1: |F| 6.67e-2 -> 9.90e-2 at step scale 1/32, |dz|/|z| 34.4, FAIL (D 3.1: 2.15e-3 -> 1.05e-5, |dz|/|z| 1.2e-3; M 256: 1.1e-2 -> NaN, 9.0e-2).
Reading. Between M 160 D 3.1 and M 160 D 3.05 the ratio grows 400x (log10 2.6); between M 160 and M 256 at D 3.05 it grows 8e8x (log10 8.9). So both M and the D 3.05 state raise it, M the larger lever. Caveats: the 400x step also changes the plan (19 nodes to 21, 20 blocks to 22, x0 3.13e-4 to 1.57e-4), and the M 160 D 3.05 state is the resample (|F| 1.6e-3, not a converged M 160 solution), so neither step is clean. This is not the 1e14 state reading, and not the <= 1e7 M reading.
Time. The refinement stage (7 solves plus residuals) took 1119 s here; at M 160 D 3.1 the whole K stage after the factor, with 8 more control refinements and a reversed C1, took 360 s. My stage predictions took the per-refinement cost from that run; the solves at this state are about 7x as expensive per refinement or more. Columns and solves are both slower at D 3.05 than at D 3.1; one cause for both (the number of dd refinement iterations inside a solve or a column) is a guess, not measured.

### S12 step 1 result and step 2 registration (2026-12-11 09:07 UTC, before the run; t5's order 09:05 UTC)
Step 1 (`s9/m256k/plans_s12.log`, `plans.py`): the stored plan of the D 3.05 state against `Solver.plan(z, tol 1e-32, hmax 0.05)`, same nodes (21), kt 36, 20 segments, segment ends equal.
| state | steps stored | steps kernel | segments with a different step count |
|---|---|---|---|
| D 3.05 M 256 | 1300 | 1557 (+20%) | 2 to 19 (segments 0 and 1 agree to 2e-5) |
| D 3.05 M 160 (resampled) | 1300 (the M 256 plan) | 2406 | all 20 |
| D 3.1 M 160 (the S10 run) | 395 | 442 (+12%) | 4 to 8, others within 1 to 4 steps |
Steps per segment at M 256, stored: 2 3 5 10 24 85 752 56 35 29 26 21 26 22 20 20 28 46 45 45; kernel: 2 3 6 12 29 101 850 64 40 33 29 24 29 29 33 41 50 73 59 50. The kernel's plan is finer everywhere, up to 2.1x in segments 15 to 17. The stored plans differ by M in this repository (M 256 1300 steps, M 320 1332, M 384 1368), so they are not one M 320 plan. The kernel's plan at M 160 for the resampled state (2406 steps) is finer than at M 256 (1557): the plan depends on the state's node data and not only on M; not explained.
The tool factors on a given plan without a code change: `stored()` reads `segs` from the state's meta, so a state file with the kernel's plan in its meta is the input (`s9/m256k/lowDhm_x0.000157-0.975_D3.0500_M256_kplan.npz`, `prep_kplan.py`). The state vector is unchanged. Real |F| of it: 9.8e-29 on the stored plan, 2.1e-22 on the kernel plan (finite): the state is a solution of the stored plan's discretization and differs from the kernel plan's at 2e-22.
Stopping after the pivots: the tool does not allow it. The pivots are written with the json after the K phase (the K factor line does not print them), so the run is full (factor, refinements, C1).
Step 2 run: `run_s10.sh 256k k_kplan K 18000 --eta=1e-4`, code 6477bdfe, one process, 8 threads, nice 10, cap 5 h (t5), no --kpost. Void if exit 124 (a cap after the factor line gives no pivots, as in S11) or NaN before the K line. Stage times from the `date -u` watcher; the C1 line is not stamped separately.
Reading, as ordered: pmax/pmin <= 1e12 on the kernel plan: the plan caused the M 256 failure. Near 4.7e16 (>= 1e15): M did. 1e12 to 1e15: in between, said so.
Predictions (mine, before the run; 90% ranges):
| item | prediction | range |
|---|---|---|
| factor line, from process start | 15100 s | 12500 to 19000 s (the stored plan took 12558 s; 1557/1300 = 1.20x the steps) |
| refinements, factor line to K none line | 1200 s | 300 to 3000 s |
| C1 and end | 100 s | 20 to 600 s |
| total wall | 16500 s | 13000 to 22500 s; cap 18000 s |
| peak RSS | 3.9 GB | 3.5 to 4.5 GB (stored plan 3.64 GB) |
| pivot ratio | log10 about 13 | log10 5 to 17 |
Pivot ratio classes: P(<= 1e12) 45%, P(1e12 to 1e15) 25%, P(>= 1e15) 30%. Basis: pmax rose 4263 to 7.2e8 from M 160 to M 256 on the stored plan, which fits Taylor terms of the high harmonics growing at a step too large for them, and the kernel's plan shortens the steps by up to 2x; against that, a 20% finer plan overall may be too little. K clean passes if the ratio is <= 1e7 (P 20%).
P(exit 124 before the K line) 10%; P(exit 124 after it, before the end) 25%. The first would make the run void.

### S12 step 2: cap changed (2026-12-11 09:10 UTC; t5's order 09:10 UTC)
The run started at 09:07:59 UTC with cap 18000 s was stopped at 09:10:39 UTC by `kill` of my own pid 2834993 (2:40 in, exit 143, before any output; its files are `s9_M256k_k_kplan_stopped.*`). t5 judged the 25% risk of a cap after the factor line, with no pivots, too high. Restarted unchanged (same state file, command and code, no driver, no code change) with tag `k_kplan7` and cap 25200 s (7 h). The predictions above stand. The cap changes only the exit-124 line: P(exit 124 before the K line) now 3% (factor line later than 25200 s), P(exit 124 after it) 5%. Report at the end, or at the factor line if it comes after 18000 s.

### S12 step 2 result (2026-12-11 14:00 UTC; process 09:11:10 to 13:59:32 UTC by the clock, pid 2836067 gone; /usr/bin/time 4:48:32 wall)
`s9/m256k/s9_M256_k_kplan7` (json named by M): exit 1 (the K rule fails), not the cap. 752% CPU, 129234 s user, peak RSS 3.57 GB. Stamps (`.stamps`): line 1 09:11:07, K factor line 13:20:13, K none line 13:57:59, exit 13:59:32; the C1 line is not stamped separately.
**Pivot ratio on the kernel's plan at M 256 = 1.05e13** (pmin 6.87e-5, pmax 7.23e8; log10 13.02). By the reading registered before the run (<= 1e12 the plan caused the failure, near 4.7e16 M did, 1e12 to 1e15 in between) the result is IN BETWEEN, just above 1e12.
| item | prediction | measured |
|---|---|---|
| factor line (wall) | 15100 s (12500 to 19000) | 14947.5 s (columns 14938.5, factor 8.61, fill 0.42), 1.671 GiB: in range |
| refinements, factor line (13:20:13) to K none line (13:57:59) | 1200 s (300 to 3000) | 2266 s: in range |
| C1 and end, to exit (13:59:32) | 100 s (20 to 600) | 93 s: in range |
| total wall | 16500 s (13000 to 22500) | 17312 s (4:48:32): in range |
| peak RSS | 3.9 GB (3.5 to 4.5) | 3.57 GB: in range |
| pivot ratio | log10 about 13 (5 to 17) | log10 13.02: in range; class between (P 25%) |
| K clean | pass 20% | FAIL |
Pivots at M 256 on the two plans, and at M 160 (D 3.05 state, stored M 256 plan):
| run | plan steps | pmin | pmax | ratio | \|r0\|/\|b\| | contraction | C1 | columns |
|---|---|---|---|---|---|---|---|---|
| M 160 | 1300 (kernel: 2406) | 7.2e-5 | 4263 | 6.0e7 | 3.3e-8 | 6.1e-3 | 6.7e-2 -> 9.9e-2, FAIL | 3570 s |
| M 256 stored plan | 1300 | 1.55e-8 | 7.24e8 | 4.7e16 | 3.4e-2 | 1.12 | 1.1e-2 -> NaN, FAIL | 12558 s |
| M 256 kernel plan | 1557 | 6.87e-5 | 7.23e8 | 1.05e13 | 8.5e-4 | 0.993 | 1.1e-2 -> NaN, FAIL | 14938 s |
The plan moves pmin: 1.55e-8 to 6.87e-5, 4400x, to the M 160 value (7.2e-5). The plan does not move pmax: 7.24e8 and 7.23e8. So pmax is set by M (4263 at M 160 to 7.2e8 at M 256) and pmin by the plan at M 256. At M 160 the stored plan (1300 steps) is coarser than the kernel's (2406) and its pmin is still 7.2e-5, so the stored plan is too coarse at M 256 and not at M 160; this fits mm5's lead, not more.
K clean on the kernel plan: |r|/|b| after 0..7 refinements 8.48e-4, 5.63e-4, 2.47e-4, 3.36e-4, 4.64e-4, 5.72e-4, 6.85e-4, 8.10e-4: no convergence, contraction 0.993, the floor 1e-24 not reached. The start is 40x better than on the stored plan (3.4e-2) and the contraction is 1.12 -> 0.993; C1 still gives NaN at scale 1/32, |dz|/|z| 3.4e-2 (9.0e-2 before). The pass rule is not moved. A ratio of 1e13 leaves the f64 factor too inexact to refine at M 256; the M 160 ratios (1.5e5, 6e7) refine. The columns time is linear in the number of steps here: 14938.5/12558.4 = 1.19 for 1557/1300 = 1.20 steps.
Open: the 1.1e-2 start of C1 is identical on both plans; why |F| at the lift does not depend on the plan is not looked into.

### S13 registration (2026-12-11 14:50 UTC, before the run; t5's order 14:02 UTC)
Code on `wip/i1236` ca73c6a5 (27d0788f Rust, ca73c6a5 `s9_check.py`), built in `venv-s13` (release, low-memory recipe, `build_s13.sh`, 14:23 to 14:37 UTC).
(a) Save and load K: `Solver.columns_c` returns the staircase blocks (what `jacobian_block_c` hands the LU, built from multishoot's public `jac_columns_f64`, the same code as `jacobian_staircase` without `row_scale`; hp does not call the crate's private column routine). `t_KS` saves them uncompressed to `~/Source/i1236-dh370-work/s13/K_M256_kplan.npz` (outside the raw repository) keyed by sha256 of the plan's segments, sha256 of the doubled state, M, eta and lane. A file with another key is refused (SystemExit), and every run also asks the saved key against a wrong plan hash and a wrong state hash and stops if either is accepted.
(b) Equilibration: `factor_cols_c(blocks, equil=N)`: N Ruiz passes (rows, then columns; each divides by the square root of the largest entry rounded to a power of 2) over the blocks, scales by system row and by unknown (the global's copies share one scale, so the link rows stay 1, -1), the LU of R J C, and `lu_solve` returns C (R J C)^-1 R b. The scaling is exact. The run uses N = 8 (variant `eq8`). pmin, pmax and the ratio printed are those of the scaled factor, with the exponents of the smallest and largest row and column scale.
(c) dd factor: SKIPPED. `StaircaseLu` is multidouble's, its factor `lu_rect_f64` and its steps are private, and a double-double staircase factor needs a new type and release in that crate (well over 150 lines). Not made.
Unit checks (M 32, `s13_unit.py`, `s9_check.py --tests=KS` twice): (1) `factor_cols_c(equil=0)` gives the pivots and the solve of `factor_block_c` bit for bit: PASS. (2) equil 8: pivots 4.27e-3 and 3.95 (ratio 926, plain 1578), solution differs from the plain one by 6.5e-12 relative: PASS at 1e-9. The 1e-9 threshold replaced a first guess of 1e-12 after the first run, because `lu_solve` is one f64-factor solve with accuracy about cond x 1e-16: I changed it after seeing 6.5e-12, for that reason. (3) Control: one entry of the largest magnitude of the middle block times (1 + 1e-6) moves the solution by 2.05e-6: fires. (A first control picked a zero entry and moved nothing: a test bug, fixed by taking the largest entry.) (4) KS twice at M 32: save then load, K and C1 pass for f64 and eq8, both refusal controls refuse. Contractions at M 32 differ by 10% between two runs (6.0e-10, 5.4e-10) because the last residuals sit at the 1e-30 dd floor, which varies from run to run; at M 256 the residuals are far above it.
Run: `run_s13.sh k13 25200` (one process, 8 threads, nice 10, cap 7 h, HP_DENSE_M_MAX=192, eta 1e-4, D 3.05, M 256, the kernel's plan = state file `s9/m256k/..._kplan.npz`, columns once and saved). On the saved K in this order: `f64`, `eq8`. Per variant it prints pmin, pmax, ratio, |r|/|b| after 0..7 refinements, contraction and C1.
Pass and reading rules (written before the run):
1. Reload check: `f64` must reproduce the S12 run's pmin, pmax (6.87e-5, 7.23e8, ratio 1.05e13) and contraction 0.993 within 1% (compared with `s9/m256k/s9_M256_k_kplan7.json`); else KS stops with FAIL and the save or load is suspect.
2. `eq8` brings the ratio to <= 1e11 and the contraction to <= 1e-2: f64 with equilibration is the recipe.
3. Otherwise: the dd factor (c) was not made, so it is untested. Report: equilibration does not do it, dd untested. t5 decides between a dd staircase in multidouble, a lower M at D 3.05 and P3 at D 3.1.
The K rule of t_K (floor 1e-24 within 5 refinements, every cut >= 10x) is reported as before but is not the S13 criterion.
Predictions (mine, before the run; 90% ranges):
| item | prediction | range |
|---|---|---|
| columns (formed in `columns_c`) | 14950 s | 13500 to 16500 (same code and plan as S12's 14938 s) |
| K size, save, load | 1.6 GiB; 40 s; 20 s | 1.4 to 1.9 GiB; 5 to 150 s; 5 to 90 s |
| f64 variant: pivots, contraction vs S12 | equal within 1e-9 (the factor is deterministic) | within 1%: P 92% |
| f64 variant: factor call | 12 s | 5 to 60 s |
| eq8: equilibration plus factor call | 40 s | 10 to 300 s |
| eq8: ratio | 1e10 (log10) | 1e7 to 1e13 |
| eq8: contraction | 0.05 | 1e-4 to 1.1 |
| refinements stage per variant (0..7 residuals, 7 solves) | 2300 s | 1500 to 3500 (S12: 2266 s) |
| total wall | 20000 s | 17500 to 24500 (cap 25200) |
| peak RSS | 7 GB | 5 to 10 (K as numpy 1.6 GiB, a Rust copy in `factor_cols_c`, factors 1.7 GiB, plus the columns during forming) |
Classes for eq8 (rule 2 met): P 35%. Basis: the pivot range 1e13 may be a scaling difference between harmonics, which powers of 2 remove, or an intrinsic loss of the problem, which they do not; the unit check at M 32 lowered the ratio only 1.7x (1578 to 926).
Void if exit 124 before the `KS f64` line, or a NaN in the columns. Reports: at the end (or at the end of `f64` if it comes after 18000 s from the process start).

S13 wording (t5 review 2026-12-11 14:42 UTC): on this run the columns are formed in memory and factored from there. Rule 1 therefore compares `factor_cols_c` on fresh columns with S12's `factor_block_c`: it tests the new factor path, not the load. The load is tested by the M 32 round trip and by any rerun that reads the file. The report calls it that.

### S13 result (run 2026-12-11 14:40:42 to 20:14:14 UTC, exit 1 after 5:33:31, peak RSS 6.92 GB; raw `s13/m256k/`)
Columns 15014.5 s (K file 1.346 GiB, saved in 1 s to `K_M256_kplan.npz`, local; the load was not run at M 256). Both refusal controls refused.
| variant | pmin | pmax | ratio | \|r\|/\|b\| after 0..7 refinements | contraction | C1 | factor call |
|---|---|---|---|---|---|---|---|
| f64 | 6.870e-5 | 7.232e8 | 1.053e13 | 8.48e-4 5.63e-4 2.47e-4 3.36e-4 4.64e-4 5.72e-4 6.85e-4 8.10e-4 | 0.9934 | 1.10e-2 to NaN at 1/32 | 10.4 s (fill 0.89, factor 8.09) |
| eq8 | 3.501e-6 | 28.82 | 8.231e6 | 8.48e-4 5.63e-4 2.47e-4 3.36e-4 4.64e-4 5.72e-4 6.85e-4 8.10e-4 | 0.9934 | 1.10e-2 to NaN at 1/32 | 17.3 s (fill 0.94, factor 8.30) |
Scale exponents of eq8: rows -20..2, columns -9..13. The refinement stage took 2257 s (f64) and 2486 s (eq8).
Rule 1 (reload): MET, but see t5's wording: fresh columns through `factor_cols_c` against S12's `factor_block_c`: pmin, pmax, contraction differ by 0.0e+00 (bit for bit). It does not test the load.
Rule 2: NOT MET. The ratio fell to 8.2e6 (below 1e11) but the contraction stays 0.9934 (needs 1e-2 or less).
Rule 3: equilibration does not do it; the dd factor was not tested (needs a new dd `StaircaseLu` in multidouble, est. 400 to 800 lines, a release and a bump).
Observation that bears on the dd factor: the two residual sequences agree to 4 digits (8.4821e-4 and 8.4817e-4, ..., 8.1001e-4 and 8.0996e-4) although the ratio of pivots dropped by 1.3e6. The sequence does not depend on the f64 factor's pivot range. That is what an error in the operator pair (the columns' J against the jet's J x) would do, not a factor too inaccurate to refine. A hypothesis, not tested: the columns are f64 entries, and a refinement with entrywise-rounded J contracts by about eps times the Skeel condition number of J, which row and column scaling do not change and a dd factor of the same f64 columns would not change either. That would need dd columns. A test that can fail, not run: factor the saved K, then refine with J x taken from the saved K in dd (no jet): if the plateau and contraction 0.993 repeat, the cause is in the factor path; if it goes to the floor, the cause is the f64 columns against the jet's dd operator.
Predictions against results:
| item | predicted (range) | result |
|---|---|---|
| columns | 14950 s (13500 to 16500) | 15014.5 s, in range |
| K size, save, load | 1.6 GiB; 40 s; 20 s | 1.346 GiB (below 1.4 to 1.9); save 1 s (below 5 to 150, page cache); load not run |
| f64 vs S12 | within 1% (P 92%) | bit for bit, met |
| f64 factor call | 12 s (5 to 60) | 10.4 s |
| eq8 call | 40 s (10 to 300) | 17.3 s |
| eq8 ratio | 1e10 (1e7 to 1e13) | 8.2e6, just below range: better than predicted |
| eq8 contraction | 0.05 (1e-4 to 1.1) | 0.9934, in range, far above the point value |
| refinement stage | 2300 s (1500 to 3500) | 2257 s and 2486 s |
| total wall | 20000 s (17500 to 24500) | 20007 s in the process, 5:33:31 |
| peak RSS | 7 GB (5 to 10) | 6.92 GB |
P(rule 2 met) 35%: not met. The ratio part was met, the contraction part was not.

### S14 registration (2026-12-11 20:33 UTC, before the run; t5's order after S13)
Question: is the S13 plateau (|r|/|b| 8.5e-4 flat, contraction 0.9934, the same for the f64 and the equilibrated factor) the f64 columns against the dd jet, or the factor path? Test `t_KD` in `s9_check.py` (new, with `Solver.matvec_cols_c`, `model_c::matvec_blocks_c`: K z in double-double from the saved blocks, summed in the order of the layout, one thread; a test-only function, no multidouble change). The saved K of S13 (`K_M256_kplan.npz`, hash-checked against the state and plan), f64 factor (equil 0), x0 = solve(b), then x += solve(b - K x) with K x in dd, up to 8 residuals (refinements 0..7, stop at |r|/|b| <= 1e-24). The jet path's numbers are S13's `K_f64` (`--kref`). Then |K dx - J_jet dx| / |J_jet dx| for dx the first correction of the K path (J dx = b minus the jet's residual along dx), and for x0 as well when under 1500 s have elapsed. Cap 1 h, 2 threads (cores 10, 11, nice 10), `--threads=2`; the AC75d counts run on cores 0 to 9.
Unit checks at M 32 (`--kdense=1`, K_M32.npz): the dd matvec against the dense dd Jacobian times x0 within 1e-11 relative (f64 entries; the entry rounding sets it); control: the largest entry of a block times (1 + 1e-6) moves K x by more than 1e-12. The K path at M 32 must reach the floor in few steps.
Reading (t5's):
1. K path reaches |r|/|b| < 1e-12 while the jet path stalls at 8e-4: the f64 columns are the cause.
2. Both stall at the same level: the cause is in the factor path.
3. Anything in between: report and wait.
Predictions (mine; 90% ranges):
| item | prediction | range |
|---|---|---|
| K path reaches 1e-12 | P 70% (reading 1) | |
| \|r0\|/\|b\| of the K path | 1e-8 | 1e-12 to 1e-3 |
| K path contraction | 1e-3 | 1e-6 to 0.5 |
| \|K dx - J dx\| / \|J dx\| (first correction) | 1e-4 | 1e-8 to 1e-1 |
| load of K | 60 s | 10 to 200 |
| one dd matvec | 8 s | 2 to 40 |
| one solve | 15 s | 5 to 60 |
| one jet residual at 2 threads | 1100 s | 600 to 1800 |
| total wall with one jet vector | 1500 s | 1000 to 2600 (cap 3600) |
| peak RSS | 6 GB | 4 to 8 |
Basis: the jet path's two factors (pivot ratios 1.05e13 and 8.2e6) gave the same residuals to 4 digits, so the factor's own error is not what the jet refinement sees: it sees the difference between K and the jet's J, which a factor of K cannot remove. If K's f64 entries carry that difference, the K path, whose operator is K itself, contracts at the factor's own backward error. P(reading 1) 70%; the 30% is a bug in the columns (an entry that differs by more than rounding) or a factor error as large as K's own rounding, which would stall both.

### S14 result (run 2026-12-11 21:20:04 to 21:47:00 UTC, exit 0 in 26:55, peak RSS 4.68 GB, 2 threads on cores 10, 11; raw `s14/`)
Code `wip/i1236` ba389ebe (7c1f0280 Rust, ba389ebe `s9_check.py`), build in `venv-s13` (47 min on 2 threads). Same K, factor and state as S13's f64 variant (pivots pmin 6.870e-5, pmax 7.232e8, ratio 1.053e13, as before). Unit checks at M 32 (`--kdense=1`): dd matvec against the dense dd Jacobian 2.5e-12 relative (f64 entry rounding times the cancellation of |J||x| against |Jx|, about 2e4 there; limit 1e-11), control (a block entry x (1 + 1e-6)) moves K x by 1.9e-7, K path reaches 2e-28 in 1 refinement: PASS.
| path | \|r\|/\|b\| after refinements 0 to 7 | contraction |
|---|---|---|
| K path (b - K x, K's f64 entries, dd sums) | 4.45e-8, 4.90e-12, 3.95e-16, 3.63e-20, 1.74e-22, 1.46e-22, 1.46e-22, 1.85e-22 | 8.8e-3 geometric mean over all 7 steps; 1.1e-4, 8.1e-5, 9.2e-5 over the first three (cuts 9.1e3, 1.2e4, 1.1e4), then flat at 1.5e-22 |
| jet path (S13 f64) | 8.48e-4, 5.63e-4, 2.47e-4, 3.36e-4, 4.64e-4, 5.72e-4, 6.85e-4, 8.10e-4 | 0.9934 |
|K dx - J_jet dx| / |J_jet dx| for dx the first correction of the K path: 1.003 (|dx| 30.4, |J dx| 2.58e-5; one jet, 747 s). The second vector (x0) was not run: 1617 s had elapsed when it would start, over the 1500 s budget set before the run.
Reading 1 is met: the K path is under 1e-12 after 2 refinements (4.9e-12 after 1) while the jet path sits at 8e-4. The f64 columns are the cause; the factor path is not. The K path's floor, 1.5e-22 (not the 1e-24 of t_K), is the dd rounding of the sums |K||x|.
What the 1.003 says: K dx and J_jet dx differ by as much as J dx itself. The bound eps |K||dx| with |K| at least pmax = 7.2e8 gives 2.4e-6 against the observed 2.6e-5, same order within a factor 10 (|K| is larger than pmax). So the difference is of the size of f64 rounding of K's entries. A solve with K therefore differs from a solve with J by O(1) in this direction: K is numerically singular at f64 entries at this M and plan. This is my reading of the numbers, not a separate test.
Predictions against results: K path reaches 1e-12: yes (P 70%). |r0|/|b| 4.4e-8 (pred 1e-8, in range). Contraction 8.8e-3 (pred 1e-3, in range; 1e-4 per step before the floor). |K dx - J dx|/|J dx| 1.003 (pred 1e-4, range 1e-8 to 1e-1): MISSED, far above. Load plus factor 53.7 s (pred 60 for load; the factor alone was not timed apart; range 10 to 200 ok). One dd matvec 3 s (pred 8, in range). One solve: under 3 s (pred 15, range 5 to 60): missed low. One jet residual 747 s (pred 1100, in range). Total 1615 s (pred 1500, in range). Peak RSS 4.68 GB (pred 6, in range). The first residual line came 13 min after the load: the rhs (a jet) and x0 took 770 s, which I had counted inside the "jet" row only once.

### S15 registration (2026-12-11 21:50 UTC, before any S15 code ran): GMRES on the jet operator, right-preconditioned by the saved f64 factor
t5's order 2026-12-11 (after S14): solve J dx = b at M 256 (kernel plan, D 3.05, lift eta 1e-4, saved K of S13, f64 factor, pivot ratio 1.05e13) by GMRES in double-double on A = J K^-1: J z is the order-1 jet (`b - jx_residual`), K^-1 is `lu_solve` (the f64 factor, solves in dd). Start x_K = the K path of S14 (b - K x refinements until |r|/|b| of K is under 1e-19). Run `s9_check.py --tests=KG`, 2 threads, nice 10, beside the counts.
Arnoldi: vectors held in dd, scaled to 2-norm |r0|, modified Gram-Schmidt twice, h in f64 from dd_dot. LS in f64 on the (k+1) x k Hessenberg. After each iteration the residual r_k = V (e1 - H y) is formed in dd (no jet) and its max norm over |b| is logged with the 2-norm ratio, with the singular values of H.
Stop rule (t5's): |r|/|b| (max norm) under 1e-12, or 10 matvecs of J z (the b jet, the r0 jet and the final check jet are not counted), or two iterations in a row that cut |r| by less than 2x. One extra jet at the end checks the true residual of the final x against the Arnoldi estimate (rule: agree to 10% of the estimate, or 1e-15 absolute in |r|/|b|); it is a check, not a matvec. Jets at 2 threads: b, r0, up to 10 matvecs, check = 13 jets, 13 x 750 s = 2.7 h at the cap (t5's "2 h" is the 10 matvecs alone). Checkpoint after each iteration in raw `s15/gm_state.npz` (vectors, H), resume with --gresume.
Bad directions: the number of singular values of the final H below 0.5 (K^-1 J has eigenvalues near 0 there).
Decision (t5's): under 1e-12 in at most 6 iterations means the M 256 solve needs no dd columns and K plus GMRES is the plan. Stalls: dd columns and dd factor, sized first. In between (7 to 10 iterations, or a stop by the 2x rule above 1e-12): report and wait.
Controls (M 32, written now): (1) planted defect: factor a K whose block entries are changed by a rank-one defect (the largest entry of a middle block times 2), so that the jet refinement against this factor does NOT go to 1e-12 within 6 refinements (stalls or diverges: this is the case GMRES is for), and GMRES reaches 1e-12 within 6 iterations; (2) the GMRES solution agrees with the dense dd solve of the dense dd Jacobian to 1e-20 relative (max norm); (3) `--gmut=1` flips the sign of one block's component in the matvec used by Arnoldi: the final jet check must then disagree with the estimate (the control fires: the verification rule fails).
Forecasts:
| item | forecast | range |
|---|---|---|
| \|r0\|/\|b\| (jet residual of x_K) | 1e-3 | 1e-5 to 1e-1 |
| iterations to 1e-12 | 6 | 3 to 10 |
| P(1e-12 within 10 matvecs) | 70% | |
| P(within 6, the decision rule's yes) | 50% | |
| bad directions (singular values of H under 0.5) | 3 | 1 to 8 |
| smallest singular value of H at the end | 1e-2 | 1e-6 to 0.3 |
| cut per iteration after the bad directions are removed | 1e-4 (the K path's rate) | 1e-2 to 1e-8 |
| Arnoldi estimate vs final jet check | agree within 10% | P 85% |
| one jet at 2 threads | 750 s | 600 to 1100 |
| one lu_solve | 3 s | 1 to 15 |
| total wall to the stop (6 iterations) | 6800 s | 4000 to 10000 |
| peak RSS | 5.5 GB | 4.5 to 7 |
| M 32 controls: 1 fires (refinement fails to reach 1e-12), 2 holds, 3 fires | all three | P 80% |

### S15 M 32 controls (21:55 to 21:59 UTC, code `wip/i1236` 366f4974, raw `s15/m32/`)
Run before the M 256 start (21:59:54 UTC). (1) Defect (largest entry of a middle block x 2): the refinement against the defective factor reaches only 1.4e-3 after 6 steps (halves per step), GMRES reaches 2.1e-17 in 2 matvecs, true jet residual 1.4e-17: PASSES as registered. The Hessenberg's smallest singular value is 0.507 (the defect's eigenvalue 1/2), so the registered count "below 0.5" misses it; the log now also gives the count below 0.9 (1 here). (2) dense check: |x_GMRES - x_dense|/|x| = 1.5e-16 against the registered 1e-20: FAILS as registered. The rule was wrong: the run stops at 1e-12 (it went on to 2e-17), so x can match the dense solve only to the residual times the conditioning (pivot ratio 1.6e3 here: 2.1e-17 x 1.6e3 = 3.4e-14, observed 1.5e-16 inside it). Rule left as registered and failed; no replacement rule is applied to it. (3) gmut (first eighth of the matvec sign-flipped): the jet check disagrees with the estimate (1.26e-13 against 9.70e-14, 30%), so the control fires but weakly, because the mutation touches a part of the problem that barely couples. (2) was not rerun.

### S15 result (run 2026-12-11 21:59:54 to 22:59:57 UTC, exit 0, 1:00:01 wall, peak RSS 4.71 GB, 2 threads, raw `s15/`, code `wip/i1236` 366f4974)
Stopped by the registered rule "two iterations in a row that cut |r| by less than 2x" after 2 matvecs, at |r|/|b| 2.5e-4. Not under 1e-12: by t5's rule this is a stall.
| step | max-norm \|r\|/\|b\| | 2-norm | cut | H singular values (smallest) |
|---|---|---|---|---|
| start (K path x, 4 refinements to 3.6e-20 against K) | 8.48e-4 | 3.9e-4 | | |
| iteration 1 | 4.38e-4 | 2.24e-4 | 1.94x | 1.10 |
| iteration 2 | 2.48e-4 | 1.16e-4 | 1.77x | 0.73, 1.30 |
The jet residual of the K-path solution, 8.482e-4, is the same to 4 digits as the first jet refinement's in S13 (8.48e-4): K x_K = b to 1e-20, yet |b - J x_K|/|b| is 8.5e-4, so |(K - J) x_K| is that large. True jet residual of the final x 2.481e-4 = the estimate (agree). The Hessenberg's first columns are [0.904, 0.632] and [0.005, 0.897, 0.442]; its Ritz values are 0.955 and 0.846. J K^-1 has no direction near 0 (no low-rank defect seen): its Krylov steps cut by about 1.8x, which would take about 30 iterations to 1e-12 if the rate held (extrapolation, untested, rate could change). Bad directions (singular values under 0.5): 0; under 0.9: 1.
Forecasts against results: |r0|/|b| 8.5e-4 (1e-3, hit). Iterations to 1e-12: stalled at 2 (forecast 6, range 3 to 10): MISSED. P(within 6) was 50%, P(within 10) 70%. Bad directions 0 (forecast 3, range 1 to 8): MISSED. Smallest singular value 0.73 (forecast 1e-2): MISSED. Cut after the bad directions are removed 1.8x (forecast 1e-4): MISSED. Estimate vs jet check: agree (hit). Jet 671, 702, 707 s (forecast 750, hit). lu_solve 0.4 s (forecast 3, range 1 to 15: missed low). Wall 3600 s (forecast 6800, range 4000 to 10000, ended early by the stop rule). RSS 4.71 GB (forecast 5.5, range 4.5 to 7, hit). M 32 controls: 1 and 3 as forecast (3 weak), 2 failed (rule wrong, see above): forecast "all three" missed.
Decision (t5's): GMRES stalled, so dd columns and a dd factor are next, sized first. The run is resumable (`--gresume`, state in `s15/gm_state.npz`), 12 min per further matvec; not continued, over the stop rule.

### S16 sizing: dd columns and dd factor at M 256, D 3.05 (desk work, 2026-12-11 23:10 UTC, t5's order after S15)
No run. Nothing below is measured at M 256; each figure says what it is scaled from.

Corrected dense-compare rule (registered 2026-12-11 23:10 UTC, before any S16 run; replaces the S15 1e-20 rule, which stopped at 1e-12 and was left failed as registered). For a staircase solve x_a and a dense solve x_d of the same b at M 32 (or M 48), with residuals r_a, r_d and kappa = |K|_1 |K^-1|_1 from the dense inverse:
- PASS if |x_a - x_d|/|x| <= 10 x kappa x max(|r_a|, |r_d|)/|b|.
- S15's numbers under it: 10 x 1.6e3 x 2.1e-17 = 3.4e-13; observed 1.5e-16: pass.
- Control that must fail: `--gdefect=1` (a middle block's largest entry x2) must break it by more than 100x the bound.

Can the dd columns come from the jet operator? No. A column of the jet operator is one jet (about 270 s at 8 threads, 700 s at 2); 45058 columns is 1.2e7 s. The dd columns come from the same exact-Jacobian code as the f64 ones, with dd lanes: `Shooting::jac_column::<Double>` (one dd tangent per column) or `jacobian_tangents::<Double, Dun<N>>` (N tangents per evaluation, as the octo-double columns use `Oun<2>`). Lifting the f64 K gives K_hi only, which is S13's matrix. So lifting is not an option and the cheaper route is the dd lanes.

What does not exist (code, so t5's call):
1. dd staircase blocks: `staircase_blocks_c` is f64-only (`T::TAN_F64`). The dd path `jacobian_c` is dense: 45058^2 x 16 B = 32.5 GB, over the 20 GB cap. The dd columns must be written straight into the staircase blocks.
2. A dd staircase LU. `StaircaseLu` (multidouble 7.3.0) factors f64 steps only. The solve is already dd.

| Item | Estimate | Scaled from |
|---|---|---|
| dd columns, 8 threads | 12 to 16 h (43500 to 55500 s), range 11 to 22 h | S13 f64 columns 15014.5 s x dd/f64 ratio 2.9 (M 96: dense dd Jacobian 362 s over staircase columns 124 s) to 3.7 (M 32: 8.2 s over 2.2 s). The f64 columns' exponent in n rose with M (2.5, 3.14, at least 3.9), so the ratio may not hold at M 256: that is the upper range. `Dun<N>` tangents may cut it by about 1/1.4 (the octo-double figure). |
| dd factor | 5 to 30 min | f64 factor 10.4 s x 30 to 170 for dd flops (22 steps of ld ~4096, np ~2048, nrc ~2048: ~7.6e11 f64 flops). Unmeasured; no dd factor exists. |
| one dd solve | 2 to 10 x the f64 factor's solve | M 32: f64 factor solve 3 ms against dd 10 ms. |
| peak RSS | 8 to 12 GB | S13 peak 6.92 GB with 1.446 GB of f64 blocks; dd blocks 2.9 GB, the dd factor another 2.9 GB, the f64 K_hi not needed. |
| disk, saved columns | 2.9 GB (K_hi + K_lo, local, outside the raw repo) | 2 x 1.446 GB |
| total | 12.5 to 17 h at 8 threads, RSS under 20 GB | columns dominate |

Verdict on the start rule (under 20 h and 20 GB): the memory is under 20 GB. The time central value (14 h) is under 20 h but its upper range (22 h) is not. The start rule also needs the two code items above, which are not written. I do not start; I wait for t5's word on the code and the time.

Forecasts (the dd stage, jet residual |r|/|b| of x from the dd factor, `--tol` 1e-12 as S15's decision rule):
- Why: S14 measured the f64 mismatch |K dx - J dx|/|J dx| = 1.003 at entry rounding 1.1e-16, so about 8.5e12 amplifies an entry error into the jet residual. Entry error of dd columns: 4.9e-32 rounding, up to 1e-28 after the Taylor steps.
- After the dd factor's first solve: 1e-17 (range 1e-21 to 1e-13).
- After 3 refinements: 1e-17 (range 1e-21 to 1e-13). It does not fall below the first solve's value by much: refinement removes the factor's error (f64 factor contraction 9e-5 per step in S14; dd factor about 4e-20), not the columns' error.
- Chance the jet residual passes 1e-12 after the first solve: 85%.

Stop rule. t5's rule is: stop if the first dd refinement does not cut |r|/|b| by 10x. The forecast above conflicts with it: if the first solve already reaches the columns' floor, the refinement cannot cut 10x and the rule fires although the stage worked. Registered form, which keeps t5's rule where it can mean something: (a) if |r|/|b| after the first solve is at or below 1e-12, the stage is met, and refinements are logged but not ruled on; (b) if it is above 1e-12 and the first refinement cuts it by less than 10x, stop.

Control that must fail (t5's): the saved f64 factor in place of the dd one, against the dd operator. It must keep the plateau: |r|/|b| 8.5e-4 (range 3e-4 to 2e-3) after three refinements and a contraction above 0.9. If it falls below 1e-6, the dd factor is not the cause and the stage's reading is void.
Second control: the dd factor with one column block's K_lo zeroed (so its f64 part only) must return to the plateau (above 1e-6).

P3 at D 3.1 stays queued behind this stage, as ordered. Not started.

### S16 correction and step 1 estimates (2026-12-11 23:08 UTC by `date -u`)
Correction: the S16 sizing entry above is headed 23:10 UTC and its post says 23:12 UTC. Both times were written before reading the clock. `date -u` read 23:04:23 at the start of the sizing and 23:06:45 after the code reading, so the entry was written at about 23:05 and the post made at about 23:06 UTC. This entry's own time is from `date -u` (23:07:26 when the text was composed).

t5's order (S16 accepted; the rule, the two controls and the dense-compare rule stand; code approved). Step 1, the estimates, in hours of my work, each stopped and reported if passed by 2x:

| Piece | Where | Lines | Hours (range) |
|---|---|---|---|
| `lu_rect_dd`: the rectangular partial-pivoting LU of a dd matrix in hi/lo planes, from `DDLu::factor_blocked_on` the way `lu_rect_f64` came from `factor_f64` | multidouble | 150-250 | 3 (2-5) |
| `StaircaseLuDd`: factor over dd steps (fill writes both planes), dd `solve`, `bytes`, `pivot_range`, the `Pivot` and `Link` controls and a new `Lo` control (drops the lo plane) | multidouble | 250-350 | 2.5 (2-4) |
| unit test against a dense dd solve (`DDLu`) on a staircase fixture, the mutations, doc | multidouble | 150 | 1.5 (1-2.5) |
| PR and CI | multidouble | | 0.5 |
| multidouble subtotal | | | 7.5 (5.5-12) |
| `staircase_blocks_dd` (dd columns by `Shooting::jac_column::<Double>`, one dd tangent per column, written into the blocks of `StairLayout`), dd `matvec_blocks`, `equilibrate`, `factor_blocks_dd`, the Python bindings | hp, wip/i1236 | 300 | 3 (2-5) |
| s9_check test `KD2` (M 32: dd blocks against the dense dd Jacobian entry by entry, dd staircase solve against the dense dd solve under the dense-compare rule, mutations `--gdefect=1` and the `Lo` control) | hp | 150 | 1.5 (1-2.5) |
| hp subtotal | | | 4.5 (3-7.5) |
| total, my hours | | | 12 (8.5-19.5) |

Not in the total: t5's review, merge and release of the multidouble PR, and the hp rebuild after the bump (the S14 build took 47 min with 2 jobs). Until the release, hp builds against a git dependency on the PR branch for the M 32 check only; the M 256 run uses the released version.

Where the step 2 gate sits, and one change I ask t5 to approve: the M 256 columns do not need the dd LU, only the dd blocks. If the hp blocks pass their M 32 entry check (dd blocks against `jacobian_c`, entry by entry, with a mutation) before the multidouble release, I can start the 12-16 h column run then, and the dd factor is applied afterwards to the saved blocks (2.9 GB). That saves the review wait from the critical path. I start the columns only on t5's word, as ordered (after the dd LU passes at M 32).

### S16 step 2a: the dd staircase blocks (registered 2026-12-11 23:11 UTC by `date -u`, before any run)
Code (hp, wip/i1236): `model_c::staircase_block_dd` (block b of the matrix of `staircase_blocks_c` in double-double, one dd tangent per column by `Shooting::jac_column::<Double>`, the evaluation that the dense `jacobian_c` uses), `matvec_blocks_dd`, `stair_map_c` (where each block entry sits in the dense matrix), the Python `block_dd_c`, `matvec_dd_c`, `stair_map_c`, and the test `t_DB` of `s9_check.py` (`--tests=DB`). Projected rows are refused (none exist without kfreeze).

M 32 entry check (`--tests=DB --kdense=1`), the gate for the M 256 column run (t5, 2026-12-11):
- Every block entry against the dense dd Jacobian: PASS if max |block - dense| <= 1e-30 max|J|, every slot that must be zero (copies of the globals in a block's first group, row slots of b > 0 without a system row) is zero, and no dense entry lies outside the blocks.
- Prediction: the same evaluation and the same additions, so the entries are bit-identical: max difference 0 (90%); if not 0, below 1e-31 max|J| (95%). Zero slots 0, dense entries in no block 0 (95%).
- Controls that must fail, each on the middle block's largest entry: the lo part x (1 + 1e-22), and the hi part's sign flipped. Each must give a max difference above 100 x the bound (1e-28 max|J|). Prediction: about 1e-22 times the entry for the first, twice the entry for the second; both pass the control rule if that entry is above 1e-6 max|J| (95%).
- Cost at M 32: blocks 8 to 20 s (the dense dd Jacobian took 8.2 s), the whole test under 3 min, peak RSS under 3 GB.

M 256 column run (starts on the M 32 pass, t5's word of 2026-12-11; cap 24 h):
- Forecasts, from S13's f64 columns (15014.5 s, 8 threads) times the dd/f64 ratio 2.9 (M 96) to 3.7 (M 32), and the column time's exponent rising with M: total 12 to 16 h (43500 to 55500 s), range 11 to 22 h; per block 2000 to 2500 s (22 blocks, the first and last blocks smaller).
- Peak RSS 1 to 4 GB, central 2 GB (the blocks are saved as they end and not kept; one block is 2 x 67 MB of columns plus a 134 MB buffer, the solver and the state about 1 GB).
- Disk 2.95 GB in 22 files `dd_block_BB.npz` of about 134 MB (the hi and the lo plane, each 2050 rows by 4100 columns of doubles), local, outside the raw repo; the K file stays local.
- Cap 24 h wall at 8 threads (`taskset -c 0-7` after the AC75d counts end, nice 10); the run resumes from the saved blocks after any kill. Stop and report at 18 h with fewer than 15 blocks done (the rate then misses the cap) or if the per-block time passes 2x the forecast (5000 s).
- Check on the run's output (no dense matrix exists at M 256): each saved block's hi plane against the same block of the f64 K file (`K_M256_kplan.npz`), PASS if max |hi - K| <= 1e-9 max|K block| (the f64 tangents accumulate rounding; expected 1e-14 to 1e-12). Mutation that must fail: the K file's block with its largest entry x (1 + 1e-6) (a difference 1e-6 of that entry, above the bound when that entry is the block maximum).

### S16 step 2a result: M 32 entry check (graded 2026-12-11 23:47 UTC by `date -u`; hp at wip/i1236 7c8c4e24)
`s9_check.py --M=32 --tests=DB --kdense=1 --eta=1e-4`, 2 threads, 71 s wall, peak RSS 0.34 GB, log `s16/m32/s16_M32_DB.log`.
| item | rule | prediction | result |
|---|---|---|---|
| max abs(block - dense) over 1251076 entries | <= 2.36e-30 (1e-30 max abs J) | 0 (90%) | 0 (bit-identical): PASS |
| zero slots in the blocks | 0 | 0 | 0: PASS |
| dense entries in no block | 0 | 0 | 0: PASS |
| control: lo of the middle block's largest entry x (1 + 1e-22) | difference > 2.36e-28 | about 1e-22 x entry | 1.34e-22: fires |
| control: hi sign flipped | difference > 2.36e-28 | twice the entry | 2.68: fires |
Block times at M 32: 1.3 to 6.3 s (predicted 8 to 20 s; faster, two threads). The M 256 forecasts above stand (they came from the f64 columns' time, not from this).

### S16 step 2a: M 256 column run started (2026-12-11 23:57 UTC by `date -u`, hp wip/i1236 7c8c4e24)
`~/Source/i1236-dh370-work/run_s16.sh dd1 86400`: one process, 8 threads on cores 0,3-9 (cores 1 and 2 hold the last two AC75d boxes), nice 10, cap 24 h (to 2026-12-12 23:57 UTC). Blocks go to `~/Source/i1236-dh370-work/s16dd256/dd_block_BB.npz` (local); log, time and stamps in `s16/m256/`. Stop rules as above (18 h with fewer than 15 blocks done; a block over 5000 s).

### S16 step 2a: M 256 column run stopped on the 5000 s block rule (2026-12-12 07:20 UTC by `date -u`)
Blocks 0-9 are saved; I killed the process (pid 3042496) at 07:19:59 by number. The run had passed the rule long before: block 7 took 20145 s (ended 06:38:03).
My waiter watched for block 9 only, so I did not see block 6-7 slow down; the stop came about 5 h after block 7 passed 5000 s. This is my miss, not a decision.
| block | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| seconds | 120 | 57 | 84 | 174 | 325 | 742 | 2395 | 20145 | 1508 | 949 |
| max abs entry | 1.0 | 1.4 | 1.4 | 4.2 | 5.9 | 7.9 | 9.1 | 8.8e8 | 7.5 | 1.8 |
Forecast was 2000-2500 s per block (range 11-22 h in all), so the forecast did not hold: the per-block time is far from uniform. Elapsed 26499 s (7.4 h) for 10 of 22 blocks, 0 to 20145 s per block.
Cause not known. Facts: the 8 worker threads ran at 99% CPU the whole time (not contention, not a spin wait); three gdb samples of one worker show `taylor_coeffs_c` / `dmat_apply` / `ccs` in the Avx2 backend under `taylor_path` (real work); no subnormal entry in any saved block (smallest hi 3e-19..., lo 1e-36...), so not denormal assists; block 7 holds the only huge entries (8.8e8), so the adaptive Taylor step count probably depends on the state. Not tested.
Not run yet: the hi-plane check against `s13/K_M256_kplan.npz` (script `~/Source/i1236-dh370-work/s16_check_k.py`, mutation largest K entry x (1 + 1e-6)).
The earlier hc line "about 20x faster than forecast" was wrong (it came from blocks 0-3).

### S16 step 2a: why block 7 took 20145 s (2026-12-12, from the plan and the logged times; post 7647357782)
Block b walks plan segment b-1 at the fixed order kt = 36. dd columns cost 23.8 s per Taylor step (8 threads), flat from 2 to 850 steps (blocks 1-9: 1107 steps, 26379 s). Block 7 = segment [0.01, 0.02] with 850 of the 1557 plan steps (h to 4.7e-6 at x 0.0149); step rule is absolute in the coefficients (e_36 1e132 to 1e160), so a near-singular point there is inferred, not measured.
Prediction for the restart: blocks 10-20 have 450 steps, 450 x 23.9 s = 10755 s (3.0 h), plus block 21 (series). Not measured: one column in block 6 and 7, W and V along block 7 (no entry point in hp).

### S16 step 2a: restart from the saved blocks 0-9 (2026-12-12 07:35:01 UTC by `date -u`; t5's order: stop a block past 1.5 x its plan steps x 24 s, the run at 14 h)
Written before the restart. Block b walks plan segment b-1 (plan steps below); forecast = steps x 23.9 s (blocks 1-9 measured 23.8 s per step on 8 threads, boxes off). Pass rule per block: time within 0.9-1.1 x forecast. Total blocks 10-20 forecast 10755 s (2.99 h) with block 21 (series) 120-600 s; the AC75d low-ell boxes run on cpus 1,2,10,11 beside it (SMT siblings of the run's 7,8,4,5), so s per step may rise: I stop the boxes if a block's s per step exceeds 26.1 (10% over 23.7), t5's 10% rule.
| block | plan steps | forecast s (x 23.9) | stop at s (x 1.5) |
|---|---|---|---|
| 10 | 33 | 789 | 1188 |
| 11 | 29 | 693 | 1044 |
| 12 | 24 | 574 | 864 |
| 13 | 29 | 693 | 1044 |
| 14 | 29 | 693 | 1044 |
| 15 | 33 | 789 | 1188 |
| 16 | 41 | 980 | 1476 |
| 17 | 50 | 1195 | 1800 |
| 18 | 73 | 1745 | 2628 |
| 19 | 59 | 1410 | 2124 |
| 20 | 50 | 1195 | 1800 |
| 21 (series, right end) | 0 | 120-600 (block 0's series took 120 s) | 1500 |
| 10-20 sum | 450 | 10755 (2.99 h) | |
Run cap: 14 h counted as compute time of the whole run: 26499 s done, so the restart's timeout is 23900 s (6.6 h). The stop rule is watched by `s16_watch.py` (logs and writes ALERT; I stop the run by pid). Block 10's limit adds 120 s for the start-up.

Block 10 (restart dd2): 925.5 s for 33 steps = 28.0 s per step against the forecast 23.9 (+17%; pass rule 0.9-1.1: FAIL). The AC75d low-ell boxes ran on 4 SMT siblings beside it. t5's 10% rule: I stopped the boxes at 07:51 UTC by pid (4 in flight killed, no .exit; the other 165 of 204 boxes done). Blocks 1-5 of the first run (28.5, 28.0, 29.0, 27.1, 25.6 s per step) had also run beside boxes and the multidouble build; blocks 6-9 ran alone at 23.6-23.7. Prediction for block 11 on: 23.7 s per step (alone).

### S16 step 2a: result of the restart (finished 2026-12-12 10:51:17 UTC by `date -u`)
All 22 dd blocks saved (`s16dd256`, 2.7 GB, local only). Restart ran 11769 s (blocks 10-21); with the first run's 26499 s the whole run took 38268 s = 10.6 h, under the 14 h cap. No block passed its 1.5 x stop limit; no ALERT. `s16_check_k.py` on all 22 blocks: PASS (hi plane vs the f64 K file, rule 1e-9 of max|K|; worst 7.8e-11 at block 20, block 7 6.9e-12; the mutation of K's largest entry by 1e-6 fires on every block); `check_k_blocks0-21.json`. The lo plane is at the 1e-16 level of max|K| in every block, as a dd block should be.
Forecasts scored (pass = 0.9-1.1 x forecast):
| block | plan steps | forecast s | actual s | ratio | s per step | rule |
|---|---|---|---|---|---|---|
| 10 | 33 | 789 | 926 | 1.17 | 28.0 | FAIL (boxes beside it) |
| 11 | 29 | 693 | 691 | 1.00 | 23.8 | pass |
| 12 | 24 | 574 | 559 | 0.97 | 23.3 | pass |
| 13 | 29 | 693 | 674 | 0.97 | 23.2 | pass |
| 14 | 29 | 693 | 673 | 0.97 | 23.2 | pass |
| 15 | 33 | 789 | 768 | 0.97 | 23.3 | pass |
| 16 | 41 | 980 | 956 | 0.98 | 23.3 | pass |
| 17 | 50 | 1195 | 1164 | 0.97 | 23.3 | pass |
| 18 | 73 | 1745 | 1698 | 0.97 | 23.3 | pass |
| 19 | 59 | 1410 | 1371 | 0.97 | 23.2 | pass |
| 20 | 50 | 1195 | 1156 | 0.97 | 23.1 | pass |
| 21 (series) | 0 | 120-600 | 1134 | 1.9 x the top | | FAIL |
| 10-20 | 450 | 10755 | 10635 | 0.99 | 23.6 | pass |
Block 10 is the only one that ran beside the AC75d boxes. Blocks 11-20 ran alone at 23.1-23.8 s per step, 3% under the 23.9 forecast. Block 21's forecast came from block 0's series (120 s) and was wrong by 1.9 x the top of its range; the cause is not measured (the right-end series is not a plan segment, so the per-step rule does not cover it).
