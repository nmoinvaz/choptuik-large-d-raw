# I1274-mm5/m463_z65r: F(z65r; D_j) on the m462 line, j = -20..20, against z66's (check only, no solve)

Machine mm5 (Mac mini M5 Pro). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (t5 order m463, beside the m455 gamma run).
Written 2026-12-17 14:22 UTC, before any kernel evaluation of this folder. This README and `forecast.md` are pushed before the first evaluation;
`cmp63.py` (the analysis, with its selftest and mutations) is pushed before any new vector is read (the evaluation lines show only max abs F).
Held by t5, not run: options 1 and 3 of m462 (the NaN-edge bisection, the decimals series). Option 2 (a direction analysis against the
Jacobian) is not done: it is not free, it needs the 29,441 x 29,441 Jacobian at z66, and the order allows it only if it costs nothing.

## Question (t5, m463)

Each walk state solves F(z, D) = 0 to 1e-27, so the jitter of m456 to m462 cannot be noise added to every evaluation. What fits is
F(z, D) = G(z, D) + N(D), with G smooth and N rough in D but not in z, entering nodes 6 and 7. Then z(D) solves G = -N(D) and inherits N's
roughness. The test is whether the rough part depends on z: the sixth difference d6 of F along D at fixed z, at two states one walk step apart.

## Protocol (registered before the first evaluation)

Inputs:

| item | value |
|---|---|
| z66 | W66r's state, `I1153-mm5/frontier/h22/W66_r5/nh30884375h22wr_D3.008844_M320.npz`, sha256 c44820ac6ae2c656b62377877a0345fcaa7ab02c99bf2e7ef7399a087c6c8281, D 3.00884375 |
| z65r | W65r's state, bit for bit, `.../W65_r5/nh308875h22wr_D3.008875_M320.npz`, sha256 08f880c5e0198c6363c89a11472d8f8d8e71c24471fb118545ffc639866b2c61, D 3.008875 (= D66 + 32.768 x 2^-20, not on the line) |
| line | D_j = D66 + j 2^-20, j = -20..20 (41 doubles, exact), the m462 line |
| z66's vectors | m462's (`I1274-mm5/m462_linescan`, raw c727007d0), not re-evaluated: F(z66; D_j), names k0, f_m<j>, f_p<j> |
| z65r's vectors | this folder: names g_z (j = 0), g_m<j>, g_p<j> |
| kernel, tilt chart, match | the m462 path: `rii.build` with `--match valley --tilt --plan stored`, 4 threads, nice 10, venv-1274, worktree choptuik-1274m (23a065f8) |

"The same stored plan": W65r's and W66r's stored plans (`meta["segs"]`, 21 segments) are bit for bit equal in 20 segments and differ in segment 6,
the valley segment (nodes 0.005 to 0.02), which has 4053 steps for W65r and 4237 for W66r. Nodes, chart (h, h'), A, kappa, valley, kt, kc, ks are equal.
So on the line **every z65r evaluation uses W66r's plan** (z66's plan, as in m462), so the two states differ in z only, and `dscan63.py` sets
`meta["segs"]` to W66r's. Only the pipeline check `pipe` uses z65r's own plan.

Evaluations (44, one at a time, in this order; `run.sh`):

| name | state | D | plan | purpose |
|---|---|---|---|---|
| pipe | z65r | 3.008875 | z65r's own | pipeline check: max-norm of F reads 1.380e-28 (planchk/W65_r5_pt_stored.log, 11:35), within 2e-3 relative, else STOP (rc 3) |
| pmut | z65r | 3.008875 | W66r's | control of the plan override: its vector must differ from pipe's, in entries of n6.a, n6.c, n7.p, n7.m only (else STOP rc 3; Deviation 1) |
| chk66 | z66 | D66 | W66r's | this path reproduces m462's k0 bit for bit (else STOP rc 6) |
| g_z, g_m1, g_p1, ..., g_m20, g_p20 | z65r | D_j | W66r's | the line |

Every evaluation must be finite (else STOP, rc 5) and the 41 line evaluations must share one plan hash with valley length 4237 (rc 7).

Reading (registered now; centre j = 0 is primary):

- d6 at step 2^-20, about j = 0, exact (integers of 2^-400), per block of n6.a, n6.c, n7.p, n7.m, for z65r (a) and z66 (b).
- Relative difference of a block = ‖a - b‖2 / max(‖a‖2, ‖b‖2).
- **N(D)** (the rough part does not depend on z): all four blocks <= 1%. **z-dependent**: all four blocks > 50%. Otherwise **between**: report the
  four numbers, the cosines and the norm ratios (also printed), and no verdict.
- A block with both norms below 1e-14 is at the floor: no reading, so no verdict.
- **Control**: the same comparison with z65r's vector one step along, d6 of z65r about j = +1 against d6 of z66 about j = 0. It must read > 50% in all
  four blocks, or the agreement says nothing (for white noise the cosine of d6 at adjacent centres is -0.857, so the relative difference is 1.93).
- Supplementary, report only: the same at all 35 centres j = -17..17 (counts of N(D), z-dependent, between; median and minimum of the relative
  difference per block) and the control at the 34 centres c = -17..16.
- Cross-checks: z66's d6 2-norms at j = 0 equal m462's `results.json` to the bit; chk66 equals k0 bit for bit.
- If the primary reads N(D): the reply lists, from the code and without runs, every quantity the valley segment's equations (nodes 6 to 7) compute
  from D alone at evaluation time, how each is computed and where. No code change and no bisection until t5 answers. If it reads z-dependent or
  between, that list is not made unless asked.

Exit codes of `cmp63.py report`: 0 ok (the verdict is printed, it is not an exit code), 3 pipeline, 4 control fails, 5 missing or non-finite vector,
6 chk66 not equal to k0 or a d6 does not reproduce m462's.

Design choices of mine (not in the order, registered here): the 1% and 50% rules are on the 2-norm of the block's d6 difference; the floor 1e-14; the
control is the one-step shift; z66's side is m462's stored vectors; `pmut` and `chk66` are added to the 42 of the order.

## Tools

| file | what |
|---|---|
| `dscan63.py` | m462's `dscan.py` (sha256 5483c87ea9388285...) with the state and plan as parameters; `dscan_m462_to_m463.diff` is the diff (85 lines). Mine, not the walk's code. sha256 of `dscan63.py` a2b85a93f3cc859d, of the diff dacfc206e11a317a |
| `run.sh` | the 44 evaluations and the stop rules; resumes (an evaluation with its vector and row is kept); `run_v1.sh` is the first version, which stopped at pmut |
| `cmp63.py` | the analysis; `--selftest` (17 checks) and `--mutate=nodiff|noshift|nofloor|nobit|nopipe|plannone|planout`, each makes its own check fail (`selftest.out`, `mut_*.out`) |
| `forecast.md` | forecast with ranges, scored after the run |
| `evals.jsonl`, `eval.log`, `chk_<name>.log` | one row, one line and the full log of each evaluation |

The vectors (44 npz of 29,441 entries in two float64 parts) stay in `~/Source/i1274-scratch/m463_vectors`, not pushed (as m460's and m462's).

## Deviations

1. **The pmut rule (14:24 UTC).** As registered, pmut had to read a max-norm of F different from 1.380e-28 by more than 2e-3, as the control of the plan
   override. `run_v1.sh` stopped on it (rc 3, `eval.log`): pmut read 1.3800135460710075e-28, bit for bit pipe's, with plan hash 7aa3be5f76bfe786 and valley
   length 4237 against pipe's 1245345f5eea0b86 and 4053. So the override was applied, and the rule tested the wrong quantity: the max-norm of F of z65r
   is the Delta entry (-1.38001e-28), which the valley plan does not touch. Cause checked in the vectors: pmut differs from pipe in 1273 of 29,441 entries,
   all in n6.a, n6.c, n7.p, n7.m, by at most 5.7e-29 (n6.a). The rule is replaced by what it was meant to test, `cmp63.plan_control`: pmut's vector
   differs from pipe's, and only in entries of those four blocks (it fails if nothing changes or if anything outside changes; selftest `plan_pass`,
   `plan_nothing`, `plan_outside`, mutations `plannone`, `planout`). It reads 1273 entries, 0 outside: ok. The line evaluations' rule (one plan hash,
   valley length 4237, read from `evals.jsonl`) is unchanged. The change was made after reading the vectors of pipe and pmut only; no line vector had been
   evaluated or read. The pipeline check of the order (pipe reads 1.380e-28) is unchanged and passed: 1.3800135e-28.

## Results

Written 2026-12-17 14:58 UTC (read from the clock). 44 evaluations (pipe, pmut, chk66, g_z and 40 line points), 14:22:38 to 14:56:03 with the stop between, all finite, one
plan hash (7aa3be5f76bfe786) and valley length 4237 for the 43 on W66r's plan. `cmp63.py report` (sha256 prefix c011e4755f82c847) exit 0, `report.out`,
`results.json`. `run.sh` sha256 prefix c31db495dca32fe3.

| check | result |
|---|---|
| pipe: max-norm F of z65r at D 3.008875, own plan | 1.3800135e-28 (expected 1.380e-28 within 2e-3): ok |
| pmut: plan override | differs from pipe in 1273 entries, 0 outside the four blocks: ok (Deviation 1) |
| chk66: z66 at D66 through this path against m462's k0 | bit for bit equal |
| z66 d6 2-norms at j = 0 against m462's results.json | equal in all four blocks |

Primary, d6 at stride 1 about j = 0, z65r against z66:

| block | d6 z65r | d6 z66 | rel diff | cosine | norm ratio |
|---|---|---|---|---|---|
| n6.a | 5.907e-04 | 2.404e-03 | 1.114 | -0.368 | 0.246 |
| n6.c | 4.415e-08 | 1.657e-07 | 1.102 | -0.269 | 0.266 |
| n7.p | 3.141e-07 | 1.135e-06 | 1.120 | -0.320 | 0.277 |
| n7.m | 3.520e-14 | 1.608e-12 | 0.983 | 0.792 | 0.022 |

Verdict by the registered rule: **z-dependent** (all four > 0.5). Control (z65r at j = +1 against z66 at j = 0): rel 0.994, 1.004, 0.992, 1.062, so the
control fires as it must. Supplementary, same centre, 35 centres j = -17..17: z-dependent 34, between 1, N(D) 0; control at one step of shift: z-dependent 33,
between 1, N(D) 0. The two states' d6 vectors are about as far apart at the same D as one D step apart in the same state (rel diff about 1.1 against 1.0).
So the rough part of F is not a function of D alone in these blocks: F = G(z, D) + N(D) with N independent of z is not supported. By the order, no list of
the quantities computed from D alone was made.

### Post-hoc (after the reading above, not registered; `post63.py`, `post63.out`)

Could the rough part still be a z-dependent map applied to one shared sequence in D, F_rough = A(z) r(D)? The test: the top-r left singular space (the 35
centres) of one state's d6 matrix, and the share of the other state's energy it holds, in units of what the other's own top-r space holds. Planted check in
`post63.py --selftest`: a shared sequence reads 0.98, independent sequences 0.07, a shared sequence with a shift of 8 centres 0.09. On the data, rank 3
(n6.a, n6.c, n7.p): same centres 0.41 to 0.47; shift +8: 0.28 to 0.43; shift -8: 0.44 to 0.53. The control reads as high as the same centres, so no shared
sequence is seen; the test cannot see one either at these ratios (35 rows, a Gram matrix whose first eigenvalue holds 0.4 to 0.5 of the energy in both
states). The per-centre d6 amplitude of z66 grows with j (n6.a 1.6e-4 at j = -17, 4.2e-3 at +17); z65r's does not follow it (2.7e-4, 1.3e-3 at the ends,
6e-4 at the centre, and 2.5e-4 at j = +6). n7.m is at 1e-12 to 1e-14 and reads as one outlier row (Gram fraction 0.99).

### Forecast score

pipe hit; pmut a miss, flawed rule (Deviation 1); chk66 hit; finite hit; plan hash and length hit; z66 norms hit; primary reading z-dependent, the class I
gave 0.25 (N(D) 0.40, between 0.35 missed); n6.a relative difference 1.114 inside the 80% interval (1e-5..1.4) but far from the median 0.05; n7.m in the
class of the other three hit; control hit; supplementary same-centre N(D) not applicable (given N(D) primary), z-dependent control centres 33 of 34 hit
(forecast at least 28 of 34); wall 32 min (31..43) hit; user cpu 3,045 s (3,150..3,800) a miss, 3% below; RSS 0.557 GB hit.

