# I1119-dh370: one relaxed horizon column at D 20000 peaks at 124.8 KiB per order, on the linear model

Raw data for #1119 step 3 (memory per thread of form S) on dh370-fedora (i7-8700, 6 cores / 12 threads, 31 GB, Fedora,
AVX2). Written 2026-11-29. The machine is shared: corona's jobs ran beside these (load 5 to 7), and t56's #1124 build
ran beside the last row, so the seconds are slow and noisy; the memory is allocator-counted.

Builds use A's inlining like `I1119-win2` (multidouble `test/inline-relax`, 5.1.0 at 1613695; #1122 has not adopted it).

## Builds

hp's `_hpkernel`, profile `dev-o1`, features `python,memprof`, `RUSTFLAGS=-C target-cpu=native`, 4 jobs, nice 10
(`scripts/build370.sh`, `build370_new.sh`, `build_md370.sh`; `logs/build_*/` hold env.txt, time.txt, sample.log).

| build | what | wall | max RSS |
|---|---|---|---|
| ref | aaf596f5, ring-less | 8.7 min | 3.98 GB |
| new | rings (e94cc905's `form_s.rs`) | 6.9 min | 3.88 GB |
| win | rings and window (2754a60e's `form_s.rs`), multidouble `test/inline-relax-window` | 7.4 min | 3.97 GB |

`logs/build_new_reused/` is the first new build: its `form_s.rs` was older than the ref build's dep-info, so cargo
reused the ref's artifacts (3 s, the `.so` equal to ref's). It is kept as the record of the mistake; the rows below use
the rebuild (`logs/build_new/`: `form_s.rs` touched, the `.so` checked to differ from ref's).

## Profiles

Allocator profile (`--features memprof`: allocations of at least 1 MiB), `HP_HORIZON_RELAXED=1`, build new, from
`scripts/prof370.sh` and the list `scripts/prof370_a1.full.txt`. `out/*_ks<ks>_ks<ks>.json` carry a doubled ks from the
driver; `scripts/fetch370.sh` renames them. `logs/status_prof.log` has the exit, max RSS and the available memory at start.

| run | ks | peak MiB | KiB per order | seconds | max RSS MB |
|---|---|---|---|---|---|
| `rx_resid_new_S20_t4_ks21000` (D 20000, residual, 4 threads) | 21000 | 1758 | 85.7 | 369 | 1720 |
| `rx_resid_new_S50_t4_ks27918` (D 50000, residual, 4 threads) | 27918 | 2244 | 82.3 | 390 | 2172 |
| `rx_resid_new_S20_t4_ks51000` (D 20000, residual, 4 threads) | 51000 | 3793 | 76.2 | 1366 | 3732 |
| `rx_hz_new_S20_t1_ks21000` (D 20000, one horizon column, 1 thread) | 21000 | 2559 | 124.8 | 1640 | 2592 |

The model from `I1119-win2` (D 1291, ks 300 to 9600) for build new is 125.6 KiB per order for one column on one thread
(108.3 per thread + 17.3 shared); the measured 124.8 at ks 21000 is 0.6% under it, so memory stays linear in ks to there.
The residual's KiB per order falls with ks (85.7, 82.3, 76.2), so it is sub-linear by about 10% from ks 21000 to 51000.

S20 and S50 are the D 20000 and D 50000 states (`load_o`: octo-double, 8 parts).

## Not run

`scripts/prof370_a2.txt` (10 rows: the 4-thread columns at ks 21000, the window build's columns at ks 21000 and 27918,
the new build's at ks 27918, and the 51000 rows) was stopped at 23:27 UTC for t56's runs and has not run. Per t5, those
rows move to another machine or run here after t56's residuals.

## Layout

```
I1119-dh370/
├── README.md
├── out/        the four profiles' JSON, driver output, time -v and the available-memory log (every 5 s)
├── logs/       status_prof.log; build_ref, build_new, build_new_reused, build_win (env, time, sample, site)
└── scripts/    build and profile drivers, the lists, ks_bits.py, ks_mem.py, ks_memcols.py, fetch370.sh
```
