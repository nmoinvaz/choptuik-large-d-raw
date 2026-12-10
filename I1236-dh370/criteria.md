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
