# I424-sprite: the RT centre xi = 0: sympy analysis, centre Taylor rows (--centre Kc), planted checks, the acceptance at D 50.01 on 32x121 and 32x123

Machine: a Fly sprite (8 cores, 16 GB, shared with one other task agent), task agent of coordinator t5. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/424

Code: worktree `~/w424` of main at b88ef02a, uncommitted changes (t5 commits): `solver/rt/rt_centre.py` (new),
`rt_model.py` and `rt_mp.py` (`centre=Kc`), `rt_run.py` (`--centre`, `--mutate=nocentre`), `rt_mpsolve.py` (a
fallback for the name `_dd_dot`). Python 3.14.4, python-flint 0.9.0 (FLINT 3.6.0), numpy 2.5.4, scipy 1.18.1, sympy
1.14.0, mpmath 1.3.0; multidouble's Python package built from the commit hp/pyproject.toml names (372709037a16, package
version 6.4.0) into `~/out424/mdsite` (MULTIDOUBLE_SITE), ~/venv unchanged.

## What was established before these criteria (03:27 UTC, `checks/symbolic*.log`)

`rt_centre.py symbolic` (exit 0; `--mutate=coef` exit 1, `--mutate=omega4` exit 1), on #145's 32x101 state at
D 50.007491:

- Every 1/xi of the rows acts on an odd combination (mu((D-3) omega_1 + 2 o_2), -mu (D-3)(D-2) omega_1/2, mu (D-2) o_4),
  so for polynomials the division is exact.
- Frobenius exponents at xi = 0: 0 (x3, the even parts: free data e_j(0,t)), -2 (o_2), -(D-2) (o_4), and the roots of
  mu r^2 + (mu + i k + <eps2 - eps3>) r - <eps2> (D-3)(D-2) = 0 (omega_1 with o_3), eps_j = omega_j^-(t, 0).
- At D 50.007491: <eps2>/mu = -0.1344 (since <eps3> = mu - Delta/(4 pi) < 0), so the k = 0 roots are -1/2 +- 17.41 i,
  and the largest Re r over k = 0..16 is -0.021 (k = 15). Every centre branch is unbounded (Re r < 0); none is a
  bounded non-analytic branch like the horizon's lambda_2, lambda_4.
- The Taylor recursion at xi = 0 has the divisors mu(n+1+sigma), sigma = 2, 0, D-2, and on omega_1 the indicial
  polynomial at r = n+1, never zero here: the smooth solution near the centre is fixed order by order by e_j(0, t).
- Omega_5^+(t, 0) = -2 mu (eps2 - eps3); on the state max_t |eps2 - eps3| = 1.2e-11 (harmonic 0: 2e-19).

## The treatment

`--centre Kc` (rt_model.py): the collocated rows of Omega_{2,3,4}^+/xi at the 2 Kc points nearest xi = 0 are replaced
by their Taylor coefficients at xi = 0 of orders 0..2Kc-1, and the rows of (1+P) Omega_1^+/xi at the Kc points of
xi > 0 nearest 0 by its orders 1, 3, .., 2Kc-1, the division by xi done exactly (a shift of the series). Kc = 1
imposes the equations at xi = 0 itself (orders 0 and 1), which a branch with Re r < 0 violates; so Kc = 1 is the
treatment of the acceptance. A factored basis (o_j = xi q_j) is the same polynomial space at the same points, so it
cannot change a root (not run).

## Criteria (written before the planted check and before every solve; not to be changed)

Options of #163 (`--solver mp --tol 1e-12 --max_products 250 --refresh_dz 1e-5 --patient --it_max 20 --full_below 1e-4
--newton_tol 1e-40 --resample_mp`), horizon rows off (K = 0), D = 50.007491. hp: row D = 50.007491 of
`hp/data/delta_all.csv` (line 520: Delta 1.841631133202264441563002295340001, dd, err 2e-15, source
data/delta_dd.csv:up8). Start a: #145's 32x101 continuation state (`I145-mac/cont/cont_32x101_D50.0075_32x101.npz`),
start b: #145's 32x141 root (`I145-mac/fol/fol_32x141_D50.0075_32x141.npz`), both resampled exactly. A root counts when
its record has ok true.

0. **Planted** (`rt_centre.py planted --raw RAW --Kc 1`, and `--Kc 3`): (a) the centre rows equal sympy's Taylor
   coefficients at xi = 0 of a manufactured analytic state (arb < 1e-30, f64 scaled < 1e-12 of N); (b) newton_mp
   recovers the planted root z* of F_c(z) - F_c(z*) = 0 (z* the D 50.007491 root on 32x41) from z* + 1e-6 smooth to
   < 1e-30 within 10 steps; (c) the centre rows equal the Taylor coefficients of the collocated rows' polynomial
   (< 1e-30). Pass: exit 0. Control `--mutate=taylor` must exit 1. The acceptance runs only if 0 passes.
1. **Acceptance, 32x121, Kc = 1**: both starts converge, |Delta_a - Delta_b| < 1e-18 and both |Delta - Delta_hp| <
   1e-14 (`rt_grids.py A B --D 50.007491 --tol 1e-14 --tol_ab 1e-18` exits 0).
2. **Control**: the same commands with `--mutate=nocentre` (the plain collocation, #163's norows). It fires when at
   least one root misses hp by more than 1e-12 (`rt_grids.py --tol 1e-12` exits 1). The acceptance holds when 1 passes
   and 2 fires.
3. **The other family, 32x123**: 1 and 2 on 32x123, reported by family.
4. **Predictions** (from the analysis above, written now): (P1) criteria 1 and 3 fail: the centre has no bounded
   branch, so its rows add no condition the polynomials lack, and the weak direction stays. (P2) each Kc = 1 root lies
   within 1e-11 in Delta of the control root from the same start on the same grid (the rows change the discretization
   only at the truncation level). (P3) the controls repeat #163's norows values (-2.89e-12, -2.90e-12 on 121;
   -5.74e-12, -5.73e-12 on 123) to 1e-14.

Pilot first: start b on 32x123 with Kc = 1 (#163's slowest kind), cap 2 h; if it would take longer, stop and report.
Outside the criteria, if time allows: Kc = 3 on both grids from start a.

## Results (after the runs; the criteria above are unchanged)

Delta - Delta_hp at D 50.007491 (`fit/acc_*.log`, `fit/p2_*`, `fit/p3_*`; a - b from the 30-digit Delta strings):

| grid | rows | start a | start b | a - b | verdict |
|---|---|---|---|---|---|
| 32x121 (N = 1 mod 4) | Kc = 1 | -2.875e-12 | -2.871e-12 | -3.92e-15 | criterion 1 fails |
| 32x121 | none (`--mutate=nocentre`) | -2.898e-12 | -2.898e-12 | +3.96e-16 | control fires (> 1e-12) |
| 32x123 (N = 3 mod 4) | Kc = 1 | -5.710e-12 | -5.702e-12 | -8.76e-15 | criterion 3 fails |
| 32x123 | none | -5.733e-12 | -5.730e-12 | -2.62e-15 | control fires |
| 32x121 | Kc = 3 (outside the criteria) | -2.84e-12 | | | |
| 32x123 | Kc = 3 (outside the criteria) | -5.80e-12 | | | |

- P1 holds: the acceptance fails on both families.
- P2 holds: Kc = 1 moves each root by +2.24e-14 to +2.85e-14 from the control from the same start.
- P3 holds: the controls lie 5.6e-16 to 6.7e-15 from #163's norows roots (not bit for bit: another machine).
- Planted 0 passed (Kc 1 and 3, exit 0; `--mutate=taylor` exit 1 for both). (b) had no control of its own in these
  runs; `--mutate=forcing` (F_c(z*) formed without the centre rows), added after the solves, makes (b) fail
  (max|z - z*| 2.0e-6 after 10 steps, exit 1, `checks/planted_Kc1_mutate_forcing.log`), and the rerun of `--Kc 1`
  after that change repeats its numbers (`checks/planted_Kc1_rerun.log`). The three runs in
  `checks/discarded_unsplit_args/` are mislabeled duplicates of the Kc 1 run (NOTE.txt there).
- Every solve: 3 Newton steps, final max|F| 1e-41 to 1e-48, 427-487 s, 1.72-1.77 GB; the second step (it 1) jumps
  2.2e-13 to 3.1e-12 from a residual of 2e-35 to 9e-34, with or without the centre rows.
