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
| S66_j8_t1 | D 6666 | 400 | SAME | SAME | not run |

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
| `prof_rxq_hz_*`, `prof_rxq_jac_*` | the 4-part (quad-double) path, relaxed (`prof_a8`) | 1 |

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

## Quad-double (4-part) path

D 100000's first Jacobian is the 4-part one (Newton-Krylov preconditioner, 8 threads, ks 100600), so `scripts/prof_a8.txt`
repeats the horizon columns with `--parts=4`: column 544 on 1 thread and columns 544, 552, 560, 568 on 4, at ks 300 to
2400, and the whole 4-part Jacobian (`--jac=4`) on 8 threads at ks 1200 and 2400, for new (rings) and win (rings and
window), `HP_HORIZON_RELAXED=1`. It ran 2026-11-30 00:27:44 to 00:33:13 UTC, inside `prof_a7`'s row
`rx_jac_win_S13_t4_n1` (00:13:10 to 00:40:56). The allocator peaks are per process and unaffected; the seconds in the
`prof_rxq_*` JSON are not clean timings. `prof_a7` ended at 00:40:56 UTC (its seven rows are in `prof/`; `logs/status_prof.log`
lists them).

Per-order model of one horizon column, fitted at ks 2400 (`graph/qd_fit.txt`; KiB per series order):

| build | per thread | shared | one column on one thread |
|---|---|---|---|
| new (rings), relaxed | 58.7 | 16.8 | 75.5 |
| win (rings and window), relaxed | 41.1 | 17.7 | 58.8 |

The model predicts the whole 4-part Jacobian on 8 threads at ks 2400 within 5%: new measured 485.9 KiB per order against
486.7 (-0.2%), win 330.3 against 346.5 (-4.7%). Every thread holds a horizon column at the Jacobian's peak, so peak =
shared + T x per thread holds for the Jacobian, with no large base at D 1291. At D 100000 the matrix and the other
columns are not in these numbers.

Projection to ks 100600 and 190000 (GiB, horizon part only, linear in ks; the last two columns are the largest thread
count under win2's 80 GB and dh610's 50 GB):

| ks | build | T=1 | T=2 | T=4 | T=8 | T=16 | win2 | dh610 |
|---|---|---|---|---|---|---|---|---|
| 100600 | rings | 7.2 | 12.9 | 24.2 | 46.7 | 91.8 | 13 | 8 |
| 100600 | rings and window | 5.6 | 9.6 | 17.5 | 33.2 | 64.8 | 19 | 12 |
| 190000 | rings | 13.7 | 24.3 | 45.6 | 88.2 | 173.3 | 7 | 4 |
| 190000 | rings and window | 10.6 | 18.1 | 33.0 | 62.8 | 122.4 | 10 | 6 |

At ks 190000 and 8 threads the rings alone (88 GiB) do not fit win2; the window (63 GiB) does.

D 100000 anchor, reported by t5 (hc; not re-read here: the committed `I1098-win2/ladder/D100000/mem.log` showed a top
working set of 8.09 GB when fetched): build A (hp d40a9c62, no rings, A's inlining), `HP_HORIZON_RELAXED=1`, 8 threads,
ks 100600, 4-part Jacobian: peak working set 50.6 GiB (PowerShell `/1GB`, which is 2^30). The rings model gives
46.7 GiB. A ref-build estimate by the octo ratio, not measured, is about 53.5 GiB.

## Graphs

`graph/` draws the figures from the profile JSON (Python standard library only; `data_graphs.py` is the arriba house copy,
unchanged). `bash stage.sh` copies the JSON of `prof/` and `../I1119-dh370/out/` under the names the scripts read into
`stage/` (not committed), then:

```
python3 mem_vs_threads.py stage .      # mem_vs_threads.svg, mem_per_order.svg, mem_vs_threads.txt (octo, 8 parts)
python3 qd_fit.py stage . ../../I1119-dh370/out/rx_resid_new_S20_t4_ks51000_ks51000.json   # mem_vs_threads_qd.svg, qd_fit.txt
```

`mem_vs_threads.svg` is the octo (8-part) model, peak memory against threads at ks 51000, 100000 and 190000, with win2's
80 GB and dh610's 50 GB as lines; it has no measured points. `mem_vs_threads_qd.svg` is the 4-part model at ks 51000,
100600 and 190000 with the measured points: dh370's octo residual at ks 51000 (3793 MiB, 4 threads), t56's at ks 100600
(7876 MiB, tiled, 4 threads), and the D 100000 anchor (50.6 GiB, 8 threads). ks 190000 is projection only.
`mem_per_order.svg` plots peak per order against ks of one octo column (flat is linear).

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
├── graph/      the figure scripts, stage.sh, the SVGs and their tables
├── prof/       allocator profiles and their driver output
├── scripts/    PowerShell, cmd and Python run on win2, and the profile lists prof_a1.txt to prof_a8.txt
└── tests/      multidouble's series tests and clippy on each backend
```

## Whole octo-double Jacobian, one tangent (`prof_a7`)

`prof_rx_jac_*` runs `ks_mem.py --jac=8 --tangents=1` on S13 with the relaxed products: the 33 horizon columns and the 544 light
ones, at ks 2400 (and 1200 on 4 threads). Peak of the Jacobian's allocator table against the horizon-only model of
`scripts/tab_rx.py`, (shared + T x per thread) x ks:

| build | threads | ks | whole Jacobian (MiB) | horizon-only model (MiB) | difference |
|---|---|---|---|---|---|
| new (rings) | 1 | 2400 | 297 | 294 | +1% |
| new (rings) | 4 | 2400 | 1059 | 1056 | +0.3% |
| win (rings and window) | 1 | 2400 | 226 | 224 | +1% |
| win (rings and window) | 4 | 2400 | 937 | 745 | +26% |

The rings build matches its model. The window build on 4 threads holds 192 MiB more than the horizon columns alone explain; about
205 MiB of its peak is in allocations under 1 MiB, which the table of allocations of at least 1 MiB does not list. The cause is not
found. The 4-thread rows took 1667 s (new) and 1666 s (win) for ks 1200 and 2400 together; the win row overlapped `prof_a8`.
