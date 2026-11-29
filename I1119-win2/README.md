# I1119-win2: hp builds in 7 to 8 minutes over relaxed inlining, in 58 minutes at 61 GB without

Raw data for #1119 step 3 (memory per thread of form S's residual and Jacobian) on win2 (95.6 GB RAM, commit limit
108 GB, Windows). Written 2026-11-29; the memory profiles follow.

Both builds use A's inlining, which #1122 has not yet adopted: its bits and its runtime are pending. A is multidouble's
`test/inline-relax` at 1613695, which is `release/5.1` (0d9c688, the tiling of long pairs) with every
`#[inline(always)]` in `src` relaxed to `#[inline]`; the numerics are unchanged.

## Builds

hp's `_hpkernel`, profile `dev-o1`, features `python,memprof`, `RUSTFLAGS=-C target-cpu=native`, 2 jobs, at
`status_build.log`. The working set is the largest rustc (and the sum of rustc, cargo, maturin, cc1 and link) at
any 15 s sample, of any process on the machine, other jobs' compiles included, so these are upper bounds.

| build | hp tree | multidouble | wall | largest process | sum |
|---|---|---|---|---|---|
| ref, stopped by hand | aaf596f5 | 0d9c688 (forced inlining) | 58.1 min, not finished | 60.9 GB | 68.7 GB |
| ref | aaf596f5 | 1613695 (A) | 7.3 min | 5.4 GB | 8.2 GB |
| new (rings, e94cc905's `form_s.rs`) | aaf596f5 + `form_s.rs` | 1613695 (A) | 8.3 min | 4.5 GB | 6.2 GB |

The first attempt (08:49 UTC, release-dev profile, over 0d9c688) put one rustc at 31.8 GB within 6 minutes and was
stopped at t5's request (`logs/commit_first_attempt.log`, `logs/status_build.log`).

`build2.ps1` stopped after the ref build over A with exit 1: `Start-Process -PassThru` leaves `ExitCode` null until
`$p.Handle` is read. `build3.ps1` does the rest (`site_ref`, then the new build) with that fixed. About 3 h
(15:32 to 18:25 UTC) were lost.

## Bit checks: the two-slot rings against the ring-less build

`bits/` holds the SHA-256 of the residual F and of the Jacobian J, per part, for the ref build (aaf596f5) and the new
build (e94cc905: four horizon series as two-slot rings), both over A, with `compare.txt` (`scripts/compare_bits.py`;
exit 0 when every part is SAME). `ks_bits.py` runs each case at the given `--mutate`.

| case | state | ks | threads | Jacobian parts | F and J |
|---|---|---|---|---|---|
| S13_j2 | D 1291 | 300, 600 | 4 | 2 | SAME |
| S13_j4 | D 1291 | 300, 600 | 4 | 4 | SAME |
| S13_j8_t1 | D 1291 | 300 | 4 | 8 (1 tangent) | SAME |
| S13_j8_t2 | D 1291 | 300 | 4 | 8 (2 tangents) | SAME |
| S66_j2 | D 6666 | 400 | 4 | 2 | SAME |
| S66_j8_t1 | D 6666 | 400 | 4 | 8 (1 tangent) | SAME |
| S66_j8_t2 | D 6666 | 400 | 4 | 8 (2 tangents) | SAME |

Control: `--mutate=53` (`FS_MUT_ZREC`, which scales `rz` by 1 + 2^-60) on the new build against the unmutated ref
DIFFERs in every part of F and J of S13_j2, S13_j4 and S13_j8_t1 (`compare.txt`, the last three sections; exit 1 as
required).

## Layout

```
I1119-win2/
├── README.md
├── bits/       per-case hashes of F and J (ref, new, new with the control) and compare.txt
├── logs/       status_build.log, status_bits.log, mem.log (commit charge every 30 s), the build output
└── scripts/    PowerShell and Python run on win2 (ks_bits.py, compare_bits.py, ks_mem.py, ks_memcols.py)
```
