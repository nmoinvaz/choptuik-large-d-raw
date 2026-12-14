# reuse_work: R (2ea9fb0f, multishoot reuses the Taylor work across evaluations) against M9 (9781a75f4), tests, timings and call graph on dh170

Machine: dh170 (i7-7700, 4 cores / 8 threads, AVX2, L2 256 KiB per core, L3 8 MiB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
(task 1274 job 2 ran beside every step; loads are in `driver.log`).

R = wip/reuse-ab at 2ea9fb0f: main 9781a75f4 + fe1bc9cb (hp sets multishoot's `Equations::REUSE_WORK`) + a bench commit that takes multishoot
from git at 1b0eec7e (branch perf/reuse-work); multidouble 9.0.0, multisolver 0.8.0. M9 = 9781a75f4 (multishoot 9.0.0), the build of
`../fused_x86/`. Low-memory recipe, 4 jobs, nice 10, native, `--locked`. R's build 1:11 (06:36-07:47 UTC 14 Dec).

## Tests (R, `--profile release-dev --lib`, `-C target-cpu=native`)

| Step | Result |
|---|---|
| `reuse_` (`test_r_reuse_.log`) | `2 passed; 0 failed` (`reuse_control`, `reuse_poisoned_work`), compile 14 min, peak 3.3 GB |
| `cols_` (`test_r_cols_.log`) | `2 passed; 0 failed`; 22 lane cases, every one `0 of N entries differ`; controls 141 to 2208, none 0 (R has no fused form, so 22 lines, not G's 44) |

## Timings (`step_timing_check.py --driver=installed --threads 4 --reps 6`, order M9 R M9 R R M9, 18 reps each)

Medians with min-max (s), from `stats_reuse_work.txt`.

| Quantity | M9 | R | R/M9 |
|---|---|---|---|
| block wall | 7.054 (6.436-7.736) | 6.607 (6.103-7.063) | 0.9366 |
| block CPU | 22.760 (21.660-24.210) | 21.565 (20.540-23.060) | 0.9475 |
| dense Jacobian | 6.414 (5.856-7.035) | 6.118 (5.670-6.551) | 0.9539 |

Per-run block wall medians: M9 6.858, R 6.770, M9 7.322, R 6.529, R 6.683, M9 7.123. Per-pair R/M9: 0.987 (2/1), 0.892 (4/3), 0.938 (5/6).
The pairs spread from 0.89 to 0.99; the pooled ratio is the figure to use. Load (1 min) at the start of runs 1-6: 9.1, 11.4, 11.8,
12.0, 11.9, 11.8 (job 2, 8 threads, ran beside all of them). This M9 set is 4% slower than the M9 set of `../fused_x86/` (6.771) under
similar load. The script's closure checks 1, 2, 4 fail on every build; `driver.log` has the real exit codes (1).

## Call graph (`perf record -e cycles:u --user-callchains --call-graph=lbr -F 999`, `--threads=4 --reps=3`, 171559 samples, load 11.5)

`perf report --call-graph=callee` aborts with "double free or corruption" on this file after the first two callers (the half-written
`R_*_callers.txt` files are those partial outputs). The callers come from `perf script -F ip,sym` instead (`script_callers.py`,
output `R_callers_summary.txt`), depth 1 of each sample's stack. `.data` not pushed.

| Symbol (share of all samples) | W (`../perf/callgraph`) | F | R |
|---|---|---|---|
| `__memmove_avx_unaligned_erms` | 6.57% | 6.96% | 4.52% |
| callers of memmove: `Vec::extend_with` | 2.36% | 2.82% | 0.55% |
| callers of memmove: `taylor_coeffs` | 1.96% | 2.01% | 1.80% |
| callers of memmove: `taylor_path` (W/F: the `Map<Iter<Vec..>>` closure) | 1.54% | 1.30% | 1.51% |
| `extend_with` self | 0.89% | 1.12% | 0.24% |
| `__memset_avx2_unaligned_erms` | 0.56% | 0.59% | 0.49% |

The R columns are by `perf script` and W/F by `perf report`, which may differ by a few hundredths of a percent. Samples with
`extend_with` anywhere in the stack: 0.95% (0.86% under `jac_columns_f64`); the `from_elem` that calls it is in
`hp::model::horizon_series` (0.84% of all samples), then `left_state` (0.10%). So `extend_with` is mostly gone from under
`jac_columns_f64`'s Taylor work but not entirely: `horizon_series` still allocates per evaluation.
