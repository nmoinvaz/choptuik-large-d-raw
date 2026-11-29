# I1119-win2: hp builds in 7 to 8 minutes over relaxed inlining, in 58 minutes at 61 GB without; memory per thread of form S

Raw data for #1119 step 3 (memory per thread of form S's residual and Jacobian) on win2 (95.6 GB RAM, commit limit
108 GB, Windows). Written 2026-11-29.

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
| win (rings and window, 2754a60e's `form_s.rs`) | aaf596f5 + `form_s.rs` | bc526d4 (A + `release_below`) | 6.5 min | 3.4 GB | 3.5 GB |

The win build's log line says hp aaf596f5 because only `form_s.rs` is swapped in; its `form_s.rs` is 2754a60e's (sha256
A72AC6A28370...). Its multidouble is `test/inline-relax-window`: A with the window of `perf/relaxed-window`
(064ef0b is the same window over multidouble main).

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

## Relaxed bit checks: ref, rings, rings and window

`bits/bits_<build>_rx_<case>.json` are the same cases with `HP_HORIZON_RELAXED=1` (every row records `relaxed` = 1; the
earlier `bits_<build>_<case>` rows ran with it unset, which is term by term). `bits_win_rx_m53_*` is win with
`--mutate=53`. `bits3_*` hash single horizon columns (`ks_bits3.py`): `_rx` relaxed, `_m53` the control that scales
`rz`, `_m56` the control that drops the relaxed squares (`FS_MUT_RELAX_DROP`, multidouble `RELAXED_MUT_DROP`).
`bits/compare_rx.txt` is `scripts/compare_rx.sh` (the verdicts, one per case).

Relaxed and term by term are bit-equal on these inputs, so the check that the relaxed path ran is mutate 56, not a
comparison with the unset rows.

| case | state | ks | win vs ref | new vs ref | mutate 53 vs ref |
|---|---|---|---|---|---|
| S13_j0 | D 1291 | 300, 600, 2400 | SAME | SAME | DIFFER |
| S13_j2 | D 1291 | 300, 600 | SAME | SAME | DIFFER |
| S13_j4 | D 1291 | 300, 600 | SAME | SAME | not run |
| S13_j8_t1 | D 1291 | 300 | SAME | SAME | DIFFER |
| S66_j2 | D 6666 | 400 | SAME | SAME | not run |
| S66_j8_t1 | D 6666 | 400 | SAME | pending | not run |

j0 is the residual alone; j2, j4, j8 add the Jacobian in that many parts. `bits3_*_S13` and `_S66` compare ref, new and
win columns of the horizon tasks with the controls 53 and 56.

## Memory profiles

`prof/` holds the allocator profile (`--features memprof`: allocations of at least 1 MiB; the peak is the largest sum of
live ones) of `ks_mem.py` and `ks_memcols.py`, one JSON per ks, with the driver's output as `.txt` and `.err.txt`. State
S13 is D 1291, M 32, n 577.

| prefix | what | `HP_HORIZON_RELAXED` |
|---|---|---|
| `prof_resid_*`, `prof_hz_*`, `prof_col_*` | residual, horizon columns, whole Jacobian columns (`prof_a1` to `prof_a4`) | unset: term by term |
| `prof_rx_resid_*`, `prof_rx_hz_*`, `prof_rx_jac_*` | the same with the relaxed products (`prof_a5` to `prof_a7`) | 1 |

The first lists ran term by term because the profile scripts did not set the variable; the relaxed rows are `prof_rx_*`.
`prof_a3` was stopped by hand before it finished. `status_prof.log` reads 0.00 GB for the
working set in the early rows; the allocator profile is the measurement.

Per-order model of one horizon column (KiB per series order, linear in ks within 1 to 4% from ks 300 to 9600):

| build | per thread | shared | one column on one thread |
|---|---|---|---|
| ref, relaxed | 124.7 | 16.8 | 141.6 |
| new (rings), relaxed | 108.3 | 17.3 | 123.1 at ks 4800 and 9600 |
| win (rings and window), relaxed | 74.2 | 21.2 | 91.2 at ks 9600 |
| new, term by term | 44.1 | 16.5 | |

`scripts/tab_rx.py` fits peak = shared + T x per thread to the one- and four-column rows.

## Tests of the window

`tests/mdtest_*.txt`: `cargo test --release --test series` (15 tests, including `relaxed_release_below` and the two
`should_panic` tests that read or square below the floor) on portable, sse2 and avx2fma at multidouble 064ef0b, all ok.
`tests/mdclippy_*.txt`: `cargo clippy --all-targets -- -D warnings` on sse2, avx2fma and portable at 064ef0b, exit 0.
The AVX-512 cross-check failed on the host's build scripts (exit 101, `mdclippy_avx512.txt`); `mdclippy2_avx512.txt` passes
with `--target x86_64-pc-windows-msvc`. `mdclippy2_-.txt` and `mdclippy2_a.txt` are two failed invocations of the driver.
win2 has no AVX-512 CPU, so that backend is checked for lints only.

## Layout

```
I1119-win2/
├── README.md
├── bits/       hashes of F and J per case (ref, new, win; relaxed or not; controls), compare.txt, compare_rx.txt
├── logs/       status_*.log, mem.log (commit charge every 30 s), commit.log, the build output
├── prof/       allocator profiles and their driver output
├── scripts/    PowerShell, cmd and Python run on win2, and the profile lists prof_a1.txt to prof_a7.txt
└── tests/      multidouble's series tests and clippy on each backend
```
