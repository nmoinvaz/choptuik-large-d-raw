# I1116-mac: l = 1 eigenvalues by global Chebyshev-Fourier collocation, design toys and checks (#1116)

Machine: Nathan's Mac (the coordinator's machine, shared; light work only). Subagent of t5.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1116

Code: branch `wip/i1116-coll` of choptuik-large-d, `solver/matter/ell_coll*.py`; design note `matter/ELL_COLL.md`.

## toy/ (2026-11-28 21:0x-21:29 UTC): flat background, the (p, m, psi) block of one harmonic

`toylib.py` builds the multiplied equations x(x-1)p' + s x p = ..., x(x+1)m' + s x m = ..., x psi' = (p+m)/2 on
Chebyshev-Lobatto points of [0, 1], with psi's x = 0 row replaced by K: (p - m)'(0) = 0. The planted spectrum of the
flat problem is lambda = -(l + j), j = 0, 1, 2, ... (homogeneous polynomial solutions of the wave equation).

- `flat_k.py` (log `plain_runs.log`): plain collocation, the horizon handled by its collocated row only. For
  non-integer n it recovers none of -1 ... -5 (errors 0.08 to 7) and the box holds spurious eigenvalues; at n = 14.3,
  sigma_min / sigma_max of A - lam B is about 1e-18 at the non-eigenvalue lam = -0.5. Reason: the horizon's second
  solution p ~ u^mu, u = 1 - x, mu = n/2 - 1 - s (flat), is bounded and C^floor(Re mu), so polynomials approximate it
  and the regularity condition is lost.
- `toy_taylor3.py` (log `taylor_runs.log`): Chebyshev on [0, 1 - uL] and an analytic Taylor element on [1 - uL, 1]
  (the regular horizon series to order K, scaled coefficients, continuity at 1 - uL). n = 14.3, uL 0.2, K 40:
  errors 1e-13 to 1e-7 at -1 ... -5; n = 21.3, uL 0.2: 4e-13 to 3e-6. With uL 0.05 at n = 21.3 it fails (0.07 to 0.4):
  the condition that separates the two horizon solutions has strength about uL^(Re mu).
- `flat_rows.py` (log `flat_rows.log`): the same toy at n = 4 with six choices of the x = 0 and x = 1 rows. Scheme
  `all` (every row collocated, no K row) is singular at every lam (sigma_min / sigma_max 4e-20 to 6e-19).

## diag/ (2026-11-28 21:3x UTC): measurements of the three states that set the design

Inputs (raw main, blobs by `git hash-object --no-filters`): k_c 31 `I1025-mac/out/sol_l1kc31r1025_D10.5000.npy`
f07a8984 (record `l1kc31r1025.jsonl` e5a87ec5); K35 `I1101-mac-weakdir/B/sol_l1kc55k035m_D16.0000.npy` 9a05efa5
(record 9dfe0d9f); R0 `I1101-dh170/in/sol_l1kc127k070w2_D23.0000.npy` 90d3e655 (record d1a3a641).

- `hradius.py` (log `hradius.log`): the background's horizon series (DSSEll.ssh_series, 60 orders) and
  |c_k|^(-1/k): radius about 0.25 (k_c 31, D 10.5), 0.17 (k_c 55, D 16), 0.09 (k_c 127, D 23).
- `hsing.py` (log `hsing_d23.log`): at D 23 the coefficients' signs run + + - - with period 4 in k at every tau:
  the nearest singularities are at u = +-i R.
- `phase.py` (log `phase.log`): k_c omega int_0^1 dx / (x + c_mean): 26, 41 and 80 wavelengths of the top harmonic.

## planted/ (2026-11-28 21:5x UTC): `ell_coll.py planted`, code e8be7d60 (planted unchanged since 6eb3ba68 apart from the regularity bar)

Flat background through the same assembly, k_c 7, E 8, P 12, u_L 0.6, K 120. Bars (matter/ELL_COLL.md section 5.1):
every planted -(1 + j) -+ i omega (j = 0 .. 4) within 1e-8, nothing else in the box, and sigma_min / sigma_max of
A - lam B >= 1e-10 at three non-eigenvalues. The regularity bar was added after `noK` passed the eigenvalue bar at
n = 14.3 (its pencil is singular, sigma_min / sigma_max 5e-18), before any run on a real state.

| n | mutate | max error | extra in box | min regularity | exit |
|---|---|---|---|---|---|
| 14.3 | none | 5.1e-12 | 0 | 4.3e-7 | 0 |
| 14.3 | plain | 4.1 | 34 | 2.0e-15 | 1 |
| 14.3 | noK | 9.7e-13 | 0 | 5.2e-18 | 1 |
| 21.3 | none | 2.5e-9 | 0 | 3.1e-7 | 0 |
| 21.3 | plain | 3.7 | 40 | 2.5e-17 | 1 |
| 21.3 | noK | 5.2 | 40 | 1.1e-18 | 1 |

## check/ (2026-11-28 22:0x UTC): the k_c 31 state (f07a8984), E 8, P 10 (81 points), u_L 0.12, K 50

- `check_kc31_E8P10_none.log` (code 05e9b721): the analytic linearization against complex steps (h 1e-20) of the
  nonlinear residual, per row family: worst 1.0e-14, bar 1e-8, PASS. `check_kc31_E8P10_lin.log`: the control (one
  coefficient times 1 + 1e-6) gives 8.8e-7, FAIL, as it must.
- `resolve_kc31_E8P10.log` (code 7d6505a5 without the shift-LU change): Newton on this discretization's own
  background from the state: max|R| 5.4e-4, 4.8e-5, 1.5e-10, 1.1e-12; Delta 0.9817534210 -> 0.9817640740 (+1.07e-5);
  lam_1 2.8729458556 (the state's background at the same mesh: 2.8730068994); translation mode -4.1e-7. At 81 points
  the mesh is coarse (the state's background residual there is 5e-4), so these are not converged values.

## smoke/ (2026-11-28 22:2x UTC): the condensed path at k_c 127 on R0 (90d3e655), code 557a563b

`kc127_E2P12.log`: E 2, P 12 (25 points), u_L 0.06, K 100, sigma 0.08, 1 thread. A test of the code path and of the
memory model only: 25 points cannot resolve the top harmonic's 80 wavelengths, and the spectrum shows it (nothing
near 0.08, no translation mode). LU 1.01e8 nonzeros (10 b^2 per point), horizon map 0.18 GB, peak RSS 4.1 GB,
147 s.

## diag/deltasplit (2026-11-28 22:4x UTC, code d014d258): why the re-solved background's Delta moves by 1e-5

`deltasplit.py` (log `deltasplit_kc31_E12.log`, k_c 31 state, E 12, P 12, 145 points): the first Newton step's
Delta change, -(J^-T e_Delta) . R, split by row family. Predicted +1.002e-5 (the step gives +1.0e-5). Of it, +7.3e-6
comes from p's continuity row at x_T and +2.3e-6 from those of psi, m and a, where the state's residual is only 3e-11
and 3e-12 but the weights |dDelta/dR| reach 4.5e5 (sum of all weights 1.1e7). That is the weak selection of Delta
(matter/ELL.md section 6: |dDelta/dF| = 1.4e6 near D 10): a 1e-11 mismatch between the state's horizon series and its
RK continuation moves Delta by 1e-5. Two valid discretizations give backgrounds that differ along the weak valley by
about 1e7 times their residual difference; lambda_1 follows (about -5.7 per unit Delta in the 81-point test).

## diag/harm_nodes (2026-11-28 23:1x UTC): the states' harmonic spectra at the centre and the nodes

`harm_nodes.py` (log `harm_nodes.log`): |c_k| / max |c| of p and psi (and the centre datum q) at the centre and the
nodes 0.02, 0.1, 0.3, 0.6, 0.9 for the k_c 31, K35 (k_c 55) and R0 (k_c 127) states. Near the centre the k_c 55 and
k_c 127 backgrounds carry large high harmonics (centre q: k 21 at 0.2 and 0.3, k_c at 8e-4 and 9e-4), decaying to
1e-10 or below by x = 0.3; at k_c 31 the top harmonic is 1e-5 at the centre.

## diag/series_vs_rk (2026-11-29 00:1x UTC): how far K35's float64 horizon series can be trusted

`series_vs_rk.py l1kc55k035m.jsonl sol_l1kc55k035m_D16.0000.npy 16.0` (log `series_vs_rk_k35.log`): DSSEll's horizon
series (K terms) summed at u against RK4 from the series at u0 = 0.04 (4 times the frozen step density). Agreement
to 5e-12 at u 0.10 for K >= 80, but 6.8e-9 at u 0.12 for K 80 and 110 alike, and worse beyond: the float64 series
is good to u about 0.10 at D 16. The horizon element's u_L 0.12 run (lambda_1 3.1e-4 above u_L 0.10's) used it.

## diag/hnewton_test, rk_refine (2026-11-29 00:1x UTC, code c958782b): the horizon series by this code's Newton

- `hnewton_test.py` (log `hnewton_test_k35.log`): the background's horizon series rebuilt from its order-0 data by
  Newton on the nonlinear horizon rows (3-5 steps to 5e-14). In u it matches DSSEll's series to 1e-12 at order 1 and
  drifts at high order (7e-7 relative at order 5, 2% at order 20; the two recursions truncate in tau differently);
  both sum at u 0.10 to within 3e-12 of RK. In the mapped variable zeta (R_m 0.15) the sum at U against RK is 2.6e-12
  (U 0.10), 2.7e-8 (0.14), 2.8e-7 (0.18), 2.0e-6 (0.22), with last terms 1e-15 to 1e-20.
- `rk_refine.py`: the RK background from u0 = 0.04 at 2, 4 and 16 times the frozen step density agrees to 1e-14 at
  u 0.14 to 0.22, so RK is converged; DSSEll's 110-term u-series diverges beyond u about 0.15 (4.5e3 off at 0.18).

## diag/series_vs_rk_r0 (2026-11-29 01:1x UTC): R0's horizon series at D 23

`series_vs_rk_d23.py l1kc127k070w2.jsonl sol_l1kc127k070w2_D23.0000.npy 23.0` (log `series_vs_rk_r0.log`): R0's
horizon series agrees with its RK continuation to 1e-11 to u 0.06 (K 60) and 5.6e-11 at u 0.07 (K 100), then 3.6e-5
at 0.08 (the radius is about 0.087). So a horizon element on R0's background reaches u_L 0.07 at most, a strength of
0.07^9.6, about 8e-12.
