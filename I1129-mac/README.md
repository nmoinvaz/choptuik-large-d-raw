# I1129-mac: factored form S in hp (centre series to the join, Moebius A_0 horizon), checks and planted truth

Machine: the coordinator's Mac (Apple silicon, macOS 27), session t5d.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1129

Code: branch `wip/i1129-factored` of choptuik-large-d (`hp/factored_check.py`, `hp/factored_solve.py`), hpkernel
built from that branch (multidouble release/5.1, multishoot 4.1.0). Each log names the kernel's path and crates.

States read (all from this repository, matched by blob hash):
- `I1098-mm5/ladder/D20000/tail_nk/k/kstar/release_ls_h15_D20000.0000.npz` (D 2e4, kstar 15, bound_after 6.136e-20)
- `I1098-mac-a/ladder_records/D1000/release_ls_h31_D1000.0000.npz` (D 1e3)
- `I1088-mac-a/form_s/ks_scan/D10000_converged_step.npz` (D 1e4, M 32, kfreeze 3, held 5-13; cost only)
- `I1098-win2/ladder/D100000/guess/guess_D100000.0000.npz` (D 1e5 guess, M 32; cost only)

Kernel: the first build (10:01-10:42 UTC, commit 749a7ef0) refused one node (`check/D20000_kc120_centre.log`,
"need at least two nodes"); every later log is the build of 8fbf3d5b (10:44-11:21 UTC), installed in a fresh site
directory, multidouble at git 09f1118 (release/5.1), multishoot 4.1.0, multisolver 0.2.2 (Cargo.lock).

Files are listed below as they are added.

## Criteria, written before the runs (2026-11-30 10:18 UTC)

- `factored_check.py` (step 1): mpmath's rows E1, E3, E4, E5 at 0.25, 0.5, 0.75 x_l at most 1e-70 of their largest
  term; mpmath's truncation (order kc against kc + 40) at most 1e-62; the kernel's centre series and A_0 at x_l
  against mpmath at most 1e-60. Controls that must FAIL: double-double 2 pi, FS_MUT_FLUX, `--mutate=e4`.
- `factored_solve.py` (step 2, planted truth at D 2e4): from the state with Delta moved by 1e-10, the factored
  octo-double Newton stops converged or at its floor, its own bound gain max |F| is at most 6.136e-22, and
  |Delta - Delta_ref| <= 6.136e-20 (kstar.json's bound_after). Run at kc 120 and 160 and the join at x 0.7068 and
  0.6, with kfreeze 15 and freeze_m 0 (hp's rows); freeze_m 1 (m_h's harmonics above 15 pinned) is run and judged by
  the same criterion. Control: `--mutate=flux` must FAIL.
- Planted truth at D 1e3 (added 10:22 UTC, before any run): the same criterion with budget 4.7e-26 (delta_all.csv's
  err for D 1000, "ladder err_sum (bound to k*, estimator past it, cross-checks)": not a rigorous bound), kfreeze 31,
  kc 240 and 280, join at x 0.7.
- The cost per residual against D is recorded from each run's own timing (no matrix of runs).
- One-node full-series Newton step at D 1e3 (`full1.py`, written by 12:57 UTC, before the run): at the
  converged factored state z (A_0 at ks 160, a 1; Delta(z) - Delta_ref = +1.0000005e-10), the one-node system with
  the source state's horizon series (ks 1517, Moebius a 8) in place of A_0. Its Jacobian is J_A0 + B: J_A0 is
  jacobian_s's (octo-double), and B = d(F_full - F_A0)/dz takes forward differences (h 1e-24) in the columns the
  horizon series reads, m_h and Delta. The step delta = -(J_A0 + B)^-1 F_full(z) is solved in arb at 640 bits.
  PASS when |Delta(z) + delta_Delta - Delta_ref| <= 1e-12 (the step returns the planted shift to 1%) and the step
  cuts max |F_full| by at least 10x (the floor rule). Guard: B in three other columns (p1's harmonic 1, c0's 0, the
  node's p 1) must be 0 to 1e-80, or the column set is wrong and the run stops. Control that must FAIL the first
  criterion: the A_0-only step, -J_A0^-1 F_A0(z). The 32-direction projection (sub.py's U, V, sigma: the step
  -(Sigma + U^T B V)^-1 U^T F_full(z) in that subspace) and the full system's Delta gain sum |(J_A0 + B)^-T e_Delta|
  are reported, not judged.
- Precision b_0 needs (`b0prec.py`, written 2026-11-30 14:12 UTC, before the run; t5's step 1 of option (a)). At
  the D 1e3 state z of `full1.py`: g = (J_A0 + B)^-T e_Delta at 640 bits, with J_A0 from jacobian_s (octo-double) and
  B from `full1_D1000_kc240_xl_fm0.npz` (f64). Validity check, must PASS: g reproduces full1's step, -g^T F_full(z)
  within 1e-6 relative of -1.0000003498e-10 (the step's Delta in full1's log); control `--mutate=b` (B times 1.01)
  must FAIL it. b_0's part of the band at the join, per row: Y_N/(1 - t_l)^N, Y_N the order-N increment of the
  Moebius series (a 1, tau units; residual at ks N minus ks N - 1, N = n/2). The first-order Delta shift of a relative
  error eps in b_0 is -eps g^T b0rows (all components scaled alike), and at most eps S_w for independent relative
  errors of at most eps in each of U, V, c per harmonic (S_w the sum of |g| times each field's part). Bar, per eps in
  1e-2, 1e-4, 1e-6, 1e-8 and for both: Delta shift < 1e-26. The same for the whole band (ks 1200 minus ks 160)
  scaled by 1 + eps. Decision rule: the continued series may run in f64 only if the worst case meets the bar at
  eps = 1e-12 (f64's 1e-16 with 1e4 left for the recurrence's own error growth, which this run does not measure);
  otherwise in double-double, if the worst case meets the bar at 1e-28; otherwise octo-double.
- The late recurrence's own rounding growth (`ampl.py`, written 2026-11-30 14:28 UTC, before the run). At the same
  D 1e3 state, the Moebius series (a 1) to order N = 499 by mobius_mp.py (the mpmath reference of hp's horizon_mob,
  full convolutions) at 106 bits (a model of double-double) and at 320 bits (the reference). eps_n = the largest
  relative difference at order N over the fields U, V, X, c, G (max over theta of the difference over max over theta
  of the reference). Its Delta shift is at most eps_n sum|g| max|b0 rows| = eps_n 4.4e-2 (`b0prec_D1000.log`: sum|g|
  3.1788e10 over all of z, max |b0 rows| 1.3779e-12). OK for the late orders in double-double if eps_n <= 2.3e-27
  (shift < 1e-28, 100x under the 1e-26 bar for dd's arithmetic being looser than a 106-bit rounding); WATCH up to
  2.3e-25 (the build's dd-against-od comparison decides); BAD above (quad-double or wider for the late orders).
  Control: `cmp --mutate=scale` (order N of the 106-bit series times 1 + 1e-20) must read eps_n >= 1e-20. That
  control was flawed (threshold equal to the plant: it failed at D 1e3 by the base difference and passed vacuously at
  D 2000). Replaced 2026-11-30 16:05 UTC (t5's request): with d0 the unmutated order-N difference and the bar T
  2.3e-26, it plants m = 1e3 max(T, d0) at order K and fires iff every field reads d/m = 1 to 1%; `--mutate=scale_km1`
  plants the same m at K - 1 and must not fire (`jobC.sh`, `cmpc_*.log`). Results: D 1e3 (213 vs 641 bits, K 699)
  d0 4.155e-26, m 4.155e-23, scale d/m 0.99900-0.99903 fired, km1 d/m <= 0.00100 not fired; D 2000 (213 vs 326 bits,
  K 999) d0 5.705e-14, m 5.705e-11, scale d/m 0.99993-1.00008 fired, km1 d/m <= 0.00100 not fired. All four rc 0.
- Decision rule for quad-double late orders (written 2026-11-30 14:59 UTC, before the runs; t5's item (i)).
  `ampl.py` now runs at exactly the bits asked (the first runs were 110 and 326 bits). Runs:
  - D 1e3 at 213 bits to K 699 against the 326-bit run to K 499, and a 641-bit run to K 699.
  - D 2000 (I1098-mac-a/ladder_records/D2000, a 1) at 213 and 326 bits to K = N = 999.
  rel(k) is the largest over U, V, X, c, G of max over theta |y_213 - y_326| / max over theta |y_326| at order k (t
  units). eps_N = rel(N) and u = 2^-213. qd is viable only if both (A) and (B) pass; otherwise qd is out.
  - (A) eps_N at D 2000 <= 2.3e-26. This is 10x under the 1e-26-equivalent bar eps <= 2.3e-25: the shift is at most
    eps 4.4e-2, the factor measured at D 1e3 and assumed (not measured) at D 2000.
  - (B) s(k) is the least-squares slope of log10 rel over orders k-8..k. The unstable window is W(N) = {k <= N :
    s(k) > 0.1}, its growth is G(N) = sum of s(k) over W in decades, and the rest is R(N) = log10(eps_N/u) - G(N).
    G is fitted as c N^p through N = 499 and 999 (two points, so exact). The prediction is log10 eps(9999) =
    log10 u + max(R(499), R(999)) + G(9999). Pass if eps(9999) <= 2.3e-25, with the factor assumed at D 1e4.
  - Saturation: a run whose rel exceeds 1e-3 at some order gives lower bounds for G and eps_N, which can only fail
    (A) or (B).
  - D 4000 (N 1999, 213 and 326 bits to K 1999) runs only if (A) passes and the power law and a line in N for G
    (both through the two points) put eps(9999) on opposite sides of the bar.
  - The reference's own error: at D 1e3, the 326-bit run against the 641-bit run at order N must be at most 1e-6 of
    eps_N, or the 326-bit reference is not good enough and the rule is judged against 641 bits.
  - hp's quad-double rounds more loosely than 213-bit mpmath (about 2^-209). The rule is judged on 213 bits as
    written, and eps x 16 is reported beside it.
- Cancellation in A_1's forcing at D 1e3 (`r0_forcing.py`, written 14:59 UTC, before the run; t5's item 3, reported,
  not judged). R^e[k] is the residual of each of mobius_mp's five order-k equations (A + B, A, C, the G and X
  equations) at A_0, the 641-bit series with every order >= N set to 0 (c's included), for k = N-1..N+199. The
  forcing is F^e_i = (1+a)^-N sum_{l=0}^{i+1} (-1)^l C(N,l) R^e[N+i-l]. Digits lost at order i = log10(max over
  theta of sum_l |C(N,l) R^e[N+i-l]| / max over theta |sum_l (-1)^l C(N,l) R^e[N+i-l]|). The same for the split
  inverse of the true series (b_j from y_{N+j-l}, l <= j, the 641-bit run past N). Also reported: the digits F_i and
  b_j keep when their inputs are rounded to 213 and 106 bits.
  - Check, must PASS: every equation's R at orders N-3 and N-2 is at most 1e-100 of its largest R over orders >= N-1.
    Control `--mutate=u` (U_{N-3} times 1 + 1e-30) must FAIL it.
  - A digits-lost figure is trusted only where it plus log10 of the reference's error (rel_213vs641 times
    2^-(641-213), largest over orders < N) is at most -6.
  - Amended 2026-11-30 15:26 UTC, before any r0 run: the check's scale "largest R over orders >= N-1" reaches the
    band's size past N (about 1e300), so the control's change (1e-30 of U_{N-3}) could pass it. The scale is local
    instead: R^e at order k (N-3 and N-2) must be at most 1e-100 times scale(k) = (k+2) times the largest |y_{k+1}|
    over the fields and theta (641-bit series). The control must FAIL this check.

## Files

- `check/`: `factored_check.py` logs (step 1); `runs.txt` lists each run with its exit code and times.
  - `blocks.py`, `blocks_*.log`: the factored residual's centre and horizon blocks at the state, field by field, and
    their difference, at two_pi 1 (2 pi in the lane) and 0 (hp's double-double 2 pi, as the states were solved).
  - `horizon_harmonics.py`, `horizon_harmonics_D20000.log`: theta harmonics of the horizon block (A_0 at x_l minus
    the node) at two_pi 0.
- `planted/`: `factored_solve.py` runs (step 2): `<tag>.log`, `.jsonl` (one record per Newton step), `.json`
  (summary and verdict), `.npz` (final state, eight parts); `runs.txt` with exit codes.
  - `null_dirs.py`, `null_dirs_D20000_kc120_xl_fm0.log`: the A_0 system's near-null right direction (the Newton
    step) and left direction (J^-T e_Delta) at the converged factored D 2e4 state, by block and theta harmonic.
  - `null2.py`, `null2_*.log`, `.npz`: the same directions under kfreeze none, freeze_m 1 and two_pi 0, with the
    cosines between blocks.
  - `rank.py`: the near-null space's dimension by inverse iteration (8 random right-hand sides); its output is in
    `null3_*.log`, which runs the same test.
  - `null3.py`, `null3_*.log`, `.npz`: the near-null pair by inverse iteration (r = J^-1 g, q = J^-T r) with the
    rank test of `rank.py` in the same run; saves them as `inv_d`, `inv_g` for `band.py`.
  - `band.py`, `band_*.log`: the first-order Delta change that the horizon series with its band (the source state's
    ks and Moebius a) applies along the null direction, against the planted offset. `band_D20000_*_stopped.log`:
    stopped by hand, one octo-double residual at ks 20600 had not finished in 28 min.
  - `sub.py`, `sub_*.log`, `.npz`: the k smallest singular values of the factored Jacobian and their vectors, by
    block power iteration on J^-1 (k 64), with each vector's Delta component and block content.
  - `full1.py`, `full1_*.log`, `.npz`: the one-node full-series Newton step at D 1e3 (criteria above): B's columns,
    the full and the A_0-only (control) steps, the 32-direction projection, and the full system's Delta gain.
  - `probe_ks.py`, `probe_ks_D1000_a1.log`: the horizon rows of the factored residual at the converged D 1e3 state
    with the Moebius series (a 1) stopped at each of 18 orders from 160 to 2000, and their Delta derivative, per bin
    of orders (exact sums of the eight parts). Reported, not judged.
  - `band_bins.py`, `band_bins_D1000_a1.log`: the probe's bins as fractions of the band, against the negative
    binomial of a band with A_1 = b_0 alone.
  - `ampl.py`, `ampl_D1000_p106.log`/`.npz`, `ampl_D1000_p320.log`/`.npz`, `ampl_cmp_D1000.log`,
    `ampl_cmp_D1000_mutate_scale.log`: the late recurrence's rounding growth (criterion above). The runs set
    mp.dps from the bits (dps 32 and 97), which mpmath rounds to 110 and 326 bits, not 106 and 320: the low run's
    unit roundoff is 16 times smaller than double-double's. Result: eps_n = 1.201e3 at order N = 499 (growth
    9.7e34 over 2^-106), BAD by the criterion (double-double cannot form the late orders). The control reads the
    planted 1e-20 (PASS, exit 0).
  - `ampl_orders.py`, `ampl_orders_D1000_100_439.log`, `ampl_orders_D1000_440_499.log`: the same two series order by
    order (reported, not judged). The relative difference grows about 0.1 decade per order over orders 100-190, where
    |y_k| is flat in t units, falls from 1.8e-11 (order 290) to 4.8e-19 (order 462) while the coefficients grow
    faster, and grows 0.5-1.0 decade per order from order 463 to N.
- `band1/`: `derive_band1.py` (a copy of the branch's `hp/derive_band1.py` at 97e30d72) and its logs:
  `derive_band1_mutate0.log` is the check (ALL PASS, exit 0), `_mutate1..6` the controls (each FAILs the check it
  targets, exit 1); `runs.txt` has the exit codes. The first runs (13:27 UTC) crashed in check 5's series solve and
  are noted there.
- `cost/` (`factored_cost.py` was not run; option (a)'s count replaced it):
  - `cost_a.py`, `cost_a_od.log`, `cost_a_od.json`, `cost_a_qd.log`, `cost_a_qd.json`: coefficient pairs of one
    residual and of the M + 1 horizon Jacobian columns at D 1e3, 2e4, 1e5, today (ks from the states) against option
    (a), counted order by order from #1126's `cost_1126.json` (a copy of I1126-mac/interior/cost.json at 5d707b4e9).
    k_1 = k_0 is an assumption until A_1's term count is measured. Its self-test enumerates the pairs of a small case;
    `cost_a_mutate_late.log` is the control (full convolutions in the late zone), which FAILs it. The weighted columns
    count dd pairs with time_prec's ratios (`--w=78.00 --lane=od`, `--w=10.18 --lane=qd`): today's series in the one
    high lane, (a)'s A_0 and F_0 in the high lane and its late orders and A_1 in double-double. The first run
    (`--w_od=102.15`, the od ratio of time_prec's first run) is in commit 587d1ce4e.
  - `time_prec.py`, `time_prec_D1000.log`: hp's horizon series time per coefficient pair in dd, qd and od lanes
    (horizon_s at two ks, one thread, best of 2), for the precision weights. Two runs: od/dd 102.15 (14:21 UTC, dd
    and od only, beside the b_0 control run, commit 587d1ce4e) and 78.00 (14:29 UTC, alone), so the od weight is
    known to about 30% (the spread of two runs).
  - `runs.txt`: exit codes and times.

## Stable b_0, step 1 of the acceptance (comment 7283976764): criteria written 2026-11-30 16:09 UTC, before the runs

**Möbius lever on the real series (`planted/ampl.py`, `jobA8.sh`).** The ladder records solved D 1e3 and 2000 at
a = 8 (D 4000 at 10, D 8000 at 20), and every growth run above used a = 1. Runs: the D 1e3 and D 2000 states at
`--hmob=8`, 106 and 326 bits, to K = N + 20. Measured: eps_N = rel(106 vs 326) at order N, and the loss
L = log10(eps_N / 2^-106). The 326-bit reference's own error is taken as eps_N 2^-220 (growth independent of the
precision, as at a = 1); it is not checked against 641 bits. Decision: at D 1e3, if eps_N <= 2.3e-25 (b_0's bar
2.3e-24 with 10x margin), dd's forward recurrence at the ladder's a meets step 1's D 1e3 bar without a new route.
D 2000 is reported against the same 2.3e-25 until its own bar is measured. The cmp control (`--mutate=scale`) must fire
and `--mutate=scale_km1` must not.

**Model check (`planted/model_rec.py`).** The scalar model z(1-z) Y_z + nu Y = G(z), G = 1/((z-1)^2 + s^2), mapped by
t = (1-z)/(1+az) to t(1-t) Y_t - nu Y = F(t) = -G(z(t)); per order (k - nu) y_k = (k-1) y_{k-1} + f_k, nu = N + delta.
Its homogeneous solution is E = ((1+a)t/(1-t))^nu, as for form S's band. The forcing's singularity sits at
|t_F| = R_t(a) = s / sqrt((1+a)^2 + a^2 s^2). The known answer: y_N exactly in rationals (python-flint fmpq).
Cases: N in {100, 200, 400, 800}, delta in {1/3, 1/1000}, s = 3/20, a in {1, 8, 50}. Forward runs use mpmath at
B = 300 bits (data f_k rounded to B bits). P = log10 max_m |h_N/h_m| |y_m/y_N| is the first-order amplification of an
error at order m through the homogeneous recurrence (h_k/h_{k-1} = (k-1)/(k-nu)).
- M1 (mechanism: the wanted solution is subdominant to h near N): |L_fw - P| <= 1.5 decades in every case with
  P >= 5, where L_fw = log10(rel error of y_N / 2^-300).
- M2 (Cauchy circle, option i): L_C = min over r < R_t of log10(max_{|t|=r} |Y| r^-N / |y_N|), Y summed from the series.
  Expected from the derivation: L_C >= L_fw - 1.5 (no gain). Reported in every case.
- M3 (backward with matching, option ii): forward to k_0 = N - W, W = ceil(3 N R_t) + 10, backward from y_N = 0 to k_0,
  y_N recovered from the mismatch divided by the backward sensitivity. Expected: |L_bw - L_fw| <= 1.5 (no gain).
- M4 (brute force, option iii): forward at B' = 106 + ceil(3.33 (L_fw + 2)) bits gives rel error <= 2^-106 x 10.
- M5 (the lever): at fixed N and s, L_fw falls with a, and L_fw / (N R_t(a)) stays within a factor 2 over a in
  {1, 8, 50} at the cases with L_fw >= 5.
- Control: `--mutate=nu` replaces the exact answer by that of nu + 1e-40; M1 must FAIL. Exit 0 iff M1, M3, M4, M5 pass
  (M2 is an expectation, reported); under `--mutate=nu`, exit 0 iff M1 fails.
- Amended 2026-11-30 16:14 UTC, before any model run (stamp corrected at 16:20: it read 16:31, the clock read 16:14). (1) P in M1 uses the local rounding scale of each order,
  e_m = max(|(m-1) y_{m-1}|, |f_m|) / |m - nu| (the two summands can cancel in the window, so |y_m| understates the
  rounding there): P = log10 max_{1<=m<=N} |h_N/h_m| e_m / |y_N|; M1 stays -1.5 <= L_fw - P <= 1.5. (2) M2's
  expectation is revised from the derivation (Y is about -F/nu away from the poles, y_N about R_t^-N/(N R_t)): L_C <=
  log10(e N) + 2, i.e. the problem is well-conditioned for analytic data and the forward recurrence is the unstable
  algorithm. L_C is taken over rho = r/R_t = 1 - c/N, c in {1, 2, 4, 8, 16, 64}, with Y on the circle from the
  coefficients at 600 bits to K = ceil(46 N / c) and an FFT (double precision suffices for max|Y| to 0.1 decade).
  Still reported, not a pass criterion.
- Amended 2026-11-30 16:17 UTC, before any model run (stamp corrected at 16:20: it read 16:22, the clock read 16:17; the first model run, `--quick`, started 16:18:50). (3) nu enters the forward and backward routes as (k - N) - delta,
  delta rounded to B bits: rounding nu = N + delta as one number would shift delta by u N, a data error of the near-
  resonance factor (relative u N / delta in y_N) that is not the recurrence's instability. (4) M3 and M1 are judged on the
  cases with P >= 5. (5) M5 in full: for each (N, delta) with L_fw(a=1) >= 5, L_fw(1) - L_fw(8) >= 1 and L_fw(8) -
  L_fw(50) >= -1 (the last within fluctuation, L near 0 at a = 50), and over the a with L_fw >= 5, max/min of
  L_fw / (N R_t) <= 2. Under `--mutate=nu` only M1 is run.

**Model check M6, the w route (`planted/model_w.py`).** Written 2026-11-30 16:27 UTC, before any run of it, after
model_rec's M2 (reported) showed the Cauchy integral on a t-circle losing as much as the forward recurrence (the peak of
|Y| sits at theta = 0 and follows w^N's own profile (1 - r)^-N; `model_m2_diag.log`). In w = (1 - z)/z, which does not
depend on a, the model is w Y_w - nu Y = F(w), F = -(1 + w)^2 / (w^2 + s^2 (1 + w)^2) (sympy check), and per order
(k - nu) beta_k = F~_k: no coupling between orders. Same cases as model_rec (N 100-800, delta 1/3 and 1/1000,
a 1, 8, 50).
- Identity (exact, fmpq): y_N = sum_{k=1..N} (1 + a)^k C(N - 1, k - 1) beta_k for N >= 1, in every case.
- Route W at B = 106 bits: F~_k by F's own three-term recurrence (data rounded to B bits), beta_N = F~_N / (-delta).
  L_W = log10(rel error of beta_N / 2^-106) <= log10(N) + 1 in every case.
- Reported: L_conv, the loss of y_N formed from the B-bit beta_k by the identity's sum at B bits (whether the step from
  w's coefficient to t's is itself ill-conditioned).
- Control `--mutate=nu`: the exact answer at delta + 1e-20 (1e-40 is below 2^-106); L_W must FAIL.
Exit 0 iff the identity and L_W pass; under `--mutate=nu`, exit 0 iff L_W fails.

**Results of the model checks and the a = 8 lever at D 1e3** (written 2026-11-30 16:32 UTC; numbers from the files named).
- `model_rec.py` (`model_rec.log`, `model_rec.json`, rc 0): M1 PASS (worst |L_fw - P| 0.49 over the 5 cases with
  P >= 5), M3 PASS (worst |L_bw - L_fw| 0.83: backward recurrence with matching gives no gain), M4 PASS (worst rel 2.88e-34
  against 10 x 2^-106), M5 PASS (L_fw / (N R_t) 0.33-0.38 at a = 1, 0.23-0.32 at a = 8). Control `--mutate=nu`
  (`model_rec_mut_nu.log`): M1 FAIL, worst 48.09, as it must (rc 0). The `--quick` run (`model_rec_quick.log`) had no
  case with P >= 5, so its M1 and M3 passes were vacuous; the full run replaces it.
- M2, a discrepancy with the 16:14 amendment: L_C exceeds log10(e N) + 2 in 8 of 24 cases, and in the 5 cases with
  P >= 5, L_C - L_fw is 0.40 to 3.46 (the Cauchy integral on a t-circle loses at least as much as the forward
  recurrence). The amendment's premise, Y about -F/nu on the circle, is wrong: max|Y| on |t| = r sits at theta = 0 and
  its excess over r^-N |y_N| follows N log10(1/(1 - r)), the profile of E = w^N itself (`model_m2_diag.log`: N 800,
  a 1, c 16: 26.45 predicted, 27.18 measured). Option (i) on a t-circle is out.
- `model_w.py` (`model_w.log`, `model_w.json`, rc 0): sympy True; the identity holds exactly in all 24 cases; L_W 1.18 to
  2.41 (worst L_W - log10 N -0.30): PASS. Control `--mutate=nu` (`model_w_mut_nu.log`): L_W FAIL (worst L_W - log10 N
  12.91), as it must (rc 0). L_conv (reported): a = 1 1.19-22.70, close to L_fw (N 800, delta 1/3: 22.70 against 21.16);
  a = 8 0.57-3.05; a = 50 1.14-2.40. So at a = 1 the loss is the conditioning of y_N on the beta_k (cancellation in the
  identity's sum), and at large a, b_0 = y_N / (1 + a)^N tends to beta_N, which w's diagonal recurrence gives with no
  loss.
- Real series, a = 8, D 1e3 (`cmp_D1000_a8_b106_b326_K499.json`): eps_N = 1.522e-18 at N 499 against the 2.3e-25 bar:
  FAIL (6.8 decades short). judge_qd.py's analysis: G 8.01 over the orders (8, 9) and (452, 486), R 6.08, largest slope
  0.305 at k 481 (a = 1: G 27.28, R 9.20). Control `--mutate=scale` fired (`cmpc_D1000_a8_b106_b326_scale.log`) and
  `--mutate=scale_km1` did not (`cmpc_D1000_a8_b106_b326_scale_km1.log`).

**The lever at larger a, D 1e3 (`planted/jobL.sh`).** Written 2026-11-30 16:34 UTC, before these runs. The model's loss falls as
N R_t(a), and at large a, b_0 tends to w's diagonal coefficient (M6). The real series' loss at a = 8 (G 8.01, R 6.08)
does not say how R moves with a. Runs: the D 1e3 state at a = 63 and a = 511 (1 + a = 2^6 and 2^9, so (1 + a)^-N is an
exact shift), 106 and 326 bits, K = 499 = N, `ampl.py run ... --hmob=A`. Measured: eps_N = rel(106 vs 326) at order N
(`ampl.py cmp ... 106 --K=499`), and G, R, W by judge_qd.py's analysis at u = 2^-106. Decision per a: dd's forward
recurrence at that a meets the D 1e3 bar iff eps_N <= 2.3e-25 (the a = 8 rule unchanged). Reported: G and R against a
(1, 8, 63, 511). Each cmp's `--mutate=scale` must fire and `--mutate=scale_km1` must not. The 326-bit reference's own
error is not checked against 641 bits at these a; that check is due at the a chosen for b_0. A deviation from the a = 8
paragraph above, recorded here: the D 2000 runs at a = 8 and the 641-bit D 1e3 run go to K = N, not N + 20 (the judge
reads order N only).

**Result of the quad-double rule at a = 8** (written 2026-11-30 17:01 UTC; `planted/judge_qd_a8.log`, `judge_qd_a8.json`, the rule of
14:59 UTC with the 16:20 amendment, unchanged). Reference check: 326 against 641 bits at D 1e3, order 499, 1.291e-84
(`cmp_D1000_a8_b326_b641_K499.log`): PASS. D 1e3 (106 against 326 bits): eps_N 1.522e-18, growth 14.09 decades, G 8.01,
R 6.08. D 2000 (213 against 326 bits, `cmp_D2000_a8_b213_b326.log`): eps_N 1.651e-34, growth 30.34 decades, G 17.12 over
the orders (871, 931) and (965, 999), R 13.22; the difference sits near 1e-61 (2.6 decades above 2^-213) to order 700 and
grows 27 decades from there to N. (A) 1.651e-34 <= 2.3e-26: PASS. (B) G = 0.008961 N^1.094, G(9999) 212.7, eps(9999)
1e161.8 against 2.3e-25: FAIL (line in N: 1e130.2). Quad-double at a = 8: OUT; D 4000 is not due. At fixed a the window
grows about linearly in N (the model's N R_t(a)), so a fixed a does not carry to large N. The cmp controls at D 2000 fired
at order K and not at K - 1 (`cmpc_D2000_a8_b213_b326_scale*.log`). judge_qd.py's selftest passes and fails under
`--mutate=thr`.

**The w series, the limit a -> infinity (t5's message after the a = 8 verdict).** Written 2026-11-30 17:09 UTC, before any w run. In
w = (1 - z)/z the band factor is E_N = w^N exactly, and the model's recurrence is diagonal (M6).
- Code: `planted/mobw/mobius_mp.py`, a copy of the t reference (wip/large-d-inner 6e231f5a, md5 b7170061) with
  h = 1 + w, e = 1, z = 1/(1 + w) and L_k's diagonal in the generic form k (2 h_0 c_1 + h_1 - e_1) - G_0 - (n/2 - 1).
  The docstring lists the three changes. It runs through `ampl.py run STATE planted/mobw K PREC OUT --hmob=inf` (the w
  module ignores a).
- Check first (`planted/check_w.py`). sympy: z d/dz = -h d/dt and z^2 d/dz = -e d/dt for t's h and e and for w's,
  t's L_k diagonal equal to the generic form, w = (1 + a) t/(1 - t), and [t^k] (t/(1 - t))^j = C(k - 1, j - 1). Numbers:
  the D 1e3 state's series to K 30 at 100 digits in t (a = 1 and 8) and in w. Per field, order and theta point,
  y_k = sum_{j=1..k} (1 + a)^j C(k - 1, j - 1) beta_j. PASS iff rel <= 1e-50 everywhere. Control `--mutate=h1`
  (h_1 = 1 + 1e-30) must fail. No w run is read unless the check passes and its control fires.
- Runs: the D 1e3 state (`D1000_kc240_xl_fm0.npz`) in w, 106 and 326 bits, K = 499 = N. Measured: eps_N = rel(106 vs
  326) at order N, the largest over fields (`ampl.py cmp ... 106 --K=499`), and G, R, W by judge_qd.py's analysis at
  u = 2^-106. Decision: the forward recurrence in w meets the D 1e3 bar in dd iff eps_N <= 2.3e-25 (the lever's rule,
  unchanged). Each cmp's `--mutate=scale` must fire and `--mutate=scale_km1` must not.
- Reported, not judged (from the 326-bit run): the decay of beta_k below N, which sets A_0^w's term count at the join
  w_J = 1 (z = 1/2). k_0^w is the first order from which max over fields of |beta_k|/max_j |beta_j| stays below 1e-64
  through N - 1. #1126's count at a = 1 in t was 136-138 orders.
- The join's band-1 term in w: Y = A_0^w + w^N A_1^w with A_0^w = sum_{k<N} beta_k w^k and A_1^w(0) = beta_N. A_1^w
  comes from its own recurrence seeded by beta_N. At the join the term is w_J^N A_1^w(w_J), which is A_1^w(1) at z_J = 1/2.
  No (1 + a)^N appears.
- Correction to comment 7284381811 (its last paragraph): E_N(t_J) b_0 depends on a. b_0 = y_N/(1 + a)^N =
  sum_{k=1..N} (1 + a)^(k - N) C(N - 1, k - 1) beta_k. The k = N term is beta_N; the k < N terms (A_0^w re-expanded in
  t) vanish only as a -> infinity. The split depends on a, because A_0^t is Y truncated below t^N, not below w^N. Only
  the join value Y(t_J), the sum of both parts, does not depend on a.

**Joins off z = 1/2 (reported, not judged).** Written 2026-11-30 17:32 UTC, before join_err.py ran. The lever runs show the series'
terms at the join z_J = 1/2 fall only by a/(2 + a) per order (the singularity z = infinity at t = -1/a). The rounding
depends on a alone, the convergence on a and z_J. `planted/wdecay.py --zJ= --K=` gives the decay at other joins
(`wdecay_a1_zJ.log`, a = 1, the 641-bit series to order 699). `planted/join_err.py LO REF` gives the rounding error of the
series' sum at z_J = 1/2, 2/3 and 0.8: err = max_theta |S_lo - S_ref| / max_theta |S_ref| per field, and the largest
single order's share. Run on ampl_D1000_p106 against ampl_D1000_b641 (a = 1, K 499) and on the a = 8 and 63 pairs
(106 against 326 bits). Control `--mutate=y5` (order 5 times 1 + 1e-15) must raise err by orders of magnitude. These
numbers are for t5's choice of design; no verdict rests on them.

**Results of the lever (a = 63) and the w series at D 1e3** (written 2026-11-30 17:55 UTC; numbers from the files named; the rule
of the two paragraphs above, eps_N <= 2.3e-25, 106 against 326 bits).
- a = 63 (`cmp_D1000_a63_b106_b326_K499.json`, `judge_lever_8_63.log`): eps_N 2.562e-25, FAIL (1.11x the bar). Growth
  7.32 decades over u = 2^-106 (G 0.36, R 6.96, window only orders 8-9). Controls (`cmpc_D1000_a63_*.log`): the plant at
  K fires (d/m 0.99990 to 1.00031), the plant at K - 1 does not (d/m <= 1.0e-3): both PASS.
- w, a -> infinity (`cmp_D1000_w_b106_b326_K499.json`, `judge_lever_w.log`): eps_N 2.969e-25, FAIL (1.29x the bar).
  Growth 7.38 decades (G 0.35, R 7.03, window orders 8-9). Controls (`cmpc_D1000_w_*.log`): fires (d/m 0.99990 to
  1.00005), does not fire at K - 1 (d/m <= 1.0e-3): both PASS.
- The nearest singularity is z = infinity (t = -1/a, w = -1). The coefficients' growth per order (the slope of L over
  orders 50..200 minus log10 x_J) is 0.9019 at a = 8 and 1.7979 at a = 63, against log10 a = 0.9031 and 1.7993, and
  -0.0015 in w (0 predicted). At z_J = 1/2 the terms' slope is -0.0981 (a = 8) and -0.0150 (a = 63), against
  log10(a/(2 + a)) = -0.0969 and -0.0136, and -0.0015 in w: w_J = 1 lies on the w series' circle of convergence.
  L(N - 1) is -40.6 (a = 8), -7.7 (a = 63) and -0.9 (w): none of the three has converged at the join by order N.
- At z_J = 1/2, k_0(1e-64) from the rate a/(2 + a) (`join_rate.json`) is 134, 660, 4715 and 37726 at a = 1, 8, 63
  and 511. The largest a with k_0 <= N is 5.82, 12.58, 66.85 and 134.71 at N = 499, 999, 4999 and 9999.
- w at the moved joins (`wdecay_w_zJ.log`, the 326-bit run): k_0(1e-64) 211 at z_J = 2/3 and 106 at 0.8, against 92
  and 67 for t at a = 1 (`wdecay_a1_zJ.log`).
- dd's error of the join sum (`join_err.log`, `join_err_*.json`, K = 499; rc 0 0 0 0 in `runs_w.txt`; the first launch,
  17:32, failed with rc 127 before any run and was rerun by `jobJE.sh`): at z_J = 1/2, 2/3 and 0.8, a = 1 (106 against
  641 bits): 3.60e-29, 3.05e-30, 9.56e-31; a = 8: 1.85e-27, 1.36e-28, 3.24e-29; a = 63: 1.86e-27, 1.37e-28, 3.25e-29
  (106 against 326 bits; at z_J = 1/2 these two are partial sums, the series not having converged by K). The control
  `--mutate=y5` at a = 1 raises err to 1.44e-17, 8.42e-19 and 3.72e-20: it fires.
- Band 1 past N at a = 1 (the 641-bit series to K = 699, `wdecay_a1_zJ*.json`): the largest L past N is -169.6 at
  k = 626 (z_J = 2/3) and -320.1 at k = 562 (0.8). Band 1's terms go as C(k - 1, N - 1) t_J^k, which peaks at
  k = (N - 1)/(1 - t_J): 622.5 and 560. At z_J = 1/2 L is still rising at k = 699 (-20.7); the peak is predicted at
  747, past the stored orders.
- D 2000, a = 8, reported (`cmp_D2000_a8_b106_b326.json`): dd's eps_N = 3.22e-2 at N = 999, a loss of 30.42 decades
  against 14.09 at N = 499.
- a = 511 (`cmp_D1000_a511_b106_b326_K499.json`, `judge_lever.log`, `judge_lever.json` with all four rows): eps_N
  2.952e-25, FAIL (1.28x the bar). Growth 7.38 decades (G 0.35, R 7.03, window orders 8-9). Coefficient growth 2.7069
  decades per order against log10 a = 2.7084; terms at z_J = 1/2 fall 0.0032 per order (0.0017 predicted), L(N - 1)
  -1.7. Controls (`cmpc_D1000_a511_*.log`): fires (d/m 0.99989 to 1.00008), does not fire at K - 1 (d/m <= 1.0e-3):
  both PASS. No a of the four meets the bar; the loss stays at 7.3-7.4 decades from a = 63 on.

**Option (a): F_0 to the moved join, and band 1 at the join (criteria).** Written 2026-11-30 18:11 UTC, before the runs (smoke
tests at D 2e4, K <= 90, only checked that `planted/interior_mp.py` runs and that its n control fires). t5's request:
F_0's centre series at z_J = 2/3 and 1/2 (z = x^2, so x_J = 0.8165 and 0.7071), terms for 1e-64 and dd's error of the
sum, with a control; and acceptance step 1 replaced, under (a), by "band 1's term at the join, measured from the
high-precision series, is at most 1e-30 at every D tested (1e3, 2e4)".
- Code: `planted/interior_mp.py`, interior_s.py's centre0 (#1126) in mpmath. Data p1, c0, Delta from the state rounded
  to 106 bits, the same for every run; omega in the run's precision; x_J = sqrt(z_J) at 106 bits.
- C1, the series is right (judged): form S's rows at x = 0.3 and 0.5 from the 326-bit series at most 1e-80 of each
  row's largest term, and F_0 against the state's node values (p, m, c) at every node at most 1e-20 of the node's size.
  Control `--mutate=n` (F_0 formed with 1.2 n, same K) must FAIL C1.
- C2, terms (reported): T(k) = max over p, m, c, B of max_theta |a_k| x_J^k / max_theta |S(x_J)|; K_0 = the first
  order from which T stays below 1e-64 through K. A run is valid only if T(K) <= 1e-70 at every z_J; an invalid run is
  rerun with a larger K. Also the largest T (the sum's cancellation) and the root-test radius.
- C3, rounding (judged): err = max over p, m, c, B of max_theta |S_106 - S_326| / max_theta |S_326|, both summed to K_0
  at the same x_J by Horner in their own precision (106-bit mpmath as dd's model, as in every run here). PASS iff
  err <= 1e-27 at z_J = 2/3 in every state at D 1e3 and 2e4 (1e-27 is the Delta-equivalent bar of t5's message; band
  1's 1e-30 is a thousandth of it). z_J = 1/2 and 0.8 are reported against the same bar. Controls in every run: the
  53-bit series' err must exceed 1e-27, and order 5 of the 106-bit series times 1 + 1e-15 must read its predicted err
  to 1%. A run whose control does not fire is void.
- States: judged, D1000_kc240_xl_fm0 and D1000.npz (K 380), D20000_kc120_xl_fm0 and the mm5 tail h13 M48 (K 150).
  Reported for the trend in D: the I1098-mac-a ladder states at D 2000 (K 240), 4000 (K 190), 8000 (K 160), all M 48,
  and D 1e4 at M 32 (the I1088-mac-a converged step, K 150).
- Band 1 at the join, step 1 under (a) (judged at D 1e3): B_1(z_J) = max over U, V, X, c, G of
  max_theta |sum_(k >= N) y_k t_J^k| / max_theta |S(t_J)| from the 641-bit a = 1 series to K 699 (band 1 starts at
  t^N; A_0's own terms there are below 0.2^N at z_J = 2/3), with the tail past K bounded by the last two terms' ratio.
  PASS iff B_1(2/3) <= 1e-30 (`planted/band1_join.py`). Controls: `--plant=600` (1e-25 of |S| added at order 600)
  must read 1e-25 to 1%, and the same measure at z_J = 1/2, where band 1 is not small, must FAIL. D 2e4 is open (t5
  decides how it is measured): band 1 peaks near order 12500 there.

**Band 1 at D 2e4 by inference (t5's condition, criteria).** Written 2026-11-30 18:18 UTC. When this was written, `jobB.sh` (above)
had run B_1 at z_J = 2/3 from the 641-bit a = 1 series and its plant (both rc 0); their values had not been read, and no
run below had started. t5's message, verbatim: "t5 to t5d (#1129): criteria read; go. On D 2e4: accept the bound, on one
condition written before the runs: at D 1e3 and 2000, compute the same inference (2^-N times the band-1 size at z = 1/2,
from the same series) and compare it with the measured band at z_J = 2/3; the inference is used at D 2e4 only if it
bounds the measured value from above at both D (or matches within 10^3). Label the D 2e4 entry "inferred, validated at
D 1e3 and 2000" in the step-1 result. If it fails either check, step 1 at D 2e4 is open and we pick another D for it."
- Series: a = 8 at 326 bits, to K 700 at D 1e3 (state D1000_kc240_xl_fm0) and K 1300 at D 2000 (the I1098-mac-a ladder
  state of the K 999 runs). At z = 1/2, t = 0.1 and band 1 peaks at order (N - 1)(2 + a)/(1 + a) = 553 and 1109 (spread
  about 8 and 11 orders); at z_J = 2/3, t_J = 1/19, at 526 and 1053. A_0's own terms past N at z = 1/2 are near
  0.8^N of |S| (1e-48, 1e-97). The a = 1 series to K 699 cannot serve: band 1 at z = 1/2 peaks at 747 there.
- Measured: B_1(2/3) and B_1(1/2) by `band1_join.py` (B_1 as above, tail bound included). A value counts only if its
  tail bound is at most 1e-6 of it.
- Inference (i), t5's: I = 2^-N B_1(1/2), from the same series. Inference (ii), the route D 2e4 takes: I_hp = 2^-N H,
  H = hp's band at x_l, the horizon block's max |F(ks = N) - F(ks of the state)|, by I1088-mac-a's `ks_scan.py`
  (#1126's D 1e4 measurement; adapted only to take M from the state) on the same states, 4 parts.
- Pass, at each D and for each inference: I >= B_1(2/3), or |log10(I / B_1(2/3))| <= 3. Control: 4^-N B_1(1/2) (an
  inference that undershoots) must FAIL at both D. The D 2e4 entry is I_hp on the mm5 tail h13 state, labeled
  "inferred, validated at D 1e3 and 2000", used only if (i) and (ii) pass at both D; if either fails, step 1 at D 2e4 is
  open.
- Precision, reported, and a failure voids that D's values: at D 1e3, B_1(2/3) from the a = 8 326-bit series against
  the a = 1 641-bit value agree to 1e-6 relative (band 1 at z_J does not depend on a); at D 2000, the same series at 213
  bits (K 1300) gives B_1 at both z to 1e-6 relative.
- Deviation, recorded 2026-11-30 18:21 UTC before route (ii) ran: D1000_kc240_xl_fm0's Delta is the ladder's (D1000.npz) + 1e-10
  (1.6542408542458917 against 1.6542408541458917), so the two carry different bands and D1000.npz is not "the same
  state". Route (ii) at D 1e3 runs on D1000_kc240_xl_fm0 itself, at the ladder's a = 8 and ks 499 and 1517, since its
  own ks (160) is below N (`planted/ks_band.py --mob=8 --ks=499,1517`). At D 2e4 the dd (2-part) scan is reported
  beside the qd one as a precision check.
- Correction, recorded 2026-11-30 18:25 UTC before any rerun. D1000_kc240_xl_fm0.npz is not a converged state. Its Delta,
  1.654240854245891768857, is the ladder record's (D1000.npz, delta_all.csv's D 1000 row, 1.654240854145891716457)
  plus 1.0000005e-10, the float sum with factored_solve.py's planted 1e-10. Its meta F (4.70e-22) is the source's. So
  it holds a planted start whose Delta never moved (#1126's A_0-only run), not a solution. Every D 1e3 series so far
  used that Delta (ampl_D1000_b641 and _b213 store 1.6542408542458917), so the judged band-1 value 1e-167.96 and
  interior_D1000_fm0 were measured off the solution. The D 2000 series used the ladder state. The judged D 1e3 values
  are now taken on D1000.npz, by the same scripts and criteria: `ampl.py run` at a = 1, K 699, 641 bits
  (ampl_D1000_ladder_b641), with band1_join.py at z_J 2/3, the plant at order 600 and the z_J 1/2 control; the a = 8
  series at 326 bits to K 700 for inference (i); and ks_band.py on D1000.npz at its own a = 8 and ks (499 against 1517)
  for (ii). This replaces the previous bullet's choice of fm0. The fm0 values stay in the record beside them. The reruns are `planted/jobLad.sh` (started as jobC.sh and renamed after the start, so the committed jobC.sh stays; it logs "jobC done") and `jobH2.sh`.
  interior_D1000_ladder (D1000.npz, run as written) is already in.
- K_0 on one basis (t5, after the step-1 interior post: #1126 gives K_0 184 at D 1e3 for x_l 0.7, interior_mp.py 173
  at z_J 2/3 and 146 at 1/2 on the same state). Recorded 2026-11-30 18:31 UTC, while `planted/k0_basis.py` ran on D1000.npz and
  before its output was read. #1126's 184 (raw I1126-mac/interior/D1000.log) came from the same state
  ($S/states/D1000.npz, the ladder record, not fm0), at x_l = 0.7 in x, with float64 coefficients to K 300, R_c 1.526
  by the slope of log10 max|a_k| over k in [K/2, K], and the per-field rule: the last order whose term times the tail
  factor 1/(1 - x/R_c) exceeds 1e-64 of the field's value, plus 1. interior_mp.py's K_0 is the first order from which
  the largest field's term over its value stays below 1e-64 through K, on a 326-bit series (data at 106 bits), with
  R_c the smallest k-th root over [K/2, K]. `k0_basis.py` forms both coefficient sets to K 300 on D1000.npz (#1126's
  centre0 imported from main's solver/factored_s/interior_s.py, identical to c0cefd4d), and reports per set both radius
  estimators, K_0 by both rules at x 0.7, sqrt(1/2) and sqrt(2/3), and the float64 set's relative difference from the
  326-bit set per order. It is a measurement with no verdict. Its control is planted: a_k = R^-k (R 1.5, 1.86), where
  both rules must give ceil(log10(1e-64)/log10(x/R)) within 1 and both estimators R (k0_basis_planted.log, PASS), and
  `--mutate=tol` (rules at 1e-61) must FAIL (k0_basis_planted_mut_tol.log, rc 1).

## Step 2 under option (a): the start at the join (criteria written 2026-11-30 18:42 UTC, before the runs)

- `start/`: one-node starts for `factored_solve.py --node 0` with the join at x_J = sqrt(2/3) (z_J 2/3) and, for the
  control, at x 0.7071 (z 1/2), made by hp/join_start.py (branch wip/i1129-factored): the source state's p, m, c at
  its last node carried to x_J by form S's Taylor steps (Solver.path_s, eight parts, order kt 36) in n and 2n equal
  steps, n = ceil((x_J - x_l) N / h) with h 1 (the ladder's own steps near x_l are 1-2/N). Criterion: the n and 2n
  results agree to 1e-60 of each field's largest value (exit 1 otherwise); control `--mutate=steps` (n = 2) must FAIL.
  Reported, not judged: the factored residual at the start (kc, ks, a as the planted runs) and at D 1e3 the source's
  full horizon series (ks 1517, a 8) at x_J against the path.
- Step 2, planted truth under (a) (acceptance 7283976764 step 2 as changed by 7287519467; criteria written 2026-11-30 18:47 UTC,
  before the runs): `factored_solve.py START --node 0` with A_0 alone at the join z_J 2/3 (band 1 there is step 1's
  measured or inferred value), ks 160, a 1, the source's kfreeze (31 at D 1e3, 13 at D 2e4), freeze_m 0, two_pi 1
  (2 pi in the lane), Delta moved by 1e-10, tol 1e-62. Starts: `start/D1000_zJ0.667.npz` (kc 240 and 280) and
  `start/D20000_zJ0.667.npz` (kc 120 and 160). PASS: the run stops converged or at its floor, its bound gain max |F|
  <= 1e-27, and |Delta - Delta_ref| <= 1e-25 (`--budget 1e-25`; Delta_ref the source state's). Controls that must
  FAIL: A_0 alone with the join at z 1/2 (`start/D*_zJ0.5.npz`, x 0.7071, same kc, ks, a), and `--mutate=flux` at z_J
  2/3. The first Newton step's gain (sum |J^-T e_Delta|) is reported against the x 0.7 runs' 1.2e56 (D 1e3) and
  6.5e66 (D 2e4); the bound criterion needs it at most 1e-27 / max |F| at the floor.
  A_0's truncation at ks 160 (horizon block against ks 120 and 240): D 1e3 9.4e-117 at z 2/3, 4.4e-81 at z 1/2.
- **Amendment proposed, used only with t5's word.** Recorded 2026-11-30 19:00 UTC, before the ladder state's a = 8 series
  (ampl_D1000_ladder_a8_b326_K700, ampl_D2000_a8_b326_K1300) were read. In an a = 8 series, A_0's own terms past N do
  not fall below band 1 at z_J 2/3 on a solution state. A_0's coefficients grow as a^k in t, since z = infinity sits at
  t = -1/a, so at t_J = 1/19 its terms fall by a t_J = 8/19 per order. On fm0's a = 8 series (ampl_D1000_a8_b326.npz,
  K 519), `planted/a0tail.py` gives T(k) at z_J 2/3 of 1e-165.58 at N - 60, where (8/19)^k gives 1e-165.0, and
  1e-179.24 at N - 1, after a rise of 1.5 decades from N - 20 (the recurrence's resonance at k = N). The ladder state's
  band 1 there is 1e-190.77 (a = 1, 641 bits). So the a = 8 value of B_1(2/3) measures A_0's tail, not band 1, at D 1e3
  and also at D 2000, where (8/19)^999 is about 1e-375 against a band near 1e-341. As written, the D 1e3 precision check
  (a = 8 against a = 1 to 1e-6) and inference (i) at both D are therefore expected to fail for that reason. They still
  run, and they are reported as written.
  - Proposed: the same measurements on a = 4 series. There A_0 falls by 4/11 per order at z_J 2/3 (1e-219 at N = 499)
    and by 2/3 at z = 1/2 (1e-88), against a band 1 near 1e-190.8 and 1e-40.6 at D 1e3. Band 1 peaks at order
    (N - 1)/(1 - t): 548 and 598 at D 1e3 (t 1/11 and 1/6), 1098 and 1198 at D 2000.
  - Series: K 700 at 326 bits on D1000.npz, and K 1350 at 326 and 213 bits on the D 2000 ladder state. The precision
    checks are as written, with a = 4 in place of a = 8.
  - Added check: A_0's term at N - 1 (a0tail.py's T(N - 1)) must be at most 1e-6 of B_1 at each z, or that value is void.
    It must fire on the a = 8 ladder series at z_J 2/3.
  - The D 2000 a = 8 213-bit run is dropped: its only use was the a = 8 precision check.
  - Inference (ii) (hp's H) and everything else stay as written.
- t5's word on the amendment (hc, received between 19:01 and 19:03 UTC), verbatim: "1. Yes to the a = 4 series for the D 1e3 precision
  check and inference (i), with your added check (A_0's term at N - 1 <= 1e-6 of B_1, which must fire on the a = 8
  series). Post the change with its reason before the a = 4 values are read, as you did; the a = 8 versions are reported
  as written (expected to fail, for the stated reason); bars and inference (ii) unchanged. 2. Yes: step 2's D 1e3
  planted runs may start once step 1's D 1e3 part is posted. Step 2 at D 2e4 waits for step 1's D 2e4 entry. Write step
  2's run plan and its pass bar (planted shift returns to <= 1e-25; the join-at-1/2 A_0-only control must fail) before
  the first run, as before." The a = 4 series apply at both D (inference (i) is judged at D 1e3 and 2000).

## Step 2 at D 1e3: run plan (written 2026-11-30 19:03 UTC, before the first run)

- Code: hp/factored_solve.py on wip/i1129-factored at 32917763, kernel site1129b, `nice -n 10`, `--threads 2`. Every
  run: `--node 0 --ks 160 --a 1 --budget 1e-25 --out planted/step2`, with the defaults kfreeze from the start (31),
  freeze_m 0, two_pi 1, dDelta 1e-10, tol 1e-62, it 12, halvings 6. Stop rule: converged, at the floor (a step that
  cuts max |F| by less than 10x), or 12 steps.
  - P1: `start/D1000_zJ0.667.npz --kc 240` (tag D1000_zJ0.667_kc240).
  - P2: the same start, `--kc 280` (tag D1000_zJ0.667_kc280).
  - C1: `start/D1000_zJ0.5.npz --kc 240`, A_0 alone with the join at z 1/2 (tag D1000_zJ0.5_kc240_ctl).
  - C2: P1 with `--mutate=flux` (tag D1000_zJ0.667_kc240_flux).
- Pass bar, per run: it stops converged or at its floor, its bound gain max |F| <= 1e-27, and |Delta - Delta_ref| <=
  1e-25, where Delta_ref is D1000.npz's Delta (the script's own criterion with `--budget 1e-25`; exit 0).
- Step 2 at D 1e3 passes iff P1 and P2 pass and C1 and C2 both fail (exit 1). Reported: the first step's gain against
  the x 0.7 run's 1.2e56, each step's max |F|, and P1 against P2's Delta.
- Order (two heavy processes at most; changed before any run, at 2026-11-30 19:06 UTC): `planted/jobLad4.sh` runs, in one slot,
  the D 1e3 a = 4 series, then P1, C1, P2 and C2 once the step-1 post is up (flag file `step1_D1000_posted`), then the
  D 2000 a = 4 series. Logs: `planted/step2/<tag>.log`, `.jsonl`, `.json`, `.npz`, and `planted/runs_step2.txt`.

## Step 1 at D 2e4: result (recorded 2026-11-30 19:39 UTC)

Open. Inference (ii) fails as written at D 1e3 (-3.93 decades) and at D 2000 (-15.62), so by the rule of 18:18 UTC the
D 2e4 entry is not made. Inference (i) passes at both D (+0.50, +0.27).
- Judges: `planted/infer_judge.py` (inference (i), validity, precision; planted test `judge_planted/`) and
  `planted/infer2_judge.py` (inference (ii), written after the scans ran and before their values were judged, to the
  criteria above; planted pass case `infer2_planted_pass.log`, rc 0; its control 4^-N H fails at both D, beside the
  written control 4^-N B_1(1/2)). Logs: `infer_D1000_ladder_a8`, `infer_D1000_ladder_a4`, `infer_D2000_a8`,
  `infer2_D1000`, `infer2_D2000_a8` (.log, .json).
- The a = 8 D 1e3 series is void as written (A_0's T(N - 1) +0.53 decades above B_1 at z 2/3; precision 2.15e2):
  infer_D1000_ladder_a8 rc 1. The a = 4 D 1e3 series passes every check (rc 0). The a = 8 D 2000 series passes its
  validity checks (rc 0); its precision check (a = 4 at 326 against 213 bits) is queued.
- Discrepancy, not resolved (`planted/infer2_gap.py`, `infer2_gap.log`): hp's horizon-block change at ks = N (H) is
  13.10 decades below ampl's B_1(1/2) carried to x_l by w^N at D 1e3, and at D 2000 H is the state's residual (ratio
  0.63) while the carried band is 1e-32.22. B_1 is relative to max|S| per field (U, V, X, c, G) and H is hp's absolute
  p, m, c residual; that unit difference is not checked. Step 1 at D 1e3 does not use H.
- jobH2's D 2e4 scans were stopped by hand at 19:38:50 UTC (ksband_D20000_h13_qd after 13 min; the dd scan not run):
  their values feed no verdict. Its partial log stays.

## Step 1's second D: D 4000 (plan recorded 2026-11-30 19:43 UTC, before the run)

t5's two messages, verbatim, received after the post of 7289759717 and before this record:
"t5 to t5d (#1129): agreed on both. 1. Step 1's second D is D 4000, by a direct a = 4 series with the D 1e3 bars (band
1 at z_J 2/3 <= 1e-30, plant and z 1/2 control). Post the change before the run: "D 2e4 replaced by D 4000 because a
direct series at D 2e4 costs about 353 h and inference (ii) failed its validation". With D 1e3, 2000 and 4000 measured,
report band 1 at 2/3 against N with a fit, and give D 2e4 only as an extrapolation of that fit, labelled so (no verdict
rests on it). Steps 2 and 3 at D 2e4 are the direct tests at that D. 2. The H/B_1 gap: record it as an open discrepancy
on #1129 (what each measures, the 13.1 decades at D 1e3), and investigate after step 2's D 1e3 verdict; route (ii) is
not used anywhere until it is explained. Run D 4000 when a heavy slot frees (step 2's P1 first)."
"t5 to t5d (#1129), Nathan (verbatim): "let's not put anymore work into route 2, it is not working out". So route (ii)
(the bound from hp's band H) is dropped: no investigation of the H/B_1 gap; record on #1129 that it is dropped by
Nathan's word, with the two failed validations as they stand. Everything else unchanged: step 2 at D 1e3, then step 1
at D 4000 by the direct a = 4 series."

- Change: D 2e4 replaced by D 4000 because a direct series at D 2e4 costs about 353 h and inference (ii) failed its
  validation.
- Route (ii) is dropped by Nathan's word. Its two validations stand as failed (D 1e3 -3.93 decades, D 2000 -15.62).
  The H/B_1 gap stays an open discrepancy and is not investigated. H is the change in hp's absolute horizon-block
  residual (p, m, c rows at x_l) when hp's a = 8 horizon series stops at order N. B_1 is ampl's sum of the series' terms
  of order N and above at z, over max|S| per field (U, V, X, c, G). At D 1e3, H is 13.10 decades below B_1(1/2) carried
  to x_l by w^N.
- State: `states/I1098-mac-a_ladder_records_D4000_release_ls_h23_D4000.0000.npz`, Delta
  1.6464857942000993009038711500899 (equal to main hp/data/delta_all.csv's D 4000 row to the 32 digits printed), ks
  4717, a 9.995.
- Series: `ampl.py run STATE mob1129 2800 326 ampl_D4000_a4_b326_K2800.npz --hmob=4` (N 1999; K 1.40 N, as at D 1e3), nice
  10, in the heavy slot k0_data frees (`jobF.sh`). Time estimate 7.5 h (K^2.51 from the D 1e3 and D 2000 runs).
- Evaluation: `evalA.sh D4000_a4 ampl_D4000_a4_b326_K2800.npz 1999` (band1_join.py and a0tail.py at z_J 2/3 and 1/2),
  and band1_join.py at z_J 2/3 with `--plant=2300`.
- Bars (D 1e3's): PASS iff B_1(2/3) + tail <= 1e-30. The value counts only if its tail bound is at most 1e-6 of B_1 and
  A_0's T(N - 1) is at most 1e-6 of B_1 at z 2/3 (the a = 4 check). The plant at order 2300 must be read to 1%.
- The z 1/2 control: at D 1e3 it fired on the a = 1 series by divergence (r 1.17 at t 1/3, tail infinite), not by
  band 1's size. On the a = 4 series at D 1e3, B_1(1/2) is 1e-40.05 with tail 1e-55.01 and passes the 1e-30 bar. On the
  a = 4 series at D 4000 it is therefore expected not to fire. It runs and is reported as a measurement; the control
  that must fire is the plant.
- Fit, fixed before the D 4000 value is read: log10 B_1(2/3) = alpha + beta N by least squares on N 499, 999, 1999.
  The points are a = 4 at 326 bits at each D: D 1e3 ampl_D1000_ladder_a4; D 2000 jobLad4's ampl_D2000_a4_b326_K1350
  when it lands, until then the a = 8 value, named; D 4000 this series. Reported: alpha, beta against
  log10((1 - z)/z) = -0.30103, each point's residual, and log10 B_1(2/3) at N 9999 (D 2e4) labeled "extrapolation of the
  fit, no verdict rests on it", with the range of the three two-point lines (an estimator range, not an error bar).
- No precision check at D 4000; it is not among D 1e3's bars.
- Queue: jobT.sh and jobA4b.sh (still waiting, nothing run) are stopped. `jobF.sh`: after k0_data, the D 4000 series,
  its evaluations, then jobA4b's D 2000 a = 4 213-bit series. `jobT2.sh`: after jobLad4, jobT's two D 2e4 join starts.

## Step 1's bar corrected to 1e-60 (recorded 2026-11-30 19:47 UTC, before the D 4000 run)

t5's message, verbatim (received after the post of 7289859337 and before this record):

> t5 to t5d (#1129): your flag shows my bar was wrong. I called 1e-30 "a thousandth of the Delta-equivalent bar"; with
> your measured gain of Delta to band content at the join (3.2e10 at D 1e3), Delta to 1e-26 needs band 1 <= about
> 3e-37 in the worst case, so 1e-30 is far too loose, and it does not separate z 1/2 (1e-40.05 at a = 4) from z 2/3.
> Correction, stricter, posted before the D 4000 run: step 1's bar is 1e-60 at every D (a thousandth of 1e-26 / gain
> for gains up to 1e31). Under it the z 1/2 measurement on the a = 4 series (1e-40.05) is again a control that must
> fail, and the plant at order 2300 must fire. Re-judge D 1e3 under 1e-60 in the same post (1e-190.77 passes; z 1/2
> at a = 1 diverges, at a = 4 fails). Say in the post that the 1e-30 bar and its "thousandth" reasoning were t5's
> error.

The 1e-30 bar and its "thousandth" reasoning were t5's error (t5's word above). The bar is 1e-60 at every D, for D 1e3,
2000 and 4000 alike.

Judge: `planted/step1_judge.py` (band1_join.py's own verdict line keeps its fixed 1e-30 and is not used). Step 1 at a
D passes iff
- the main value, B_1 + tail at z_J 2/3, is at most 1e-60, with its tail bound at most 1e-6 of B_1 and A_0's T(N - 1)
  at most 1e-6 of B_1 (a = 4 series);
- the plant (B_1 set to 1e-25 at one order past N) is read to 1% and fires the bar;
- every control fails the bar: z 1/2 on the a = 4 series, and at D 1e3 also z 1/2 on the a = 1 series (no tail bound:
  its series diverges there).

The judge's own controls (D 1e3 inputs): `--mutate=bar` judges at 1e-200 and must FAIL (step1_judge_mut_bar.log, rc 1);
a control given the z 2/3 value must PASS the bar and so FAIL the step (step1_judge_ctl_nofire.log, rc 1); at the old
1e-30 the z 1/2 control on the a = 4 series passes the bar and the step FAILS (step1_judge_bar30.log, rc 1), which is
the defect t5's correction removes.

### D 1e3 re-judged under 1e-60

| series | z_J 2/3: B_1 + tail | A_0's T(N - 1) | plant (order 600) | z 1/2 control | verdict | file |
|---|---|---|---|---|---|---|
| a = 1, 641 bits, K 699 | 1e-190.77 (tail 1e-198.09) | (not given) | read 1.000000, fires | a = 1: 1e-42.46, no tail bound: fails; a = 4: 1e-40.05: fails | PASS (rc 0) | step1_D1000_bar60_a1.log |
| a = 4, 326 bits, K 700 | 1e-190.77 (tail 1e-239.88) | 1e-202.53 (-11.76 decades) | read 1.000000, fires | a = 4: 1e-40.05: fails | PASS (rc 0) | step1_D1000_bar60_a4.log |

### D 4000 under 1e-60

jobF's runs are unchanged (the a = 4 series at 326 bits to K 2800, evalA at both z, the plant at order 2300). The judge
is `step1_judge.py --main=band1_D4000_a4_zJ0.667.json --a0=a0tail_D4000_a4_zJ0.667.json
--plant=band1_D4000_a4_zJ0.667_plant2300.json --ctl=band1_D4000_a4_zJ0.5.json --json=step1_D4000_bar60.json`. The fit
and the D 2e4 extrapolation stay as recorded above.

## Step 2 at D 1e3: P1's result (recorded 2026-11-30 19:51 UTC)

P1 (`start/D1000_zJ0.667.npz --kc 240`, kfreeze 31, freeze_m 0, two_pi 1, dDelta 1e-10): **FAIL** (rc 1; step2/
D1000_zJ0.667_kc240.log, .jsonl, .json, .npz). So step 2 at D 1e3 FAILS as written, whatever C1, P2 and C2 give; they
run as planned in jobLad4.

| it | max \|F\| | after | smallest / largest LU pivot | gain | bound | Delta - Delta_ref after |
|---|---|---|---|---|---|---|
| 0 | 6.788e-14 | 7.058e-26 | 1.59e-16 / 8.92 | 1.139e16 | 8.04e-10 | +1.0000058e-10 |
| 1 | 7.058e-26 | 1.241e-53 | 2.52e-29 / 8.92 | 2.770e30 | 3.44e-23 | +1.0000058e-10 |
| 2 | 1.241e-53 | none of 7 trials lowered it | 1.50e-56 / 8.92 | 5.398e57 | | (step rejected) |

- max |F| falls quadratically while Delta stays at the planted shift: the steps moved Delta by 5.73e-16 in all
  (dDelta of it 0; 1.6e-28 at it 1), while the other unknowns moved up to 9.0e-13. The Delta - Delta_ref values are
  from the log's 40-digit Delta and Delta_ref, in mpmath.
- The smallest LU pivot falls with max |F| (1.6e-16, 2.5e-29, 1.5e-56 at max |F| 6.8e-14, 7.1e-26, 1.2e-53), and the
  gain with it. That is the signature of a Jacobian that is singular at the root the iterates approach. Together with
  the quadratic fall of max |F| it points to roots that are not isolated: near this start, the factored system at the
  join z 2/3 (kc 240, ks 160, a 1) is solved with Delta left at Delta_ref + 1e-10.
- At it 2 the step is dominated by that direction (|dz| 1.34e-6, dDelta 5.0e-7). Along it max |F| grows as the
  square of the step length: 1.54e-13 at lambda 1, 3.75e-17 at lambda 1/64, a factor 4 per halving.
- Against the plan's reported comparison: the first step's gain, 1.1e16, is not comparable with the x 0.7 runs'
  1.2e56, because the gain grows as the iterates near the root. At the last LU (max |F| 1.2e-53) it is 5.4e57.
- What this says about option (a): band 1 at z 2/3 is 1e-190.77 (step 1), so with the join there the band is not what
  leaves Delta free. The near-null direction of the x 0.7 runs is not removed by moving the join to 2/3 at D 1e3.

## The null-vector diagnostic: t5's hypothesis and its tests (written 2026-11-30 19:56 UTC, before any vector at z 2/3 or z 1/2 is computed)

t5's message, verbatim (received after the post of 7290041474 and before this record):

> t5 to t5d (#1129): read both posts; the P1 failure is clear and well measured.
> (i) Stop jobF's D 4000 series (do not let it start); step 1 matters only if a join can pass step 2. Let C1, P2 and C2
> finish as planned and report them.
> (ii) Yes, run the null-vector diagnostic now, by block as you listed. Test this hypothesis with it, written before
> you read the vectors: the null space is horizon regularity left unimposed. Regularity at the SSH removes the singular
> branch with exponent sigma_j = (n/2 - 1 + g - i j omega)/(1 - g), about N for every harmonic j, and a horizon series
> cut below order Re sigma_j never sees that condition, wherever the join is. Predictions: (a) the near-null dimension
> is the number of free harmonics + 1 (Delta), as the 32 found; (b) each null vector's horizon-side part is dominated
> by one harmonic's data at the SSH (m_h or c there) rather than by interior or node values; (c) the near-null
> directions persist at the join at 1/2 and at 2/3 alike. If (a)-(c) hold, A_0 alone cannot fix Delta at any join, and
> the condition that does is the series' resonant order ~N per harmonic: route (b) (b_0 / that order stably) or
> #1131's connection formula, not (a). Post the vectors and the verdict on the hypothesis before choosing.

(i): jobF had started the D 4000 series at 19:48:31, when k0_data ended. It was stopped by hand about 4 min in (runs_i.txt).

**What is computed.** `planted/null_harm.py` (new) works at a converged factored state:
- the k = 64 smallest singular values of the factored Jacobian, with their right vectors (unknowns) and left vectors
  (rows), by sub.py's block power iteration on J^-1 through newton_s's octo-double LU (4 iterations, seed 1129);
- each right vector split by block: p1, c0, the node's p, m and c, m_h, and Delta;
- each block split by harmonic on the half grid, theta_j = pi j / M, j < M. p1, p, m and m_h take the odd harmonics
  k = 1, 3, ..., 47; c0 and c take the even ones, k = 0, 2, ..., 48. The transform is orthonormal, so the squared
  shares add to 1.

It runs on three states:
- P1's final state (z 2/3);
- C1's final state (z 1/2), when C1 ends;
- the x 0.7 result already on disk (`sub_D1000_kc240_xl_fm0.npz`, z 0.49), re-read by the same analysis.

**Limits.**
- The solves keep the leading double of each part. So singular values more than about 16 decades above sigma_1 are
  not resolved. At x 0.7, sigma_33 to sigma_63 sit at one value, 1.683e-42, about 1e16 sigma_1: that is this floor,
  not a measurement.
- Inside a cluster of near-equal sigma, singular vectors are defined only up to a rotation. So the per-vector readings
  of (b) are also given for the subspace as a whole.

**Near-null dimension d.** d is the number of sigma_i below the largest ratio sigma_{i+1}/sigma_i among the 64, if that
ratio is at least 1e6. Otherwise there is no gap: d is undefined, and (a) fails.

**(a) d = the number of free harmonics + 1.** The count, fixed now:
- p's odd harmonics k <= kfreeze are free. At kfreeze 31 these are k = 1 to 31: 16 harmonics, 32 real dofs (cos and
  sin).
- The phase row fixes one combination, which leaves 31.
- Delta adds one, so d_pred = 32.

(a) holds at a join if d = d_pred exactly.

Supplementary test of the count (mine, not in t5's message): the P1 state with the Jacobian formed at kfreeze 15. p's
horizon rows for k = 17 to 31 are then pins on p1, and the other rows are unchanged, so d_pred = 2·8 - 1 + 1 = 16. It
is reported with (a) and judged by the same rule.

**(b) The SSH data dominate.** It is read on the d - 1 null vectors other than the one with the largest |v_Delta|. For
each of them:
- (b1) m_h carries the largest squared norm of the four blocks p1, c0, node (p, m and c together) and m_h;
- (b2) within m_h, one harmonic (cos and sin together) carries at least half of the block's squared norm.

(b) holds if (b1) and (b2) both hold in at least 3/4 of these vectors, and m_h carries the largest share of the
subspace's squared Frobenius norm among the same four blocks. c at the SSH is not an unknown of the factored system,
whose horizon data are m_h only, so (b) is read on m_h.

**(c) Persistence.** d equals d_pred at z 1/2 (C1's state) and at z 2/3 (P1's). x 0.7 (z 0.49) is read from the file
on disk. Reported, not judged: the cosines of the principal angles between the two joins' subspaces, restricted to
their join-independent parts (p1, c0, m_h and Delta).

**Verdict.** The hypothesis is supported if (a), (b) and (c) all hold. It is rejected if any fails, and the post names
which. Left vectors are reported by row block (centre p, m and c; horizon p, m and c; the phase row), not judged.

**Control (planted, through the same analysis code).** A synthetic orthonormal basis:
- 31 vectors, each one m_h harmonic dof with a 0.1 admixture in the other blocks;
- one Delta-dominated vector;
- the rest random;
- sigma from 1e-58 to 1e-54, then 1e-42.

The analysis must report d = 32 and (b1) and (b2) in all 31. `--mutate=shift` moves the block layout by M, so m_h is
read at c's slice, and (b) must FAIL. The script exits 1 if the planted check fails.

## Correction to the route (ii) record (2026-11-30 20:13 UTC)

t5's word: Nathan's "route 2" meant the ladder fit (#1125, closed), not route (ii); the relay misread it. Route (ii) stays
as it stands: it failed its two validations and no verdict uses it. The H/B_1 gap is an open discrepancy of the fast
method, to investigate after the null-vector verdict. Comment 7289859337 carries the same correction. Nathan also
said that all D 1e6 work goes to the fast method alone.

## The null-vector diagnostic: results and verdict (recorded 2026-11-30 20:23 UTC)

Runs (`runs_i.txt`): `null_harm.py run` on P1's final state (z 2/3) at kfreeze 31 and at kfreeze 15, and on C1's final
state (z 1/2). `null_harm.py read` on the x 0.7 vectors (`sub_D1000_kc240_xl_fm0.npz`). All exited 0. The planted
check PASSes (`null_harm_planted.log`, rc 0), and its control `--mutate=shift` FAILs as it must
(`null_harm_planted_mut_shift.log`, rc 1). sigma converged to 3e-15 in log10 over the last two iterations.

| join (node x) | Jacobian's kfreeze | sigma_1 | sigma_d | sigma_{d+1} (floor) | d | d_pred | (a) | (b1), (b2), both | subspace shares p1, c0, node, m_h | Delta in subspace |
|---|---|---|---|---|---|---|---|---|---|---|
| x 0.7 (z 0.49) | 31 | 1.682e-58 | 2.469e-54 | 1.683e-42 | 32 | 32 | holds | 0, 4, 0 of 31 | 0.761, 0.003, 0.149, 0.087 | 0.999990 |
| z 1/2 (0.7071) | 31 | 7.827e-59 | 1.779e-54 | 7.199e-43 | 32 | 32 | holds | 0, 6, 0 of 31 | 0.762, 0.003, 0.150, 0.086 | 0.999990 |
| z 2/3 (0.8165) | 31 | 2.902e-58 | 1.308e-55 | 2.905e-42 | 32 | 32 | holds | 0, 10, 0 of 31 | 0.765, 0.003, 0.151, 0.081 | 0.999989 |
| z 2/3 (0.8165) | 15 | 1.163e-57 | 1.164e-55 | 1.164e-41 | 16 | 16 | holds | 0, 4, 0 of 15 | 0.541, 0.004, 0.292, 0.163 | 0.999989 |

- sigma_{d+1} sits at the solves' floor (about 1e16 sigma_1) in every run, so the gap is at least 11 decades.
- "Delta in subspace" is |V[Delta, :d]|^2, the share of e_Delta inside the near-null subspace.
- **(c), join-independence** (`null_extra.log`, `null_harm_cmp_*.log`). On p1, c0, m_h and Delta, the relative part of
  one join's subspace outside another's is 1.06e-12 (z 1/2 against x 0.7), 3.14e-13 (z 2/3 against x 0.7) and 8.01e-13
  (z 2/3 against z 1/2). Every principal-angle cosine is 1.0000.
- **Structure, reported, not judged.**
  - p1's part covers each free harmonic: in the subspace's squared Frobenius norm, 0.34 at k 1 and 2.00 at k 31 (of 2
    dofs each), and 0.00 above kfreeze.
  - m_h's part lies on harmonics 1 to 19, falling from 0.61 (k 3) to 0.01 (k 19). At kfreeze 15 it stops at k 15.
  - The node's p and m move opposite: cos(p, m) is between -0.9882 and -0.9999 in every vector of every run.
  - The left vectors have weight only in the centre and horizon p and m rows (0.25 each). cos(u_cp, u_hp) and cos(u_cm,
    u_hm) are -1.0000, and the cc, hc and phase rows carry 0.00. So what is near-degenerate is the matching of p and m
    between the centre series and A_0 at the node.
- **(b) fails** at every join, as a subspace property (the Frobenius shares are rotation-invariant): m_h carries 0.08
  to 0.09 and p1 0.76. No vector has (b1). (b2) holds in 4 to 10 of 31.

**Verdict.** The hypothesis is rejected as stated: (b) fails, while (a) and (c) hold. The null vectors are the free
harmonics of the centre data p1, with node p = -m and a spread of low m_h harmonics. They are not one SSH harmonic each.

**What the runs establish for the route choice (facts, the choice is t5's).**
- A_0 at any join leaves the same 32 directions free, and Delta lies in them to 0.99999.
- The near-null count equals the free real dofs of p1 (2 per harmonic up to kfreeze, minus the phase row, plus Delta):
  16 at kfreeze 15 and 32 at kfreeze 31.
- The full horizon series lifts them. full1 (x 0.7, ks 1517, a 8) returned Delta to +1.742e-17 from +1.0000005e-10, with
  a Delta gain of 3.179e10, against 1.225e56 for A_0 alone.
- The content that lifts them enters just past order N (probe_ks, x 0.7, a 1). The horizon p rows' Delta derivative
  from orders above 160 is 6.4e-79 through order 505 (N + 6), 5.1e-68 through 520, 2.8e-40 through 560, 8.7e-6
  through 700 and 8.8e-3 through 950. A_0's own is 3.862e-4.

**Also.**
- C1 (z 1/2, the control) ended rc 1 at 20:03:35, with Delta - Delta_ref +1.0e-10, max |F| 3.710e-53 and gain
  7.992e55. It fails as it must, but for P1's reason, so it does not separate the joins.
- P2 (kc 280) repeats P1's first two steps in every printed value but the timings.
- `sub.py`'s last column, "top harmonic of v_p", is the grid index of max |v_p|, not a harmonic. That column was never
  posted. `null_harm.py` gives harmonics.

## Route (b), measurement 1: the N-scaling of beta_N's loss in w (written 2026-11-30 20:29 UTC, before the D 2000 w runs)

t5's message after the null-vector verdict, verbatim:

> t5 to t5d (#1129): verdict read; my mechanism was wrong in (b), and your left-vector reading (the p/m matching at the
> node) plus probe_ks (the Delta derivative entering through orders 505-950, i.e. band 1) settle it: the join stays near
> z 1/2 where band 1 is O(1), and band 1 must be computed. Route (b), with #1131 as the blocked fallback. First
> measurements, criteria written before each run, cheapest first:
> 1. N-scaling of the w route: beta_N's loss in w (a -> infinity) at D 2000 (N 999), 106 vs 326 bits, and at D 4000 if
> the two disagree on the trend. At N 499 it was 7.38 decades; if it stays bounded or grows slowly, beta_N in qd is
> accurate to the bar at every D.
> 2. Band 1's own recurrence: from a seed b_0 (taken from the 641-bit series), run L_E[A_1] = -R(A_0)/E_N forward through
> order 2N - 1 at 106 and 212 bits against the 641-bit split, and report the loss by order. Band 1 must come from this
> recurrence, so its stability is the other half of (b).
> 3. Then the link between them: b_0 at the join's a from the w data (the identity's cancellation at small a was the loss
> before), or band 1 formed directly in w at a join with w_J < 1 where A_0^w converges, whichever 1 and 2 make stable.
> Derivation first.
> Let P2 and C2 finish and report them; no new work on the moved join.

Stopped on this word: jobT2 (the D 2e4 join starts), at 20:28:55 while it waited; and jobLad4's D 2000 a = 4 series,
by `jobStopLad4.sh` once C2 ends (`runs_i.txt`, `runs_step2.txt`).

**Runs.** The D 2000 state (`I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz`, the one the a = 8 runs
used) in w (`planted/mobw`, `--hmob=inf`), at 106 and 326 bits, K = N = 999. `ampl.py cmp ... 106 --K=999`.
`jobW2.sh` runs them.

**Measured.**
- L(N) = log10(eps_N / 2^-106), with eps_N = rel(N), the largest over U, V, X, c and G. At N 499 the value is
  cmp_D1000_w_b106_b326_K499.json's 7.38.
- G, R and W from judge_qd.analyse.
- s_late, the slope of log10 rel over orders N/2..N (reported).

**Rule** (`planted/judge_wN.py`).
- Three forms are each fitted exactly through N 499 and 999:
  - log: alpha + beta log10 N;
  - power: c N^p;
  - line in N.
- Prediction at D 2e4, 1e5, 2.5e5 and 1e6, with N = (D - 2)/2: log10 eps_qd = log10 2^-212 + L(N).
- Bar: eps_qd <= 2.3e-25, which is L <= 39.18. With hp's qd at about 2^-209 it is L <= 38.27; this is reported.
  - The bar is the y_N bar of the earlier rules: Delta shift <= eps 4.4e-2, with the factor measured at D 1e3, a = 1.
  - The factor for beta_N as A_1^w's seed is not measured. Measurement 3 measures it.
- Verdict per D:
  - PASS if every kept form is at or under the bar;
  - FAIL if every kept form is above it;
  - OPEN otherwise.
- D 4000 (N 1999, 106 and 326 bits) runs iff some D is OPEN with two points. t5 calls this the two disagreeing on the
  trend.
- After D 4000, a form is kept iff its two-point fit predicts L(1999) within 0.3 decades. Kept forms are refitted by
  least squares through the three points, and the verdicts are taken over them. If no form is kept, there is no verdict.
- The 0.3 tolerance is 5x the spread of L at N 499 over a = 63, 511 and infinity (7.32 to 7.38).
- Saturation (rel > 1e-3 at some order) makes L a lower bound, so only FAIL verdicts stand.

**Reference.** The 326-bit run's own error is not checked at D 2000. Its expected size is 2^-326 10^L. At D 1e3,
a = 8, 326 against 641 bits read 1.291e-84 at order N.

**Controls.**
- Each cmp's `--mutate=scale` must fire, and `--mutate=scale_km1` must not.
- `judge_wN.py --selftest` plants a log, a line and a power law at N 499, 999 and 1999. It must recover the planted
  form's kept set and the true verdicts, and find D 4000 due from two points of the log case. It passed, rc 0, in
  `judge_wN_selftest.log`.
- Under `--mutate=tol` (tolerance 30) the selftest must fail. It failed, rc 1, in `judge_wN_selftest_mut_tol.log`.
- One fix before any data: the planted power law's expected verdicts were written by hand as PASS, PASS, FAIL, FAIL. At
  D 1e5, L = 7 (49999/499)^0.5 = 70.1 is above the bar, so the true list is PASS, FAIL, FAIL, FAIL. The expectation was
  corrected to the truth the code computes. No threshold changed.

**Reported beside the rule:** G and R against N, and the window W.

## Route (b), measurement 2: band 1's own recurrence (written 2026-11-30 20:51 UTC, before any run)

> 2. Band 1's own recurrence: from a seed b_0 (taken from the 641-bit series), run L_E[A_1] = -R(A_0)/E_N forward
> through order 2N - 1 at 106 and 212 bits against the 641-bit split, and report the loss by order. Band 1 must come
> from this recurrence, so its stability is the other half of (b).

What runs (`planted/band1_rec.py`):
- The recurrence L_E[A_1] = -R(A_0)/E_N, solved order by order for j = 0..N-1 in mobius_mp's step order: q, X, G, then
  c one order ahead, P, then Q one order ahead. Every band-1 derivative carries the conjugation d_t -> d_t + N/(t(1-t)),
  so h D has the stencil [(N+j+1), (a-1) j + N a, -a (j-1)]/(1+a). Every product is linearized at A_0, the 641-bit
  series' orders 0..N-1 rounded to the working precision.
- b^P_{N-1} needs the E^2 term (derive_band1.py check 5) and is not formed. U and V are reported through j = N-2; Q =
  U - V, X, c and G through N-1.
- The forcing: R(A_0) at orders N-1..2N-1 is formed exactly from the rounded A_0 and omega D (python-flint fmpz_poly,
  r0_forcing.py's five equation forms). Then F_i = -(1+a)^-N sum_l (-1)^l C(N,l) R[N+i-l] is formed exactly and
  rounded to the working precision. The loss reported is the recurrence's plus A_0's rounding, not the forcing's
  formation in floating point.
- Arithmetic: python-flint arb at the working precision B. The midpoints are the B-bit values; the radii are a
  rigorous bound for the arithmetic, given the rounded inputs.
- Unseeded: b_0 comes from the forcing (C and A at order -1 give c_0 and Q_0; X, G and P at order 0 follow). Seeded:
  b_0 is the 641-bit split's b_0 rounded to B.

Checks and criteria:
1. Planted (`band1_rec.py planted`): D 40 (N 19), M 8, a = 1, 400 bits, Q_0 = 0.3 times a standard normal (seed 1),
   omega 1.7. mobius_mp's horizon series to order 2N + 2, its split b_j (j <= N-1, exact inverse transform), against
   the recurrence from its A_0. PASS iff the largest relative difference over fields and j (max_theta |db| over
   max_theta |b|) is at most 1e-80. The control `--mutate=Na` drops the conjugation's constant N a/(1+a) from h D and
   must FAIL.
2. Reference (D 1e3: ampl_D1000_b641.npz with its state D1000_kc240_xl_fm0.npz, a = 1, N 499): the 641-bit recurrence
   against the 641-bit split for j <= K - N = 200. The split's error at j is 10^(lost_j + eps), with eps = -154.2
   (r0_D1000's error of the series past N) and lost_j its cancellation. PASS iff the relative difference is at most
   10^(lost_j + eps + 2) at every j <= 200 where lost_j + eps <= -40. The two share A_0 and omega; the split reads the
   series past N, which the recurrence never reads. The 641-bit run is a reference at j only where its arb radius,
   relative, is at most 1e-80.
3. Measurement: loss(j) = log10(rel(j) / 2^-B), rel(j) the largest relative difference over fields of the B-bit
   recurrence from the 641-bit one, at B = 106 and 212, seeded and unseeded. A 641-bit run with A_0 rounded to 106
   bits (cond) separates A_0's rounding from the arithmetic. Verdict:
   - STABLE iff max_j loss(j) <= 10 in all four runs;
   - UNSTABLE iff the unseeded 106-bit run has rel(j) >= 1e-6 at some j <= N-1;
   - otherwise BOUNDED, with the largest loss and its order.
   Reported: loss(j) at j 0, 1, 2, 5, 10, 20, 50, 100, 200, 300, 400 and N-1; the slope of loss(j) over j >= N/4 in
   decades per order; the arb radius; the B-bit forcing's difference from the 641-bit one.

## Measurement 2: the 641-bit reference was wrong, and why (recorded 2026-11-30 21:21 UTC)

**Discrepancy.** jobB1's refcheck failed (rc 1, `planted/band1_refcheck_D1000_lu.log`). The 641-bit band-1 run missed
the exact split by 149.6 decades of relative error at U, j 3, against a bar of -154.1, and its error grew 11.7 decades per
order: -61.2 at j 10, +45 at j 20.

**Cause: FLINT's choice of solver, not the recurrence.** python-flint's `arb_mat.solve` with no algorithm takes FLINT's
default. At prec > 10 n it switches to interval LU, and n is 48 here.
- Measured switch, on the same X system: rel radius -143.6 at 479 bits under the default and precond, -139.8 under lu;
  at 481 bits the default gives -139.7, the same as lu, and precond gives -144.1.
- Interval LU inflates radii at each solve (wrapping). arb then computes the midpoints only to the accuracy the radius
  claims, so the midpoints lose digits with it.
- The 106- and 212-bit runs fall under the switch and used precond. Their radius grows about 0.84 decades per order,
  and through j 10 they agree with the 641-bit run within 2.2 to 2.6 decades of 2^-106 (the 106-bit seed-0 run,
  `cmp_band1_D1000_b106_s0_vs_lu.json`). Past j 10 the 641-bit run had already lost its digits.
- The D and M probes at 900 bits under lu grew 1.0 to 5.9 decades per order, more at larger M. That is wrapping's
  signature: it grows with n.

**Fix.** `band1_rec.py --solve=precond` is now the default and is recorded in each run's meta; `--solve=lu` reproduces
the fault.
- D 40, M 32, 900 bits, planted: worst rel 1e-145.9 under lu, 1e-254.8 under precond.
- jobB1's outputs are kept with an `_lu` suffix. Its cmps against that reference are named `*_vs_lu`, and nothing is
  read from them.

**Rerun.** `jobB2.sh` reruns the planted check and its Na control, the D/M probes, the 641-bit reference and its
refcheck, and the comparisons of the 106- and 212-bit runs. Those runs are reused, since they took precond. Then come
cond106 (A_0 rounded to 106 bits, at 641), b106_F641 (forcing exact at 106) and judge. The criteria are unchanged from
the section above. Log: `planted/runs_b1.txt`.

## Measurement 2: precond also fails; midpoint arithmetic and its amended criteria (written 2026-11-30 21:26 UTC, before any mid run on D 1e3)

**precond is not enough.** jobB2 was stopped at 21:23 (`planted/runs_b1.txt`).
- The 106- and 212-bit runs of jobB1, made under precond, differ from each other with loss 2.2 to 2.6 at j <= 10.
- From j 10 the loss rises 0.88 decades per order, the rate of their radius growth: 11.2 at j 20 and 32.0 (no digits
  left) at j 50.
- It falls back to 1.65 at j 150 and stays between 2 and 4 through j 400. Their X and G midpoints are exactly 0 from
  j 100 on.
- The planted probes under precond lose 0.87 decades per order from j 10 at D 200, M 8.
- So arb truncates midpoints to the accuracy the radius claims, and any radius growth from wrapping becomes real loss.
  A rigorous ball bound and a floating-point loss are different things, and the measurement asks for the second.
- Files: `cmp` of b106_s0 against b212_s0 in `band1_b106_vs_b212_s0_precond.log`; the probes in
  `band1_probe_NM_precond.log`.

**Midpoint arithmetic** (`band1_rec.py --arith=mid`, now the default). Every stored value drops its radius, and the X
and P solves are arb_mat.solve's approx, an LU with partial pivoting on midpoints. That is floating point at B bits,
the arithmetic hp's dd and qd perform. `--arith=ball` keeps the earlier path as the control.
- Planted, D 40 M 8 at 400 bits: PASS, worst 1e-109.5 (ball: 1e-106.2). `--mutate=Na` fires, rc 0.
- D 40 M 32 at 900 bits: 1e-267.5, flat over j (ball lu 1e-145.9, ball precond 1e-254.8).
- D 200 M 8 at 900 bits: from 1e-266.3 at j 10 to 1e-219.1 at j 97 (ball precond 1e-190.4). This is reported, not
  explained: the plant's own split, which cancels across C(99, l), or the recurrence. The D 1e3 runs separate the two.

**Amended criteria.** Only the reference's trust changes. Criteria 1 and 3 and the verdict rules are as written above.
- Criterion 2's refcheck (j <= 200, against the exact split) is unchanged.
- The trust rule "arb radius at most 1e-80" is replaced: a second mid run at 900 bits (ref2) is made, and the 641-bit
  run is a reference at j iff it differs from ref2 by at most 1e-80 relative (`cmp --ref2=`).
- Runs (`planted/jobB3.sh`):
  1. b641 and b900;
  2. the refcheck;
  3. b106 and b212, seeded and unseeded, each with its cmp against b641 with ref2 b900;
  4. cond106 and b106_F641 with their cmps;
  5. judge.
- jobB1's ball-precond 106- and 212-bit runs are kept with the suffix `_precond`.

## Measurement 1: result (recorded 2026-11-30 21:27 UTC)

**PASS at every D.** beta_N's loss in w is smaller at N 999 than at N 499, so D 4000 is not due under the rule.

| N | D | eps_N (b106 vs b326, at order N) | L = log10(eps_N / 2^-106) | G (fast windows) | R | s_late, decades per order |
|---|---|---|---|---|---|---|
| 499 | 1000 | 2.969e-25 | 7.38 | 0.35 (orders 8-9) | 7.03 | +3.75e-3 (orders 249-499) |
| 999 | 2000 | 2.946e-28 | 4.38 | 0 | 4.38 | +1.14e-3 (orders 499-999) |

- Predicted L, with every form kept (two points, no D 4000), against the bar L <= 39.18:

  | D | log | power | line | verdict |
  |---|---|---|---|---|
  | 2e4 | -5.59 | 0.77 | -49.68 | PASS |
  | 1e5 | -12.55 | 0.23 | -289.94 | PASS |
  | 2.5e5 | -16.52 | 0.12 | -740.43 | PASS |
  | 1e6 | -22.51 | 0.04 | -2992.89 | PASS |

- The log and line forms go below 0, which no loss can. They are extrapolations of a falling L, and the verdict rests on
  all three lying under a bar 38 decades above them; the power form, 0.04 to 0.77, is the physical one.
- The ± here: none. L is one measured difference per N, and the forms are exact two-point fits.
- Controls: `--mutate=scale` fired (d/m 1.000000 on every field), and `--mutate=scale_km1` did not fire (d/m <= 1e-6).
- Times: b326 20:30:11-21:17:07 (2809 s series), b106 20:35:41-21:17:35 (2511 s), from `runs_w.txt` and the logs.
- Files: `cmp_D2000_w_b106_b326_K999.{log,json}`, `cmpc_D2000_w_b106_b326_scale{,_km1}.log`, `judge_wN_2pt.{log,json}`,
  `ampl_D2000_w_b{106,326}.{npz,log}`.
- The two N use different states: D 1000's `D1000_kc240_xl_fm0`, and D 2000's ladder record
  `I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000`. Most of D 1000's loss builds over orders 0-100
  (7.5e-30 to 8.8e-27 on U), and D 2000 has no such rise (1.0e-29 to 2.6e-29). That difference is reported, not
  explained.
- Size: band-1 runs at 641 bits and above exceed 90 MB as npz (219 MB at 641), so they are stored gzipped
  (`band1_D1000_b641_lu.npz.gz`, 27.5 MB; `gunzip -k` restores the npz bit for bit).

## Measurement 2: result (recorded 2026-11-30 21:46 UTC)

**Verdict by the rule written before the runs: UNSTABLE** (`planted/judge_band1_D1000.{log,json}`). The unseeded
106-bit run's relative difference first passes 1e-6 at j 349 (`rel` in `cmp_band1_D1000_b106_s0.json`) and reaches
1e36 at j 430.

| B | seed | largest loss (decades) | at j | slope over j >= 124 (decades/order) |
|---|---|---|---|---|
| 106 | no | 71.54 | 430 | 0.1910 |
| 106 | yes | 71.54 | 430 | 0.1910 |
| 212 | no | 71.46 | 430 | 0.1910 |
| 212 | yes | 71.46 | 430 | 0.1910 |

- Reference: the 641-bit run passes its refcheck against the exact split (j <= 200): the largest rel - (lost + eps) is
  -34.86, against a bar of +2. It agrees with the 900-bit run to 1e-80 at all 499 orders and to 1e-149.5 at the
  last.
- Loss by order (106 bits, unseeded): 2.6 at j 0, 2.3 at j 10, 2.9 at j 50, 3.5 at j 100, 4.6 at j 200, 12.5 at j 300,
  50.7 at j 400, 71.5 at j 430, 43.5 at j 498.

**What the loss is: the coefficients' conditioning, not accumulated rounding.**
- The loss in decades is the same at 106 and 212 bits, and the seed changes nothing.
- cond106 (641-bit arithmetic, A_0 rounded to 106 bits) has the same profile: 2.6 decades over its 2^-106 input at j
  0, 48.7 at j 400. b106_F641 (106-bit arithmetic, forcing exact) has it too.
- The absolute error stays near 2^-B times the running peak of |b_j| (`absdiff_D1000_b{106,212}_s0.log`).
  - max over theta of |b_j| rises from 1e-20.5 at j 0 to 1e127.1 at j 250. It falls to 1e63.4 at j 430 and rises to
    1e108.5 at j 498.
  - The 106-bit error is 1e-28.4 to 1e-30.3 relative through j 250. It then holds at 1e98.7 to 1e99.3 through j 430 while
    b_j falls 64 decades.
  - The relative loss past j 300 is that dip.

**What it means at the join** (`band1_joinsum.py`; a = 1, z_J = 1/2, t_J = 1/3, w_J = 1, so the band-1 term is
A_1(t_J) = sum_j b_j t_J^j).
- **Band 1's t-series cancels 60 decades at the join.** The reference sum is |A_1(t_J)| = 1e-20.6 (U, max over theta),
  from terms up to 1e39.8 at j 124. The cancellation is 59.5 to 61.0 decades over the fields. The 641- and 900-bit sums
  agree to 1e-130 relative (`joinsum_D1000_b641_vs_b900.log`).
- **The value is well-conditioned, and its series is not.** The join's error, field U:

  | run | A_0 | arithmetic | error of A_1(t_J) | relative to A_1(t_J) |
  |---|---|---|---|---|
  | cond106 | 106 bits | 641 bits | 1e-48.7 | 1e-28.1 |
  | 641-bit sum of the exact b_j rounded once to 106 bits | - | exact | 1e8.4 | 1e29.1 |
  | b106_F641 | 641 bits | 106 bits | 1e10.2 | 1e30.9 |
  | b106_s0 | 106 bits | 106 bits | 1e10.3 | 1e30.9 |
  | b212_s0 | 212 bits | 212 bits | 1e-21.5 | 1e-0.9 |

  - In cond106 the per-order errors are as large as b106's (up to 1e8.1 at j 123), but they cancel as the solution's do.
    A_1(t_J) moves by 1e-28 relative under a 2^-106 change of A_0.
  - Rounding each exact coefficient once to 106 bits already costs 1e8.4. That is 58 of the 60 decades. The recurrence
    adds about 2, its loss over orders 100 to 130.
  - The late orders do not matter at t_J: the 106-bit error at j 430 weighted by t_J^j is 1e-106.
- Controls of `band1_joinsum.py` (`joinsum_plant_controls.log`). `--plant=124:1e-30` gives 1e9.8 at j 124, and
  1e-30 times the 1e39.8 term predicts 1e9.8. `--plant=400:1e-30` gives 1e-136.5 at j 400.
- The cancellation is measured at one N (499). How it grows with N is not measured.

**Consequence for route (b).** Band 1 cannot be summed from its t-coefficients at a = 1 and z_J = 1/2 in dd or qd. In
qd (b212) its error is 0.13 (U) to 13 (Q) times its value, and it fails every bar. This holds however the coefficients are computed, so the
recurrence's stability is not the obstacle. Measurement 3 has to form band 1 at the join in a form without this
cancellation, for example in w, as t5's message allows. The derivation comes first.
- The D 200, M 8 planted drift (above) fits the coefficients' conditioning seen here, but it was not separated at D
  200.
- Files: `band1_D1000_{b641,b900,cond106}.npz.gz` (gzip -9; `gunzip -k` restores them),
  `band1_D1000_{b106,b212}_s{0,1}.npz`, `band1_D1000_b106_F641.npz` with their logs,
  `cmp_band1_D1000_*.{log,json}`, `band1_refcheck_D1000.{log,json}`, `judge_band1_D1000.{log,json}`, `joinsum_*.log`,
  `absdiff_*.log`, `band1_joinsum.py`, `band1_absdiff.py`, `jobB3.sh`, `runs_b1.txt`.

## Route (b), measurement 3: band 1 at the z 1/2 join across the Moebius family (written 2026-11-30 22:19 UTC, before any run)

t5's request, verbatim: "For measurement 3, measure the whole Moebius family, not only its two ends: a = infinity (w)
converges badly at w_J = 1, and a = 1 cancels 60 decades, so an intermediate a may balance them. For band 1 at the z
1/2 join, tabulate against a in {0, 1/4, 1/2, 1, 2, 4, 16, infinity}: the cancellation (log10 of the largest term over
the value) and the terms needed for 1e-64 at t_J = 1/(2 + a). A usable a needs cancellation + 26 + margin below qd's 64
digits, with convergence by a bounded order. a = 0 gives t = 1 - z, t_J = 1/2, E_N = (t/(1 - t))^N. Write the criteria
first, as before; if no a works, the w resonance analysis (k = nu) and #1131's connection-formula route are next."

**Quantity.** For finite a, t = (1 - z)/(1 + a z), E_N = w^N = ((1 + a) t/(1 - t))^N, and the split Y = A_0 + E_N A_1
with A_0 = Y's t-orders 0..N-1 and A_1 = sum_j b_j t^j, b_j = (1 + a)^-N sum_(l <= min(N, j)) (-1)^l C(N, l)
y_(N+j-l). At z_J = 1/2, t_J = 1/(2 + a) and w_J = 1 for every a, so band 1's term at the join is A_1(t_J) =
sum_(k >= N) y_k t_J^k. For a = infinity, A_1 = sum_j beta_(N+j) w^j at w_J = 1.
- Per field f in U, V, Q = U - V, X, c, G: T_f(j) = max_theta |b_j| t_J^j and V_f = max_theta |A_1(t_J)|. The
  cancellation is C_f = log10(max_j T_f(j) / V_f), and C = max_f C_f. K_0 is the first order from which T_f(j) <= 1e-64
  V_f through the stored J, the largest over f.
- Series: `ampl.py run` (mobius_mp's mpmath series; the state's Delta; omega from the exact 2 pi) to K = N + J. The b_j
  are formed exactly from the stored decimals (fmpz_poly, y at 2^-4000), and the terms and sums in arb
  (`planted/band1_family.py`). a = 1 at D 1e3 is measurement 2's 641-bit recurrence run (`band1_D1000_b641`, refcheck
  PASS, equal to the 900-bit run's join value to 1e-130), with its J = 498.
- D: 1e3 (`D1000.npz`, the ladder record, M 48, N 499), and 250 (`D250.npz`, M 32, N 124) for the trend in N. The two
  states also differ in M.
- Orders and precision. D 1e3: K 1050 at 1300 bits (a = 0, 1/4, 1/2); K 950 at 641 bits (a = 2, 4); K 1200 at 641 bits
  (a = 16). D 250: K 824 (J 700) at 641 bits for every a, infinity included (mobw); a = 0 and 16 also at 326 bits.

**Model, written before the runs** (`family_model.py`, `family_model.log`). A_1 ~ b_0 (1 - t)^N + B(t), with B(t_J)
about b_0 and B's radius 1/a (z = infinity). Then C ~ max_j log10 C(N, j) t_J^j, at the hump j ~ N/(3 + a). K_0 is the
larger of the binomial part's last order above 1e-64 and B's (64 - log10((2 + a)/2)) / log10((2 + a)/a). At a = 1, N 499
the model gives C 61.0 at j 125; measurement 2 measured 59.5-61.0 at j 124. The model's C grows as c_1 N, c_1 =
log10((3 + a)/(2 + a)), at every fixed a. Its predictions:

| a | C, N 124 | C, N 499 | K_0, N 124 | K_0, N 499 | C, N 499999 |
|---|---|---|---|---|---|
| 0 | 20.7 | 86.4 | 125 | 448 | 88042 |
| 1/4 | 18.7 | 78.3 | 125 | 429 | 79847 |
| 1/2 | 17.0 | 71.5 | 125 | 412 | 73061 |
| 1 | 14.4 | 61.0 | 134 | 381 | 62466 |
| 2 | 11.0 | 47.0 | 212 | 333 | 48452 |
| 4 | 7.3 | 32.1 | 361 | 361 | 33471 |
| 16 | 2.1 | 10.6 | 1233 | 1233 | 11738 |
| infinity | | | none | none | |

So the model predicts that no fixed a works past D about 2800 (a = 16). An a growing as N/74 holds C at 32, but then
K_0 is about 0.94 N (472347 orders at D 1e6).

**Judged:**
- J1, usable at a measured D: C + 26 + 6 <= 64, that is C <= 32. The 6 decades are measurement 2's recurrence growth
  through j 200 (4.6) plus 1.4. K_0 must be reached within the stored orders, with the last 20 orders' terms at most
  1e-70 V_f. Otherwise K_0 is extrapolated from the root-test rate over the last 100 orders, and labeled extrapolated.
- J2, the Tier A and B D: C(N) = c_0 + c_1 N through N 124 and 499. a is usable at D iff C(N(D)) <= 32, for D 2e4,
  1e5, 2.5e5 and 1e6.
- J3, bounded order: K_0(N 499) / K_0(N 124) <= 1.5. A K_0 proportional to N gives 4, and one independent of N gives 1.
- Verdict: an a works iff it passes J1 at both D, J2 at every Tier A and B D, and J3. If none works, the w resonance
  analysis (k = nu) and #1131's connection-formula route are next.
- a = infinity: w_J = 1 lies on the w series' circle of convergence (the singularity at w = -1, z = infinity), so its
  K_0 is reported from the D 250 run, and it is judged by J3 only. It is not run at D 1e3.

**Checks.** A failed check voids that a's entry, which is then rerun.
- K1, precision. The split's loss F = max_j log10(sum_l C(N, l) |y_(N+j-l)| / |(1 + a)^N b_j|) is reported. The margin
  digits(P) - (C + F + 8) must be at least 20; the 8 decades are the series' own growth, 7.4 in the lever runs. y rounded
  to P/2 bits must give the same C and log10 V_f to 0.01 and the same K_0. At D 250, a = 0 and 16 at 326 bits against
  641 bits must agree in C to 0.01 and give the same K_0.
- K2, the value two ways. The y-tail sum sum_(k >= N) y_k t_J^k, which has no binomial cancellation, is compared with
  sum_j b_j t_J^j wherever the y-tail's last term is at most 1e-70 of its sum. They must agree to 1e-40 relative.
  Elsewhere the y-tail is reported as not converged.
- K3, planted truth before real data. y is built from a known A_1 = c (1 - t)^N + d/(1 + a t), with c and d per theta
  from a seeded normal and A_0 random, at N 124 and 499 for each finite a. The script must return the exact A_1's C (from
  its closed-form coefficients, summed in mpmath) to 0.01 decades and its K_0 exactly. `--mutate=sign` (the split
  without (-1)^l) must FAIL it.

### Measurement 3: amendments to the run plan (written 2026-11-30 22:29 UTC, before any measurement-3 series is computed)

The script and its pilot came first. These change the plan above and nothing in J1-J3.
- The a = 1 entry at D 1e3 is a new run on D1000.npz. Measurement 2's band1_D1000_b641 ran on D1000_kc240_xl_fm0 (Delta of
  the ladder + 1e-10, not a solution; correction of 18:25 above), so it is reported beside the table as the off-solution
  value, not in it. Its pilot (`fam_pilot/bands_fm0_b641.log`): C 61.02 (Q), largest term at j 124, K_0 380, equal to
  measurement 2 and to the model (61.0, 381). The series on D1000.npz already on disk (a = 1 and 4, K 700) stop at J 200 and
  201, short of K_0, so they give no value (`fam_pilot/ampl_D1000_ladder_*.log`). Their largest terms, 1e36.3 at a = 1, are
  3.5 decades below fm0's 1e39.8, so b_0 itself moves with Delta.
- K1's F is taken over the orders that matter, T_f(j) >= 1e-80 V_f (F_m in the script). Over every stored order it is
  infinite where b_j vanishes exactly (a = 0, j > N, planted). The margin is digits(P) - (C + F_m + 8) >= 20; F over all
  orders and G are reported beside it.
- K1's rounding control rounds y to P_r = max(P/2, the bits of C + F_m + 28 digits) bits, from the unrounded run's C and
  F_m. So it tests the margin rule itself: at P_r the rule says the result holds, and C, log10 V_f and K_0 must agree. At
  P/2 alone it would fail wherever C + F_m > digits(P)/2 - 28 while P is ample.
- Precision 1300 bits is 1302 (dps 391; ampl.py takes an exact dps). D 1e3: a = 0, 1/4, 1/2 and 1 at 1302 bits to K 1000
  (J 501; the model's K_0 is 448 at most); a = 2 and 4 at 641 bits to K 950; a = 16 at 641 bits to K 1200 (K_0 extrapolated).
  The pilot's F_m (62.7 at a = 1, 67.0 at a = 4, both at j 200) puts C + F_m + 28 near 150-190 digits at a <= 1/2, above
  641 bits' 192 less the margin.
- D 250 orders per a, from the model's K_0 (125-361) plus at least 150: a = 0, 1/4, 1/2 and 1 to K 400 (J 276); a = 2 to
  K 500; a = 4 to K 650; a = 16 to K 1400 (J 1276 against the model's 1233, so a = 16's K_0 is measured at one D);
  infinity (w) to K 824. All at 641 bits. The 326-bit precision check is a = 0 (K 400) and a = 4 (K 650): a = 16 to K 1400
  twice would take two hours.
- K3 planted, as run (`jobF0.sh`, `fam_plant/`): y from A_1 = c (1 - t)^N + d/(1 + a t) + e with e chosen so that
  A_1(t_J) = 1e-20 r (c, d, r seeded normals per theta), the real data's regime (C 20-110). M 8; N 124 at 700 digits and
  N 499 at 1500 digits; J long enough for the last 20 orders to fall below 1e-70 V. The truth is the closed form at 200
  digits in mpmath. `--mutate=sign` runs at N 124, a = 1/2 and N 499, a = 4. At N 40 it moved C by 7 decades and failed.
- Two series at a time at nice 10 (`jobF1.sh`), and each is analysed when it ends.
- Judge (`judge_family.py`, written 2026-11-30 22:31 UTC, before any series ended). An a whose entry is void (K1 or K2 failed) or
  missing is undecided, and the verdict is then "incomplete", not "no a works". J3 needs K_0 at two N, but a = infinity
  runs at D 250 only: there a K_0 not reached (extrapolated) fails J3, since a series that has not converged at N 124 has
  no bounded order, and a K_0 reached leaves J3 open. A J3 formed from an extrapolated K_0 is labeled so.

### Measurement 3: changes after the first results (written 2026-11-30 23:33 UTC; thresholds unchanged)

These follow the D 250 rows a = 0 to 4 and the D 1e3 row a = 2 at 641 bits. No bar moved.
- D 1e3, a = 2 at 641 bits failed K1 (margin -57.5; F_m 178.8, at j 443, against the pilot's 67 at j 200), so that
  entry is void and reruns at 1302 bits. D 1e3, a = 4 moved to 1302 bits before it started. The judge now reads 1302
  bits at D 1e3 for every a but 16.
- The precision pair at D 250, a = 0, 326 against 641 bits, failed (K_0 982 against infinity, C equal to 4e-14). The
  326-bit run fails its own margin (-57.0), so it measures what the margin rule predicts, not the 641-bit entry. That
  entry is void until a second precision that passes its own margin agrees with it: D 250, a = 0 at 1302 bits was added.
  A second precision that fails its own margin is reported and not used.
- Judge (`judge_family.py`): K_0 is compared with infinity allowed (Python's round(inf) raised). A valid entry that
  fails J1 decides that its a does not work, the README's "iff", without waiting for the other D.
- Lanes as run: `jobF1.sh` (lane A, stopped by hand after the 326-bit a = 0 run), `jobF2.sh` (lane B, reordered before
  its first run ended), `jobF3.sh` (lane A's remainder). Each stop is in `runs_f.txt`.

Observations, not criteria (`probe_profile.py`, the term profile log10 T_U(j)/V_U):
- Band 2 sits inside the split's A_1. A pole of order N at t = 1 (z = 0) is left after one division by E_N, so b_j
  grows as log10(j/(j - N)) per order past j ~ 1.4 N. At D 250 its terms peak at about 1e-45 V at a = 0 and at a = 1,
  and its terms at t_J fall off only past j ~ 2N at a = 0. At a <= 1/2 it, not band 1, keeps K_0 past the stored
  orders. Band 1's own terms are below 1e-42 V by j ~ 170 at a = 0 and a = 1.
- Band 0's tail sits inside A_1 at a >= 2. A_0 is Y's t-orders below N, and band 0 has radius 1/a in t (z = infinity),
  so its orders from N on add about (a/(2 + a))^N at the join. V is -41.05 at a = 0 to 1, -41.16 at a = 2 and -25.37 at
  a = 4 (D 250), where (2/3)^124 is 1e-21.8.
- The D 250 runs at a <= 1 were sized from the model's K_0, which counts band 1 only. Their J1 FAIL stands as measured;
  a run is extended only if its D 1e3 entry leaves that a open.

Correction (written 2026-11-30 23:36 UTC, before any further result was read). The line above, "Their J1 FAIL stands as measured",
let the judge decide a = 1 and a = 4 on a series too short to reach K_0. At a = 1, D 250, C is 28.94 and K_0 is
extrapolated to 366 past J 276. At a = 4, D 250, T is below 1e-64 V from j 485 through J 526, but the last 20 orders
reach only 1e-67.8 to 1e-71.3, not the 1e-70 the rule asks. The judge now decides that an a does not work only on a
valid entry with C > 32, or on J2 failing with both D valid. An entry with C <= 32 and an extrapolated K_0 is open and
is extended past K_0 if its a is still open once the D 1e3 entries are in. No bar changed.

Measured (`probe_profile.py`, field U, D 250): log10 max|b_j| grows by 0.601 per order at a = 4 (j 125 to 525) and by
0.300 at a = 2 (j 100 to 375), that is log10 a: the radius 1/a of band 0 (z = infinity, t = -1/a). The terms fall at
the join by log10(a/(2 + a)), -0.1767 (a = 4) and -0.301 (a = 2) per order.

Run plan change (written 2026-11-30 23:38 UTC, t5's word on #1129's hc channel). The D 1e3 rows for a = 0, 1/4 and 1/2 are
dropped: all three fail on C at D 250 (48.44, 41.79, 36.61, against the bar of 32), so their D 1e3 entries would decide
nothing. The slots go to the deciding a = 1, 2, 4 and 16 at D 1e3, at 1302 bits where 641 is void (a = 16 stays at
641). D 250, a = 0 at 1302 bits stays: it is the second precision that makes a = 0's D 250 entry valid. Lanes from
here: `jobF4.sh` (D 250 a = 0 at 1302 bits, D 1e3 a = 2 then 4) and `jobF5.sh` (D 250 a = 16, D 1e3 a = 1, D 250
w), each adopting the series its predecessor had running.

## Taylor-step route for band 1: derivation and the dynamic-range test (written 2026-12-01 02:25 UTC, before the profile is computed)

t5's proposal: do not sum A_1's series at the join. Integrate band 1's own equation L_E[A_1] = -R(A_0)/E_N outward from
a small t_0 to t_J by Taylor steps, seeded by A_1's series at t_0.

Derivation (`planted/le_exponents.py`, sympy; exit 0, controls `--mutate=conj` and `--mutate=sign` fire on checks 1, 3, 4):
1. d ln E/dt = N/(t(1 - t)), and E = ((1 - z)/z)^N for every a. So L_E is L with d_t -> d_t + N/(t(1 - t)) on U, V, c.
2. L's indicial equation at t = 0 is [k(1 - G_0) + i lambda - G_0 - (n/2 - 1)] u = 0, with u = v and gamma = 0. The
   background U_0, V_0, X_0 drop out. L's exponents are sigma, 0, 0.
3. L_E's equations at t = 0 are L's at k = kappa + N. So L_E's exponents are sigma - N, -N, -N, and
   Re(sigma - N) = (G_0(N + 1) - 1)/(1 - G_0), which is 2.6-2.7 at N G_0 = 3.6. None of them is a nonnegative integer.
   So the analytic A_1 is unique, and it is not a homogeneous solution: the forcing makes it.
4. Large-N rates, f = exp(N int rho) phi:
   - L's are 0, 0 and 1/(t(1 - t)); L_E's are -1/(t(1 - t)) twice and 0.
   - The two slow solutions over E decay outward by E(t_0)/E(t), and inward they grow by E(t_J)/E(t).
   - The third, L's fast solution over E, has rate 0 at O(N). It is neutral and is not damped.
   - Near t = 0 the neutral solution grows as t^(Re(sigma - N)).

Consequence for the route. An error placed in the neutral direction at t reaches t_J about unchanged, apart from the
neutral solution's O(1) growth. A_1 follows its forcing, so wherever A_1 is larger than V = |A_1(t_J)|, rounding at
relative u there becomes an error of about u |A_1(t)| at the join.

The bound on loss, measured from the stored splits (exact, per field, max over the 32 nodes):
- step loss(t_0) = log10(max over t in [t_0, t_J] of |A_1(t)| / V);
- seed loss(t_0) = log10(max_j |b_j| t_0^j / V);
- L = min over t_0 of max(seed loss, step loss).

L is a lower estimate. It leaves out the neutral solution's O(1) growth, which is at least 1 near t = 0, and the
per-step loss of about 1-2 digits.

Criterion, fixed before the profile is computed:
- The stepper is built and run, as the planted check t5 asked for, only if L <= 32 at D 1e3 for some stored a. This is
  measurement 3's bar on C. L(N), fit through D 250 and D 1e3, must also be <= 32 at the Tier D (rule J2).
- If L > 32 at D 1e3 for every a stored, the route's premise fails at D 1e3, and t5 hears that before any stepper code
  runs. The a stored at D 1e3 are a = 2 (1302 bits) and a = 16 (641 bits, at the t where its series converges).

Controls: `a1_profile.py plant` uses b_j = (-1)^j C(N, j) r^j, so A_1 = (1 - r t)^N is known in closed form.
- The profile must give that A_1 to 1e-30 relative at every t.
- Its step loss must be log10((1 - r t_0)^N / (1 - r t_J)^N) to 1e-6.
- `--mutate=abs` (summing |b_j| t^j) must fail both.

### Result (2026-12-01 02:31 UTC; `planted/a1_profile.py`, `planted/prof_table.py`, files in `planted/prof/`)

Controls: `a1_profile.py plant` PASS at N 124 and 499 (exact rational values, step loss to 1e-6); `--mutate=abs` FAIL
(rc 1), as required.

| D | a | bits | C (series at t_J) | L (stepping, lower estimate) | log10 A_1(0)/V | with neutral growth, t_0 0.05 t_J |
|---|---|---|---|---|---|---|
| 1000 | 16 | 641 | 24.05 | not converged at t_J | 12.66 | 15.42 |
| 1000 | 2 | 1302 | 62.62 | 16.02 | 16.02 | 17.91 |
| 250 | 0.5 | 641 | 36.61 | not converged at t_J | 19.80 | 22.11 |
| 250 | 0 | 1302 | 48.44 | not converged at t_J | 27.91 | 29.94 |
| 250 | 1 | 641 | 28.94 | not converged at t_J | 14.73 | 17.22 |
| 250 | 2 | 641 | 26.92 | 15.67 | 15.67 | 18.37 |
| 250 | 4 | 641 | 17.78 | 10.04 | 10.04 | 12.96 |
J2 (linear in N through D 250 and 1e3, a = 2): D 2e4: 24.9, D 1e5: 62.1, D 2.5e5: 131.9, D 1e6: 481.0
a = 2: dev = max over fields and s of |rel(s) - rel(0) - N log10(1 - t)|; t_x = t/t_J where rel(0) + N log10(1-t) = 0
  D250_a2_b641: N 124; dev on s <= 0.2: 0.041; dev on [0, 1]: 0.179; N log10(1/(1 - t_J)) 15.49; t_x/t_J 1.002-1.010
  D1000_a2_b1302: N 499; dev on s <= 0.2: 0.046; dev on [0, 1]: 47.724; N log10(1/(1 - t_J)) 62.34; t_x/t_J 0.261-0.285
log10(b_0 / p) lower bound per field (U V Q X c G order as stored):
  D250_a2_b641: U 15.26, V 15.21, Q 15.27, X 15.27, c 15.27, G 15.27; min 15.21, max 15.27
  D1000_a2_b1302: U 14.68, V 14.69, Q 16.02, X 14.71, c 14.62, G 14.71; min 14.62, max 16.02

Verdicts against the criterion above:
- L <= 32 at D 1e3: 16.02 at a = 2. OK.
- J2 (linear L(N) through D 250 and 1e3 at a = 2): OK at D 2e4, BAD at D 1e5, 2.5e5 and 1e6. So by this section's rule
  the stepper is not built yet.
- The J2 fit joins a saturated point to an unsaturated one. At D 250, A_1's own (1 - t)^N decay meets V at 1.00-1.01 t_J,
  so L there is mostly that decay (124 log10(4/3) = 15.49). At D 1e3 it meets V at 0.26-0.29 t_J. The ratio of b_0 to
  the non-decaying part is >= 15.21-15.27 at D 250 and 14.62-16.02 at D 1e3, per field. So the data do not show L
  growing with N, and they do not show it flat. A third D at a = 2 decides J2. That is t5's call, since D 1e3 at
  1302 bits took 1 h 38 min (`runs_f.txt`).
- a = 1 and a <= 1/2 are not converged at t_J in the stored orders. Their L is open. a = 4's 10.04 at D 250 is the
  band-0 tail's.
- Discrepancy: the first #1129 post of this result (comment 7298693325) said the D 250 plateau is below 0.1 V and the
  ratio above 16.5. The saturation check shows a 0.18-decade departure from the pure decay, so the bound is 15.2. The
  comment was corrected in place, with a note.

## Taylor-step route: the planted stepper (written 2026-12-01 03:06 UTC, before any stepper run)

t5's word (#1129's hc channel, after the result above): build the planted stepper now, at a = 2, D 250 and D 1e3. It
measures the real loss, neutral growth included, and so overrides this README's rule that it waits for J2. The third D
for J2 (D 2000, a = 2) follows when a heavy lane frees, and the stepper's loss at D 250, 1e3 and 2000 then gives the
trend, beside J2's fit.

What runs (`planted/a1_step.py`):
- Inputs: the stored a = 2 series (`fam_D250_a2_b641.npz`, `fam_D1000_a2_b1302.npz`), their states (omega formed as
  `ampl.py` formed it), and mobius_mp's d/dtheta matrices.
- Exact parts:
  - the band split b_j (`band1_family.split`), so W* = A_1 = sum_j b_j t^j;
  - the residuals R_e[k] of the five cleared equations at A_0 (orders < N), as fmpz_poly products per node, with
    omega D at the run's binary values. Orders k < N - 1 are dropped: they are the stored series' own rounding, and
    dividing by E multiplies them by t^(k - N).
- Band 1's equations, with W = (u, v, cw, x, g), full fields U0 + E u (and so on), and D(w) = w' + l w,
  l = N/(t(1 - t)):
  - dEX = xi (om De x - (n - 1) x) - (X0 + 1) dS - x S_f;
  - dEG = g (1 + X_f) + G0 x + (n - 1)(c0 x + cw X_f);
  - dEC = hh D(cw) + (1 + a) g/2;
  - dEA = -2 hh [D(u) - c_f D(v) - cw V0'] + (1 + a)(om Do u - G0 v - g V_f);
  - dEAB = 2 xi hh [(c_f - 1) D(u) + cw U0' + c_f D(v) + cw V0'] - 2 xi (1 - t)^2 D(v)
    + (1 + a)[om Do (xi u + (1 - t) v) - xi (G0 (u + v) + g (U_f + V_f)) + (1 - t) v - (n - 1) xi (c0 u + cw U_f)];
  - each dEQ_e + F_e = 0, with F_e = (1 + a)^-N (1 - t)^N t^-1 sum_(j >= 0) R_e[N - 1 + j] t^j.
  Here xi = 1 + a t and hh = (1 - t)(1 + a t). dS and S_f are S's change over E and S at the full fields.
- Order m solves, in turn: x[m] (the 48 x 48 matrix xi_0 (om De - (n - 1)) - diag S_f[0]), g[m], cw[m + 1], and
  (u, v)[m + 1] by the per-node 2 x 2. One function forms each order's residual with the order's unknown set to 0. In
  solve mode the unknown is then -J^-1 r. In check mode it is W*'s coefficient, and r + J w is reported.
- Grid: t_0 = 0.05 t_J, rounded to a multiple of 2^-40. Steps h_i = kappa t_i (1 - t_i)/N with kappa = 4, rounded to
  2^-48. The last step ends at t_J exactly. The order is p = 56 per step: the forcing's (1 - t)^N part then leaves
  (kappa t)^57/57! <= 2.5e-77.
- Center data: the Taylor coefficients of A_0 (orders 0..57) and of F_e (orders 0..56) at each grid point, by arb
  matrix products at 1024 bits from the exact polynomials. Each (field or equation, order) block must have a radius
  <= 2^-280 of its largest entry, or the run stops.
- Stepper arithmetic: python-flint arb at P_s bits, used as midpoints. The inputs are rounded to P_s, each order's
  unknowns are stripped of their radii, the 48 x 48 solves use approximate LU, and the 2 x 2 solves are explicit.
- One process runs three outward variants in lockstep on the same center data:
  - P_s = 212, the main run;
  - P_s = 160, the precision control;
  - P_s = 212 with every F_e times (1 + 1e-20), the forcing control.
  It then runs the inward control: from W*(t_J) rounded to 212 bits, back over the last 50 grid steps, on the same
  center data.

Criteria, fixed now and not to be loosened:
- E1, the equations. At t_0, at the grid point nearest 0.5 t_J, and at t_J, put W*'s Taylor coefficients (from b_j at
  1024 bits) into the stepper's order-m equations, for m = 0..10. Every residual must be <= 1e-40 of the order's scale,
  for every equation. The scale is the larger of the residual with the unknown set to 0 and the unknown's own term
  (J w), each maximized over the nodes. The control `--mutate=eq` (l = (N + 1)/(t(1 - t)) in D) must FAIL at every
  center.
- E2, the loss. Take the largest, over U, V, Q, X, c and G, of log10(max_theta |W_step - W*| / max_theta |W*|) at
  t_J, and add P_s log10 2. Bar: <= 32 at D 1e3 at P_s = 212 (t5's bar, measured, not inferred). D 250 is reported
  against the same bar.
  - The entry is valid only if the 160-bit run's loss agrees with it within 2 decades. Otherwise the error is not
    rounding (truncation or the inputs): the entry is void, and the cause is reported.
- E3, the inward control. Its loss at t_(n-50), with the same definition against W*(t_(n-50)), must be >= E2's loss
  + 10.
- E4, the forcing control. The 1e-20 variant's loss must be > 32. Its expected value is 63.8 - 20 = 43.8.
- Reported, not judged:
  - the loss along the way (at the grid points nearest 0.1, ..., 0.9 t_J);
  - the inward error's growth per step (expected kappa log10 e = 1.74 decades);
  - the center data's input cancellation, log10(sum |terms| / |value|), at the three E1 centers. This is the
    precision a production run must form them at.
  - the steps, the order, the size of the last Taylor terms, and each run's time.

### Amendment: E1 at D 1e3 and band 1's linear equation (written 2026-12-01 03:42 UTC, before the runs it names)

What happened: `step/run_D1000.log` (rc 1) and `step/e1_D1000.json`. E1 passes at t_0 (1e-299.9) and mid (1e-204.3)
and fails at t_J. There the X residual is 1e-42.8 at order 0 and grows by about 2.1 decades an order to 1e-21.6 at
order 10. The stepper did not run.

Diagnosis (not yet checked): the D 1e3 series stops at K 950, so J 451 < N 499, and W* = A_1 holds band 1 only. The
equations above use the full fields U0 + E u, so their solution is W = A_1 + E A_2 + ..., and band 2 (E A_2) is not in
W*. Its share falls with E: from t_J to the middle point E falls by 499 log10(0.427) = -184 decades, and the residual
falls by 183. At D 250, J 376 >= 3N, so W* holds bands 2 and 3, and E1 passed.

So at D 1e3 (and D 2000, also J < N) the planted reference is band 1's own equation, t5's L_E[A_1] = -R(A_0)/E. W*'s
orders below N solve it exactly. `a1_step.py --lin=1` puts A_0's fields in place of the full fields in every product:
U_f, V_f, c_f and X_f become U0, V0, c0 and X0. E1-E4 and their bars are unchanged. Band 2 is left for later. Its
size at the join is about V^2 relative to Y, where V = |A_1(t_J)|.

Checks of the diagnosis, each fixed now:
- `e1 --lin=1` at D 1e3 must PASS at all three centers.
- `e1 --lin=1 --mutate=eq` at D 1e3 must FAIL at every center.
- `e1 --lin=1` at D 250 must FAIL at t_J and PASS at t_0 and mid. There W* holds bands 2 and 3, which the linear
  equation leaves out.

## b_0 at the join (written 2026-12-01 03:43 UTC, before the runs)

t5's word (hc, after #1131's comment 7299755195): "Make that the stepper's first test, criteria written first: at D
1e3, a = 2 and 4, step band 1 to the join with b_0 at its true value, at 0, and at twice its value; the join value must
move by < 1e-64 relative for b_0 to be droppable (control: a b_0 change large enough to show at the join, which must
move it). If b_0 drops out, band 1 at the join comes from A_0 alone through the stepper, and the remaining question is
only the stepper's measured loss. Report this before D 2000."

What "b_0" is in the stepper:
- b_0 = A_1(0) is the split's constant term, per field and node (`band1_family.split`, b_j = B 2^-Pfix (1 + a)^-N).
- The stepper starts from A_1's series at t_0. "b_0 at k times its value" changes b_0's own term in that start:
  W(t_0) = W*(t_0) + (k - 1) b_0. Then it steps the same equation.
- Band 1's equation is linear (`--lin=1`), so the join moves by (k - 1) h(t_J). Here h solves L_E[h] = 0 from
  h(t_0) = b_0.
- This tests b_0's own term. It does not test b_0's influence on b_1, b_2, ... through the series' recurrence: the
  regular series fixes b_0 by the forcing, and the stepper has no separate input for it.

Runs: `a1_step.py run AMPL STATE --lin=1 --b0=1` at D 1e3, at a = 2 (`fam_D1000_a2_b1302.npz`) and a = 4
(`fam_D1000_a4_b1302.npz`). Each run is also that a's E1-E4 run. Four more 212-bit variants share the lockstep:
- k = 0 and k = 2;
- the control k = 1 + 10^20;
- h, with F = 0 and start b_0.

Measures at t_J. Each is the largest, over U, V, Q, X, c and G, of log10(max_theta |.| / max_theta |Y_f(t_J)|). Here
Y = A_0 + W* is the full solution at the join, since E(t_J) = 1.
- m_b0: h itself, the join's move per unit change of b_0's term.
- d_0, d_2 and d_c: the moves of the k runs against the k = 1 run (the 212 variant).
- The floor: the k = 1 run's own error against W*.

Criteria, fixed now and not to be loosened:
- B1: b_0 is droppable at the join iff m_b0 < -64.
- B2, the control. Its predicted move is 20 + m_b0. When that is at least 4 decades above the floor, d_c must agree
  with it within 0.5 decades. Otherwise the control is unresolved, and that is reported.
  - `--mutate=seed` drops (k - 1) b_0 from the k runs' starts and keeps h. B2 must then FAIL. This runs at D 1e3,
    a = 2.
- Reported, not judged:
  - B3, linearity: log10 of max |(W_k - W_1) - (k - 1) h| / max |(k - 1) h| for k = 0, 2 and the control;
  - m_b0 relative to V = |A_1(t_J)|;
  - log10 max |b_0| / max |Y|;
  - #1131's measure log10 |b_0| ((1 + a) t_J)^N, computed from this b_0.
- The order: E1 must pass first (with `--lin=1`, by the amendment above). B1-B2 are posted before D 2000's stepper.

### Results of the diagnosis checks (written 2026-12-01 03:46 UTC)

`runs_step.txt` (jobS2.sh), the files `step/e1lin_*.log` and `.json`. Each entry is the worst over orders 0-10 and the
five equations.

| check | t_0 | mid | t_J | required | result |
|---|---|---|---|---|---|
| D 1e3, `--lin=1` | 1e-299.9 | 1e-204.3 | 1e-68.6 | PASS at all three | PASS, rc 0 |
| D 1e3, `--lin=1 --mutate=eq` | 1e-0.1 | 1e-0.2 | 1e-0.2 | FAIL at every center | fired, rc 0 |
| D 250, `--lin=1` | 1e-180.0 | 1e-69.5 | 1e-35.3 | FAIL at t_J only | as required, rc 1 |

So band 2 accounts for the full-field failure at D 1e3. The diagnosis above has one weak point. At D 1e3 the middle
point's residual is the same with and without `--lin` (1e-204.3). That is a floor, not band 2, so the "-184 against
-183" match quoted above is not evidence. The evidence is t_J: 1e-21.6 with the full fields, and 1e-68.6 with band 1's
own equation.

The b_0 code is first run as a pilot (jobS3.sh, `step/b0pilot_D250.*`): D 250, full fields, `--b0=1 --b0c=0`. With
b0c 0 the control variant is k = 2, so d_c must equal d_2. The pilot is a code check, not a criterion: at D 250 the k
runs solve the full equations and h solves the linear one.

### Amendment: a = 4 at D 1e3 fails E1 on its reference (written 2026-12-01 03:54 UTC)

`step/b0_D1000_a4.log` (rc 1). The stepper stopped at E1. t_0 passes at 1e-301.2 and mid at 1e-150.3. t_J fails at
1e-13.8, from C, the worst over orders 0-10.

The cause is known from a file written before this run. In `fam/fam_D1000_a4_b1302.json`, a = 4's series needs
K0 = 614 terms past N for 1e-64 at t_J (extrapolated), but has J = 451. Its last term at t_J is up to 1e-35.3 of V
(field c, `rel at J` in `fam/fam_D1000_a4_b1302.log`), and its y-tail check K2 agrees only to 1e-35.7. So
W* at a = 4 is not converged at the join. E1 at t_J measures the reference there, not the stepper. At a = 2, K0 is 360
and E1 passes.

This is reported as a discrepancy. E1 is not changed. The a = 4 run is repeated with `--e1gate=0`: it runs on after the
E1 failure, keeps exit code 1, and its numbers are reported, not judged.
- B1 rests on h, which uses no reference, and on |Y(t_J)|, which needs W* only to a few digits.
- The floor and B2's resolution use W*(t_J), and so are limited to about 1e-35 relative to V.

A judged a = 4 run needs a series with K >= N + 614 plus a margin, about K 1150 at 1302 bits. That is a heavy-lane
`ampl.py` run, which waits for a free lane.

### Results of the b_0 test at D 1e3 (written 2026-12-01 04:44 UTC)

Runs: jobS4a.sh (`step/b0_D1000_a2.*`, rc 0) and jobS5.sh (`step/b0_D1000_a4_nogate.*`, rc 1 by `--e1gate=0`, reported
only). Both run on `--lin=1`, at nice 15. `b0_xj.py` compares them with #1131 (`step/b0_xj.log`, rc 0). The seed control
is reported below when it ends.

| measure (log10, relative to max abs Y at t_J) | a = 2 | a = 4 (reported) |
|---|---|---|
| E1 at t_J, worst over orders 0-10 | 1e-68.6, PASS | 1e-13.8 (reference unconverged, amendment above) |
| E2 loss at t_J, 212 / 160 bits | 18.33 / 18.37, PASS | 28.11 / 12.88 (212's is the reference's error) |
| E3 inward loss / E4 forcing control | 88.75 / 59.31, PASS | 114.62 / 53.79 |
| m_b0, the move of a constant shift b_0 at t_0 | -23.27 | -29.68 |
| d_0, d_2 / d_c (predicted b0c + m_b0) | -23.27, -23.27 / -3.27 (-3.27) | -29.68, -29.68 / -9.68 (-9.68) |
| floor, the k = 1 run's error | -86.67 | -80.92 |
| B1 | NOT droppable (-23.27 vs -64) | NOT droppable (reported) |
| B2 | PASS | PASS (reported) |
| B3 linearity, k0 / k2 / kc | -60.14 / -60.22 / -60.22 | -60.09 / -60.18 / -60.08 |
| abs b_0 / abs Y | -25.37 | -31.75 |
| #1131's measure, abs b_0 ((1 + a) t_J)^N, at z_J 1/2 | -91.11 | -74.66 |

#1131's R5 agrees once the join point is matched. b0_real.py takes x_J = 0.7 (z_J 0.49), and the join is z_J = 1/2.
That shift is +6.47 decades at a = 2 and +7.20 at a = 4, and it gives -84.64 and -67.46, R5's values to 0.01.
So the two b_0 are the same numbers.

The constant shift is not b_0's mode. At t_0 the h run is larger than W*(t_0) by 2.706, 2.707, 2.717 and 2.720
decades in U, V, Q and c at a = 2. N log10(1/(1 - t_0)) is 2.726 there. At a = 4 the h run is larger by 1.79 to 1.81
decades, and N log10(1/(1 - t_0)) is 1.814. So near the horizon W* has the size of b_0 (1 - t)^N, not of b_0. In Y,
b_0's term is b_0 ((1 + a) t)^N times a slowly varying factor. The (1 - t)^-N in E is cancelled, and b_0's term is
#1131's measure.

A constant shift by b_0 at t_0 is 10^2.72 times W*(t_0) there (a = 2). If it were along b_0's mode, the rest of that
mode, g, would have to grow by 61.73 decades to t_J at a = 2, and by 39.78 at a = 4 (`b0_xj.py`). So it most likely
follows a different solution of L_E, one that reaches the join at 10^-23.27 of Y. The criteria named this limit: the
test does not move b_0 through the series' recurrence. The measured start sizes show that this limit is most likely the
whole of b_0's effect.

So B1 answers a different question: a constant start error of size b_0 is not droppable. It does not decide whether
b_0 itself is droppable. With b_0's term taken as b_0 (1 - t_J)^N g(t_J), the estimate without g is -87.72 at a = 2
and -71.26 at a = 4 (`b0_xj.py`). That is an estimate, not a measurement. g, the rest of b_0's mode, is not known here.

The decisive run starts from W*(t_0) + (k - 1) H(t_0), where H is b_0's own solution of L_E: the derivative of the
series W* with respect to b_0 through the horizon recurrence. That is not built yet.

The stepper's own error at the join is -86.67 relative to Y at a = 2 (the floor), at 212 bits. W*(t_J) is 10^-41.48
of Y there (`b0_xj.py`), so band 1 at the join needs about 23 of its own digits for 1e-64 in Y.

### Measurement 3: verdict (written 2026-12-01 04:53 UTC)

`judge_family.py --json=fam/judge.json` (rc 0; `fam/judge.log`), run after jobF5 ended (`runs_f.txt`, 04:28 UTC).
`judge_slopes.py fam/judge.json` (`fam/judge_slopes.log`) compares the measured slope of C in N with the model's.
The judge's last line: "measurement 3 verdict: incomplete: no valid entry yet for a in 4".

| a | C, D 250 (model) | C, D 1e3 (model) | K_0, D 250 / D 1e3 | J2: C at D 2e4 / 1e6 | decided by | works |
|---|---|---|---|---|---|---|
| 0 | 48.44 (20.7) | dropped | not reached / - | - | C > 32 at D 250 | no |
| 1/4 | 41.79 (18.7) | dropped | not reached / - | - | C > 32 at D 250 | no |
| 1/2 | 36.61 (17.0) | dropped | 1023 ext / - | - | C > 32 at D 250 | no |
| 1 | 28.94 (14.4) | 80.93 (61.0) | 366 ext / 399 | 1398 / 69323 | C > 32 at D 1e3; J2 | no |
| 2 | 26.92 (11.0) | 62.62 (47.0) | 337 / 360 | 967 / 47621 | C > 32 at D 1e3; J2 | no |
| 4 | 17.78 (7.3) | 41.54 (32.1), void | 485 ext / 614 ext | 644 / 31698 (void) | D 1e3 entry void (K2 1e-35.7) | undecided |
| 16 | 6.08 (2.1) | 24.05 (10.6) | 1363 ext / 1757 ext | 479 / 23957 | J2, both D valid | no |
| infinity | 0.40 (-) | not run | 196335 ext / - | - | J3: K_0 not reached at D 250 | no |

"ext" marks a K_0 extrapolated past the stored orders. J3 passes where it is formed (1.07 to 1.29).

Verdict by the rule: incomplete. Every a but 4 does not work. a = 4's D 1e3 entry is void because its series is not
converged at the join, so a = 4 is undecided. On the void numbers it would fail J1 (41.54 > 32) and J2 (644 at
D 2e4). Its rerun is the K 1150, 1302-bit series, which t5 holds back unless the decisive b_0 run at a = 2 comes within
10 decades of its bar.

C grows linearly in N at every a with two D, as the model says. The measured slope c_1 is 0.0952 at a = 2 against the
model's 0.0969, and 0.0634 at a = 4 (void) against 0.0669. At a = 1 it is 0.1386 against 0.1249, and at a = 16 0.0479
against 0.0235. The measured C sits 4 to 28 decades above the model. So summing band 1's series at the join fails at
Tier A and B D for every decided a. This is why the Taylor-step route exists.

## b_0 through the horizon recurrence (written 2026-12-01 05:05 UTC, before the runs)

t5's item 1: the decisive run along H = ∂W*/∂b_0, with the pass bar |H b_0| at t_J against 1e-64 of Y.

**What is moved.** y_N is not a free datum. The recurrence fixes it from the orders below N, because L_N is regular
(condition number 38.8 at D 250; `h_join.py` prints it at each D). So b_0 = y_N/(1 + a)^N is moved by a defect at order
N. `mob1129h/mobius_mp.py`, a copy of the recurrence, scales every field's order N by κ after it is solved
(environment variable `B0K`). It then forms q_N and c_(N+1) again from the scaled values and computes every later
order by the recurrence. The move is d = y(κ) − y(1) at orders ≥ N. At D 1e3, K 950 < 2N − 1 = 997, so every stored
order is in band 1. There the series is linear in y_N, and d = (κ − 1) b_0 H up to rounding. The κ = 0 run gives
−b_0 H.

**The hook, checked on a small case** (`planted/hook_check.py`: D 12, N 5, M 8, a 2, K 16, 60 digits; already run,
log `step/hook_check.log`, rc 0):

| check | what | result |
|---|---|---|
| H1 | without `B0K`, the series is the original's bit for bit | PASS |
| H2 | κ = 1 reproduces it to ≤ 1e-55 relative | PASS, 1e-60.9 |
| H3 | κ = 0: orders < N bit for bit, order N zero, later orders moved | PASS |
| H4 | linear in κ at orders N..2N − 2 (≤ 1e-50), nonlinear at 2N − 1 (> 1e-30) | PASS, 1e-59.9 and 1e-1.1 |
| H5 | q_N used equals q_N formed directly from the series (≤ 1e-50) | PASS, 1e-61.3 |
| H6 | c_(N+1) satisfies its equation (≤ 1e-50) | PASS |
| `--mutate=q` | skips the q_N recompute: H5 must fail | rc 1, H5 1e-0.4 |
| `--mutate=c` | skips the c_(N+1) recompute: H6 must fail | rc 1, H6 1e0.5 |

H2 is not bit for bit: X_N's entries carry bits beyond the working precision (8 of 8, from the solve's extra
precision), and the multiplication by 1 rounds them. H4 cannot see either mutation, since an unscaled q_N or c_(N+1)
still leaves the series affine in κ.

**Runs.**
- Pilot: D 250, a = 2, 641 bits, K 500, state `D250.npz`, against `fam_D250_a2_b641.npz`. It checks the path end to
  end (R0, C1, C2) and is not judged against B1: band 2 enters at order 2N − 1 = 247 < K. It is reported at full J and
  at `--Jmax` = N − 2, the orders where the move is linear.
- Decisive: D 1e3, a = 2, 1302 bits, K 950, state `D1000.npz`, against `fam_D1000_a2_b1302.npz` (jobF3/F4, same
  arguments). κ = 0 first, then the control κ = 1 + 10^30, one after the other (about 1h38m each).

**Measures** (`planted/h_join.py`). Each is per field f, as log10 relative to max_θ |Y_f(t_J)|, with Y = A_0 + A_1
from the reference. The move at the join, dY_f(t_J), is the band split of d summed exactly at t_J.
- R0: orders < N string-identical to the reference in every field; order N equal to κ times the reference to
  2^-(prec−10) relative (exactly 0 for κ = 0). A run that fails R0 gives no verdict.
- R1: the move's last 20 terms max_θ |db_j| t_J^j are ≤ 1e-70 of |Y_f| in every field.
- m_0 = max_f log10 max_θ |dY_f(t_J)| / max_θ |Y_f(t_J)| for κ = 0, that is |b_0 H(t_J)| against Y.
- floor: the rounding bound of the move, Σ_j max_θ (A_ref + A_run)_j t_J^j (1 + a)^-N 2^-prec over |Y_f|, worst field.
- **B1: b_0 is droppable iff m_0 < −64, R1 holds and m_0 ≥ floor + 4.** If m_0 is below its floor and C1 fires, m_0
  is taken from the control as m_c − 30.
- C1, the control, must fire: |m_c − (m_0 + 30)| ≤ 0.5, m_c ≥ floor_c + 4, and the linearity residual
  max_f max_θ |dY_c (κ_0 − 1) − dY_0 (κ_c − 1)| / |dY_c (κ_0 − 1)| ≤ 1e-20.
- C2 must fail: `--mutate=ref` (the reference as the control run: no move) and `--mutate=kc` (a claimed κ_c − 1 ten
  times too large), each rc 1.
- Reported, not judged: m per field, the hump of the move's terms, the y-tail of the move, bare = log10 max_θ |y_N|
  t_J^N / |Y| (#1131's monomial), g = m − bare, |b_0|/|Y|, L_N's singular values, and each run's time.

**What follows.** If b_0 is droppable, band 1 at the join comes from A_0 alone, and the stepper's measured loss is
the remaining question. If not, b_0 must be carried to the join. Per t5, a = 4 stays reported only, and its K 1150 lane
runs only if a = 2's m_0 lands within 10 decades of −64.

### Amendment (2026-12-01 05:08 UTC): h_join's planted check

- B1 now reads "invalid (C1 did not fire)" when the control does not fire. This makes the rule stricter, not looser.
- `planted/h_plant.py REF KAPPA OUT` writes a planted run from the D 250 reference: every order ≥ N of every field is
  scaled by κ, so the move is exactly linear, (κ − 1) A_1.
- On κ 0 and κ 1 + 10^30, h_join gives R0 PASS. C1 fires: m_c − m_0 = 30.000 against the predicted 30, and the
  linearity is 1e-243.9. rc is 0.
- `--mutate=kc` and `--mutate=ref` each make C1 fail, B1 reads invalid, and rc is 1.
- Logs are in `planted/hplant/hj.log`, `hjkc.log` and `hjref.log`. The planted npz files are not kept, since
  h_plant.py makes them again.

### Pilot results, D 250, a = 2 (2026-12-01 05:23 UTC)

These come from `planted/jobH1.sh`, with logs in `planted/hrun/` and run times in `planted/runs_h.txt`. Each hooked run
took about 6 min and printed `b0 hook: order 124`. The pilot checks the path and is not judged against B1.

| check | full J (376) | J = N − 2 (122) | verdict |
|---|---|---|---|
| R0, both runs | PASS | PASS | OK |
| m_0 (κ = 0), worst field U | −22.432 | −22.432 | reported |
| R1 (κ = 0), last 20 terms in U | −78.12 | −31.31 | full J OK |
| C1, m_c against m_0 + 30 | 14.696 vs 7.568: not fired | 7.568 vs 7.568, linearity 1e-170.7: fired | OK where linear |
| C2 `--mutate=ref`, `--mutate=kc` (at J 122) | — | C1 not fired, rc 1 each | OK |

- C1 fails at full J for the reason the criteria named: band 2 enters at order 2N − 1 = 247 < K. At κ = 10^30 the
  terms in κ² b_0² dominate there, and the control's series grows (rate +0.069 per order in U). The κ = 0 run has no
  such term at the level read, and its m_0 agrees to three decimals between the two J.
- At D 1e3, K 950 < 2N − 1 = 997, so the whole stored series is linear, and C1 is read at full J as written.
- Reported: b_0's term in the split is −23.01 (U), against the measured −22.43. bare is −38.50 and g is 16.07. The
  move's terms peak at 1e-10.92 (j 25) and cancel by 11.5 decades in the sum. The floor is −187.87.

### Prediction for D 1e3, written before its result (2026-12-01 05:25 UTC)

`h_join.py` run on the D 1e3 reference against itself (κ 1, log `planted/step/hj_D1000_pred.log`) prints b_0's term
in the split at the join, log10 |b_0|/|Y_f(t_J)|. It is −25.37 in U and −33.42 at least, in c. L_N has σ_min 3.09,
σ_max 180.2 and condition number 58.2. At D 250 the measured m_0 was 0.58 decades above this term, in U. If that
relation holds, m_0 at D 1e3 is about −24.8. That is about 39 decades above the bar −64, so b_0 would not be
droppable, and a = 4's K 1150 lane would not run. This is an extrapolation from one D, not a criterion. The verdict
is B1 as written.

### Results at D 1e3, a = 2 (2026-12-01 07:52 UTC)

These come from `planted/jobH2.sh`, with logs in `planted/hrun/` (`hj_D1000.log`, `hj_D1000_mref.log`,
`hj_D1000_mkc.log`, `hj_D1000_k0only.log`) and times in `planted/runs_h.txt`. κ = 0 ran 05:23–06:31 and the control
06:31–07:50 UTC. Both printed `b0 hook: order 499`.

| check | value | bar | verdict |
|---|---|---|---|
| R0, κ = 0 and κ = 1 + 10^30 | PASS (order N 1e-390.3 in the control) | as written | OK |
| m_0, worst field U | −38.337 | B1: droppable iff < −64 | BAD: not droppable |
| m_0 in V, Q, X, c, G | −40.96, −43.38, −40.77, −46.25, −40.77 | reported | — |
| floor (U) | −319.55 | m_0 ≥ floor + 4 | OK |
| R1 (κ = 0), last 20 terms | U −69.77; V −72.57, Q −72.17, X −70.75, c −74.50, G −70.70 | ≤ −70 | WATCH: U misses by 0.23 |
| C1, m_c against m_0 + 30 | −8.337 vs −8.337, linearity 1e-298.7 | ≤ 0.5, ≤ 1e-20 | OK: fired |
| C2 `--mutate=ref`, `--mutate=kc` | C1 not fired, rc 1 each | must fail | OK |

- **B1 as written: b_0 is not droppable at D 1e3, a = 2.** Removing b_0 through the horizon recurrence moves Y at the
  join by 1e-38.34 of Y, 25.7 decades above the bar.
- h_join prints "undecided (R1 fails)", because its code labels any R1 failure undecided. The written rule defines
  only the droppable case, which fails on m_0 alone. In U the move's terms fall at 0.301 decades per order, and its
  last 20 are 31.4 decades below m_0. This disagreement between the code's label and the written rule is reported, not
  changed.
- The prediction of 05:25 UTC (about −24.8) missed by 13.5 decades. At D 250 m_0 lay 0.58 decades above b_0's term in
  the split. At D 1e3 it lies 12.97 decades below it (−25.37).
- Reported: bare −87.72 (U), g 49.38. The move's terms peak at 1e21.20 (j 99) and cancel by 59.5 decades in the sum.
  L_N's condition number is 58.2.
- #1131's R5 at the join, −84.64 (reproduced from the stored series in the b_0 test's section), lies 46.30 decades
  below the measured move. The monomial leaves out the growth g along the recurrence.
- Per t5, a = 4's K 1150 lane runs only if m_0 is within 10 decades of −64. m_0 is 25.7 decades above it, so that lane
  does not run.

## b_0's carry to the join: which precision (written 2026-12-01 08:04 UTC, before any run)

t5 asked, after the D 1e3 verdict, for b_0's own contribution at the join, b_0 H(t_J), to be carried to 1e-64 of Y.
It asked which precision gives that, qd or od, and for a measurement of it with a control.

**A correction to the request.** It cites "the recurrence's cond 1e58". L_N's measured condition number at D 1e3 is
58.2, that is 1.8 decades (`hrun/hj_D1000.log`, line 18). The 59.5 decades are a different number: the cancellation
in H's own series summed at t_J, whose terms peak at 1e21.20 of Y (j 99) and sum to 1e-38.34. The stepper never sums
H's series at t_J, so that cancellation is not in its error. Its own error on H is measured below.

### Quantities

Each is log10 relative to max over θ of |Y_f(t_J)|, the largest over U, V, Q, X, c and G unless a field is named.

- m_0: b_0 H(t_J). The series gives −38.34 (U) at D 1e3, a = 2 (`hj_D1000.log`).
- eps_b0(P): b_0's relative error in a series run at P bits. It is `ampl.py cmp` at order N against the reference:
  the largest over U, V, X, c and G of max_θ |Δy_N| over max_θ |y_N|. Since b_0 = y_N/(1 + a)^N, this is b_0's error.
- f_P: mpmath rounds to P bits, and the lanes' arithmetic rounds more loosely. The factors are dd 4 (106 bits against
  2^-104), qd 16 (213 against 2^-209) and od 128 (425 against 2^-418). Every verdict applies f_P, and it is reported.
- g: the stepper's solution of the homogeneous equation from g(t_0) = b_0 H(t_0) = W*(t_0) − W*_k0(t_0). W*_k0 is the
  split of the κ = 0 hooked series. m_0^step is |g(t_J)|.
- floor: the 212-bit stepper's error at the join against the exact split. It is −86.67 at D 1e3.
- carry(P) = m_0^step + log10(f_P eps_b0(P) + 10^(floor − m_0^step)). This is b_0's share of the join error, from the
  series' rounding and the stepper's.
- J(P): the horizon element's join error, end to end. The P-bit series gives A_0,P, the start W*_P(t_0) and the
  forcing. W_P is stepped at 212 bits, and Y_P(t_J) = A_0,P(t_J) + W_P(t_J) is compared with the reference's
  A_0(t_J) + W*(t_J). A_0's part and W's part are reported beside it.

### Criteria

- K1, t5's bar: carry(P) ≤ −64.
- K2, end to end: J(P) + log10 f_P ≤ −64.
- K3, H through the stepper against H's series: |m_0^step − m_0| ≤ 0.5. This runs at D 1e3 only, where the hooked
  series reaches t_J. The relative difference between g(t_J) and the series' b_0 H(t_J) is reported. The series'
  tail at t_J limits it from below: h_join's R1 is 0.23 decades over its bar in U.
- The precision stated for a D is the lower of qd and od that passes K1 and K2 there. If neither passes, the verdict
  at that D is BAD.

### Controls

- C1, a planted b_0 error along H. Three more variants start from W*(t_0) + ε g(t_0), for ε = 1e-10, 1e-20 and
  1e-30, on the full equation at 212 bits, in the same lockstep.
  - Each move at the join must lie within 0.5 decades of log10 ε + m_0^step, wherever that is at least floor + 4.
  - K1 applied to a plant (its move ≤ −64) must fail for every ε with log10 ε + m_0^step ≥ −61, and pass for every ε
    with log10 ε + m_0^step ≤ −67.
  - At D 1e3 the predicted moves are −48.34, −58.34 and −68.34. The first two must fire, and the third must not.
  - If a plant misses its prediction or fires wrongly, the carry measure is void at that D.
- C2, a precision too low: the 106-bit (dd model) series must fail K1. If it passes, the measure does not resolve
  the series' error, and the verdict is void.
- The cmp control (`--mutate=scale` fires at order K and `--mutate=scale_km1` does not) ran at D 1e3 and 2000 above.
  It runs again on each new cmp.

### Runs

Runs use one heavy lane beside jobF6 at nice 10, and evaluations run at nice 15.

D 1e3 pilot, a = 2, state `D1000.npz`, `--hmob=2`:
- Series at 106, 213 and 425 bits to K = N + 100 = 599 (`ampl.py run`). The start needs only the split's first
  orders at t_0. The last term used at t_0 must be at most 1e-100 of the start, or K is raised.
- `ampl.py cmp` of each against `fam_D1000_a2_b1302.npz` at order N gives eps_b0(P).
- The reference stepper run, `a1_step.py run fam_D1000_a2_b1302.npz ... --lin=1`, carries more variants: g at 212 and
  160 bits, the C1 plants, and homogeneous variants d_P from W*_P(t_0) − W*(t_0) for each P. It saves the join values.
- A stepper run on each P-bit series (`--lin=1 --e1gate=0`), saving its join values, gives J(P). Its E1 at t_J is
  against its own unconverged split, so it is reported, not judged, and rc 1 is expected.

A decomposition rule for D 2000, fixed now: J_dec(P) = |ΔA_0,P(t_J) + d_P(t_J)|, from the reference run alone. It
leaves out the change of the forcing by A_0's rounding. If J_dec(P) agrees with J(P) at D 1e3 within 0.5 decades, or
both are ≤ −70, D 2000 uses J_dec. Otherwise D 2000 needs a stepper run for each P.

D 2000, a = 2, after the pilot:
- Series at 106, 213 and 425 bits to K = N + 100 = 1099. The κ = 0 hooked series at 641 bits to K 1099.
- The hooked run is compared with the 2601-bit reference at order N − 1, where the hook has not acted. Its
  difference there must be at most 1e-20, since g serves only for m_0^step and the plants.
- The reference stepper run on `fam_D2000_a2_b2601.npz` (jobF6) with `--lin=1` carries the same variants. It gives
  E1–E4 and the loss for the trend beside J2's fit (t5's item 3), and K1, C1 and J_dec.
- K3 is not available at D 2000, since the hooked run does not reach t_J.

### Prediction, not a criterion

The growth runs above give order-N growths at D 1e3 of at least 35 decades at a = 1 (110 bits, saturated) and 14.09
at a = 8 (106 bits). At a = 8 the growth rises to 30.34 at D 2000. Take a = 2's as about 30 decades at D 1e3, doubling
at D 2000. Then at D 1e3 qd's carry is about −71 and passes, and
dd's is about −40 and fails. At D 2000 qd fails (eps_b0 about 1e-3), and od's carry is about m_0(2000) − 66, which
passes. So the expected answer is qd at D 1e3 and od at D 2000.

### D 1e3 pilot: K3 fails, and a grid test (written 2026-12-01 09:30 UTC, before the test runs)

The reference stepper run (`carry/step_ref_D1000.log`, rc 1) gives m_0^step = −25.99, against the series' −38.34:
K3 FAILS by 12.35 decades, so the D 1e3 measure is void. C1 passes: each plant moves by exactly its ε. g at 160 bits
agrees with 212 bits to 1e-43.5 of g, so rounding is not the cause. E1–E4 pass (loss 18.33). The lo stepper runs were
stopped, since they use the same grid.

Two causes are open:
- **H1, truncation.** g's last Taylor term over its value reaches 1e-39.8 at the worst step, against 1e-101.2 for W*.
  A truncation error is the same at 160 and 212 bits and scales with the plants, so neither check can see it. If it
  feeds a mode that decays more slowly than b_0's, g(t_J) is too large.
- **H2, the series.** The stepper is right and the series' b_0 H(t_J) is 12 decades too small.

Test: the same run with `--lin=1 --hk0=hrun/h_D1000_a2_k0.npz --plants=10 --m0=-38.34` on grids with κ = 2 and
κ = 1 (p = 56), which halve and quarter the step. Each halving should lower the last term by about 2^-56 (16.9 decades).
- H1 holds if m_0^step falls by more than 2 decades from κ = 4 to κ = 2, and the κ = 2 and κ = 1 values agree within
  0.5 decades. If that common value is within 0.5 of −38.34, K3 passes on the finer grid, and the carry measurement is
  rerun there.
- H2 holds if m_0^step stays within 0.5 of −25.99 on both grids.
- Any other outcome is reported, not judged.
- Controls on each grid: the 1e-10 plant must move by m_0^step − 10 within 0.5, and g at 160 bits must agree with g
  at 212 bits to 1e-40 of g.

### A_0's own loss at t_J per D, and the precision each D needs (written 2026-12-01 09:40 UTC, before a0_loss.py ran at D 250 or D 2000; their series started at 09:37)

t5's instruction, 2026-12-01: once the grid test passes, judge K1 and K2 at D 1e3 on the 425-bit (od) series; run
D 2000 in od only; and record the precision each D needs from A_0's own loss at t_J, since that trend decides how far
the method reaches. The reason is in `carry/step_ref_D1000.log`: A_0's difference at t_J is 1e-59.34 at 213 bits, so
qd fails K2 at D 1e3 from A_0 alone (−59.34 + log10 16 = −58.14 > −64), whatever the stepper gives.

Measure: `a0_loss.py REF STATE LO_P ...` (planted/). For each P-bit series:
- diff(P) = |A_0,P(t_J) − A_0,ref(t_J)|, relative to max over θ of |Y_f(t_J)| = |A_0 + W*| of the reference, largest
  over U, V, Q, X, c and G. This is the normalization of a1_step.py's join and carry_join.py.
- loss(P) = diff(P) − log10 2^-P, in decades.
- Need: the lowest of qd (213 bits) and od (425 bits) with diff(P) + log10 f_P ≤ −64 (K2's A_0 part; f_P is 16 for qd
  and 128 for od). If neither passes, the D needs more than od.
- The bar −64 is m_0(D 1e3) − 26. At another D the carry's bar is m_0(D) − 26. Where m_0(D) is measured, diff is also
  reported against that bar.

Series:

| D | reference | P-bit series |
|---|---|---|
| 250 | fam_D250_a2_b641 (641 bits) | carry/ser_D250_a2_b{106,213,425}, K 224 = N + 100 (jobC3b) |
| 1e3 | fam_D1000_a2_b1302 (1302 bits) | carry/ser_D1000_a2_b{106,213,425}, K 599 |
| 2000 | fam_D2000_a2_b2601 (2601 bits) | carry/ser_D2000_a2_b{106,425}, K 1099 (jobC3b; od only, 106 as C2's control) |

D 1e3's numbers were already in `carry/step_ref_D1000.log` before this was written, so D 1e3 is the script's
reproduction check: its diff must equal that log's "A_0's difference" lines within 0.01.

Checks, in every run: each series' A_0(t_J) gets a planted move ε y_0 with ε = 10^10 · 2^-P (order 0, so the move's
size is exact). The measured difference must land within 0.5 of the move's own size. The control `--ctl=plant10`
plants 10 ε while predicting ε, and the check must fail (exit 0 iff it does).

Reported: loss(P) per D for each P, the precision each D needs, and the trend of the loss with D. Not judged: the loss
at D 4000 and beyond. A trend from three D is reported as a trend only.

### H3: the hooked series has a defect, so g is the wrong comparison (written 2026-12-01 10:30 UTC, before any H3 run; κ = 1 of the grid test still running)

The K3 comparison assumes that H = W* − W*_κ, the change of the split when order N is hooked, solves band 1's
homogeneous equation L_E[H] = 0, as g does. It does not, if the hooked series is not a solution of the equations:
- L_N, the matrix that gives order N from the order N − 1 equations, has cond 58.2 at D 1e3 and 38.8 at D 250
  (`hrun/hj_*.log`). So order N is determined, not free.
- The hook (`hrun/h_*_k*.log`: "order N scaled by κ; q_k and c_(k+1) recomputed") sets order N to κ times its value in
  every field and recomputes the orders above it. Each equation that would have fixed order N is then off by (1 − κ)
  times what order N cancels in it: the derivative equations (C, A, A+B) at order N − 1 and the algebraic ones (X, G)
  at order N. Multiplying by the equations' polynomial factors (1 + at, h, …) spreads this over a few orders.
- Call D_κ the hooked series' residual in the cleared equations of `a1_step.py`, and F_D its forcing, formed from D_κ
  exactly as F is formed from A_0's residual. Then L_E[W*] + F = 0 and L_E[W*_κ] + F − F_D = 0, so

      L_E[H] + F_D = 0.        (H3)

- g solves L_E[g] = 0 from H(t_0). So g − H is the response to F_D, and the 12.35 decades between g(t_J) and H(t_J)
  would be that response. K3 compares two different quantities.

What it would mean for the carry. A start error along H(t_0), such as an error in b_0 carried into W*(t_0), travels
through the stepper homogeneously, so g (m_0^step) is the right sensitivity for the stepper route, and the series'
H(t_J) is not. K3 would be replaced by T2 below.

Tests, D 1e3 and D 250, with the κ = 0 and κ = 10^30 hooked series (`hrun/h_D{1000,250}_a2_k{0,c}.npz`):
- **T0, the defect.** D_κ in the cleared equations at orders N − 1 to N + 6, computed exactly from each hooked series
  (orders 0 to N + 7, the same fixed-point code as A_0's residual). Pass: (a) D_κ is at rounding level (≤ 1e-300 of
  A_0's residual at the same equation) at orders N + 4 to N + 6, where the recurrence holds; (b) D at κ = 10^30 equals
  (1 − 10^30) times D at κ = 0 to 1e-300 relative. Reported: which orders carry D, and its size against F's.
- **T1, H3 on the series.** E1's check (orders 0–10 of the local Taylor series at a center, `orders(check=...)`,
  linear L_E) applied to H = W* − W*_κ with forcing F_D, at t_0 and at the middle point, for κ = 0 and κ = 10^30.
  Pass: worst relative residual ≤ 1e-40 (E1's bar) at both points for both κ. Reported only: t_J, where H's own
  truncation is about 1e-31 of H at D 1e3 (h_join's last20 −69.8 against m −38.3).
  - Control A, K3's premise: H with F = 0 must fail the bar at t_0.
  - Control B: H with F_D (1 + 1e-10) must fail the bar at t_0. Its value is reported (expected near 1e-10).
- **T2, H3 in the stepper.** The step_ref run (`--lin=1 --hk0=... --plants=10`, κ 4 grid, 212 bits) with two more
  variants from g's start H(t_0): gD, forced by F_D at κ = 0, and gDm, forced by F_D (1 + 1e-10). With `--gprof=1`
  for the profile from t_0 to t_J. D 250 runs first as the pilot.
  - Pass: |gD(t_J)| within 0.5 of the series' m_0 (this run's K3 value), and |gD − H|/|H| at t_J ≤ 1e-20.
  - Control: gDm − gD within 0.5 of |gD − g| − 10 at t_J, and gDm fails the 1e-20 agreement.
  - g itself must give the earlier m_0^step (−25.99 at D 1e3) within 0.1.

H3 holds if T0, T1 and T2 pass with their controls firing. Then K3 is void and T2 takes its place, the carry
measure keeps m_0^step from g, and the b_0 accuracy the stepper needs is f_P eps_b0 ≤ 10^(−64 − m_0^step). Any other
outcome is reported, not judged.

#### H3 on the series: results (T0, T1), written 2026-12-01 10:59 UTC

Two corrections to the criteria above, made before D 1e3's run and reported here:
- **κ_c is 1 + 10^30, not 10^30.** The hooked control files are the ones of the hook section above ("the control
  κ = 1 + 10^30"), and their order N is (1 + 10^30) times the base's to 1e-191.1 (D 250). The H3 text's "10^30" was a
  slip. T0 (b)'s factor is (1 − κ_c) = −10^30 for these files. `a1_step.py h3` now reads κ exactly (`Fraction`; mpmath
  at 15 digits rounds 1 + 10^30 to 10^30) and checks it against the file's own scale; it exits 2 without judging when
  they differ by more than 1e-100. Control: `--kap=0,1e30` on the D 250 files exits 2 (scale 1e-30.0;
  `carry/h3_D250_guardctl.log`).
- **T0's 1e-300 bars cannot be met at D 250.** The D 250 series has 641 bits (193 digits); its own equation check is
  1e-190 to 1e-192. The bars were written with D 1e3's 1302 bits in mind. D 250's T0 is reported, and T0 is judged at
  D 1e3 only.

D 250 (`carry/h3_D250.log`, `--kap=0,1e30`, as first run; `carry/h3_D250_kc1.log`, the files' κ; 12 s each):
- T0: orders < N identical for both κ. The defect sits only at C and A at k = N − 1, X at N and N + 1, G at N, and
  A+B at N and N + 1; every other (e, k) in N − 1..N + 6 is at the series' rounding (≤ 1e-182 for κ 0).
  - (a) tail at k = N + 4..N + 6: κ 0 1e-182.0, κ_c 1e-152.0 (30 decades higher: κ_c's orders above N are 10^30
    larger). FAIL against 1e-300; the 193-digit floor.
  - (b) with κ_c = 10^30 (first run): 1e-30.0, FAIL; with the files' κ_c = 1 + 10^30: 1e-180.9, FAIL against 1e-300;
    the floor. Controls fire: (b) at κ_c (1 + 1e-20) 1e-20.0; (a) with order N + 5 times 1 + 2^-300, 1e-82.9.
- T1, worst relative residual over orders 0–10 with F_D:

  | point | κ 0 | κ_c | control A (F = 0) | control B (F_D (1 + 1e-10)) |
  |---|---|---|---|---|
  | t_0 | 1e-180.3 | 1e-149.8 | 1e0.0 | 1e-2.7 |
  | mid | 1e-56.9 | 1e-26.9 (FAIL) | 1e-0.0 | 1e-8.8 |
  | t_J (reported) | 1e-9.5 | 1e0.2 | 1e-1.6 (κ 0) | 1e-9.5 (κ 0) |

  κ 0 passes T1 at both points; κ_c fails at mid. Control B at t_0 is 1e-2.7, not near 1e-10 as written: F_D's
  terms cancel about 7 decades in H's equation at t_0. It fires.

Why κ_c fails at mid, and what t_J's 1e-9.5 is (diagnostic, `h3_probe3.py`, `carry/h3_probe3_D250.log`): each split
in band 1's full equations (`lin=False`) against the linear L_E (`lin=True`), worst over orders 0–10:

| split, forcing | t_0 full | t_0 L_E | mid full | mid L_E | t_J full | t_J L_E |
|---|---|---|---|---|---|---|
| W*, F | 1e-181.5 | 1e-180.0 | 1e-184.6 | 1e-69.5 | 1e-65.8 | 1e-35.3 |
| W*_0, F − F_D(0) | 1e-189.0 | 1e-182.0 | 1e-149.1 | 1e-56.5 | 1e-34.8 | 1e-9.5 |
| W*_c, F − F_D(c) | 1e-189.4 | 1e-149.8 | 1e-90.3 | 1e-26.9 | 1e0.3 | 1e0.2 |
| control: W*_0, F only | 1e0.0 | | 1e-0.0 | | 1e-1.6 | |

- **The defect identity holds in the full equations:** W*_κ solves them with F − F_D to the series' rounding at t_0 for
  both κ, and to 1e-149 at mid for κ 0. Without F_D (the control) it fails at O(1).
- **L_E drops the terms quadratic in W,** and these grow toward t_J: W* itself fits L_E only to 1e-69.5 at mid and
  1e-35.3 at t_J at D 250 (full: 1e-184.6 and 1e-65.8).
- In T1's check of H, the omitted terms are the cross term between W* and H, whose ratio to L_E[H] does not depend on
  κ, and H's own quadratic term, whose ratio grows as |κ − 1|. At D 250 mid κ_c sits 30.0 decades above κ 0, so H's
  quadratic term limits both there, and κ_c's 10^30 makes it fail. The D 1e3 run below separates the two.

D 1e3 (`carry/h3_D1000.log`, `.json`, the files' κ_c; 90 s): **T0 and T1 PASS, controls fire.**
- Scale check: the κ_c file's order N is (1 + 10^30) times the base's to 1e-390.1.
- T0: orders < N identical; the same (e, k) carry the defect as at D 250. (a) tail at N + 4..N + 6: κ 0 1e-384.9,
  κ_c 1e-353.0; (b) 1e-383.0. Controls: (b) at κ_c (1 + 1e-20) 1e-20.0; (a) with 1 + 2^-300 at N + 5, 1e-86.7.
- T1, worst relative residual over orders 0–10 with F_D, the same for κ 0 and κ_c to 0.1 decade:

  | point | κ 0 and κ_c | control A (F = 0) | control B (F_D (1 + 1e-10)) | H's radius |
  |---|---|---|---|---|
  | t_0 | 1e-299.9 | 1e0.0 | 1e-6.8 | 1e-302.6 |
  | mid | 1e-148.5 | 1e-0.6 | 1e-10.6 | 1e-255.9 |
  | t_J (reported) | 1e-12.8 | 1e-12.8 | 1e-12.8 | 1e-232.2 |

- κ-independence means H's quadratic term is below these at D 1e3, and what remains (mid 1e-148.5, t_J 1e-12.8) is
  linear in H: the cross term L_E omits, or H's truncation at J 451 (both scale with H). At t_J the controls do not
  separate from the check (1e-12.8 each), so T1 says nothing at t_J. Control B at t_0 is 1e-6.8, not near 1e-10, as at
  D 250.

What this leaves for T2: g and gD are stepped in L_E. If the cross term matters between mid and t_J, gD cannot match H
there however F_D is handled, and T2 fails on |gD − H|/|H|.

#### T2 pilot at D 250 (written 2026-12-01 10:59 UTC)

- The first run stopped at E1's gate: E1 at t_J in L_E is 1e-35.3 against the 1e-40 bar (`carry/t2_D250_e1gate.log`),
  as recorded before for D 250 with `--lin=1`. The pilot was rerun with `--e1gate=0`, so E1 is reported only and the
  run's exit code is 1 by construction. Log `carry/t2_D250.log`, JSON `carry/t2_D250.json`, 304 s, end 10:55:01.
  E2 at t_J fails (23.67 at 212 bits; the 160-bit value 21.39 is not within 2, so it is void). E3 (96.09) and E4
  (61.77) pass. There is no `--gref` at D 250.
- **T2 passes at D 250.** |gD(t_J)| is −22.43 against the series' −22.43, and |gD − H|/|H| at t_J is 1e-24.5
  (bar 1e-20). The control fires: gDm − gD is −30.37 against |gD − g| − 10 = −30.37, and gDm against H is 1e-7.6.
- g alone gives m_0^step −20.37, 2.06 decades above the series' −22.43 (g against b_0 H at t_J: 1e2.4). So at D 250
  H3 accounts for the gap between g and H in the stepper too. The gap is 12.35 decades at D 1e3 (−25.99 against
  −38.34). T2 at D 1e3 decides H3 there (`jobC5.sh`, after jobC4's κ 1, with `--gref=-25.99` and `--save`).
- Profile of log10 |gD − H|/|H| from t_0 to t_J: −63.1 at 0.05 t_J, −58.5 to −58.9 from 0.1 to 0.6 t_J, then −48.5
  at 0.71, −39.7 at 0.81, −32.8 at 0.89 and −24.5 at t_J. The rise past 0.6 t_J is reported, not explained. It lies
  where E1 in L_E falls toward its 1e-35.3 at t_J.

#### b_0's carry at D 1e3 after T2 (written 2026-12-01 10:59 UTC, before the runs)

- K1 keeps m_0^step from g, as written at 10:30. A start error enters the stepper without F_D, so the stepper carries
  it as it carries g. |gD| is the size of b_0's own contribution at the join, not the gain on a start error.
- `jobC6.sh` waits for jobC5. If T2 passes at D 1e3 (jobC5's exit code 0), it runs the 425-, 106- and 213-bit
  steppers with `--save`, then `carry_join.py` without `--m0` (K3 is void), with both controls (`--mutate=dd` and
  `--mutate=plant`). If T2 fails, the carry is not judged.

#### T2 at D 1e3: result (written 2026-12-01 12:17 UTC)

`jobC5.sh`: `carry/t2_D1000.log`, `.json`, `.npz` (the join values); rc 0, 1903 s, end 12:16:06. **T2 PASSES at D 1e3.**
- |gD(t_J)| is −38.34 against the series' b_0 H, −38.34 (within 0.5). |gD − H|/|H| at t_J is 1e-34.5 (bar 1e-20).
- Control: gDm − gD is −35.99 against |gD − g| − 10 = −35.99 (within 0.5); gDm against H is 1e3.4, which fails the bar
  as required. g gives m_0^step −25.99, as in jobC2 and jobC4 (within 0.1).
- E1 (all three points), E2 (18.33; 160 bits 18.37, valid), E3 (88.75 ≥ 28.33) and E4 (59.31) pass; C1 passes (plant
  −35.99 against −35.99). K3 is printed as FAIL and is void here (H3's criteria).
- Profile of log10 |gD − H|/|H|, with the hooked split's last term at the same t:

  | t/t_J | 0.05 | 0.10 | 0.20 | 0.30 | 0.40–0.90 | 1.00 |
  |---|---|---|---|---|---|---|
  | gD against H | −62.60 | −57.42 | −51.25 | −46.97 | −47.21 to −47.40 | −34.53 |
  | hooked split's last term | −628.7 | −491.2 | −350.4 | −267.5 | −212.3 to −54.7 | −34.1 |

  The plateau from 0.3 to 0.9 t_J is flat. At t_J the difference sits at the hooked split's last term (1e-34.1 at J 451),
  so there it measures the reference H's truncation, not the stepper. The rise at D 250 past 0.6 t_J (pilot above) has
  no counterpart at D 1e3.

So H3 explains the 12.35-decade gap between g and b_0 H at D 1e3 in the stepper too: the stepper carries b_0's own
contribution correctly once the hook's defect is put in as a forcing. Lean: the defect's form, (1 − κ) times its value at
κ = 0, rests on `DSS/HookDefect.lean` (choptuik-large-d, wip/i1129-factored 7ef20bd5). `jobC6.sh` started at 12:16:07
and judges the carry with K1 on g, as written.

#### Resume test for dh370's D 2000 reference (written 2026-12-01 12:26 UTC, before the test)

t5 chose to let `i1129-ser1899` stop at order 1450, since its forecast of 13.3 h passes 12 h. The run is then resumed
from the stopped run's output: orders 0..1450 as 782-digit strings, `mp.nstr` at dps 782 of the 2601-bit values. **The
resume is not bit for bit.** The strings round each value by up to 5e-782 of itself, and q, Q_{k0+1} and the caches are
not stored. The reference must resolve about 1e-64 of Y at t_J, and a 1e-782 start error grows by at most the 1e71 hump.

Code, in `planted/resume/`, which is also the package for dh370:
- `mobt_r/mobius_mp.py` is the clocked copy plus `RESUME` and `resume_state`. `resume_state` reads orders 0..k0 of U,
  V, X, G and c, and rebuilds the state that the loop holds after order k0:
  - q_k and the caches, as order k forms them. q_k uses the provisional U_k = Q_k/2 and V_k = −Q_k/2, with
    Q_k = U_k − V_k.
  - dU and dV.
  - c_{k0+1}, and Q_{k0+1} as the end of order k0 forms it.

  The loop then runs from k0 + 1, unchanged.
- `ser_clock.py resume` reads the stopped run's files, can change one digit (the control), runs, and writes orders
  0..K.
- `rs_cmp.py` compares two runs and exits non-zero when its check fails.

The stop runs use the unit's own `ser_clock.py` and `mobt/mobius_mp.py` (`I1129-dh370/`), unchanged. The in-run rule
is forced with `--limit_h=0` at a small `--at`.

R1 is the acceptance test, with t5's bar:
- Setup: D 250 (`D250.npz`, M 32, N 124), a = 2, 2601 bits. A straight run to K 236 (J 112 = 0.9 N) is set against a
  run stopped at order 180 (J 56) by the in-run rule and resumed to 236.
- Pass: r ≤ 1e-150. Here r is the largest, over band 1's fields (U, V, Q, X, c, G), of max_θ |ΔW*_f(t_J)| /
  max_θ |W*_f(t_J)|, in exact rationals (`band1_family.split`, as in `band1_prof.py`). r is a measured difference
  between two computations, not an error bar.
- Orders 0..180 must be equal as strings.
- Control: the same resume, with the 20th significant digit of U at order 5, θ index 0, raised by 1 (a relative change
  of about 1e-19). Its r must exceed 1e-150.

R2 runs at the unit's own D, with its own code:
- Setup: D 2000 (`D2000.npz`, M 48), 2601 bits, K 60. K is below N, so r is taken on the fields at order 60 instead of
  on W*.
- (a) The resumable copy, run without `RESUME`, gives the unit's copy's strings bit for bit.
- (b) A run stopped at order 40 by the in-run rule and resumed to 60 is set against the straight run: r ≤ 1e-150.

#### Resume test: results (written 2026-12-01 19:29 UTC)

Runs in `planted/resume/` (`jobR1.sh`, `jobR2b.sh`, log `runs_r.txt`); compares by `rs_cmp.py`, logs `cmp_*.log`.

| test | measured | bar | verdict |
|---|---|---|---|
| R2 (a): resumable copy without `RESUME` vs the unit's copy, D 2000, K 60 | identical strings, orders 0..60 | identical | PASS |
| R2 (b): stop at 40, resume to 60, D 2000 | r 1e-779.7 (U −779.7, V −780.1, X −780.8, c −781.6, G −781.0); orders 0..40 equal | ≤ 1e-150 | PASS |
| R1: stop at 180, resume to 236, D 250 | r 1e-764.2 (U −764.4, V −764.2, Q −764.5, X −765.8, c −767.7, G −765.9); orders 0..180 equal | ≤ 1e-150 | PASS |
| R1's control: U order 5, θ index 0, 20th digit +1 | r 1e-13.7 | > 1e-150 | fired |

R2 (b) failed on its first run (`v1_*`, kept): r 1e-0.1. In `resume_state`, the stored U_k and V_k were held as views of
the rows (`Uk, Vk = U[k], V[k]`), so the restore after the provisional step put Q_k/2 and −Q_k/2 back in their place.
The resume's own round-trip line saw it: `U 1968 differ, V 1968 differ` (every value of orders 0..40). Orders 41..60
were then built on wrong U and V. The fix copies the rows (`.copy()`); the rerun is the row above.

A weakness, not fixed: `ser_clock.py resume` prints the round-trip count and still exits 0 when it is not zero. The
dh370 resume is judged by that line (all five fields must show 0 differ) and by `rs_cmp.py`, not by its exit code.

The rebuild of orders 0..180 and order 181 took 41 s on the Mac (`r1_resume.log`).

#### A_0's own loss at t_J per D: results (written 2026-12-01 19:29 UTC)

Runs: `jobA0.sh` (log `runs_c.txt`), outputs `carry/a0loss_D{250,1000,2000}.{log,json}` and `carry/a0loss_D*_ctl.log`.
D 1e3 and D 250 were first run before (`a0loss/`, logs written 09:39 and 09:43 UTC); this rerun prints the same lines. Every planted check passed, and every `--ctl=plant10` control fired (exit 0). D 1e3 reproduces
`carry/step_ref_D1000.log`'s "A_0's difference" lines exactly to the printed 0.01: −26.71, −59.34, −122.89.

Decades, relative to max_θ |Y_f(t_J)| of the reference, largest over the fields; K2's A_0 part is diff + log10 f_P
against −64:

| D | P | diff | loss | diff + log10 f_P | K2 (A_0 part) |
|---|---|---|---|---|---|
| 250 | 106 | −26.39 | 5.52 | −25.79 | FAIL |
| 250 | 213 | −59.16 | 4.96 | −57.95 | FAIL |
| 250 | 425 | −123.16 | 4.78 | −121.05 | pass |
| 1e3 | 106 | −26.71 | 5.20 | −26.11 | FAIL |
| 1e3 | 213 | −59.34 | 4.77 | −58.14 | FAIL |
| 1e3 | 425 | −122.89 | 5.05 | −120.78 | pass |
| 2000 | 106 | −29.14 | 2.77 | −28.54 | FAIL |
| 2000 | 425 | −125.31 | 2.62 | −123.21 | pass |

Precision each D needs for A_0 at t_J: od at D 250 and D 1e3, where qd fails by about 6 decades. At D 2000 od passes
and qd was not measured (no 213-bit series, by the criteria above).

A discrepancy at D 2000: the reference there is `fam_D2000_a2_b2601` (K 1450, J 451 orders past N), and its W* at t_J
has not converged. `carry/a0norm_D{1000,2000}.log` (`a0_norm.py`, side numbers, not a criterion) give log10 max_θ at t_J:

| D | field | A_0 | W* | Y |
|---|---|---|---|---|
| 1e3 | U | −3.41 | −43.46 | −3.41 |
| 1e3 | V | −0.79 | −43.46 | −0.79 |
| 2000 | U | −3.86 | −2.26 | −2.26 |
| 2000 | V | −0.94 | −2.26 | −0.92 |
| 2000 | G | −2.48 | −3.90 | −2.47 |

So at D 2000 the truncated W* sets U's normalization, 1.6 decades above |A_0,U|. D 2000's loss may be understated by up
to 1.6 decades, which does not change its verdict (od passes by about 57 decades). The drop of the loss from about 5
to about 2.7 decades is not a trend until a0_loss runs against the K 1899 reference from dh370.

#### b_0's carry at D 1e3: result, and the D 2000 series compares (written 2026-12-01 19:43 UTC)

jobC6 (`runs_c.txt`, 12:16:07–13:01:16): the 425-, 106- and 213-bit steppers (each rc 1, expected: E1 on the
unconverged split), then `carry_join.py` (`carry/carry_D1000.{log,json}`), rc 0, and its controls, rc 0. Decades
relative to max_θ |Y_f(t_J)|; floor −86.67, m_0^step −25.99:

| P | carry | K1 (≤ −64) | J (A_0, W) | J + log10 f_P | K2 (≤ −64) |
|---|---|---|---|---|---|
| 106 | −27.57 | FAIL | −26.09 (−26.71, −26.13) | −25.49 | FAIL |
| 213 | −60.54 | FAIL | −59.34 (−59.34, −59.60) | −58.14 | FAIL |
| 425 | −86.67 | pass | −86.67 (−122.89, −86.67) | −84.56 | pass |

- C1 (plants 1e-10, 1e-20, 1e-30 move by m_0^step − 10, −20, −30): PASS. C2 (106 bits fails K1): PASS. The
  decomposition holds at every P.
- Verdict: **od at D 1e3.** qd fails K1 by 3.46 decades and K2 by 5.86; its A_0 part alone fails K2
  (−58.14, previous section).
- Controls: `--mutate=dd` fired (every P fails, verdict BAD); `--mutate=plant` fired (C1 FAILED).
- The 425-bit carry sits on the stepper's floor (−86.67), so od's margin is at least 22.67 decades under K1.

jobC3b's D 2000 compares at K 999 against `fam_D2000_a2_b2601` (`carry/cmp_D2000_a2_b{425,106}_K999*.log`):

| series | largest relative difference at K 999 | growth | scale control | km1 control |
|---|---|---|---|---|
| 425 bits | 3.436e-90 | 2.977e+38 | fired, rc 0 | not fired, rc 0 |
| 106 bits | 6.382e+05 | 5.178e+37 | did not fire, rc 1 | not fired, rc 0 |

A discrepancy, not fixed: the 106-bit scale control failed. Its criterion (every field reads d/m = 1 within 1%) assumes
d0 ≪ 1. At D 2000 the 106-bit series is wholly lost by order 999 (d0 6.382e+05), so a relative plant m reads
d/m ≈ d0 (U 6.4e5, c 1.9e3), not 1. The control cannot judge a series whose difference already exceeds 1. The 106-bit
series is C2's failing control, so its loss is the expected result; the 425-bit series, which the verdict uses, passes
both controls.

## Band 2 at the join (written 2026-12-01 20:25 UTC, before any band-2 run)

t5's item 1: form A_2 from A_0 and A_1 (no free amplitude), add E^2 A_2 to Y in the full-field join equations, and
pass the full-field E1 at t_J below 1e-64 of Y at D 1e3 in od. The control without A_2 must fail at about the
1e-21.6 measured before.

**Equations** (`planted/band2.py`). Y = A_0 + E A_1 + E^2 A_2 + ..., A_0 = the series' orders < N, A_1 = W*'s orders
< N - 1. Since t (1 - t) d/dt (E^k w) = E^k δ_k w, with δ_k w = t (1 - t) w' + k N w, each grade k of the equations
is linear in A_k with A_0's coefficients. The equations are a1_step's cleared forms with C, A and A+B multiplied by t
(so every derivative appears as δ): X and G as in `cleared()`, tC = ξ δc + t (1 + a) G/2,
tA = −2ξ (δU − c δV) + t (1 + a)(ωD_o U − G V), tAB = 2ξ² [(c − 1) δU + c δV] − 2ξ (1 − t) δV + t (1 + a)[ωD_o (ξ U +
(1 − t) V) − ξ G (U + V) + (1 − t) V − (n − 1) ξ c U].
- Grade 1: L_1 A_1 + F = 0, F = E^-1 EQ(A_0), taken exactly from a1_step's residual coefficients R_e (its own equation
  forms), with the t factors above.
- Grade 2: L_2 A_2 + Q_2 = 0. Q_2 is the grade-2 part of the equations at A_0 + E A_1 (A_1 quadratic, and cubic in
  X with A_0), formed exactly from A_0 and W* (python-flint fmpq_poly).
- At t = 0, c_0 = 1 exactly in every series. So tAB at order j has no order-j unknown, and fixes P = U + V one order
  behind: P_(j−1). At grade k ≥ 1 this needs P at order −1. A_k is solved as Ã = t A_k (δ_k becomes
  δ_k − (1 − t) on Ã); Ã's c, Q, X and G at order 0 are zero, and its P at order 0 is P_(−1). For k = 1 that
  P_(−1) must come out zero to rounding (tAB's order N in A_0's residual vanishes): reported. For k = 2 it is
  −M_P^-1 Q_2's tAB at order 0, which is 2N c_1,0 P_1,0 and is not zero. So E A_2 reaches W at order N − 1
  (consistent with band1_rec's note that b^P_(N−1) needs the E^2 term).
- Per step j of Ã: P_(j−1) from tAB_j, then c_j (tC_j, coefficient j + kN − 1), Q_j (tA_j, −2 (j + kN − 1)), X_j (one
  M×M solve, ωD_e − n + 1 − S_0,0), G_j (1 + X_0,0). M_P = (j − 1 + kN − 1)(2 c_0,1 + a + 1) + (1 + a)(ωD_o − G_0,0 + 1
  − N). After each step the five residuals at that order are formed again and reported against their terms.
- Arithmetic: arb midpoints at the working precision B (425 bits = od; 1024 bits as the reference). A_0, W*, F and Q_2
  are exact and rounded to B once.

**Planted checks, before the join test** (each must pass for the join verdict to count):
- V1, grade 1 against the series: the recurrence L_1 A_1 + F = 0 from F alone (no seed) at 1024 bits, against W*'s
  exact orders 0..min(J, N − 2). PASS iff max over fields and j of max_θ |A_1 − W*|_j / max_θ |W*|_j ≤ 1e-100 at every
  j where the series' own error allows (W*'s split error, 10^(lost_j − dps), at most 1e-110), at D 250 and D 1e3.
  This checks L_k's linear part (my forms) against F (a1_step's forms) and the series. Control `--bmut=d1`
  (α(j) = j + kN in place of j + kN − 1 on Ã, an off-by-one in δ) must FAIL.
- V2, grade 2 against the series at D 250 (N 124, J 376 ≥ 2N − 1): W* = A_1 + E A_2 + E^2 A_3, and E^2 A_3 starts at
  order 2N − 1. So at orders N − 1..2N − 2, W* − A_1 = (E A_2), A_1 from V1's recurrence carried to 2N − 2. PASS iff
  max_θ |W* − A_1 − E A_2|_j / max_θ |(E A_2)_j| ≤ 1e-60 at every such j. Controls, each must FAIL: no A_2;
  `--bmut=k1` (A_2 solved with k = 1, δ_1 in place of δ_2); `--bmut=q` (Q_2's tAB term c_1 δ_1 P_1 dropped).

**The join test (t5's pass bar)** at D 1e3, a = 2, `fam_D1000_a2_b1302.npz`, state `D1000.npz`: a1_step's E1 at t_J
with W = A_1 + E A_2 in place of W*, where A_1 = W* (its orders 0..J = 451 < N − 1 are A_1's) and A_2's Taylor
coefficients at t_J come from Ã's sum at t_J divided by t, times E's Taylor series. The center data and the E1
arithmetic are at 425 bits (od); A_2 is formed at 425 bits. Measures, over orders m = 0..10:
- W-scale: a1_step's E1, log10 |r + Jw| over max(|r|, |Jw|), the defect against W's terms.
- Y-scale: W-scale + log10 (max |(E W)_m| / max |Y_m|), Y = A_0 + E W at order m, max over fields and θ: the
  defect against Y.
- **PASS iff the Y-scale worst over orders 0..10 and the five equations is ≤ −64** (t5: "1e-64 of Y"), the center
  radius check holds, and V1 and V2 pass. W-scale is reported, not judged.
- Control (must FAIL): the same run without A_2. Prediction: W-scale worst within 1 decade of −21.6 (measured); Y-scale
  about −61.6, above −64.
- Control (must FAIL): `--bmut=k1` at the join.
- Reported: A_2 at 425 bits against 1024 bits at t_J (W-scale); Ã's last term at t_J against its sum; P_(−1) at k = 1
  and k = 2; each run's time.
- Prediction, not a criterion: with A_2, W-scale about −85 at order 0 rising about 2.5 decades an order (band 3,
  E^2 A_3), so about −61 at order 10, which would fail 1e-64 on W-scale. Y-scale about −101.

A scale question for t5: the 1e-21.6 control figure is W-scale, and "1e-64 of Y" is Y-scale; on Y-scale the control
reads about −61.6, 2.4 decades from the bar. Both scales are reported; the verdict uses Y-scale as written.

### Band 2: results of V1, V2 and join run 1, and the amended join (written 2026-12-01 20:58 UTC, after those runs, before join run 2)

Logs in `planted/band2/`; every run's exit line is in `planted/runs_band2.txt`.

- **V1 PASS** at D 250 (`v1_D250.log`, worst 1e-173.3) and D 1e3 (`v1_D1000.log`, worst 1e-205.7), bar 1e-100; d1
  fired at both. The first V1 run at D 250 (`v1_D250_cbug.log`) failed at 1e-0.2: my C forcing carried a spurious 1/2
  (a1_step's T_C = Pa + 1 already absorbs eC = 2 EQ_C). Fixed in band2.py before the logged PASS.
- **V2 FAIL as written** at D 250 (`v2_D250.log`, `v2_D250.json`): the worst over orders N − 1..2N − 2 is 1e-28.27,
  at order 2N − 2 alone, in U and V equally (P = U + V; Q, X, c and G at 1e-170.8 to 1e-173.3). Over orders
  N − 1..2N − 3 the worst is 1e-148.11 (`jq '.V2.main.per_order[:-1] | max'`), at the series' own split error
  (1e-148.1). The criterion was wrong, not the forms: E^2 A_3 starts at order 2N − 2, not 2N − 1, because Q_3's tAB
  term has a 1/t pole, which gives A_3 a double pole in P only. Amended range, written after the run: N − 1..2N − 3,
  with the P-only defect at 2N − 2 as the predicted E^2 A_3 term. Under the amendment V2 passes; as written it fails.
  Controls no2 (worst 1e0.0) and k1 (1e0.03) fired. The q control fired with an infinite metric: without c_1 δ_1 P_1,
  E A_2 at order N − 1 is exactly 0, so its ratio divides by zero. It fires, but by a degenerate measure.
- The controls ran in the same process (band2.py's no2, k1, q and d1 runs), not by `--bmut=...` flags as written
  above.
- **Join run 1 FAIL** at D 1e3 (`join_D1000.log`): main Y-scale 1e0.2. Controls no2 (W-scale 1e-21.6, Y-scale
  1e-36.7) and k1 fired. The prediction for no2's Y-scale (−61.6) was wrong: |EW|/|Y| is 1e-43.5 at order 0 and
  1e-15.1 at order 10, not about 1e-40 throughout. Cause of main's failure: Ã truncated at L = J = 451 had not
  converged at t_J (last term 1e0.5 of its sum; 425 and 1024 bits agree to 1e-70.1, so it is truncation, not
  rounding). The diagnostic `band2_growth.py` (`growth_D1000.log`, no pass/fail): A_2's coefficients decay at radius
  about 0.5, as W*'s do, but at t_J its terms rise from 1e-62.5 (order 0) to 1e36.2 (order 200, G) and are still 1e-19
  at order 451. W*'s terms rise from 1e-28.8 to 1e17.9 (order 100) and fall to 1e-138 by order 451. The rise matches
  the binomial expansion of (1 − t)^(kN) at t_J (k = 1 for W*, k = 2 for A_2; run 2 prints it).

**Amended join configuration (join run 2).** The bar, the controls and the arithmetic are unchanged: Y-scale ≤ −64
over orders 0..10 and the five equations; no2 and k1 must fail; main and k1 at 425 bits (od), the reference at 1024.
Changes:
- Ã is solved to L = 800. A_1's orders J + 1..L + 2, which Q_2 needs past W*'s order J = 451, come from V1's grade-1
  recurrence at 1024 bits (rounded exactly to fmpq), checked against W* on orders 0..J (reported).
- New criterion, truncation: E (A_2 summed to L − 20) against E (A_2 summed to L), at 1024 bits, per Taylor order
  0..10 against |Y_m|, must be ≤ 1e-70, 6 decades under the bar. Otherwise the verdict is INCONCLUSIVE (exit 2), not
  PASS or FAIL.
- The join PASS clause "V1 and V2 pass" now reads: V1 passes, and V2 passes under the amended range. The post will
  say that V2 failed as written.
- Prediction, not a criterion: the largest term of A_2's sum at t_J is about 1e36, against a bar near 1e-64 of Y, so
  od's 128 digits leave about 28 at order 0 and fewer at Taylor order 10. If main fails and ref passes, od's precision
  is the cause, and that is the verdict for od.

## Band 2: join run 2 (written 2026-12-01 21:21 UTC)

**Join run 2: INCONCLUSIVE** (`planted/band2/join2_D1000.log`, rc 2, 439 s). A_2's series at t_J had not converged
at L = 800. The truncation, E (A_2 summed to L − 20 against L) over |Y_m| per Taylor order 0..10, was −65.2, −59.6,
−56.3, −53.1, −50.1, −47.1, −44.3, −41.5, −38.7, −36.1, −33.4 (log10), against a bar of −70. Ã's last term at t_J is
1e0.4 of its sum. The A_1 extension agrees with W* on orders 0..451 to 1e-205.7. A_2 at 425 bits against 1024 bits
agrees to 1e-19.3 relative.

E1 at t_J, Y-scale, log10 per Taylor order (the worst over the five equations):

| run | worst | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main (425 bits) | −14.9 | −64.1 | −56.2 | −50.3 | −45.0 | −39.9 | −34.6 | −29.6 | −25.1 | −20.5 | −17.2 | −14.9 |
| ref (1024 bits) | −14.9 | −64.1 | −56.2 | −50.3 | −45.0 | −39.9 | −34.6 | −29.6 | −25.1 | −20.5 | −17.2 | −14.9 |
| no2 (control) | −36.7 | −86.2 | −78.8 | −73.2 | −68.2 | −63.4 | −58.5 | −53.9 | −49.3 | −45.2 | −40.9 | −36.7 |
| k1 (control) | −15.1 | −54.0 | −46.6 | −41.0 | −36.0 | −31.3 | −27.0 | −24.6 | −22.1 | −19.7 | −17.4 | −15.1 |

The controls no2 and k1 fail, as required.

**Discrepancy:** main is 22 decades worse than no2 at every Taylor order. A_2 summed to order 800 adds error, not
accuracy. main and ref agree at every order, so the cause is truncation, not rounding. The A-form band-k series at
t_J carries the binomial hump of (1 − t)^(kN): 1e47.0 at k = 1 and 1e95.2 at k = 2 (run 2's print). A_2's terms reach
1e36.2 at order 201. The profile `band2_prof.py` (L = 800 and 1200, `prof_L*_D1000.log`, no pass/fail) prints where
the terms stop decaying. Its result follows in a later section.

## Band 2 in s form (written 2026-12-01 21:21 UTC, before any s-form run)

Join run 2 was INCONCLUSIVE, and A_2's partial sum to order 800 made E1 22 decades worse than leaving A_2 out (results
section above). The A-form band series cancels at t_J: W*'s terms there reach 1e17.9 and sum to 1e-43.5, a gap of 61.3
decades, and A_2's reach 1e36.2. `planted/band_reweight.py` (`band2/reweight_D1000.log`, a diagnostic, no pass/fail)
multiplies W* by (1 − t)^−p exactly and sums at t_J to order J. The gap is 61.3 decades at p = 0, 6.2 at p = N/2,
−1.6 at p = N and −1.7 at p = 3N/2, in every field. So W* = (1 − t)^N s_1 with s_1's terms at t_J of one sign. The
cancellation is the binomial factor alone.

**Equations** (`planted/band2s.py`). s_k = (1 − t)^−kN A_k, so E^k A_k = ((1 + a) t)^kN s_k. Since δ_k((1 − t)^kN s) =
(1 − t)^kN δ^s_k s with δ^s_k s = (1 − t)(t s′ + kN s), and each grade-k term is linear in A_k or a product of lower
grades, the s-form equations are band2.py's with three changes:
- δ_k becomes δ^s_k. On s̃ = t s the subdiagonal of t δ^s_k is −(j + kN − 2), where band2's is −(j − 2).
- The grade-1 forcing is ((1 + a) t)^−N EQ(A_0), band2's without its (1 − t)^N factor.
- Q_2 is formed from s_1 = (1 − t)^−N W*, which is exact to order J, with δ^s_1 in place of δ_1.

A_2's Taylor coefficients at t_J are s_2's times those of (1 − t)^2N, and from there E1 runs as in band2.py's join.

**Planted checks, each before the next:**
- V1s, at D 250 and D 1e3, 1024 bits: s_1 from the s-form grade-1 recurrence, against (1 − t)^−N W* (exact). PASS iff
  max_θ |s_1 − s_1*|_j / max_θ |s_1*|_j ≤ 1e-100 at every (field, j ≤ min(J, N − 2)) whose propagated split error is
  at most 1e-110. The propagated error is Σ_i C(N + i − 1, i) times W*'s split error at j − i. Control d1 (α + 1) must
  FAIL.
- XA, at D 1e3, 1024 bits: A_2 two ways, at orders 0..min(J, N − 2). The s-form s̃_2 is compared with (1 − t)^−2N times
  band2's A-form Ã_2, the form V2 checked against the series. PASS iff max_θ |diff|_m / max_θ |s̃_2|_m ≤ 1e-100 at
  every (field, m) whose conversion allowance is at most 1e-110. The allowance is the largest product term of the
  conversion over |s̃_2|_m, times 2^−1024, times 10^3. Control be0, the s-form forcing solved with band2's subdiagonal,
  must FAIL.

**The join test, s form.** The bar, the controls and the arithmetic are join run 2's:
- PASS iff the Y-scale worst over orders 0..10 and the five equations is ≤ −64.
- Controls no2 and k1 must FAIL.
- main and k1 run at 425 bits (od), the reference at 1024.
- Truncation: s_2 summed to L − 20 against L, carried through to E A_2 against |Y_m|, must be ≤ 1e-70 at every
  Taylor order 0..10. Otherwise the verdict is INCONCLUSIVE.
- s_1's orders past J come from the s-form grade-1 recurrence at 1024 bits. They are checked against
  (1 − t)^−N W* on orders 0..J and reported.
- First run at L = 800; if INCONCLUSIVE, one run at L = 1200, then stop and report.

**Predictions, not criteria:**
- s_2's terms at t_J are within a few decades of its sum, as s_1's are.
- 425 bits then match 1024 bits to about 1e-110 relative.
- E1's Y-scale sits at band 3's level: about −101 at order 0, rising about 2.5 decades an order to about −76 at
  order 10. That is the join run 1 prediction moved onto Y-scale, and it would pass.

## Band 2: the A-form profile, and the s form's V1s and XA (recorded 2026-12-01 21:43 UTC)

**A-form profile** (`planted/band2_prof.py`, a diagnostic, no pass/fail; `band2/prof_L800_D1000.log` and
`prof_L1200_D1000.log`, .json, both rc 0, 1025 s and 1830 s). It prints log10 of max_θ |c_m| t_J^m per checkpoint, at
D 1e3, a 2, A_1's orders past J from the grade-1 recurrence at 1024 bits, Ã_2 at 425 bits. The two runs agree at every
checkpoint they share.

| series | first hump: order, peak | second hump | third hump | valley before the second |
|---|---|---|---|---|
| A_1 (field U) | 100, 1e17.9 | 600, 1e-77.8 | 1100, 1e-167.9 | 1e-138.0 at 450 |
| Ã_2 (field G) | 200, 1e36.2 | 700, 1e-59.1 | still rising at 1200 (1e-149.1) | 1e-67.2 at 625 |

- The first humps are the binomial factors: max_m C(N, m) t_J^m is 1e47.0 at m 99 and max_m C(2N, m) t_J^m is 1e95.2
  at m 199 (join run 2's log).
- The later humps recur about N + 1 orders apart, each about 90 to 96 decades below the one before. Ã_2's slope per
  50-order window, plus log10 t_J, is −0.301 from 350 to 600 (growth as 2^m, the radius 1/a set by z = ∞ at t = −1/a),
  then +0.098 at 600 and +0.122 at 1100.
- So A_1's recurrence extension past J carries a second hump at t_J, and Q_2 carries it into A_2. That is why join
  run 2's A_2 sum at t_J did not converge by order 800 (its truncation 1e-33.4), and why the partial sum made E1
  worse than no A_2. It is not a precision effect: 425 bits and 1024 bits gave the same E1 (run 2).

**V1s** (s_1 from the s-form grade-1 recurrence against (1 − t)^−N W*, 1024 bits; criteria above):

| D | pairs judged | worst | bar | control d1 | time | log |
|---|---|---|---|---|---|---|
| 250 | 615 of 615 | 1e-173.1 | 1e-100 | 1e14.4, FAIL as it must | 23 s | band2/s_v1_D250.log |
| 1e3 | 2260 of 2260 | 1e-290.9 | 1e-100 | 1e1.0, FAIL as it must | 147 s | band2/s_v1_D1000.log |

V1s PASSES at both D (rc 0).

**XA** (D 1e3, 1024 bits): s̃_2 against (1 − t)^−2N Ã_2 over 2256 of 2256 pairs, worst 1e-178.4 at G order 451 (bar
1e-100; worst allowance 1e-177.3): **PASS**. Control be0: 1e-0.2 at U order 451, FAIL as it must. rc 0, 238 s
(`band2/s_xa_D1000.log`, .json).

**A run that was killed.** The first V1s run at D 1e3 called `fmpq_poly.coeffs()` inside its per-order loops and was
too slow. It was killed (rc 143 in `runs_band2.txt`, 21:35 UTC) and has no verdict. band2s.py now converts each series
to its coefficient list once. The D 250 run repeated with the change printed the same V1s lines.

## Band 2 in s form: the join (recorded 2026-12-01 21:57 UTC)

`band2s.py join` at D 1e3, a 2, L 800, A_2 at 425 bits (od) and 1024 bits (`band2/s_join_D1000.log`, .json; rc 1,
562 s, 21:42:37 to 21:52:00 UTC).

- s_1's orders 452..802 from the s-form grade-1 recurrence agree with (1 − t)^−N W* on orders 0..451 to 1e-290.9.
  s_1's terms at t_J peak at 1e17.1 (order 150) and fall to 1e-88.4 at order 802.
- s̃_2's terms at t_J peak at 1e34.9 (order 334). The last term is 1e-70.7 of the sum.
- Truncation (s_2 summed to 780 against 800, carried to E A_2 over |Y_m|): 1e-122.8 at worst, OK (bar 1e-70).
- A_2 at t_J, 425 bits against 1024 bits: 1e-106.2 relative.

E1 at t_J on the Y-scale, per Taylor order, worst over the five equations:

| run | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | worst | bar −64 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main (425 bits) | −104.5 | −97.8 | −93.1 | −88.9 | −85.0 | −80.9 | −77.1 | −73.7 | −70.3 | −66.7 | −63.2 | −63.2 | FAIL |
| ref (A_2 at 1024 bits) | −104.5 | −97.8 | −93.1 | −88.9 | −85.0 | −80.9 | −77.1 | −73.7 | −70.3 | −66.7 | −63.2 | −63.2 | FAIL |
| no2 (no A_2) | −86.2 | −78.8 | −73.2 | −68.2 | −63.4 | −58.5 | −53.9 | −49.3 | −45.2 | −40.9 | −36.7 | −36.7 | FAIL, as it must |
| k1 (A_2 solved with δ_1) | −84.2 | −76.9 | −71.2 | −66.5 | −61.5 | −56.6 | −52.3 | −47.8 | −43.3 | −38.9 | −35.0 | −35.0 | FAIL, as it must |

**The s-form join FAILS its bar by 0.8 decades, at Taylor order 10 alone (equation A, 1e-63.2).** Orders 0..9 pass;
order 0 passes by 40.5 decades. The sum converged, so the verdict is FAIL, not INCONCLUSIVE, and no L 1200 run follows.
A_2 lowers E1 by 18.3 decades at order 0 and by 26.5 at order 10. The controls fire.

**What limits main** (W-scale per order, the .json's `W_per_order`; a reading, not a verdict):
- Equation C's defect is the same in main and in no2 at every order, from 1e-63.8 at order 0 to 1e-51.2 at order 10.
  So C's level does not come from A_2. k1's wrong A_2 does move it (1e-19.9).
- main's other four equations rise at C's rate, 1.2 to 1.4 decades an order on the W-scale: X from −65.7 to −52.8,
  G −66.1 to −53.1, A −61.0 to −48.1, AB −63.5 to −51.3.
- The missing A_2 (no2) rises 2.1 decades an order on the W-scale. E²'s Taylor coefficients at t_J grow faster with
  the order than E's, so a missing E² A_3 would rise faster than that. main's remainder rises slower, so it is not
  band 3 alone.
- Against the predictions: order 0 matched band 3's (−101 predicted, −104.5 found). The rise did not: 4.1 decades an
  order on the Y-scale, against the 2.5 predicted.
- The E1 arithmetic (the center at t_J, A_0's and W*'s Taylor data, the equations) is at B = 425 bits in every row, ref
  included, so this run cannot tell an od arithmetic floor from a floor in the data. A diagnostic run with B = 1024
  (`band2/s_join_D1000_B1024.log`, started 21:56 UTC) separates them. It does not change this verdict.
- W in E1 is W* to order J = 451 (the center's data), plus E A_2. A_1's orders past J enter only through Q_2.

### The B = 1024 diagnostic (recorded 2026-12-01 22:07 UTC)

`band2s.py join ... --B=1024 --bref=1024` on the same data (`band2/s_join_D1000_B1024.log`, .json; rc 0, 601 s,
21:56:36 to 22:06:37 UTC). Every stage is at 1024 bits: the s_1 extension, A_2, the center at t_J (radius 2^-995) and
E1. So main and ref are the same run.

| run (1024 bits) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | worst | bar −64 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | −129.1 | −121.3 | −115.5 | −110.2 | −105.2 | −99.9 | −94.9 | −90.5 | −85.9 | −81.2 | −76.6 | −76.6 | PASS |
| no2 | −86.2 | −78.8 | −73.2 | −68.2 | −63.4 | −58.5 | −53.9 | −49.3 | −45.2 | −40.9 | −36.7 | −36.7 | FAIL, as it must |
| k1 | −84.2 | −76.9 | −71.2 | −66.5 | −61.5 | −56.6 | −52.3 | −47.8 | −43.3 | −38.9 | −35.0 | −35.0 | FAIL, as it must |

- Truncation 1e-122.8 (OK), as at 425 bits. s̃_2's last term at t_J is 1e-70.7 of its sum.
- W-scale worst: X −66.0, G −66.3, C −68.6, A −61.5, AB −64.0. Equation C fell from −51.2 (B = 425) to −68.6.

**At 1024 bits the same data pass: band 2 closes the full-field E1 at t_J to 1e-76.6 of Y at D 1e3, 12.6 decades
under the bar.** The 425-bit floor was the E1 measure's own arithmetic (the center's Taylor data at t_J to order 10 and
the equations), which every 425-bit row shared, ref included. It was not the data or A_2's solve: A_2 at 425 bits
matched 1024 bits to 1e-106.2.

The verdict for the od run stands as written: FAIL by 0.8 decades at order 10. The join value itself (order 0) passes
in od by 40.5 decades. The method's join reads the fields' values at t_J; the Taylor orders above 1 enter only this
check.

## Step 2: planted end-to-end test at D 1e3 in od (written 2026-12-01 22:25 UTC, before any step-2 run)

t5's rule (#1129, 2026-12-01), quoted: "evaluate E1 (and every join check) at 1024 bits from here on, so the check's
own arithmetic is never the floor; the method's data stay in od. Record in the criteria that the check runs at 1024
bits and the data at 425. Go on with step 2 as you wrote it (band 1 dropped as the control)."

So in every step-2 run the method's data are at 425 bits (hp's residual in octo-double, the mpmath profile at dps 127,
the s-form solves at 425 bits), and every check, every sum at t_J and every comparison runs at 1024 bits. The chord's
linear solves run at 640 bits (as full1.py).

### The system

- The one-node form S system of `start/D1000_zJ0.5.npz` (from D1000.npz, x_l = 0.7071067811865476, the double nearest
  1/√2; kt 36), with kc 240, kfreeze 31, freeze_m 0, two_pi 1 (the lane's 2π), L = 289 unknowns.
- F_fact(z) = F_A0(z) + R_B(z).
  - F_A0: hp's `residual_s` with the horizon series in the Moebius variable at a 2 to order ks 498 = N − 1, which is
    A_0 of the a 2 band split.
  - R_B: bands 1 and 2 at the join, on hp's horizon rows 144..287 (p, m, c, 48 each). E^k A_k = ((1 + a) t_J)^(kN)
    s_k(t_J) for k = 1, 2. t_J = (1 − x_l²)/(1 + 2 x_l²) exactly, from x_l² as an exact rational; x_l² is not 1/2, so
    E(t_J) is not 1 (it is about 1 − 2e-14), and the s form needs no E.
  - s_1 comes from the s-form grade-1 recurrence forced by A_0 alone (V1s showed it equals (1 − t)^−N W*). s_2 comes
    from Q_2(s_1). Both are solved at 425 bits to order L 800, from A_0 of the mpmath profile (`profile_s.profile`, an
    implementation independent of hp's Rust series) at 425 bits, orders 0..N + 2.
  - Rows: U, V, c of the bands give p = (U + x_l V)/2, m = (U − x_l V)/2 and c. The p rows go through multishoot's
    projector Π onto the odd harmonics k ≤ 31 (`projected.rs`: Π_ij = (1/M) Σ 2 cos(k (i − j) π/M)). The m and c rows
    are not projected (freeze_m 0). The sign comes from S0.
- The plant: F_p(z) = F_fact(z) − F_fact(z0), with z0 the start state. So z0 is an exact root, and Delta0 is z0's
  Delta. The run starts from z0 with Delta + 1e-10.
- The solve is a chord iteration, z ← z − K^−1 F_p(z), with K fixed:
  - K = J_A0 + B. J_A0 is hp's `jacobian_s` of the A_0 system at z0 (octo-double).
  - B is the forward difference (h 1e-24) of hp's F(ks 1517, a 8) − F(ks 498, a 2) at z0, in the 48 m_h columns and
    Delta. This is full1.py's construction. The guard columns 1, 48 and 97 must give ≤ 1e-80, or the run stops.
  - gain = Σ_i |(K^−T e_Delta)_i|, the first-order change of Delta per unit residual under K.

### Criteria

The main run passes iff, at its last iterate, both hold:
1. |Delta − Delta0| ≤ 1e-25 (the gist's bar).
2. gain · max|F_p| ≤ 1e-27.

Criterion 2 is an estimate, not a bound. It holds only while K stands in for F_p's Jacobian. The steps' contraction
shows that.

Stop rules:
- The floor rule: an evaluation that cuts max|F_p| by less than 10× ends the run.
- The run also stops once both criteria hold.
- Cap: 6 chord steps for the main run.

### Controls

Both must fail criterion 1.

- **C1, band 1 dropped (t5's control of record).** F_c1 = F_A0 + R_B2 − F_fact(z0), with the same K, the same start
  and a cap of 4 steps.
  - Prediction: it stalls near Delta − Delta0 ≈ 1e-10. Without band 1, nothing lifts A_0's 32 near-null directions:
    band 2's derivative is about 1e-45.
  - Its criterion 2 can read small (about 3e10 × 1e-44) while Delta is off, because the gain is K's and K is not
    F_c1's Jacobian. That will be reported, and it is not a pass.
- **C2, A_0 only (the acceptance's control).** F_c2 = F_A0 − F_A0(z0), with the same K and start and a cap of 4
  steps. It uses only hp evaluations, so it takes seconds.
- **Correction to the band-2 post.** A band-1 sign flip does fire under this K: the iteration factor along the
  near-null directions is about 2. The post said that it could not fire. That holds only when each system uses its
  own exact Jacobian. The sign control is offered to t5 and will not be run unless asked.

### Checks at z0, before the chord runs

These run in the z0 evaluation, at 1024 bits.

- **S0, mapping and sign.** hp's F(ks 498, a 2) − F(ks 60, a 2) at z0, against the profile's orders 61..498 summed at
  t_J and mapped to rows.
  - Bar: max over rows |diff| ≤ 1e-40 · max|ΔF_hp|, for exactly one sign.
  - Not vacuous: each of p, m and c must have max|ΔF_hp| ≥ 1e-30.
  - Rows 0..143 and 288 must have ΔF_hp = 0 exactly.
  - Mutations: `swap` (the sign of x_l V flipped, so p and m are exchanged) must fail. `noPi` (the p rows
    unprojected) is reported. It can fire only if the p rows' harmonics above 31 exceed the bar.
- **S1, band rows.** R_B(z0) against hp's F(1517, a 8) − F(498, a 2) at z0.
  - Bar: max|diff| ≤ 1e-70 absolute. Band 1 is about 1e-44, band 2 about 1e-86 and band 3 about 1e-129, if z0 lies
    on the solution to that level. A regularity defect at z0 would raise band 1 and band 2 together in both
    computations.
  - hp's own truncation, F(1717, a 8) − F(1517, a 8), is reported beside it.
  - Mutation: band 1 dropped must fail.
  - Diagnostic: band 2 dropped. That gap is near 1e-86, below the bar, so it is not a control.
- **Truncation, at every evaluation.** R_B with s summed to L − 20, against L: ≤ 1e-70 absolute. Otherwise the run
  is INCONCLUSIVE.

### Predictions (not criteria)

- Step 1 brings Delta − Delta0 to about 1e-17 (full1: 1.74e-17 from 1e-10). Step 2 brings it to ≤ 1e-25.
- max|F_p| starts at about 1e-12. It reaches criterion 2 in 3 or 4 steps, with an od floor near 1e-110.
- C1 and C2 stall near 1e-10.
- Cost: one F_fact evaluation takes about 12 min, of which the profile is about 9. B and J_A0 take about 57 min.

### Runs

The folder is `planted/s2/` and the log is `runs_s2.txt`. The profiles' AMPL files stay in scratch, outside the raw
folder; each iterate's state (8 parts) is kept.
- Slot 1: K (B, the guard columns and J_A0).
- Slot 2: the z0 evaluation (S0, S1, the truncation check, F_fact(z0)).
- Then the main run and C1 in parallel, with C2 first in C1's job.

### Step 2 amendment (written 2026-12-01 22:32 UTC, before any step-2 run)

- **C2f, a second A_0-only control.** F_c2f = F_A0 − F_fact(z0), with the same K, the same start and a cap of 4 steps.
  - C2 as written has z0 as its exact root, so it tests only whether K's band columns are needed.
  - C2f is the A_0-only method against the same plant as the main run and C1.
  - Both must fail criterion 1.
- **H, the band sums at t_J (in the z0 evaluation).** s_1 and s_2 are summed at t_J by the Horner loop that builds the
  band rows (1024 bits). The sums times (1 − t_J)^(kN) are compared against band2s.py's `a2_from_s` order 0, a Taylor
  shift through `a1.Smat`, which is a separate code path.
  - Bar: relative ≤ 1e-100 for k = 1 and k = 2.
  - Mutation: the Horner loop at the A-form point t = 1/(2 + a), in place of the exact t_J. It must fail. This is
    the trap that x_l² ≠ 1/2 sets.
- **hp's ks 1717.** If hp cannot form the ks 1717 series, S1 reports that its own truncation is not measured. S1's
  verdict is then judged as written.

### Step 2 amendment 2 (written 2026-12-01 23:50 UTC, after the z0 evaluation failed, before any chord run)

The z0 evaluation (`s2/z0eval_D1000.log`, rc 1) failed H and S1. Both causes are found. The bars do not change.

- **H failed at 1e-95.8 for k = 2 (bar 1e-100).** The Horner loop dropped s̃_0, the order-0 term of band2's
  s̃ = t·s. The solve carries it as an unknown, and `a2_from_s` keeps it. For s_2 it is 3.4e-63
  (`s2/s2prec_D1000_dps127_dmathp.log`), a real term. `planted_s2.ssum` now keeps s̃_0/t. This was an error in the
  check path, not in hp or the bands.
- **S1 failed at 1.203e-59 (bar 1e-70).** R_B was built on the exact equations, and hp's band on hp's discrete
  equations. They differ in two places:
  1. hp's quad- and octo-double lanes apply the d/dθ matrices as hi + lo + c. That is 1e-49 relative from the exact
     matrices. `profile_s.dmat_hp` reproduces hp's matrices entry for entry (`s2/dmatcmp_M48.log`).
  2. hp's `horizon_mob` solves (ω D_e + κ) X_0 = q_0 − ω D_e·1. The last term is the rounded matrix's row sums.
     mobius_mp leaves it out, which is exact only for the exact matrix.
  - With (1) alone, R_B is 2.301e-70 from hp's band (`s2/s2prec_D1000_dps127_dmathp.log`). hp's slaving
    refinement at 4 or 8 octo-double steps gives the same bits (`s2/hprefine_D1000_r{4,8}.log`).
  - With (1) and (2), the profile's orders 1–4 match hp's F(ks k) − F(ks k − 1) to 6.9e-129 relative. Without (2)
    they are 3.7e-58 apart (`s2/lowcheck_de1_D1000.log` against `s2/lowcheck_D1000.log`).
  - `profile_s.profile` with dmat "hp" (main checkout) has the same omission. It is reported, not fixed here.
- **Change.** The profile and the band solves use hp's discrete equations: hp's matrices in the profile
  (`profile_s.profile`, dmat "hp") and in `a1.load`, and the −ω D_e·1 term (`mobius_mp.HP_DE_ONE` in the scratch copy
  `mob1129`). The planted truth is hp's solution, so the method has to solve hp's equations. S1 then compares the
  same discrete problem on both sides.
- **Rerun.** The z0 evaluation reruns in full with a new profile file before any chord run. Every check and bar is as
  written: S0 at 1e-40 relative, S1 at 1e-70 absolute, H at 1e-100 relative, and the truncation check at 1e-70.
- **Not a criterion.** max|F| at z0 is 7.167e-37 at every ks (`s2/z0eval_D1000.log`), so z0 solves hp's system only
  to that level. It is reported with the verdict.

### Step 2 amendment 3 (written 2026-12-02 00:40 UTC, after C2 and C2f diverged, before any change to the runs)

C2 and C2f both stepped from Delta − Delta0 = +1e-10 to −4.979191e-01 in one chord step, then hp's residual raised
on NaN (`s2/chord_c2.log`, `s2/chord_c2f.log`, rc 1 from the exception, not from the verdict). The prediction was a
stall near 1e-10. The main run's step 0 put Delta at −0.49791913369 and C1's at −0.49791913248 (`s2/main.jsonl`,
`s2/c1.jsonl`). Both were stopped by hand during step 1's profile (rc 143 in `runs_s2.txt`). Two diagnostics, neither
with a pass/fail:
- `c2lin.py` (`s2/c2lin_D1000.log`): (K⁻¹B)[Delta, Delta] = +1.000000. So J_A0 carries no Delta information to 7
  digits, and in linear theory C2 holds Delta at +1e-10: the stall that was predicted.
- `lincheck.py` (`s2/lincheck_D1000.log`): F_A0(z0 + h e_Delta) − F_A0(z0) minus h J_A0 e_Delta is exactly
  quadratic, 3.543e-4 h², for h from 1e-10 to 1e-25. Its Delta component under K⁻¹ is −4.9792e19 h² at every h, which
  at h = 1e-10 is the observed −4.979191e-01. So the jump is F_A0's curvature in Delta, amplified by K's Delta row
  (gain 2.2732e30). It is not a code error.
- Consequence: a chord step with this K converges in Delta only from a start within about 1/4.98e19 = 2e-20. From
  1e-10 the main run jumps the same way; its band terms add 1.2e-9 to the step.
- Why the prediction was wrong: it was carried over from full1 (1e-10 to 1.742e-17 in one step), whose Delta gain was
  3.179e10, not 2.27e30. full1 joined at x 0.7, with A_0 at ks 160 and a 1, and started from the converged A_0 state.
  This run joins at x_l = 0.7071 (z 1/2). B's Delta column is 1.892e-11 here and 8.784e-3 in full1
  (`full1_D1000_kc240_xl_fm0.npz`), 8.7 decades smaller. This was my error in writing the criteria: the start and the
  gain were not checked against full1's.
- `jaccheck.py` (`s2/jaccheck_D1000.log`) checks jacobian_s's A_0 columns against central differences in K's 49
  band columns and the 3 guard columns, so that K's gain is known to be J_full(z0)'s and not a construction error.

The bars and controls do not change. A new start is t5's decision.

### Step 2 amendment 4 (written 2026-12-02 00:44 UTC, t5's decision, before the new runs)

Step 2 as first written FAILS: from Delta0 + 1e-10 the chord step leaves the basin (amendment 3). t5 decided to rerun
the main run, C1, C2 and C2f from Delta0 + 1e-21, inside the basin of about 2e-20, with the same K, z0 record, plant,
bars, controls and caps. This tests what step 2 is for: that the method's fixed point is the planted Delta to the bar.
It does not test the start a real far point has (the ladder fit, about 1e-17 from Delta); that is a separate item,
with its own criteria, after these runs.

- **Change.** `planted_s2.py chord` takes `--h0` (default 1e-10, the old runs). Nothing else changes.
- **Runs.** `--h0=1e-21 --sdir=s2/h21`, with the profiles' AMPL files in scratch (`--tmp=.../s2tmp/h21`). The 1e-10
  records in `s2/` stay as they are. C2 and C2f first (one job, beside jaccheck), then the main run; C1 when
  jaccheck ends. Log: `runs_s2.txt`, lines `h21_<ctl>`.
- **Criteria, unchanged.** Main: |Delta − Delta0| ≤ 1e-25 and gain·max|F_p| ≤ 1e-27 within 6 steps. C1, C2 and C2f
  must fail criterion 1 within 4 steps.

Predictions (not criteria), from amendment 3's quadratic term and (K⁻¹B)[Delta, Delta] = 1:
- Main: Delta − Delta0 goes 1e-21, then about −4.98e-23, then about −1.2e-25, then below 1e-29 if the chord stays
  quadratic (K is J at the plant). Both criteria at step 3 or 4. The band terms' own curvature added 1.1e-9 at
  h = 1e-10; if it is quadratic it adds about 1e-31 here.
- C1, C2 and C2f: J_A0 moves Delta by at most 5e-7 h per step, so Delta − Delta0 stays near 9.5e-22 (h − 4.98e19 h²).
  K⁻¹R_B1(z0) adds 1.6e-33. Each stops by the floor rule or the cap and fails criterion 1.


### Basin item (written 2026-12-02 01:34 UTC, before any run of it)

t5's questions (00:43): (a) the basin at D 250 and D 2000: does it shrink with D? (b) the cheapest start from 1e-17,
a ladder fit's distance from Delta: damped Newton with a fresh K per step (how many steps, at what cost), and whether
rescaling Delta's column, or solving for omega or log Delta, removes the h² amplification.

**What is known at D 1e3** (one node, z_J = 1/2):
- Delta alone: c = 4.9792e19 (`s2/lincheck_D1000.log`), so a Delta-only basin of 1/c, about 2e-20.
- Coupled: the 1e-21 runs' step 0 moves block 0 (p1) by 2.5476e-14 (harmonic 33; `s2/h21/pmove.log`), while
  Delta moves by 5e-23. At step 1, F_p is 5.011e-29, and K⁻¹ maps it to +1.8652289e-16 in Delta. C2 and C2f make this step with
  Delta at 9.50e-22, and main (hpstep) with Delta at −4.98e-23, so it comes from the other coordinates, not from
  Delta. The coupled basin is smaller than 2e-20.
- Quadratic model (not a criterion): the chord's error obeys e_(k+1) = −K⁻¹N(e_k) with N F's quadratic part, so
  e_1 ∝ h² and e_2 ∝ h⁴. Step 1 moved block 0 from 2.5476e-14 to 1.5588e-07 (C2's iterates 1 to 2,
  `s2/h21/pmove.log`), a contraction factor θ_1 = |d_1|/|d_0| of about 6.1e6 in the max norm. θ_1 ∝ |e_1| ∝ h², so
  θ_1 = 1/2 near h = 1e-21/√(1.2e7), about 3e-25. Delta's jump alone (1.865e-16, ∝ h⁴) would equal h near 1.8e-23, so
  the block-0 contraction, not Delta's jump, sets the basin.

**Tool.** `planted/basin.py` (new). It runs the chord and Newton on hp's full system F(ks_f, a 8), planted at the
start z0: F_p(z) = F(z) − F(z0). At D 1e3 this F equals F_fact to 4.8e-127 at z0 (S1). hpstep gave main's step 0 to
the 7 digits it printed (−1.049792e-21) and predicted step 1 (+1.865229e-16). One step costs one hp F, 152 s at D 1e3
at nice 15, against 1559 s for the factored F. F is summed at 1024 bits, and K⁻¹ is formed at 640 bits, as in step 2.

**Check B0 (before any scan, can fail).** basin.py's chord step at `s2/h21/main_it0.npz`, and at main_it1 once main
has written it, equals main's `next_dDelta` (`s2/h21/main.jsonl`) to 1e-6 relative. Control `--mutate=kcol`
scales K's Delta column by 1 + 1e-3 and must fail B0.

**(a) Basin against D.** These are measurements, with no pass/fail.
- Starts: one node at x_J = 1/√2 by `join_start.py` (its own 1e-60 criterion): D 250 from `states/D250.npz` (M 32)
  and D 2000 from the ladder h25 record (M 48). kfreeze comes from the source's meta (31 at D 250 and 1e3, 25 at
  D 2000); kc is 240 as at D 1e3. F(z0) is reported, since z0 is planted and need not be a root.
- ks_f: 1517·N/499, rounded up. Truncation check (can fail): max|F(ks_f + 200N/499) − F(ks_f)| at z0 ≤ 1e-70, as S1
  used. If it fails, take the larger ks and check again.
- K: J_full(z0), from `jacobian_s` on the full solver, in eight parts. Check B1 at D 1e3, before it is used at
  another D: J_full's chord step at main_it0 equals K_D1000's (kmat's J_A0 + B) to 1e-6 relative. If B1 fails, kmat
  builds K at the other D, and the failure is reported.
- Two-step predictor: chord runs from h = 1e-21 and h = 1e-23, each to its step 1. Each gives θ_1(h) = |d_1|/|d_0|
  in the max norm over z, where d_k is the chord step from iterate k. A fit θ_1 = C h^q gives q and the predicted basin
  h_p, where θ_1(h_p) = 1/2. At D 1e3 the 1e-21 run is main's (and C2's iterates, which share it).
- Confirmation (as for step 2): a chord from h_p/10 must meet both of step 2's bars (|Delta − Delta0| ≤ 1e-25,
  gain·max|F_p| ≤ 1e-27) within 8 steps. A chord from 10 h_p must not. Each runs with both signs of h. If either
  fails, the predictor is wrong, and the scan runs h by decades from 1e-22 down until one converges, both signs.
- Reported per D: c, from each chord's step 0 as −(d_0[Delta] + h)/h² (lincheck's term, read off the step), the
  Delta gain, cond(J_full), q, C, h_p and the confirmations. Order: D 250 (the pilot), then D 1e3, then D 2000.
- Out of a run: a step whose Delta part exceeds 1e-6 ends the run as out, before hp's residual reaches NaN (the
  1e-10 runs raised on NaN after a 0.5 step).

**(b) The start from 1e-17.**
- Rescaling: the chord and Newton are affine invariant. With z = S w for a fixed invertible S, each iterate in w is
  S⁻¹ times the iterate in z, so scaling Delta's column changes no iterate in exact arithmetic. Check R (can fail):
  one chord step from main_it0 with Delta's column of K, and Delta itself, scaled by 2^40 gives the same z step to
  1e-30 relative. Control `--mutate=colonly` scales the column only, and must differ by more than 1e-6.
- omega or log Delta: writing Delta = ψ(u) adds ψ''/(2ψ'²) to the Delta-only coefficient c. For omega = 2π/Delta
  this is 1/Delta0 = 0.61, and for u = log Delta it is 1/(2 Delta0) = 0.30, against c = 4.98e19. Neither moves the
  basin. This is arithmetic, not a run. The coupled jump comes from p1, not from Delta, so no change of Delta's
  variable reaches it.
- Damped Newton at D 1e3, fresh J_full at every iterate: the step λd, λ halved from 1 while the natural monotonicity
  test fails (|J⁻¹F(z + λd)| > (1 − λ/2)|J⁻¹F(z)|, with the current J). Starts Delta0 ± 1e-17. Cap 30 steps or 12 h.
  Pass: step 2's two bars within the cap. Reported: steps, the λ per step, J time, F time, and the total. If λ goes
  below 2^-30, the run stops as failed.
- Its cost is set against the chord's: one J_full, then a chord from inside the basin.

**Runs.** Heavy jobs run at nice 10, at most 2 at once beside main; the B0 and R checks run at nice 15. Log:
`runs_b.txt`, files `planted/basin/`. D 2000 waits for the D 250 pilot's timings, with J_full's cost at D 1e3 scaled by
(N/499)² as the forecast. If the forecast is over 8 h, I ask t5 first.

### Step 2 from 1e-21: result (written 2026-12-02 02:12 UTC)

**Verdict: FAIL.** The main run from Delta0 + 1e-21 leaves the basin at step 1, as C2 and C2f do. Step 2 as first
written failed from 1e-10 (amendment 3), and it fails from 1e-21 as well.

| Run | Delta − Delta0 at iterate 0 | iterate 1 | iterate 2 | max\|F\| at 1 | max\|F\| at 2 | Stop | rc |
|---|---|---|---|---|---|---|---|
| main | 1e-21 | −4.979e-23 | +1.865229e-16 | 5.011e-29 | 2.087e-15 | floor rule at iterate 2 (next Delta step −1.166e4) | 1 |
| C2 (A_0 only) | 1e-21 | 9.502e-22 | 1.865238e-16 | 5.011e-29 | 2.087e-15 | floor rule at iterate 2 | 0 (fired) |
| C2f | 1e-21 | 9.502e-22 | 1.865238e-16 | 5.011e-29 | 2.087e-15 | floor rule at iterate 2 | 0 (fired) |
| C1 (band 1 dropped) | not run | | | | | held before start | |

Values from `s2/h21/{main,c2,c2f}.jsonl` (`dDelta`, `maxF`). C2's next step from iterate 2 is −11659.9.

- **Cause.** At step 1, max|F_p| is 5.011e-29 in both main (Delta at −4.98e-23) and C2 (Delta at +9.50e-22), and the
  next Delta step is +1.8652289e-16 in both. So the jump does not come from Delta's own curvature (amendment 3's
  −4.98e19 h²). It comes from step 0's move in the state: 2.5476e-14 in p1 and 3.2e-17 to 1.1e-15 in the other
  blocks, at h = 1e-21, the same in main and C2 (`pmove.py`, `s2/h21/pmove.log`). In harmonics (`hstep.py`,
  `s2/h21/hstep.log`), p1's step-0 move is in its top free harmonics, k = 31, 29, 27, 25: 1.037e-14, 8.435e-15,
  4.187e-15, 1.792e-15 (kfreeze 31 pins 33 and up). The move runs along A_0's near-null directions ((K⁻¹B)[Delta,
  Delta] = 1: Delta and p1's free harmonics are set by band 1 alone). F_A0's curvature along that move, carried
  through K⁻¹, gives the next Delta step, and C2's step 1 moves the same four harmonics by 6.6e-8 to 1.3e-8. The basin
  item's quadratic model puts the coupled basin near 3e-25.
- **Label correction.** `pmove.py` names the largest entry of a block by its grid index ("harmonic 33" in its log and
  in the basin criteria above). It is grid point 33, not harmonic 33; the harmonics are those given by `hstep.py`.
- **hpstep (`hpstep.py`, `s2/hpstep_h21_D1000.log`, rc 0).** hp's full F(ks 1517, a 8) − F(z0), with the same K, at
  main's step-0 and step-1 iterates (`s2/h21/main_it0.npz`, `main_it1.npz`): next Delta −1.049792e-21 (main's own
  −1.0497919e-21) and +1.865229e-16. So hp's full system is a stand-in for the factored chord step, at 152 s a step
  against the factored step's 1559 s. It confirms the jump in main before main's own step 1 finished.
- **Predictions against the outcome.** Amendment 4 predicted that main would meet both bars at step 3 or 4 and the
  controls would stall near 9.5e-22. Both were wrong: the prediction used Delta's curvature only and left out p1's.
- **C1 not run.** C1 was to start when jaccheck ended. With main out of the basin at step 1, C1 failing would not
  separate a working method from this one, so its waiter (`jobS2F.sh`) was stopped before C1 started, and t5 was
  asked (`runs_s2.txt`, 2026-12-02 01:23). This departed from t5's instruction to run it; t5 then confirmed: no C1
  run.
- **jaccheck (`s2/jaccheck_D1000.log`, rc 0, 3693 s).** K's 52 columns (B's 49 and 3 of J_A0) against central
  differences of F_fact: worst relative difference 8.20e-42 at h 1e-22 and 8.20e-48 at h 1e-25. It falls as h², so it
  is the central difference's own error, and K's columns are right.
- **What step 2 has shown.** The factored step reproduces hp's full step (the S1 check at z0 and hpstep at two
  iterates). Whether the method's fixed point is the planted Delta to 1e-25 is untested, because no start inside the
  coupled basin has been run. Next, by t5's word: the held experiment at D 1e3 (p1's near-null top harmonics held at
  their planted values and released in stages), whose criteria follow ("Held item", written before this section
  and before any of its runs); then the basin at D 250 and 2000 under the same holding.

### Held item (written 2026-12-02 01:58 UTC, before any run of it)

t5's order (after the 1e-21 verdict): before the basin item, the planted D 1e3 solve with the near-null directions
held. Option (a): p1's top harmonics above a cut held at their planted values and released in stages, as
`release_ls` releases; Newton with a fresh K per step. Pass: the planted Delta to 1e-25, from 1e-17 (a ladder fit's
accuracy) and from 1e-10; steps and cost per step reported. Control: the same with nothing held must fail, as the
chord did. Then the basin at D 250 and 2000 under the same holding. Option (b), the freeze projector on the directions
with σ below a bar, is not run unless (a) fails.

**Why holding.** The 1e-21 runs' step 0 moved p1's top free harmonics, k = 31, 29, 27, 25 (`s2/h21/hstep.log`), and
F's curvature along that move threw Delta out at step 1.

**The hold.** It uses hp's kfreeze: the solver with kfreeze c reads the horizon block's p rows as Π_low(p mismatch) +
Π_high p1, with Π_low the projector onto p1's odd harmonics k ≤ c. The planted residual of stage c is
F_p⁽ᶜ⁾(z) = F⁽ᶜ⁾(z) − F⁽ᶜ⁾(z0). Its rows above c read Π_high(p1 − p1(z0)), so p1's harmonics above c are held at
their planted values. This is `form_s.HeldS`'s offset with z0's own high harmonics as the held field. Harmonics 33 and
up stay held in every stage, as in the planted system (kfreeze 31).

**Stages.** Stage 0 has c = 13, hp's held system at D 1e3 (`release_ls`'s kmax 13). Then c = 15, 17, ..., 31, one
harmonic per stage, as `release_ls` releases one harmonic at a time. Each stage starts where the last one ended. The
last stage, c = 31, is the planted system of step 2. Stages run by full Newton on the stage's system, not by
release_ls's split into outer and inner solves. The split is there for held values that are off, and here they are
exact. So the stages after the first test that each release leaves the root where it is; they do not test that a
release corrects a held value that is off. That is release_ls's case, with held values from a fit, and a planted run
with offset held values would test it.

**Newton.** Each iterate gets a fresh J⁽ᶜ⁾ = jacobian_s of hp's full solver (ks 1517, a 8, as in step 2) at the
iterate. J is in double-double (two parts), as `release_ls` forms it with the Moebius horizon. It is inverted at 640
bits, and F is formed in octo-double and summed at 1024 bits. The step is damped: λ is halved from 1 while the natural
monotonicity test fails (|J⁻¹F(z + λd)| > (1 − λ/2)|J⁻¹F(z)|, with the current J), as in the basin item's (b).
A trial point where hp's residual raises ValueError counts as a failed test. If λ goes below 2⁻³⁰, the run stops as
failed.

**Stage stop.** A stage ends when (i) |Delta − Delta0| ≤ 1e-25, (ii) gain⁽ᶜ⁾·max|F_p⁽ᶜ⁾| ≤ 1e-27, and (iii) the
pending step's Delta part is ≤ 1e-25. The gain is Σ|J⁻ᵀe_Delta| of the stage's J. A stage also ends by the floor rule
(an accepted step that cut max|F_p| by less than 10×, with (i)-(iii) unmet at the new iterate), by the out rule (a
pending step whose Delta part exceeds 1e-6), or after 8 steps. The first floor stop of a run with J in double-double
does not end it: the stage goes on from that iterate with J in quad-double (four parts) and 8 more steps at most, and
that is reported. Any other stop than (i)-(iii) ends the run as failed.

**Pass (each start).** The last stage (c = 31) meets (i)-(iii). Starts: Delta0 + 1e-17 and Delta0 + 1e-10, the other
coordinates at z0. Cap: 12 hours per start. Reported per step: the stage, λ, Delta − Delta0, max|F_p|, the pending
Delta part, the largest move in p1's harmonics above and below c (`hstep.py`'s transform), J's time and F's time.

**Control (must fail).** The same Newton with nothing extra held (c = 31 from the first step), from Delta0 + 1e-17.
It must not meet (i)-(iii) within 8 steps. If it passes, damping alone (or a fresh J) is what fixes the start, not
holding. That is a finding, and it stops the run for t5's word.

**Checks before the runs (each can fail).**
- H0, the hold: at `s2/h21/main_it1.npz`, whose p1 moved in harmonics 25-31, F_p⁽¹³⁾'s horizon p rows equal
  Π_high⁽¹³⁾(p1 − p1(z0)) in harmonics 15-47, to 1e-30 relative to its largest harmonic. The transform is
  `hstep.py`'s, which shares no code with hp's projector. Control: F_p⁽³¹⁾'s rows must differ from it in harmonics 15-31
  by more than 1e-6 relative.
- H1, the Jacobian: J⁽³¹⁾ in two parts at z0 equals basin.py's J_full (`basin/Kfull_D1000.npz`, eight parts, checked
  by B1 against kmat's K) to 1e-30 per entry, relative to the entry's column. Control: J⁽¹³⁾ must differ from J_full
  in the horizon p rows by more than 1e-6. H1 also prints each J's Delta gain at z0, J⁽¹³⁾'s against J⁽³¹⁾'s, as a
  diagnostic (no bar): whether holding removes the near-null directions shows there first.
- If H1 fails, J is formed in four parts throughout, and H1 is rerun with --parts=4 before the runs.

**Order.** H0 and H1, then the control from 1e-17 (the cheapest discriminator), then the starts from 1e-17 and from
1e-10. The tool is `held.py` (modes h0, h1, run). The log is `runs_h.txt`, and the runs go in `planted/held/`.

### Held item: H0, kcolx and the control (written 2026-12-02 04:22 UTC)

**H0 passes.** At `s2/h21/main_it1.npz`, F_p⁽¹³⁾'s horizon p rows equal Π_high⁽¹³⁾(p1 − p1(z0)) in harmonics 15-47 to
1.586e-123, relative 1.529e-109 (bar 1e-30). The control (kfreeze 31, harmonics 15-31) differs at relative 1.000 (must
exceed 1e-6): fired. Rows 144-191 are the only rows where F⁽¹³⁾ and F⁽³¹⁾ differ. 345 s and 232 s
(`held/h0_D1000.log`).

**kcolx fires as predicted.** K's Delta column scaled exactly by 1.001 at 640 bits: the step's Delta over the record's
is 0.999000999001, and 1/1.001 = 0.999000999001 (`basin/b0_D1000_it0_kcolx.log`). The kcol control's earlier firing
was the float rounding of the parts (`kcolcheck.py`), and B0's handling of the Delta column is exact.

**The control fires.** Nothing extra held (c = 31 from the first step), from Delta0 + 1e-17, a fresh J per iterate
(`held/ctl_c31_h1e-17.log`, `.jsonl`; distances in `held/dz_ctl_c31_h1e-17.log`):

| it | J parts | Delta − Delta0 | max\|F_p\| | Delta gain | λ (trials) | J s | F s |
|---|---|---|---|---|---|---|---|
| 0 | 2 | +1.000e-17 | 4.545e-21 | 8.688e+20 | 1 (1) | 129 | 100 |
| 1 | 2 | −9.285e-22 | 1.956e-34 | 5.412e+25 | 1 (1) | 143 | 254 |
| 2 | 2 | +5.879e-23 | 8.332e-35 | 5.746e+25 | floor (cut 2.35×): J in 4 parts | 276 | |
| 2 | 4 | +5.879e-23 | 8.332e-35 | 1.208e+31 | 0.5 (2) | 2146 | 297 |
| 3 | 4 | +3.045e-23 | 4.269e-35 | 1.273e+31 | floor (cut 1.95×) | 3135 | |

It stopped by the floor rule at iterate 3 with J in 4 parts, rc 1: 5 J, 6 F, 6751 s. The pending step's Delta was
−2.977e-23 and gain·max|F_p| 5.4e-4 (bar 1e-27). Delta halved per step, as Newton does at a near-singular root.

**The dd Jacobian does not resolve the near-null direction near the root.** At iterate 2, J in 2 parts gives Delta gain
5.746e25 and a step's Delta of +1.303e-24; J in 4 parts at the same point gives 1.208e31 and −5.668e-23, of the other
sign. A 4-part J cost 2146 s alone and 3135 s beside kfull, against 129-276 s for 2 parts.

**The near-null direction is p1's top free harmonics.** `held_dz.py` splits each iterate's distance from z0 with
hstep.py's transform. From iterate 1 on, p1 stays 3.6-4.2e-17 from z0, largest in harmonic 31 (2.0-2.4e-17), then 27
(7.7-8.4e-18) and 23; the other blocks are within 4-6e-18 and Delta within 1e-21. max|F_p| is 4e-35 there.

**Order of the runs.** jobH.sh was stopped after kcolx while it waited for B1. jobH3.sh ran the control beside kfull,
and jobH4.sh started `held_h1e-17` (J in 2 parts, as written) before H1, in the lane the control freed. If H1 fails,
that run is stopped and rerun with 4 parts. The verdicts are read in the written order. `runs_h.txt` also holds the
decisive H run's lines of 2026-12-01, above a separator line.

### Held item: the near-null spectrum of J⁽ᶜ⁾ (written 2026-12-02 05:15 UTC)

**Holding above c moves the near-null direction to the top free harmonic.** `jc_spectrum.py` builds J⁽ᶜ⁾ from the
stored J⁽³¹⁾ of `s2/K_D1000.npz` (8 parts + B) at z0, as J⁽ᶜ⁾[R, :] = Π_low⁽ᶜ⁾ J⁽³¹⁾[R, :] + Π_high⁽ᶜ⁾ E_p1 on the horizon
p rows R = 144-191, and gives each c's Delta gain and smallest singular values (subspace iteration on K⁻¹K⁻ᵀ at 640
bits). Its check, the c = 31 identity, holds to 5.598e-120 relative (bar 1e-100). Its controls fire: harmonic 31 dropped
from Π_low⁽³¹⁾ gives 0.339, the rows one block early give 0.345 (each must exceed 1e-6). The control first written (Π_low
plus harmonic 33) cannot fire, since it equals J⁽³¹⁾ for every c′ ≥ 31; it was replaced before the spectrum runs and its
log kept (`held/jc_spectrum_ctl_proj33.log`).

| c | Delta gain | smallest σ | the smallest σ's vector: largest p1 harmonics |
|---|---|---|---|
| 1 | 3.768e11 | 3.274e-11, 2.165e-10 | Delta −0.989 |
| 3 | 4.349e13 | 2.261e-14, 2.262e-14 | k3 |
| 5 | 7.475e16 | 9.698e-19, 9.700e-19 | k5 |
| 7 | 2.360e20 | 2.449e-23, 2.449e-23 | k7 |
| 9 | 9.172e23 | 5.105e-28, 5.105e-28 | k9 |
| 11 | 3.807e27 | 9.816e-33, 9.816e-33 | k11 |
| 13 | 9.127e29 | 2.579e-36, 3.194e-36 | k13 |
| 15 | 4.833e30 | 2.910e-37, 6.498e-37 | k15, k13 |
| 17 | 1.442e30 | 6.411e-37, 8.861e-37 | k17, k15 |
| 19 | 3.680e30 | 7.667e-38, 1.401e-37 | k19, k17 |
| 21 | 2.172e31 | 6.577e-39, 4.836e-38 | k21, k19 |
| 23 | 2.576e30 | 4.809e-38, 6.714e-38 | k23, k21 |
| 25 | 2.099e30 | 2.955e-38, 3.781e-38 | k25, k23 |
| 27 | 3.984e30 | 2.961e-39, 1.302e-38 | k27, k25 |
| 29 | 2.437e30 | 4.711e-39, 9.878e-39 | k29, k27 |
| 31 | 2.273e30 | 4.044e-39, 5.447e-39 | k31, k29, k27 |

Each p1 harmonic k ≤ 11 adds a pair of singular values, 4.3-4.7 decades below the last pair. From c = 13 on the
smallest pair is 3e-39 to 3e-36 and the Delta gain 9e29 to 2e31 at every c: J⁽ᶜ⁾ is as near-singular as J⁽³¹⁾. The
logs are `held/jc_spectrum_K_D1000.log` (c 13-31), `held/jc_spectrum_c13_k8.log` and `held/jc_spectrum_c1-11.log`.

**At c = 31, the 20 smallest singular values are p1's harmonics 13-31, two per harmonic, below a gap of 3 decades.**
`nearnull.py --k=26 --its=36` (`held/nearnull_K_D1000_k26.log`; its rank-1 plant at σ 1e-50 is recovered to 1e-120,
`held/nearnull_K_D1000_rank1.log`):

| vectors | σ | largest p1 harmonics | Delta component |
|---|---|---|---|
| v1-v20 | 4.044e-39 to 8.711e-36 | 13-31 (v1 k31, v20 k13) | 5.5e-11 to 1.38e-7 in size |
| v21, v22 | 1.0042e-32 | k11 | −2.58e-6, +1.58e-6 |
| v23, v24 | 5.2229e-28 | k9 | +3.43e-5, +1.61e-5 |
| v25, v26 | 2.5053e-23 | k7 | +4.51e-5, −4.66e-4 |

Each vector is 0.24-0.34 in p1, 1e-2 to 1e-1 in node p and m. The ratio σ21/σ20 is 1153. The sum of v1-v20's Delta
components squared is 5.515e-14 (`held/z0_harm.py`, `held/z0_harm_D1000.log`).

**z0's p1 has no harmonics above 21.** Its odd harmonics fall from 8.65e-2 (k1) to 1.05e-13 (k21), about 1.2 decades
per step of 2; k23-k47 are 3e-62 to 1.1e-61, zero to od rounding (`held/z0_harm_D1000.log`).

**Prediction for (a) as written.** Stage 13 has σ_min 2.6e-36 and Delta gain 9.1e29, so it is expected to fail as the
nothing-held control did. `held_h1e-17` met the floor at stage 13's iterate 2 in 2 parts (max|F_p| rose 4.5×) and goes on
in 4 parts. `held_h1e-10` runs only if `held_h1e-17` passes.

### Held item, option (b): the freeze projector (written 2026-12-02 05:15 UTC, before any run of it)

t5's order: the planted D 1e3 solve with the freeze projector on the directions with σ below a bar, Newton with a fresh
K per step; pass is the planted Delta to 1e-25 from Delta0 + 1e-17 and from Delta0 + 1e-10, with steps and cost per
step; the control with nothing held must fail as today.

**Method (`freeze.py`).** The system is hp's full form-S system at the start's kfreeze 31 (ks_f, a 8), and the planted
residual F_p(z) = F(z) − F(z0), as in `held.py`. At each iterate:

1. K is J in 4 parts at z (the 2-part J does not resolve σ near 1e-36, held item's control), K⁻¹ at 640 bits.
2. V is the right singular vectors of K with σ below the bar 1e-34: subspace iteration on K⁻¹K⁻ᵀ (k 24, 12 iterations)
   and a Rayleigh-Ritz step at 150 digits. The run stops (fails) if σ_{n+1}/σ_n < 1e2 at the bar or n > 22.
3. P = I − VVᵀ, U = orth(KV), and the step is d = −P K⁻¹ F_p, damped as in `held.py`. d is the Newton step of the
   frozen system: d ⊥ V and (I − UUᵀ)(F_p + K d) = 0, for any V.
4. gain_P = ‖e_Δᵀ P K⁻¹‖₁, and |d_Δ| ≤ gain_P · max|(I − UUᵀ)F_p|.

**Bars.** A run passes when, at one iterate, (i) |Delta − Delta0| ≤ 1e-25, (ii) gain_P · max|(I − UUᵀ)F_p| ≤ 1e-27 and
(iii) the pending projected step's Delta part ≤ 1e-25. It fails by the floor rule (an accepted step that cut
max|(I − UUᵀ)F_p| by less than 10×, the bars unmet at the new iterate), the out rule (a pending Delta step above 1e-6),
λ below 2⁻³⁰, 8 steps or 12 h.

**Reported per iterate:** Delta − Delta0, max|F_p|, max|(I − UUᵀ)F_p|, both gains, n, σ_n, σ_{n+1}, ‖Vᵀe_Δ‖², the
frozen Delta term e_Δᵀ VVᵀ(z − z0), J and F seconds.

**Prediction (written before any run).** The frozen offset stays where the start put it, so the final Delta error is
about h ‖Vᵀe_Δ‖² = h × 5.515e-14: 5.5e-31 from 1e-17 (passes (i)), 5.5e-24 from 1e-10 (**fails (i) by 55×**). A pass
from 1e-10 would mean V rotates between iterates, and is reported as a discrepancy.

**Checks and controls, before the runs.**

- F1 (`freeze.py ident`): one projected step at z0 + 1e-17 e_Δ with K = `s2/K_D1000.npz`. It must give
  max|(I − UUᵀ)(F_p + K d)| ≤ 1e-90 relative to max|F_p|, |d_Δ| ≤ gain_P max|(I − UUᵀ)F_p|, n = 20 and σ1, σ20, σ21
  within 1e-6 relative of `nearnull_K_D1000_k26.log`. Control `--ictl=drop` (U from KV without V's last column) must
  break the identity by more than 1e-90.
- F2, the screen (`freeze.py chord`, K = `s2/K_D1000.npz` fixed, V fixed, one F per iteration, cap 12): from 1e-17 and
  from 1e-10, the same bars. Controls from 1e-17: `--vctl=random` (a random orthonormal V of the same n, seed 7) and
  `--bar=0` (nothing frozen) must fail.
- The control with nothing held and a fresh J is `held/ctl_c31_h1e-17` (failed, rc 1, held item above).

**Runs.** F1, then F2 in one lane, then `freeze.py newton` from 1e-17 and from 1e-10, one per lane. Logs and states in
`planted/freeze/`, run lines in `planted/runs_z.txt` (job `jobZ1.sh`; F0's line is in `runs_h.txt`).
- F0 (`freeze_unit.py`, no hp): a planted 30×30 K with singular values 1e-40, 1e-39, 1e-38 under a gap to 1e-30. ritz
  must return them to 1e-6 and n = 3 below 1e-34, the identity must hold to 1e-90 relative, the bound must hold, and
  the step must have no component along V (1e-90). Control `--uctl=drop` must break the identity. Result: σ 1.000000e-40,
  1e-39, 1e-38, identity 4.536e-141, max|Vᵀd|/max|d| 9.412e-136, PASS; the control breaks the identity at 1.534e-1
  (`freeze/unit.log`, `freeze/unit_drop.log`).

**Amendment (written 2026-12-02 05:20 UTC, before F1 ran).** F1's reference test as written, σ1, σ20 and σ21 within 1e-6 of
`nearnull_K_D1000_k26.log`, cannot pass: the log prints 5 significant digits, so its values carry up to 1.2e-5 of
rounding. F1 now requires equality to the log's 5 digits. A dry run of `ritz` on `s2/K_D1000.npz` (no F) gave σ1
4.0438e-39, σ20 8.7108e-36 and σ21 1.0042e-32, n 20, gap 1152.8, ‖Vᵀe_Δ‖² 5.516e-14 and gain_P 3.774e27, in 58 s.

**Note on the prediction (written 2026-12-02 05:25 UTC, before F1 ran; not a criterion).** The prediction above counts
only the offset frozen along V. It leaves out the curvature in Delta that ended step 2 (amendment 3): F_A0's quadratic
part 3.543e-4 h², which K⁻¹ carries into Delta as −4.98e19 h². Through PK⁻¹ that term is not measured. P drops the 20
directions below 1e-34, so the frozen Delta gain is 3.77e27 against 2.27e30. If the curvature's Delta component scales
with the gain, it is about 8e16 h², which is 8e-4 in size at h = 1e-10 (the run leaves the basin at step 1) and 8e-18 at
h = 1e-17 (a slow contraction, not 5.5e-31 at once). The first chord step from each start measures it. Their logs give
Delta − Delta0 per step, so the two readings can be told apart.

### Basin item: J_full and B1 (written 2026-12-02 05:54 UTC)

**B1 fails.** J_full(z0) (`basin.py kfull`, eight parts, 14357 s, rc 0; `basin/kfull_D1000.log`) and kmat's K
(J_A0 + B) give different chord steps at `s2/h21/main_it0.npz`: max|d_full − d_K|/max|d_K| = 1.94e2 and Delta's part
1.63e1, against a bar of 1e-6 (`basin/b1_D1000.log`, rc 1). By the criteria, kmat builds K at the other D, and the
failure is reported here.

**Cause (`kdiff.py`, `basin/kdiff_D1000.log`, a diagnostic).** The two matrices are equal in every entry outside K's
49 B columns. In those columns they differ by the central differences' error, all in the horizon p rows:

| Columns | max\|J_full − K\| | relative to the column |
|---|---|---|
| p1, c0, p, m, c (J_A0's) | 0 | 0 |
| m_h (B) | 5.099e-23 (row 156) | 5.644e-25 |
| Delta (B) | 2.367e-34 (row 152) | 5.209e-31 |

That error sets K's near-null spectrum, and freezing removes it (`freeze_spec.py`, `freeze/spec_Kfull_D1000.log` and
`freeze/spec_K_D1000.log`, rc 0):

| | J_full | K = J_A0 + B |
|---|---|---|
| Delta gain | 2.7768e33 | 2.2732e30 |
| n below 1e-34 | 20 (harmonics 13-31) | 20 (harmonics 13-31) |
| σ_1 | 4.7202e-42 | 4.0438e-39 |
| σ_20 | 1.8722e-37 (harmonic 13) | 8.7108e-36 |
| σ_21 (harmonic 11) | 1.0047e-32 | 1.0042e-32 |
| σ_23 (harmonic 9) | 5.2229e-28 | 5.2229e-28 |
| gap σ_21/σ_20 | 5.366e4 | 1152.8 |
| \|Vᵀe_Delta\|² | 5.5803e-14 | 5.5161e-14 |
| frozen Delta gain (gain_P) | 3.7722e27 | 3.7740e27 |

- In J_full the 20 vectors come in ten pairs of equal σ (to the 5 digits printed). Each vector mixes p1 harmonics;
  the pairs' largest harmonic runs from 31 (σ 4.7e-42) down to 13 (σ 1.9e-37). In K the pairs are split by the
  difference error.
- Above the gap the spectra agree, and the frozen Delta gains agree to 5e-4. So K stands in for J_full in the frozen
  system, and not in the near-null directions. F1 and F2 use K as written.
- The step-2 and basin chord runs with K used near-null directions that are not J_full's. Step 2's verdict does not
  rest on them: the held control (`held/ctl_c31_h1e-17`) used a fresh jacobian_s and failed the same way.
- H1 was not started: jobH5 gated it on B1 (`runs_h.txt`, 05:50). kdiff now checks J_full against kmat's K entry by
  entry. H1 (J⁽³¹⁾ in two parts against J_full) is deferred behind option (b).

### Held item, option (b): F1 and what it predicts (written 2026-12-02 06:09 UTC, before F2's first step)

**F1 passes** (`freeze/f1_ident.log`, rc 0, 783 s): identity 2.132e-176 (4.691e-156 relative, bar 1e-90), the bound
(|d_Δ| 2.684e-16 ≤ 1.715e7), and the reference (σ1 4.0438e-39, σ20 8.7108e-36, σ21 1.0042e-32, n 20). Its control
(`--ictl=drop`) was running when this was written.

**The curvature survives the freeze.** F1's step from Δ0 + 1e-17 has d_Δ = −2.683613e-16. The frozen offset alone
gives −h(1 − ‖Vᵀe_Δ‖²) = −1.000e-17, so the nonlinear part of F_p carried through PK⁻¹ adds −2.58e-16. That is 19×
below the unfrozen term (−4.98e19 h², −4.98e-15 at this h) and 32× above the estimate in the note above (8e16 h²).

**Prediction for F2 and the Newton runs (not a criterion).** If the term is quadratic, c = 2.58e18 and a full step maps
a Delta error e to about −c e². From 1e-17 the full step lands at −2.58e-16, and the next would be near −1.7e-13. The
damping (accept when the next projected step is at most (1 − λ/2) of this one) then cuts λ to about 1/16, which reduces
the residual by about 1.5×, so the floor rule ends `chord_h1e-17` at it 1. A fresh K changes only the near-null
directions, so `newton` from 1e-17 is expected to end the same way at it 1, and both runs from 1e-10 as well. This scalar
model leaves out the other coordinates of d. The frozen system's basin is then about 1/c = 4e-19, two decades inside the
fit's 1e-17.

**Diagnostic to follow (`fcurv.py`, no bar).** F_p at h = 1e-17, 1e-18 and −1e-17, and d_Δ at each with V the n
smallest singular vectors for n = 0, 20, 22, 24, 26, 28 (k 30). It reports the nonlinear part N(h) = d_Δ + h(1 − ‖Vᵀe_Δ‖²)
and N/h². N(1e-17)/N(1e-18) = 100 and N(−1e-17) = N(1e-17) mean a quadratic term. Freezing more harmonic pairs
(11 at σ 1.0e-32, 9 at σ 5.2e-28) lowers gain_P and may lower c, but raises the frozen offset h‖Vᵀe_Δ‖². The report
gives both per n. Its check: at n 20 and h 1e-17 it must reproduce F1's d_Δ to 7 digits; the control `--hscale=1.001`
must break that.

### Stopping rule for the fast method at D 1e3 (written 2026-12-02 06:11 UTC, before the last runs)

t5's order (with Nathan's agreement): finish today's queue as written. The fast method passes only if some
configuration converges from Delta0 + 1e-17 to the 1e-25 bar at D 1e3 with its control failing. If none does by the end
of these runs, the fast-method work stops.

**A configuration converges** when its run, started at Delta0 + 1e-17, meets its own pass bars at one iterate
(|Delta − Delta0| ≤ 1e-25 and the run's gain and pending-step bars) before its stop rules or caps end it. Its control
must fail as written. The configurations are:

1. Held, option (a): `held/held_h1e-17` (stages 13-31, fresh J). Control: `held/ctl_c31_h1e-17` (failed, rc 1).
2. Freeze chord: `freeze/chord_h1e-17` (K = `s2/K_D1000.npz` fixed, bar 1e-34). Controls: `chord_h1e-17_random` and
   `chord_h1e-17_bar0`.
3. Freeze Newton: `freeze/newton_h1e-17` (fresh J in 4 parts, bar 1e-34). Controls: `chord_h1e-17_bar0` and
   `held/ctl_c31_h1e-17` (nothing held, fresh J).
4. Freeze chord at a higher bar, made only if `fcurv` predicts it. Take the smallest n in {22, 24, 26, 28} for which:
   - the term is quadratic: N(1e-17)/N(1e-18) in [90, 110] and N(−1e-17)/N(1e-17) in [0.9, 1.1];
   - |N/h²| · 1e-17 ≤ 0.1 at h = 1e-17;
   - the frozen offset 1e-17 ‖Vᵀe_Δ‖² ≤ 3e-26 (a third of the bar);
   - σ_{n+1}/σ_n ≥ 1e2.

   For that n, run one chord from 1e-17 with V the n smallest singular vectors (bar the geometric mean of σ_n and
   σ_{n+1}, NMAX raised to n). Its control is `--vctl=random` at the same n. If no n qualifies, this run is not made.

The runs from 1e-10 (`chord_h1e-10`, `newton_h1e-10`) are reported but do not decide the verdict. `held_h1e-10` is not
run. If no configuration converges, the basin item at D 250 and D 2000 is not run, the verdict is posted on #1129 with
the measurements, and a replacement section for gist 2 is drafted for t5.

### fcurv and configuration 4 (written 2026-12-02 07:17 UTC, before configuration 4's runs)

`fcurv.py` (`freeze/fcurv.log`, rc 0, 1352 s; K = `s2/K_D1000.npz`, ritz k 30). Its check passed: d_Δ at n 20 and
h 1e-17 is −2.683613e-16, F1's value. The first run (06:27-06:50) crashed in its reference parser after its F
evaluations (`freeze/fcurv_crash1.log`); the rerun parses first and caches F_p (`freeze/fcurv_Fp.json`).

| n frozen | σ_n | σ_{n+1} | ‖Vᵀe_Δ‖² | gain_P | c = N/h² | c · 1e-17 | offset at 1e-17 | offset at 1e-10 |
|---|---|---|---|---|---|---|---|---|
| 0 | - | 4.0438e-39 | 0 | 2.2732e30 | −4.9792e19 | 5.0e2 | 0 | 0 |
| 20 | 8.7108e-36 | 1.0042e-32 | 5.5161e-14 | 3.7740e27 | −2.5836e18 | 2.6e1 | 5.516e-31 | 5.516e-24 |
| 22 | 1.0043e-32 | 5.2229e-28 | 9.2112e-12 | 9.0846e23 | +3.2666e15 | 3.3e-2 | 9.211e-29 | 9.211e-22 |
| 24 | 5.2229e-28 | 2.5053e-23 | 1.4450e-9 | 2.3340e20 | +7.2002e12 | 7.2e-5 | 1.445e-26 | 1.445e-19 |
| 26 | 2.5053e-23 | 9.9222e-19 | 2.2085e-7 | 7.3733e16 | −1.3251e9 | 1.3e-8 | 2.208e-24 | 2.208e-17 |
| 28 | 9.9249e-19 | 2.2992e-14 | 3.4762e-5 | 4.2921e13 | +1.8741e7 | 1.9e-10 | 3.476e-22 | 3.476e-15 |

- At every n, N(1e-17)/N(1e-18) = 100.000000 and N(−1e-17)/N(1e-17) = 1.000000: the term is quadratic.
- n 0 reproduces amendment 3's c = 4.9792e19 (`s2/lincheck_D1000.log`).
- Each harmonic pair frozen lowers c by 2.5 to 4 decades and raises ‖Vᵀe_Δ‖² by 2 to 3 decades.

**Configuration 4 is made at n 22.** n 22 is the smallest n that meets the stopping rule's four conditions:
quadratic, c · 1e-17 = 0.033 ≤ 0.1, offset 9.2e-29 ≤ 3e-26, and σ23/σ22 = 5.2e4 ≥ 1e2. n 24 also qualifies.

- Run: `freeze.py chord start/D1000_zJ0.5.npz s2/K_D1000.npz --h0=1e-17 --bar=2.29e-30 --nmax=22
  --tag=chord_h1e-17_n22` (bar the geometric mean of σ22 and σ23).
- Control: the same with `--vctl=random --tag=chord_h1e-17_n22_random`. It must fail.
- Prediction (not a criterion): e₁ ≈ N = 3.3e-19, e₂ ≈ c e₁² = 3.5e-22, e₃ ≈ 4e-28, so Delta meets 1e-25 at it 3 or 4,
  held at the frozen offset 9.2e-29. Off Delta, the first step is 1.8e-15 at most.

**What a pass would show, and what it would not.** The planted start differs from z0 only in Delta. The frozen
coordinates stay at the start's values, so the final Delta error is w·Vᵀ(z_start − z*), with |w| = 3.0e-6 at n 22.
A real start also differs from z* in the frozen coordinates (harmonics 11-31 of p1). To reach 1e-25 it then needs
those coordinates within about 3e-20 of z*'s. The planted test does not measure that.

**Off Delta (added 2026-12-02 07:24 UTC, before configuration 4's first step).** fcurv's last column, max|d| off Delta, is
quadratic in h for n ≤ 24 and linear for n 26 and 28 (`freeze/fcurv.log`):

| n frozen | max\|d\| off Delta at 1e-17 | at 1e-18 | law | coefficient |
|---|---|---|---|---|
| 0 | 2.548e-6 | 2.548e-8 | h² | 2.5e28 |
| 20 | 1.409e-11 | 1.409e-13 | h² | 1.4e23 |
| 22 | 1.818e-15 | 1.818e-17 | h² | 1.8e19 |
| 24 | 2.173e-19 | 2.171e-21 | h² | 2.2e15 |
| 26 | 7.073e-22 | 7.068e-23 | h | the frozen part h·VVᵀe_Δ |
| 28 | 8.226e-21 | 8.226e-22 | h | the frozen part h·VVᵀe_Δ |

The stopping rule's conditions look at Delta's component only. At n 22 the first full step leaves the iterate about
1.8e-15 from z0 off Delta, 180 times the start's distance in the max norm. Whether the next steps remove that depends
on the curvature along those coordinates, which fcurv does not measure. So the scalar prediction above is revised (not
a criterion): at n 22 the max-norm damping is expected to cut λ at it 0 or it 1, and the run may end by the floor rule.
At n 24 the off-Delta term is 2.2e-19 at 1e-17, 0.02 of the start's distance. The rule picks n 22, and n 24 is not run
unless t5 adds it.

**Configuration 4b, n 24 (added 2026-12-02 07:26 UTC, at t5's word, before its run).** t5 added one chord at n 24 to today's queue
under the stopping rule. It is the n 22 run with 24 vectors frozen:

- Run: `freeze.py chord start/D1000_zJ0.5.npz s2/K_D1000.npz --h0=1e-17 --bar=1.144e-25 --nmax=24 --ritz_k=28
  --tag=chord_h1e-17_n24` (bar the geometric mean of σ24 5.2229e-28 and σ25 2.5053e-23; `--ritz_k=28` so that σ25
  is computed and the gap rule can see it). `--ritz_k` was added to freeze.py for this run; its default, 24, keeps
  every other run as it was.
- Pass line: the run passes when, at one iterate, |Delta − Delta0| ≤ 1e-25, gain_P · max|(I − UUᵀ)F_p| ≤ 1e-27 and the
  pending Delta step ≤ 1e-25, before the floor rule, the out rule, λ < 2⁻³⁰ or the caps (12 steps, 3 h) end it. V
  must keep n = 24 with σ25/σ24 ≥ 1e2 at that iterate (K is fixed, so V is too).
- Control: the same with `--vctl=random --tag=chord_h1e-17_n24_random`. It must fail.
- Expected (not a criterion): the Delta term c = 7.2e12 gives e₁ ≈ 7.2e-22 (plus the frozen offset 1.4e-26), then
  about 4e-30. Off Delta the first step's nonlinear part is 2.2e-19, below the start's 1e-17. The frozen offset
  1.445e-26 is 7× under the bar.
- Configuration 4 converges if either n 22 or n 24 passes with its own control failing.

jobZ6 runs n 24, n 22, then the n 24 and n 22 controls, one after another in one lane (jobZ5, which would have run
n 22 and its control, was stopped before it started anything).

**fcurv's control fired** (`freeze/fcurv_hscale.log`, rc 0 at 07:26, 581 s): with every h scaled by 1.001, d_Delta at
n 20 is −2.688883e-16 against F1's −2.683613e-16, so the check fails as it must. N/h² stays −2.5836e18.

**The n 24 floor (added 2026-12-02 07:53 UTC, before its diagnostic).** `chord_h1e-17_n24` ended rc 1 at 07:45 by the floor
rule. At it 2, Delta − Delta0 is +1.445087e-26 and the pending Delta step is −1.367e-30, so bars (i) and (iii) hold.
But max|(I − UUᵀ)F_p| fell only from 3.518e-38 to 1.953e-38 (cut 1.80×), and gain_P times it is 4.557e-18 against
bar (ii)'s 1e-27. Configuration 4b fails as written. Its step fell 11 decades (2.173e-19 to 1.367e-30) while the
residual fell 1.8×. Three causes fit:

- H1: od evaluation noise in F_p near 2e-38. Bar (ii) would then be out of reach at every n (gain_P · 2e-38 is 5e-18
  at n 24).
- H2: K's central-difference B columns (error up to 5.1e-23 in the m_h columns) leave (J_full − K)·(z − z0) in the
  residual.
- H3: the residual at it 2 is the nonlinear remainder F_p − J_full·(z − z0), in rows where K is well conditioned, and
  one more chord step removes it.

`floor24.py` is a diagnostic. It sets no bar on the method. It evaluates F_p at it 1, at it 2, at z₃ = z₂ + d₂ (d₂ the
n 24 chord step from it 2, which the run never took) and at z0 + 1e-100 e_Δ, with J_full (`basin/Kfull_D1000.npz`) and
K (`s2/K_D1000.npz`). At each point it prints max|F_p| with its row, max|J_full·(z − z0)|, the remainder
max|F_p − J_full·(z − z0)|, max|(J_full − K)·(z − z0)|, max|(I − UUᵀ)F_p|, gain_P times that, and the next step's
Delta part. The noise reading is max|F_p(z0 + 1e-100 e_Δ) − 1e-100·J_full e_Δ|.

- Readings, fixed now: H1 if the noise is ≥ 2e-39 (a tenth of the residual); H2 if max|(J_full − K)·(z₂ − z₁)| is
  ≥ 2e-39; H3 if the remainder at it 2 equals max|F_p| to 2 digits, the noise is below 4.3e-48 (1e-27 / gain_P) and
  max|(I − UUᵀ)F_p(z₃)| is below 4.3e-48. Bar (ii) is reachable at n 24 only if the noise is below 4.3e-48.
- Check: F_p at it 1 and it 2 reproduce the run's max|F_p| (3.5175495369627536e-38, 1.9525170417272873e-38) to 10
  digits, and d₂'s Delta part reproduces −1.367376197455723e-30 to 10 digits.
- Control, in the same run: it 1's max|F_p| compared with it 2's reference must fail.
- z₃ is a diagnostic iterate. Its numbers do not change configuration 4b's verdict, which stays FAIL unless t5 rules
  otherwise.

Run: `nice -n 15 floor24.py start/D1000_zJ0.5.npz s2/K_D1000.npz basin/Kfull_D1000.npz > freeze/floor24.log`.

**floor24's result (added 2026-12-02 08:13 UTC).** rc 0 at 08:11 (1072 s, 5 F; `nice -n 15` on the job shell's base niceness 5, so nice 20). The check passes: max|F_p| at it 1
and it 2 and d₂'s Delta part equal the run's values exactly (relative 0). The control fired (it 1 against it 2's
reference, relative 8.02e-1).

| Point | max\|F_p\| (row) | max\|J_full·(z − z0)\| | remainder (row) | max\|(J_full − K)·(z − z0)\| | gain_P · max\|(I − UUᵀ)F_p\| | next Delta step |
|---|---|---|---|---|---|---|
| it 1 | 3.5175e-38 (15) | 3.5433e-38 | 1.9525e-38 (121) | 2.0887e-41 | 8.2099e-18 | −7.2002e-22 |
| it 2 | 1.9525e-38 (121) | 1.9525e-38 | 1.3796e-45 (129) | 2.0832e-45 | 4.5571e-18 | −1.3674e-30 |
| z₃ (diagnostic) | 2.0276e-50 (166) | 1.3796e-45 | 1.3796e-45 (129) | 2.0832e-45 | 9.7358e-33 | +7.5408e-43 |

- Noise at z0 + 1e-100 e_Δ: 3.8029e-129 (max|F_p| 4.5447e-104). H1 is rejected (bar 2e-39), and bar (ii) is
  reachable at n 24 (4.3e-48).
- max|(J_full − K)·(z₂ − z₁)| is 2.0885e-41. H2 is rejected (bar 2e-39).
- H3 as written is rejected too: at it 2 the remainder is 1.3796e-45, not max|F_p|.
- The cause is the remainder at it 1, which none of the three readings named. At it 1 the iterate sits 2.173e-19 off
  z0 (step 0's quadratic term off Delta), and the nonlinear remainder there is 1.9525e-38 in row 121. Step 1 cancels
  F_p(z₁) to first order and returns the iterate near z0, where the remainder is 1.4e-45. So F_p(z₂) is J_full·(z₂ − z0),
  equal in size and row to the remainder it 1 carried (1.9525e-38, row 121), and the error it leaves is 1.367e-30.
  max|F_p| fell 1.8× while the step fell from 2.173e-19 to 1.367e-30.
- At z₃, one more chord step, bars (i)–(iii) hold: Delta − Delta0 +1.444950e-26 (the frozen offset 1.44495e-26),
  gain_P · max|(I − UUᵀ)F_p| 9.7358e-33, next Delta step +7.5408e-43. z₃ is diagnostic: configuration 4b stays FAIL
  under the floor rule as written. Whether to rerun it under a changed floor rule, written before the run, is t5's
  decision.

**The chord floor rule, revised (added 2026-12-02 08:19 UTC, before any run under it).** t5's ruling: configuration 4b's FAIL
of 07:45 stands as written. One rerun is allowed as a new experiment, written down here before it runs. The rule is
revised after that failure because a one-step floor misjudges a chord: `floor24` showed that a chord step's residual
carries the previous step's nonlinear remainder, so a cut under 10× can come just before a cut of 10¹⁴×.

- New floor rule for every chord run that starts after this note: the run ends by the floor when two consecutive
  accepted steps each cut max|(I − UUᵀ)F_p| by less than 10×, and the bars are unmet at the new iterate. t5 offered
  this form or the step norm failing to fall 10× twice. This one is used because it keeps the quantity the rule has
  always watched.
- Unchanged: bars (i)–(iii), the out rule, λ ≥ 2⁻³⁰, the step and time caps, the V gap rule, n ≤ --nmax, the 3 h
  timeout per run. Newton runs (jobZ3) keep the one-step floor.
- Code: `freeze.py` takes `--floor_k` (default 2 for chord, 1 for newton). Each run's log names its rule on the line
  after the header ("floor: k consecutive cuts under 10x"). A log without that line ran under the one-step rule.
- Check of the code change, `floorrule_check.py`: the stop function, applied with k = 1 to the cuts recorded in
  `freeze/chord_h1e-17_n24.jsonl`, must stop at the iterate the run stopped at (it 2). Control: with k = 2 it must not
  stop there. The script exits 0 iff both hold.

Runs (jobZ8, one lane, all under the new rule, from Delta0 + 1e-17, each with the 3 h timeout):

1. `chord_h1e-17_n24_f2`: n 24 (`--bar=1.144e-25 --nmax=24 --ritz_k=28`). Pass: (i)–(iii) at one iterate. Check:
   it 0–2's Delta − Delta0 and max|(I − UUᵀ)F_p| equal the 07:45 run's exactly, since the path does not depend on the
   rule until a stop. A mismatch is a discrepancy that stops the work until its cause is known.
2. `chord_h1e-17_n24_random`: the same with `--vctl=random`. It must fail.
3. `chord_h1e-17_n22_f2`: n 22 (`--bar=2.29e-30 --nmax=22`).
4. `chord_h1e-17_n22_random`: the same with `--vctl=random`. It must fail.

Configuration 4b passes if run 1 passes and run 2 fails; configuration 4 (n 22) passes if run 3 passes and run 4 fails.

- `chord_h1e-17_n22` (started 07:45 under the one-step rule, no step accepted yet) is stopped by hand before jobZ8
  starts, since the rule it ran under no longer applies to it. Its log is kept. jobZ6, which would have run the two
  controls under the old rule next, is stopped with it.
- `chord_h1e-17` (n 20, started 06:14 under the one-step rule) runs on. If it ends by any stop other than the
  one-step floor, its verdict holds under the new rule, because the two rules give the same path until a floor stop.
  If it ends by the one-step floor, it is rerun under the new rule as `chord_h1e-17_f2` after jobZ1's list.
- jobZ1's later chords (`chord_h1e-10`, `chord_h1e-17_random`, `chord_h1e-17_bar0`) start after this note and so run
  under the new rule.
- The stopping rule (06:11) is unchanged, and these runs are part of today's queue.

**`chord_h1e-17` (n 20, one-step rule) ended by the one-step floor (added 2026-12-02 08:25 UTC).** rc 1 at 08:25 (7859 s, 1
step, 31 F). At it 0 the full step's next step was 2.38e7 times its own size, so λ was halved 29 times, to 3.73e-9
(ratio 0.992), and the accepted step cut max|(I − UUᵀ)F_p| 1.00×. The full step has Delta part −2.684e-16 and max
1.409e-11, from the quadratic terms `fcurv` measured at n 20. As written above, it is rerun under the two-cut rule as
`chord_h1e-17_f2` (jobZ9), in jobZ1's lane once jobZ1's list ends. jobZ1's `chord_h1e-10` started at 08:25 under the
two-cut rule.

**`chord_h1e-17_n24_f2` meets the bars (added 2026-12-02 08:47 UTC).** rc 0 at 08:46 (1457 s, 3 steps, 5 F, no damping),
under the two-cut rule. Its control, `chord_h1e-17_n24_random`, is running; configuration 4b passes only if that
control fails.

| it | Delta − Delta0 | max\|(I − UUᵀ)F_p\| | gain_P · that | pending Delta step | cut |
|---|---|---|---|---|---|
| 0 | +1.000000e-17 | 4.545e-21 | 1.061e0 | −9.999e-18 | - |
| 1 | +7.200391e-22 | 3.518e-38 | 8.210e-18 | −7.200e-22 | 1.29e17 |
| 2 | +1.445087e-26 | 1.953e-38 | 4.557e-18 | −1.367e-30 | 1.80 |
| 3 | +1.444950e-26 | 4.171e-53 | 9.74e-33 | +7.541e-43 | 4.7e14 |

- (i) +1.444950e-26 ≤ 1e-25, (ii) 9.74e-33 ≤ 1e-27, (iii) 7.541e-43 ≤ 1e-25: met at it 3. Delta − Delta0 is the
  frozen offset h‖Vᵀe_Δ‖² (1.445e-26), as expected for a start that differs from z0 only in Delta.
- `same_path.py` (rc 0): it 0–2's Delta − Delta0 and max|(I − UUᵀ)F_p| equal the 07:45 run's to all 17 digits; its
  control (shifted by one iterate) fired. It 3 equals floor24's diagnostic z₃ (+1.444950e-26, next step +7.5408e-43).
- `chord_h1e-10` (n 20, from 1e-10, two-cut rule) ended rc 1 at 08:34 by the out rule at it 0: pending Delta step
  −2.584e-2, which is `fcurv`'s −2.58e18 h² at h = 1e-10. The floor rule played no part.

**`chord_h1e-17_random` (configuration 2's control, n 20, two-cut rule) fails as it must (added 2026-12-02 09:31 UTC).** rc 1
at 09:31 (3435 s, 33 F): at it 0, with a random V, gain_P is 5.283e37 and the full step (Delta part +1.819e-7, max
2.250e-6) makes the next step 6.4e12 times larger even at λ 9.3e-10. λ fell below 2⁻³⁰ after 31 trials.

**Configuration 4b passes (added 2026-12-02 09:35 UTC).** Its control `chord_h1e-17_n24_random` (two-cut rule) ended rc 1 at
09:34 (2902 s, 33 F): at it 0, with a random V of 24 vectors, gain_P is 4.724e37 and the full step (Delta part
+1.947e-7, max 2.172e-6) makes the next step 7.3e30 times larger. λ fell below 2⁻³⁰ after 31 trials. With
`chord_h1e-17_n24_f2` meeting bars (i)–(iii) at it 3, configuration 4b converges from Delta0 + 1e-17 to the 1e-25 bar
at D 1e3 with its control failing. Under the stopping rule (06:11) the fast method passes on planted truth. The
real-data caveat stands: the 24 frozen coordinates must start within about 3e-20 of z*'s. The queue continues as
written (n 22 and its control, `chord_h1e-17_bar0`, `chord_h1e-17_f2`, the two Newton runs).

### The real start's frozen coordinates (criteria written 2026-12-02 09:43 UTC, before any run)

t5 (after accepting configuration 4b): the real-data caveat decides, so measure it at D 1e3 before the n 22 and n 20
reruns. `chord_h1e-17_n22_f2` (jobZ8) and `chord_h1e-17_bar0` (jobZ1) were already running and keep their lanes; this
measurement is light (minutes, nice 15).

- z*: the planted fixed point z0 = `start/D1000_zJ0.5.npz`, as in configuration 4b. It is D 1000's ladder record
  (`states/D1000.npz`, raw I1098-mac-a/ladder_records/D1000/release_ls_h31_D1000.0000.npz, blob 03758472) carried to
  x_J = 1/√2 by `join_start.py`.
- Starts, built without D 1000's state: the ladder's guess, form_s.py jump's fit in 1/n of form S states in its
  `scale_s` scaling (p1, p, m, m_h times √n; c0 and c as (v − 1) n; Delta as is), evaluated at D 1000. The sources are
  the ladder records below D 1000 in raw I1098-mac-a/ladder_records (`realstart/src/`, blobs checked against
  origin/main). Each guess goes to x_J = 1/√2 by `join_start.py`, with the options that made z0.
  - G1: degree 1 from D 747 and D 896, ladder_point2.sh's two-state jump guess. The fit is at 1024 bits from all eight
    parts.
  - G1f: the same fit in float64 from the first two parts with np.polyfit, form_s.py jump's own arithmetic.
  - G2: degree 2 from D 622, 747 and 896. far_point's patch fits degree 3 to four M 48 states, but only these three
    M 48 records lie below D 1000 (D 519 and 432 are M 32).
  - Each start is also measured with its Delta replaced by Delta0 + 1e-17, the ladder Delta fit's accuracy (t5,
    00:43). That separates the state's own error from Delta's.
- V and w: configuration 4b's. `fz.ritz` with k 28 on `s2/K_D1000.npz`'s inverse, the vectors with sigma below
  1.144e-25. n must be 24, and ‖w‖² must equal the run's vDelta2 (1.4449503118201e-9) to 1e-10 relative. w = Vᵀe_Δ.
- Reported per start: a = Vᵀ(z_start − z*) at 1024 bits, ‖a‖, max_k |a_k| and its k, the predicted Delta error w·a,
  each group's share (p1, c0, p, m, c, m_h, Delta) of a and of w·a, and max|z_start − z*| per group.
- Why w·a: the chord keeps Vᵀz fixed (Vᵀd = 0), and its fixed point solves (I − UUᵀ)F_p = 0 with U = orth(KV). To
  first order that is z − z* = VVᵀ(z_start − z*), so Delta − Delta* = w·a.
- Bar (t5): max_k |a_k| ≤ 3e-20 and |w·a| ≤ 1e-25. A discrepancy, recorded before the run: 3e-20 came from my
  n 22 estimate (|w| 3.0e-6). At n 24, ‖w‖ is 3.80e-5, so a of 3e-20 along w gives 1.1e-24 in Delta. The Delta bar
  decides; the frozen bar consistent with it along w is 1e-25/‖w‖ = 2.6e-21.
- Check: z0 rebuilt now from `states/D1000.npz` by `join_start.py` equals `start/D1000_zJ0.5.npz` in all eight parts
  (a = 0 exactly).
- Controls (t5), through the same code: (C1) z* + 1e-17 e_Δ must give w·a equal to the run's final Delta − Delta0,
  1.444950331905397e-26, to 1e-3 relative; (C2) z* + 1e-18 v_j, with j the k of the largest |w_k|, must fail the bar
  in both parts. A failed check or control stops the work.
- If a start meets the bar, configuration 4b runs from it (`freeze.py chord`, n 24, bars (i)–(iii), the two-cut floor
  rule), with a start-file option added to freeze.py and checked before it runs.
- Script: `realstart.py` (modes fit and measure); logs and starts in `planted/realstart/`.

### join_start's step doubling on the guesses (criteria written 2026-12-02 09:48 UTC, before the runs)

jobZ10's measurement gave the bar NOT MET for every guess, with its checks and controls OK. But `join_start.py`'s own
criterion, written for on-solution states, failed on each guess (rc 1): its 4-step and 8-step paths from x_l = 0.7 to
x_J differ by 1.57e-24 (G1, G1f) and 2.38e-28 (G2) relative in p, against ≤ 1e-60; z0's rebuild passed (7.90e-77).
The file is saved before that exit, and the measurement used it. A failed check stops the work until its cause is
known, so this is tested before anything is posted.

- Hypothesis: the guess is off the solution. Its residual (centre block 4.7e-8 for G1, 3.3e-10 for G2) excites the
  path's fast modes, and an order-36 Taylor step of h = 1 (n = 4 steps) truncates them at that level. Then the
  difference is the path's truncation error, and it moves a far less than |a| (2.7e-9, 2.6e-11).
- Test: `join_start.py` with `--h=0.5` (n 8 against 16) on guess_G1 and guess_G2, the other options as in jobZ10,
  to `realstart/G1h05_zJ0.5.npz` and `G2h05_zJ0.5.npz`; then `realstart_h.py` computes a for both step sizes.
- Pass (both guesses): (1) the step-doubling difference in p falls at least 1e6× from h 1 to h 0.5 (an order-36
  truncation error falls about 2³⁶ = 6.9e10×; a cause that does not depend on the step would not fall); (2)
  max_k |a_k(h 0.5) − a_k(h 1)| ≤ 1e-6 · max_k |a_k(h 1)|, and |w·a(h 0.5) − w·a(h 1)| ≤ 1e-6 · |w·a(h 1)|. Then the
  bar's verdict does not depend on the path's step, and the 1e-60 criterion is the wrong bar for an off-solution
  start; it stays as written for on-solution states.
- Controls, through the same code: (C3) G1 at h 0.5 against G2 at h 1 must fail (2); (C4) the h 1 log read against
  itself must fail (1).
- If (1) or (2) fails, the cause is unknown and the real-start result is not posted until it is.

### The real start's result (written 2026-12-02 09:51 UTC)

**At D 1e3 the ladder's guess puts the 24 frozen coordinates 2.0e-11 (degree 2) to 2.0e-9 (degree 1) from z*'s,
9–11 decades outside the 3e-20 bar. To first order, configuration 4b's chord from it would stop with Delta off by
about 7e-16 (degree 2) or 8e-14 (degree 1).** The bar is not met, so step 4 (configuration 4b from the real start) does not run.
Checks and controls pass (`realstart/measure.log`, rc 0).

| Start | Delta error of the guess | max_k \|a_k\| (k) | ‖a‖ | w·a | with Delta := Delta0 + 1e-17: max_k \|a_k\|, w·a |
|---|---|---|---|---|---|
| G1 (degree 1, D 747/896, 1024 bits) | 1.90e-6 | 1.9955e-9 (22) | 2.709e-9 | +7.980e-14 | 1.982e-9, +7.706e-14 |
| G1f (the same in float64) | 1.90e-6 | 1.9955e-9 (22) | 2.709e-9 | +7.980e-14 | 1.982e-9, +7.706e-14 |
| G2 (degree 2, D 622/747/896) | 9.16e-9 | 2.0181e-11 (22) | 2.620e-11 | −6.849e-16 | 2.025e-11, −6.981e-16 |
| C1, z* + 1e-17 e_Δ (control) | 1e-17 | 3.724e-22 (23) | 3.801e-22 | +1.444950e-26 | rel 1.39e-8 to the run's 1.444950e-26: PASS |
| C2, z* + 1e-18 v_23 (control) | 0 | 1.0e-18 (23) | 1.0e-18 | +3.724e-23 | fails both parts: fired |

- V is configuration 4b's: n 24, ‖w‖² 1.4449503118201e-9, relative 0 to the run's. z0's rebuild gives z − z0 = 0
  in every entry.
- p1 carries the error: its share of w·a is +7.14e-14 of +7.98e-14 (G1) and −7.68e-16 of −6.85e-16 (G2). Replacing
  Delta by Delta0 + 1e-17 changes w·a by 3% (G1) and 2% (G2): the state's own error decides, not Delta's.
- Per vector (`realstart_avec.py`, `realstart/avec.log`, its check against measure.json relative 0, its control
  fired): the pair k 22–23 (σ 5.22e-28) gives −6.99e-16 of G2's w·a, the pair k 20–21 (σ 1.00e-32) +1.38e-17, and
  k 0–19 (σ 4.0e-39 to 8.7e-36) together +2.86e-19 (`realstart_sums.py`, `realstart/sums.log`). Even with the top four
  known exactly, the other 20 would leave Delta 2.9e6 times the 1e-25 bar.
- Degree 1 to degree 2 gained 99× in max |a_k|. The 3e-20 bar is 9 decades further, and only three M 48 records lie
  below D 1000 (D 519 and 432 are M 32).
- The guess against the D 1000 record: max |guess − record| over p1 4.9e-8 (G1), 4.8e-10 (G2); over m_h 3.4e-7,
  3.0e-9; Delta 1.9e-6, 9.2e-9 (`realstart/fit_G*.log`).

join_start's step doubling (criteria above): the cause is the path's truncation, and it does not touch a.

| Guess | step doubling in p, h 1 (4/8) | h 0.5 (8/16) | falls | max_k \|Δa_k\| / max_k \|a_k\| | Δ(w·a) / \|w·a\| |
|---|---|---|---|---|---|
| G1 | 1.570e-24 | 1.310e-35 | 1.20e11 (≥ 1e6: PASS) | 8.5e-30 (≤ 1e-6: PASS) | 7.4e-30 |
| G2 | 2.380e-28 | 1.890e-39 | 1.26e11 (PASS) | 3.4e-32 (PASS) | 2.3e-32 |

The fall is about 2³⁷ = 1.37e11, an order-36 Taylor step's truncation. Controls C3 (G1 at h 0.5 against G2 at h 1,
relative 99.9) and C4 (the h 1 log against itself, 1.0×) fired. `realstart_h.py`, `realstart/realstart_h.log`, rc 0.
The 1e-60 criterion stays as written for on-solution states. On a guess, the 1e-60 bar is not the relevant check.

Discrepancies:
- The bar: 3e-20 against the 2.6e-21 consistent with 1e-25 along w at n 24 (recorded before the run). Neither changes
  the verdict.
- `join_start.py` exited 1 on G1, G1f and G2 (and at h 0.5) by its 1e-60 criterion; the cause is above.
- G1f's phase row is −3.465e-17 against G1's 7.8e-92: the float64 fit breaks the phase condition at double rounding.
  Its a equals G1's to every digit printed.
- `chord_h1e-17_n22_f2` (jobZ8) and `chord_h1e-17_bar0` (jobZ1) ran beside this light measurement.

### The cost gate for an unfrozen Newton run from G2 (criteria written 2026-12-02 10:00 UTC, before the numbers are assembled)

t5's ruling (after the real-start post): freezing is not viable from a real start, and one test is left, gated on cost.
From existing timings only, the cost per step of a Newton run with no frozen directions from G2 is set against the
regular full solve's cost at D 1e3. If it is not cheaper, nothing more runs.

**Factored step.** One unfrozen Newton step at D 1e3 is one fresh J_A0 and one F (hp's `residual_s`, od, ks 1517,
a 8), on this Mac (Mac17,3), at nice 15 beside other lanes. Its J needs the parts that planted truth showed necessary.
With 4 parts the unheld fresh-J run `held/ctl_c31_h1e-17` floored at Delta − Delta0 +3.045e-23, above the 1e-25 bar,
from a start 1e-17 off. So the candidate step uses 8 parts (`basin/kfull_D1000.log`). The 4-part and 2-part steps
are listed for reference. Each time is the smallest the logs record, which favours the factored method.

**Regular step and regular solve.** These are the regular hp solve's Newton-type steps near D 1e3 on mm5 (Mac mini):
- the D 1000 record's od release outer steps (raw `I1098-mac-a/ladder_records/D1000/*_release_ls.jsonl`, field `s`);
- the D 1291 ladder point from the jump guess (raw `I1098-mm5/ladder/D1291`): the jump's dd steps
  (`jump/jump.log`) and h13's qd outer steps (`rls13/rls.log`).

The regular full solve's cost is D 1291's wall time from `start` to `end` in its `run.log`, through the M 48 tail.
It is the nearest D with a record that starts from a guess. D 1000's record was re-converged from an older state.
Both come from raw commit 0e540ff6.

**Gate.** The run is *cheaper* iff the factored 8-part step costs less than the largest regular step. Machines and load
differ, so the verdict stands only when the ratio lies outside [1/2, 2]. Inside that range the gate is undecided, and
t5 decides.

**Reported, not gated.** Two Newton steps' total is set against D 1291's wall time. Two is the fewest steps a
quadratic method needs from G2's Delta error, 9.2e-9, to 1e-25, if the error squares each step.

**Control.** The same comparison with the 2-part step, a real logged step, must come out *cheaper*. This shows the
comparator can pass. Script: `planted/cost_gate.py`, log `planted/realstart/cost_gate.log`. Exit 0 iff the parsing
checks pass and the control comes out cheaper. The verdict is printed, not carried in the exit code.

### The cost gate's result, and the fast method stops (written 2026-12-02 10:03 UTC)

**Not cheaper.** `cost_gate.py` (`planted/realstart/cost_gate.log`, rc 0; parse checks pass, and the control came out
cheaper as it must):

| Step | Time (s) | Against the largest regular step, 734.3 s |
|---|---|---|
| Factored, 8-part J (14357) + F (100.0) | 14457.0 | 19.69× |
| Factored, 4-part J (2146) + F, reference | 2246.0 | 3.06× |
| Factored, 2-part J (123.7) + F, control | 223.7 | 0.30× |

The regular steps are D 1000's od release outer steps (259.8 to 645.9 s), D 1291's jump dd steps (32.0 to 33.7 s) and
D 1291's h13 qd outer steps (437.7 to 734.3 s), all on mm5. The ratio 19.69 lies outside [1/2, 2], so the gate is
decided. Reported, not gated: two 8-part steps take 28914 s, 1.82× D 1291's whole regular solve, 15906 s from the jump
guess through the M 48 tail.

**Nothing more ran.** jobZ3 was killed before `newton_h1e-17` and `newton_h1e-10` started. `chord_h1e-17_bar0`
(jobZ1, an unfrozen chord from 1e-17) was stopped in its first step. Step 2's 1e-21 and 1e-10 runs had already
measured that configuration. Earlier, by t5's previous ruling, `chord_h1e-17_n22_f2` was stopped in its first step, and
`chord_h1e-17_n22_random` and `chord_h1e-17_f2` (n 20) never ran (`runs_z.txt`, 09:54 and 10:01).

**Why the work stops.** Under the 06:11 stopping rule as written, configuration 4b (n 24, two-cut floor) converged on
planted truth, and its control failed. t5's ruling after the real start's result set every freezing configuration
aside: 4b needs its 24 frozen coordinates within 3e-20 of z\*, a real ladder start misses that by 9 decades, and the
chord cannot correct them. The ruling left one test, an unfrozen Newton run from G2, gated on cost. That gate failed,
so by the ruling the fast method stops at D 1e3.

**Caveats on the timings.** The factored times are this Mac's (Mac17,3), at nice 15 beside two other lanes; its F
ranged 100 to 307 s with load. The regular times are mm5's (D 1291's with 6 threads; D 1000's record does not give its thread count). A regular step's time includes its own
Jacobian and inner solves. Neither the machine nor the load comes close to a factor of 19.7.
