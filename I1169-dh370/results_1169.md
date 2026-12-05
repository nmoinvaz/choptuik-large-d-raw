Results, 2026-12-05 UTC, against prediction_1169.md (written 2026-12-04 23:04 UTC before the build).

Build: wip/i1169-md690, hp built at 45c42469 (low-memory recipe, jobs 6, nice 10; 17 min 9 s, peak rustc RSS about 4.4 GB). The pushed head 757ecf97
has the same tree (the fixup squashed into the planner commit).

| Check | Reference | Result | Control | Control result |
|---|---|---|---|---|
| ref, Ms 8-128 | I1169-dh170/resample/ref_resample_exact.json | FAIL, 122 of 192 differ (70 identical) | none | not applicable |
| scaled | T81/scaled_main.json | PASS, 22 outputs identical | wrong scale at order 7, M 192 | fires |
| lu | I1169-dh170/lu/lu_md680.json | PASS, 31 outputs identical | --mutate=norefine --Ms=32 | fails: 16 of 20 differ |
| jets | I1169-dh170/jets_md680/jets_md680.json | PASS, 28 outputs identical | --mutate=kappa | fails: 28 of 28 differ |
| ref, new build, second run | ref_md690/ref_md690.json (saved by the first run) | PASS, 192 outputs identical | none | not applicable |

ref, hashes identical / differing per M: 8: 10/14, 16: 10/14, 32: 10/14, 48: 8/16, 64: 8/16, 80: 8/16, 96: 7/17, 128: 9/15.
The segs (plan) hash differs at every M; series_* and newton_piv hashes are identical at every M.

Plan points moved (plans/plan_moved.json; old plan from venv-i800's build, new plan from this build, same states):

| M | points | moved | largest move, ulps of the point | moved points that are a segment's first step |
|---|---|---|---|---|
| 8 | 87 | 1 | 1 | 0 |
| 16 | 113 | 30 | 2 | 0 |
| 32 | 175 | 75 | 5 | 1 |
| 48 | 68 | 5 | 4.3e8 | 1 |
| 64 | 84 | 6 | 6.1e6 | 1 |
| 80 | 98 | 16 | 1.7e11 | 2 |
| 96 | 358 | 116 | 2 | 2 |
| 128 | 373 | 9 | 2 | 1 |

Prediction against result:
1. The plan moves at all 8 M: true (1 to 116 points). "Almost every later point differs": false, only 1% to 43% of the points moved (M 96: 32%).
2. ref fails: true. "All plan-dependent hashes differ at every M": false, 70 of 192 hashes are identical (the series_* and newton_piv ones at every M,
   and others per M, for example residual_hi and newton_dz_hi at M 8).
3. "scaled moves": WRONG. scaled_hashes reads the stored m["segs"] and never calls the planner, so scaled passes.
4. lu and jets stay equal: true.
5. The new h is nearer the exact root, shown for one h: M 48, segment 5, first step (k 35, e1 = 6.782172672253357e+38, tol/e1 = 1.474453760357819e-69):
   exact root 0.01079914721706119822045489963610423840475 (mpmath, 40 digits); powr rounded 0.010799147217061197, -0.47 ulp from exact; libm pow(x, fl(1/k))
   0.0107991472170612, +0.53 ulp. The new h is the nearer by 0.06 ulp. Over 150 dithers of e1 (plans/dither_fit_M48s5.log) libm is more than 0.5 ulp from
   the exact root in 129, worst 1.38 ulps; powr is the exact root rounded once from double-double.

Where a plan point moves, the later plan points of the segment move more, because the step is a function of the Taylor coefficients at the point: M 48, 64
and 80 have an ill-conditioned plan (a 1-ulp point difference grows to 1e-8 to 5e-6 in x within a segment, steps differ by up to 6.6e-4 relative at M 80).

Not needed: 6.9.0's Python package (hp/pyproject.toml and requirements-dd.txt keep their commit; the checks ran with the package 6.8.0 and the
dd helpers they use are unchanged).

The ref reference is regenerated in ref_md690/ref_md690.json (192 hashes, same plan inputs as the old one: the stored states, resample exact). The scaled,
lu and jets references are not regenerated: they pass.

Later check, 2026-12-05 01:5x UTC: ref of this build against the old T81/ref_main.json at M 48, 64 and 80 (checks/bits_ref_T81_main.log): FAIL, 48 of 72
differ (the segs hash at all three M, 16 of 24 hashes each). The old file holds the plans of libm's pow.
