# I1274-mm5/m460_dscan: F(z; D_k) at W66r's fixed state and plan, and its sixth difference in D (check only, no solve)

Machine mm5 (Mac mini M5 Pro). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (t5 order m460, beside the m455 gamma run).
Written 2026-12-17 13:09 UTC, before any kernel evaluation of this folder. `dscan.py --selftest` (no kernel) ran before this README; its outputs
are `selftest*.out`. The script, `run.sh` and this README are pushed before the first evaluation.

## Question

m457 found that the h22 walk's d6 noise w, added to W66r's state z, gives |F(z+w)| = 8.152e-6 (sigma_eff 5.35e-4 on the max norm, 1.4 on
the part without p1), while each state of the walk has |F| ~ 1e-27. If every state is a root of one smooth F(z, D) on one plan,
that cannot happen. The direct test: hold z and the plan fixed and move D. Is F(z66; D_k), as a vector in k, smooth, or does it jitter?

## Protocol

| item | value |
|---|---|
| state z | W66r's, bit for bit: `I1153-mm5/frontier/h22/W66_r5/nh30884375h22wr_D3.008844_M320.npz`, sha256 c44820ac6ae2c656b62377877a0345fcaa7ab02c99bf2e7ef7399a087c6c8281 (`zh`, `zl` never change; checked at every evaluation) |
| plan, chart, match node | the state's stored plan (`meta segs`, `--plan stored`), designed chart, match node 6, as `rii.py --tilt --plan stored` builds them: the evaluation calls `rii.build()` unchanged |
| D_k | D66 + k dD, k = -3..3, D66 = 3.00884375 as the double of the npz's meta |
| dD (main) | 2^-15 = 3.0517578125e-5, and the second step 2 dD = 2^-14 |
| why this dD | the walk's step is 3.125e-5; 2^-15 is 2.3% smaller, and every D_k = D66 + k 2^-15 (and k 2^-14) is exactly a double, so the solver's D (a double, made double-double in `make_solver`) carries no rounding of D itself |
| extra series c | dD = 3.125e-5 (the walk's own), each D_k = nearest double of the decimal, as the walk's states were solved. Flagged extra: it tells whether rounding D to a double jitters F |
| quantity | the residual vector F(z; D_k) (29,441 entries, double-double hi+lo) from `Solver.residual`, one evaluation per D_k |
| d6 | per entry, exactly (Fractions of hi + lo): -F(k-3) + 6 F(k-2) - 15 F(k-1) + 20 F(k) - 15 F(k+1) + 6 F(k+2) - F(k+3), centre k = 0 |
| norm | primary: max over entries of \|d6\|; the 2-norm is reported beside it |
| threads | 4, nice 10, check only, worktree choptuik-1274m (kernel of venv-1274 as in m455/m457) |

### Reading rule (t5's, written before the run)

| max-norm d6 of the residual vector at dD | reading |
|---|---|
| below 1e-15 | smooth |
| 1e-15 to 1e-8 | intermediate, reported as such |
| 1e-8 or more | jittering |

A smooth F gives d6 proportional to dD^6, so d6(2 dD) / d6(dD) = 64; a jitter that does not depend on the step gives about 1. Under
the smooth reading d6 sits at the rounding floor of the residual and the ratio is not meaningful; it is reported anyway.

### Checks, each of which can fail

1. Pipeline check. At k = 0, |F| must read W66r's 2.745e-28 within 2e-3 relative (3 digits), else stop. Its mutation, the evaluation `mut`
   at D66 + 2^-40, must make the check fail: `dscan.py pipe` returns rc 0 only if it fires.
2. Control. The same d6 with z + w (m457's late w, `z_wlate.npz`, sha256 215db351...) used at k = 0 only and all else unchanged, for both
   steps. Its max-norm d6 must be at least 1e-6; below that the measurement says nothing, and I stop and report.
3. The 64x rule above, on the two steps.
4. `dscan.py --selftest`: planted data with a known answer (a degree-5 polynomial in k reads smooth, 1e-6 planted at one entry and k = +2
   reads 6e-6 at that entry, h^6 scaling 64, the pipeline and control rules). Mutations `--mutate=nojitter|nostep|nopipe|noctl`
   each make exactly their check fail (rc 1): `selftest_<name>.out`.

If the reading is jittering or intermediate, `top20.txt` lists the 20 largest entries of d6 by block (node.field, or p1, c0, m_h, a_h,
Delta) and index in the block. The layout is the state's; the residual's row r is in the position of the unknown it is solved for.
No code is changed to chase it.

## Evaluations (`run.sh`; `eval.log`, `chk_<name>.log` and `evals.jsonl` record them)

| name | D | state |
|---|---|---|
| k0 | D66 | z |
| mut | D66 + 2^-40 | z (pipeline mutation) |
| ctl | D66 | z + w late |
| a_m3 .. a_p3 | D66 + k 2^-15 | z |
| b_m3 .. b_p3 | D66 + k 2^-14 | z |
| c_m3 .. c_p3 | decimal D66 + k 3.125e-5 as doubles (extra) | z |

The residual vectors are in `~/Source/i1274-scratch/m460_vectors/` (15 MB, rebuildable by `dscan.py eval NAME`; their sha256 are in
`evals.jsonl`), not in this folder. The d6 vectors (`d6_<series>.npz`), `results.json` and the report files are.

Forecast: `forecast.md`, written before the first evaluation and scored after.

## Deviation 1 (2026-12-17 13:18 UTC, after seven evaluations, before the next)

The evaluations ran in order k0, mut, ctl, a_m3, a_m2, a_m1, a_p1; the pipeline check read 2.7447e-28 (ok) and its mutation `mut` fired
(|F| 1.485e-08). a_p2 (D66 + 2^-14 = 3.00890478515625) read |F| = NaN: the kernel's residual is not finite there. My own assertion in
`dscan.py eval` (a max |F| equal to `rii.build`'s) then failed on NaN != NaN, `run.sh` stopped on its FAILED rule (eval.log), and the vector was not
saved. What was seen before it stopped:

| k | D_k - D66 | max abs F(z66; D_k) | entry of the max |
|---|---|---|---|
| -3 | -9.155e-5 | 1.356 | n6.a 169 |
| -2 | -6.104e-5 | 0.955 | n6.a 169 |
| -1 | -3.052e-5 | 0.4945 | n6.a 169 |
| 0 | 0 | 2.745e-28 | Delta |
| +1 | +3.052e-5 | 0.4858 | n6.a 169 |
| +2 | +6.104e-5 | NaN | |

So series a and b cannot be formed as pre-registered: the sixth difference needs k = +2, +3, and b_p1 is the same D as a_p2. Changes, made
before any further evaluation and described here:

1. `dscan.py` (my glue, not the walk's code; sha256 prefix 980cdb018248b891 before, 5ebcdd44c57125da after): the assertion no longer
   runs when an entry is not finite; `eval` records the number of non-finite entries and their blocks in `evals.jsonl`; `report` treats a series with
   a non-finite entry as undefined and prints the count by k; new series d (dD = 2^-18 = 3.8147e-6) and e (dD = 2^-17 = 7.6294e-6), every D_k
   again an exact double, with k = +3 of series e at +2.289e-5, inside the finite range seen (+3.05e-5). Their pairing, control and reading
   rule are those of a and b (the 64x rule d6(e)/d6(d)). Selftest and its four mutations rerun: unchanged results.
2. The evaluations a_p2 and a_p3 are still run (pre-registered; they say where the residual is not finite). The series b and c are not
   run: b_p1, b_p2, b_p3 are at or beyond a_p2's D, and c (the walk's 3.125e-5) has k = +2, +3 beyond it as well. The series d and e replace
   them. A rounding-of-D series on the walk's decimals at the small step is not run; it is listed as an open option for t5.
3. `run2.sh` is the continuation: a_p2, a_p3, series d (6 evaluations; k0 shared), report, series e (6), report.

The forecast rows for the NaN and for series d and e are in `forecast.md` (section "Added after the NaN"), written before these evaluations.
