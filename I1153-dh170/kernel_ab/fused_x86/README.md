# fused_x86: G (f57f415e, fused sums on x86-64) against M9 (9781a75f4, its base), tests and timings on dh170

Machine: dh170 (i7-7700, 4 cores / 8 threads, AVX2, L2 256 KiB per core, L3 8 MiB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
(task 1274 job 2 ran beside every step below; loads are in `driver.log`).

Both builds: multidouble 9.0.0, multisolver 0.8.0, multishoot 9.0.0; low-memory recipe (`CARGO_PROFILE_RELEASE_LTO=false`,
codegen units 16, 4 jobs, nice 10), native. Worktrees `choptuik-kab-g`, `choptuik-kab-m9`; each timing run used its own venv
(the `hpkernel` line in each `time_*.log` names it).

## Tests (G, `--profile release-dev --lib`, `-C target-cpu=native`, 14:03 compile, peak 3.3 GB)

| Step | Result |
|---|---|
| `cols_` (`test_g.log`) | `2 passed; 0 failed`; 44 "fused false"/"fused true" lines, every one `0 of N entries differ`; every control above 0 (smallest 111, largest 2208) |
| `COLS_MUT_FUSE=1 ... cols_coeffs` (`test_g_mutfuse.log/.err`) | exit 101, `cols_coeffs_bitwise ... FAILED`: "the lane-vector form ran the other form of its sums" |

## Timings (`step_timing_check.py --driver=installed --threads 4 --reps 6`, order M9 G M9 G G M9, 18 reps each)

Medians with min-max (s); from `stats_fused_x86.txt`.

| Quantity | M9 | G | G/M9 |
|---|---|---|---|
| block wall | 6.771 (6.227-7.494) | 6.115 (5.655-6.812) | 0.9031 |
| block CPU | 22.385 (21.030-24.080) | 19.520 (18.640-20.790) | 0.8720 |
| dense Jacobian | 6.422 (6.068-6.738) | 5.500 (4.889-6.501) | 0.8564 |

Per-pair block wall, G/M9: 0.9293 (runs 2/1), 0.8771 (4/3), 0.8820 (5/6) (`summary_fused_x86.txt`).

## Notes

- The script's own closure checks 1, 2 and 4 fail on every build, as on the earlier builds; `driver.log` here records the
  real exit code (`rc=$?` right after the command), 1 on every run.
- Load average (1 min) at the start of the six runs: 9.6, 11.7, 11.5, 11.7, 12.1, 11.9. Job 2 (8 threads) and
  nothing else of mine ran beside them; the numbers are contended and the ratio is the quantity to read.
- Tests and builds ran 03:36-06:12 UTC 14 Dec; timings 06:12-06:21 UTC.
