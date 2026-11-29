# I1119-dh610: per-square profile of form S's relaxed products at the D 50000 state, and the tiling's gate runs (#1119)

Instrumented multidouble (`prof.patch`: per-square plan, time and direct-pair time, gated by `MD_SERIES_PROFILE` and
`MD_SERIES_DUMP`; branch `i1119-profile` on multidouble 09f1118, whose `series.rs` equals main's) under hp at
c21ba40d. One residual of the D 50000 state (`I1098-dh610/ladder/D50000/jump/start_kc260.npz`, a 125) through
`ks_time.py --threads 4 --parts 8 --kc 260` with `HP_HORIZON_RELAXED=1`, octo-double, nice 19, beside other jobs (the
harness reads only `--key=value` flags, so those three were ignored: the run used 18 threads and the state's own kc,
260) (wall times are inflated by that contention; compare shares, not seconds).

| ks | residual | summed per-call time | side-2^13 squares | their share | direct pairs | direct time |
|---|---|---|---|---|---|---|
| 21000 | 376.8 s | 2325.6 s | 52 | 3% | 0 | 0 s |
| 27918 | 1941.9 s | 20847.8 s | 52 | 77% | 52 (1 each) | 15938.8 s |

- At ks 27918 the 52 squares with 8192-term operands each hold one pair of two blocks of up to 5800 terms. That pair
  has la + lb - 1 > 8192 terms, so `mullow_pairs` forms it term by term (1.76e9 terms in all). `cost()` prices it as
  an FFT. All other levels have no direct pair.
- At ks 21000 the largest squares have 4617-term operands. The block cut (spread up to 64) leaves every pair under
  8192 terms, so nothing is direct.
- Scaled exponent spread is at most 128 bits, the fitted slope is 0 and the fit about -0.02 bits per index on every
  lane: the series are flat blocks, not wide in exponent. The product's cost per level is equal (the md-prof tables).

Files:

- `profile_ks21000.log`, `profile_ks27918.log`: the runs' stderr. `md-sq` lines are the squares of side 1295 and more
  (one line each), `md-prof` tables are cumulative per side.
- `analysis_ks21000.md`, `analysis_ks27918.md`: `python3 analyze_profile.py LOG` on them.
- `dump_ks21000/`, `dump_ks27918/`: the leading exponents of a few squares (side 4096 and 8192). `replay_mac.log`
  replays them on the Mac (`examples/relaxed_replay.rs` at multidouble f53d4d4: random mantissas with the dumped
  leading exponents, one thread, release). The side-8192 squares take 40 s on the Mac with 1 direct pair of 3.
- `ops_ks27918/`: the operands (full mantissas) of two block pairs past 2^13 terms, for #1120's exact-convolution benchmark.
- `profile.sh`, `profile2.sh`: the units (the D 20000 state's profiles at ks 27918 and 51000 follow in a later
  commit).

## gate_d50000/: the tiling against the old build, D 50000 state, ks 27918 (multidouble#209, gate part 2)

One octo-double residual of `start_kc260.npz`, `HP_HORIZON_RELAXED=1`, `--threads=4 --parts=8`, nice 19, one job at a
time on a shared machine (load average about 12 to 15). Old: multidouble 09f1118. New: 09f1118 plus the tiling commit
55dacf2 (`src` equal to `release/5.1`), with the counters patch `prof2.patch` (off unless `MD_SERIES_PROFILE`).

| run | residual | setup | max RSS |
|---|---|---|---|
| `d50k_old27918.log` | 4931.4 s | 0.7 s | 2404 MB |
| `d50k_new27918.log` | 1305.7 s | 0.8 s | 2385 MB |
| `d50k_new51000.log` (new, ks 51000) | 4463.7 s | 0.3 s | 4135 MB |

- `compare.log`: `compare.py` of old against new and against the counters run (`d50k_prof.log`, 266 tiles of side-2^13
  squares, no direct pair): 577 entries, 91 differ in a bit, max difference 4.998e-124, 1.256e-119 of max|F|.
- `compare_control.log`: the control, old against the D 6666 residual (`ctl_flip.npz`: 577 differ) and old against itself (0).
- `status4.log`, `status5.log`: the queue's logs; `measure2.sh`, `measure3.sh`: the queue, `ks_resid.py`, `compare.py`.
- `d50k_new51000.log`, `d50k_new51000_ks51000.npz`: the new build at ks 51000 (no old-build run at that ks). From ks 27918
  to 51000 (1.827 times) the residual takes 3.419 times as long: exponent 2.04, 0.0468 to 0.0875 s per order. The
  machine was shared, so the load was not the same in the two runs.
- `graph_time_vs_ks.py`, `data_graphs.py`, `time_vs_ks.svg`: residual time against ks for the runs above and the D 6666 pair
  (`../d6666_ks8600/`, no tiles, bit-identical). `python3 graph_time_vs_ks.py` prints the table and rewrites the SVG.
- Step 3's memory profile follows in later commits.
