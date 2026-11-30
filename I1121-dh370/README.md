# I1121-dh370: D 50000's and D 100000's relaxed residuals by the NTT kernel against the tiled float kernel, profiles, hp checks, x86 micro-benches (#1121)

Machine: dh370 (Fedora, i7-8700, 12 threads, 31 GB).

dh370 (Fedora, 12 CPUs, AVX2, `-C target-cpu=native`). Corona's radstart jobs ran beside every run (load 4 to 9 on 12
CPUs, sampled each minute in `runs/load.log`, `runs_rep/load.log`, `prof/load.log`, `d100k/load.log`, `prof2/load.log`), so timings carry that load.
hp runs use 4 threads, 8 parts, `HP_HORIZON_RELAXED=1`, `nice -n 19`, state `start_kc260.npz` (D 50000, M 32, 6513 Taylor
steps, kc 260, kfreeze 3).

Variants:

| name | hp | multidouble | what |
|---|---|---|---|
| A | f91c9c1e (#1122) | 1613695a | the tiled float kernel (`site_A`, t58's tree, read only) |
| N | 1ec4def4 (`wip/i1121-ntt-kernel`) | ac7628d (`wip/i1121-ntt-inline`) | the NTT kernel: `src` of the PR branch except `#[inline(always)]` relaxed to `#[inline]` (build time); the other differences to the PR tip are inside `mod tests` |
| P | the same, 7004b97 | `mullow` timed by side and route | N plus the profile output (`MDPROF` lines on stderr) |

A and N are both built with the relaxed inlining. N is not shown bit-identical to a forced-inline build.

## Files

| file | what |
|---|---|
| `runs/`, `runs_rep/` | `ks_resid.py` residual runs: `*.ks<ks>.log` (setup, residual s, max abs F, max RSS), `.time` (`/usr/bin/time -v`), `*_ks<ks>.npz`, `compare.log` (A against N), `status`, `load.log` |
| `prof/` | N with `mullow` timed: `P.ks51000.log` (cumulative `MDPROF` lines every 30 s), `P.ks51000.table.md` (the last block), `.time`, `load.log` |
| `bench/` | `walk2.rs` (std-only copy of the `benches/series.rs` shapes), `walk2_thresholds.log`, `walk2_large.log`, `exp-ntt-min.diff` (scratch patch: NTT from 2^`MD_NTT_MIN_LG` terms; not in the PRs) |
| `checks_stored_N/`, `checks_chain.log` | the hp checks against stored references (below) |
| `build_N/`, `build_P/` | build logs, env, time, wheel sha256 |
| `d100k/` | D 100000's gated start (`jump_ks100600_ph.npz`, ks 100600): `A.*`, `N.*` logs, `.time`, `*_ks100600.npz`, `compare.log`, `status`, `load.log` |
| `build_C/`, `d100k_c/`, `build_c.sh`, `ks_c.sh` | the scratch build C and its ks 100600 run beside a rerun of A (section "ks 100600: the scratch NTT (C)"): logs, `.time`, `*_ks100600.npz`, `compare.log` (A against C), `compare_CN.log` (C against N, hashes), `load.log`, `status` |
| `prof2/` | N under a stack sampler (`eu-stack` every 10 s at ks 51000, 15 s at ks 100600): `*.stacks.gz`, `*.table.md` (the tables below), `.log`, `.time`, `status`, `load.log` |
| `graph_time_vs_ks.py`, `data_graphs.py`, `time_vs_ks.svg` | residual time against ks, A, N and #1119's dh610 runs |
| `ks_runs.sh`, `ks_rep.sh`, `ks_d100k.sh`, `prof_run.sh`, `prof_ks.sh`, `build_n.sh`, `build_p.sh`, `bench_large.sh`, `tools/` | the scripts (`tools/`: `ks_resid.py`, `compare.py`, `stack_sampler.sh`, `prof_stacks.py`, `prof_chain.py`) |

## Check 3 and 4: D 50000's residual, tiled (A) against NTT (N)

| ks | run | A residual s | A user CPU s | A RSS MiB | N residual s | N user CPU s | N RSS MiB | N / A |
|---|---|---|---|---|---|---|---|---|
| 27918 | first | 300.0 | 1015 | 2410 | 337.5 | 1056 | 2838 | 1.12 |
| 27918 | repeat | 332.1 | 1038 | 2394 | 332.5 | 1036 | 2844 | 1.00 |
| 51000 | one | 811.8 | 2238 | 4211 | 788.0 | 2024 | 5429 | 0.97 |

The same kernel varies 10% between two runs at ks 27918 (A: 300.0 and 332.1 s) under this load.

| slope, ln(t 51000 / t 27918) / ln(51000 / 27918) | A | N |
|---|---|---|
| with the first 27918 run | 1.65 | 1.41 |
| with the repeat | 1.48 | 1.43 |

Bars: slope at most 1.3 and ks 51000 at most half of the tiled time. N misses both (slope 1.41 to 1.43; ratio 0.97).
Memory: N's peak is 29% above A's at ks 51000 (5429 against 4211 MiB; the baseline of #1119 is 4135 MB).

`compare.log`: 577 entries; 93 (ks 27918) and 95 (ks 51000) differ between A and N; the largest difference is 1.090e-123 at
entry 490 against max |F| 3.979e-05: 2.740e-119 of max |F|, 1.19e9 times 2^-424 max |F| (2^-424 = 2.308e-128). The tiled float
kernel itself differs from the old direct route by 1.256e-119 of max |F| (91 of 577), so the difference is of the float
tiles' own error class (about 1e-120).

## Profile (N, ks 51000, `prof/`)

Elapsed 778 s against 788 s without the timing. The process used 1981 s of user CPU; the time in `mullow`, summed over
the 4 threads, is 1085 s (55%). The rest is outside `mullow` and was not examined. Sides are the larger factor of a
`mullow` call, rounded to a power of two (the squares of a relaxed step).

| side | route | calls | secs | share of `mullow` |
|---|---|---|---|---|
| 2^4 to 2^12 (9 levels) | f64 | 322869 to 1092 | 57.8 to 172.4 each, 828.5 together | 76.4% |
| 2^13 | f64 (short outputs) | 104 | 4.1 | 0.4% |
| 2^13 | NTT | 364 | 162.7 | 15.0% |
| 2^14 | f64 (short outputs) | 104 | 4.1 | 0.4% |
| 2^14 | NTT | 52 | 85.7 | 7.9% |

Only 2 of the 11 levels reach the NTT: 248 s, 12.5% of the process's CPU. A's CPU is 214 s higher, so the same levels cost an
estimated 460 s in A (21% of its CPU): the NTT cuts them by about 1.85 times, within the micro-benches below (1.3 to 3.3
times at 8192 and 16384 terms, by the number of outputs), and cannot cut more than those 21%. The levels below 2^13 are unchanged by design.

## x86 micro-benches (`bench/`, one thread, AVX2, load about 5)

Each row: `mullow` by the NTT (default) against `MUT_NO_NTT` (the f64 tiles), best of 5 (2 for the large sides). Shapes are
`benches/series.rs`'s: `walk` (exponents drifting like D 50000's blocks) and `decayed`.

Full products, outputs 2^k - 1, so the pairs of 2^14 to 2^17 terms the f64 FFT can only form by tiles; `walk`, change of the time:

| side | dd | qd | od | od: NTT ms against f64 ms |
|---|---|---|---|---|
| 8192 | -29.6% | -33.5% | -42.6% | 230 against 400 |
| 16384 | -60.9% | -61.8% | -70.2% | 536 against 1797 |
| 32768 | -75.1% | -77.7% | -82.2% | 1306 against 7325 |
| 65536 | -74.8% | -81.4% | -83.8% | 3913 against 24105 |

`decayed`: dd -22.3%, -33.1%, -22.9%, -4.8%; qd -29.9%, -45.1%, -40.8%, -23.2%; od -40.8%, -59.1%, -54.0%, -51.2% (the same sides).
Per output term (od, `walk`): the NTT costs 14, 16, 20 and 30 us, the f64 tiles 24, 55, 112 and 184 us at 8192, 16384, 32768 and 65536.

Where the NTT starts (`walk2_thresholds.log`: `MD_NTT_MIN_LG` = the pairs of more terms than 2^LG go to the NTT, with the
scratch patch; 13 is the PR). Full products of a side of 1024 to 4096 terms (outputs 2047 to 8191, transforms of 2^11 to 2^13
rows), which the f64 FFT forms without tiles; change of the time over the six `walk` and `decayed` rows of each size:

| NTT from | sides 1024, 2048, 4096: NTT against f64 |
|---|---|
| 2^13 (the PR) | -2.0% to +8.6% (the same route as the f64 FFT: noise) |
| 2^12 | +28% to +49% at side 4096 (the pairs above 2^12); the smaller sides use the f64 FFT (noise, up to 10% at 3 ms) |
| 2^9 | +14% to +93% at every side |

The NTT is slower than the f64 FFT by 14 to 93% at every size measured up to 2^13 rows and faster only where the f64 FFT must tile.
A lower threshold would cost time here and change the bits of the pairs it takes over.

## hp checks of the N build against stored references (`checks_stored_N/summary.txt`)

All as expected: `ref_compare`, `jets_compare`, `scaled_compare` exit 0; the planted-hash and `mutate_kappa` controls exit 1; the
octo steps `octo_ST`, `octo_ST2` are byte-identical to variant A's and differ from A's `--mutate_dz 1` output.

## ks 100600: D 100000's gated start (`d100k/`)

State `I1098-win2/ladder/D100000/jump/jump_ks100600_ph.npz` (raw ee6bf19c, git blob 686bc6ef): D 100000, M 32, 12886 Taylor steps,
kc 260, kfreeze 3, ks 100600. One residual each, A then N, 4 threads, 8 parts, `HP_HORIZON_RELAXED=1`, `nice -n 19`, started
20:03:48 UTC, after the bars were posted (comment 7261768275: speed N / A at most 0.70 by wall time, exactness at most 1e-117 of max|F|).

| | A (tiled) | N (NTT) | N / A |
|---|---|---|---|
| residual wall s | 1909.4 | 1610.1 | 0.843 |
| user CPU s | 5340 | 4151 | 0.777 |
| cores used (CPU / wall) | 2.80 | 2.58 | 0.92 |
| max RSS MiB | 7876 | 10171 | 1.29 |
| mean load (1 min) during the run | 6.56 | 6.60 | |

Speed bar: 0.843 against at most 0.70, missed. The ratio is outside the 0.63 to 0.77 band set for a repeat, so the first pair decides.
Exactness: `compare.log`, 577 entries, 93 differ, largest difference 1.236e-123 at entry 493 against max|F| 2.816e-05: ratio 4.387e-119 of
max|F| (bar 1e-117; 1.9e9 times 2^-424 = 2.308e-128); passed. Memory: +29%.

| ln(t2 / t1) / ln(ks2 / ks1) | A wall | N wall | A CPU | N CPU |
|---|---|---|---|---|
| 27918 to 51000 (mean of the two ks 27918 runs) | 1.57 | 1.42 | 1.29 | 1.10 |
| 51000 to 100600 | 1.26 | 1.05 | 1.28 | 1.06 |
| 27918 to 100600 | 1.40 | 1.22 | 1.29 | 1.08 |

| N / A | wall | user CPU |
|---|---|---|
| ks 27918 (mean of two runs each) | 1.06 | 1.02 |
| ks 51000 | 0.97 | 0.90 |
| ks 100600 | 0.84 | 0.78 |

A minus N in CPU is 214 s at ks 51000 and 1190 s at ks 100600. With the profile's NTT-route share (below) the levels the NTT takes
cost about 490 s in A at ks 51000 (22% of A's CPU, cut 1.8 times) and about 2070 s at ks 100600 (39%, cut 2.35 times).

`time_vs_ks.svg` graphs the wall times.

## What is outside `mullow` (`prof2/`)

N under a stack sampler (`tools/stack_sampler.sh`: `eu-stack -p PID` for every thread, about 0.25 s a sample), ks 51000 (state
`start_kc260.npz`, 83 samples) and ks 100600 (118 samples). A thread is running when its leaf is not a wait (futex, condvar, yield,
rayon's search, OpenBLAS's pool); 85% of the thread-samples are waits. The sampled runs took 886 s and 1839 s of residual against
788 s and 1610 s unsampled (the sampling stops the process for 0.25 s a sample; the load was 7 to 8), so only the shares are used.
`tools/prof_stacks.py` and `tools/prof_chain.py` made the tables, in full in `prof2/*.table.md`. Share of the running thread-samples
(196 at ks 51000, 288 at ks 100600; one sigma of a share near 47% is 3.6 and 2.9 points):

| where | ks 51000 | ks 100600 |
|---|---|---|
| inside `series::mullow`, NTT route (`pair_ntt`, `ntt::*`) | 13.8% | 21.2% |
| inside `series::mullow`, f64 route | 39.3% | 31.6% |
| outside `mullow` | 46.9% | 47.2% |
| outside: hp `taylor_coeffs_s`, its own code (under `taylor_step`; `OV::dmat_apply` is on 38% and 33% of the outside stacks) | 14.8% | 16.0% |
| outside: `Relaxed::sum`, called from hp `horizon_mob` | 13.8% | 16.3% |
| outside: `DDLu::solve_lanes_refine_t`, from `taylor_coeffs_s` (7.7%, 7.6%) and `horizon_mob` (6.6%, 4.5%) | 14.3% | 12.2% |
| outside: the rest (`horizon_mob`, `Relaxed::step`, `Shooting::residual`) | 4.1% | 2.8% |

The share outside `mullow` is the same at both ks, 47%, and none of it goes through the NTT. The timed profile at ks 51000 (`prof/`)
gave 45%.

## The gap to #1119's times on dh610

#1119's tiled residuals of the same state took 1305.7 s (ks 27918) and 4463.7 s (ks 51000) on dh610
(`I1119-dh610/gate_d50000/d50k_new27918.log`, `d50k_new51000.log`; multidouble#209); A's took 300 to 332 s and 811.8 s here. That is
4.0 to 4.4 times at ks 27918 and 5.5 times at ks 51000, and the log-log slope is 2.04 there against 1.48 to 1.65 here.

| | A here | #1119 |
|---|---|---|
| state | `start_kc260.npz`, D 50000, 6513 steps, kc 260, a 124.995, max abs F 3.979e-05 | `I1098-dh610/ladder/D50000/jump/start_kc260.npz`: the same log header (D 50000, M 32, 6513 steps, kc 260, a 124.995) and max abs F; the file hashes were not compared |
| hp | f91c9c1e | c21ba40d; the three commits between f91c9c1e and it change the multidouble pin and `ladder_record.py` only |
| multidouble | 1613695a: 0d9c688f plus one commit relaxing 1455 `#[inline(always)]` to `#[inline]` | 09f1118 plus the tiling commit 55dacf2 (`src` equal to release/5.1), forced inlining, plus a counters patch off unless `MD_SERIES_PROFILE` |
| build | LTO off, 16 codegen units, `target-cpu=native` | not recorded in the gate README |
| run | 4 threads, 8 parts, `HP_HORIZON_RELAXED=1`, `nice -n 19`, one job of mine at a time, load 4 to 9 | the same flags, `nice -n 19`, load about 12 to 15 on 20 threads |
| machine | i7-8700, 12 threads, 31 GB | i7-12700, 20 threads, 62 GB |
| CPU time | recorded: 1015 to 1038 s (ks 27918), 2238 s (ks 51000) | not recorded |

What is shown: the code differs only by the inline attributes. dh610 has the faster CPU. If the dh610 run did the same work as A's
2238 s of CPU, it ran on about half a core on average (2238 / 4464) beside its load of 12 to 15; that is not shown, since the
logs carry no CPU time. What is not shown: whether the inline attributes cost x86 anything on a long relaxed product. #1122's
measurement on the M5 (NEON) puts A within 5% of its forced-inline baseline on six calls, which cannot account for 4 to 5.5 times,
but no x86 run exists: the baseline does not build on dh370 (rustc passes 25 GB of 31, `I1122-dh370/README.md`). The check that
settles it is one tiled residual at ks 27918 from a forced-inline build on a machine with at least 32 GB (dh610, win2), run with
`/usr/bin/time -v` so that CPU and wall are both recorded. #1119's old-against-new ratio (4931 s against 1306 s) was taken on one
machine in one queue and is not touched by this.

## ks 100600: the scratch NTT (C) beside a rerun of A (`build_C/`, `d100k_c/`)

C: hp 1ec4def4 on `wip/i1121-ntt-scratch-kernel` (`Cargo.toml` and `Cargo.lock` pinned to multidouble d6c5a3b = f093d29 with
`#[inline(always)]` relaxed to `#[inline]`, `wip/i1121-ntt-scratch-inline`): one process-wide scratch, the two primes one after the
other, intra-convolution threads. Build 9:35, peak 3.7 GB (`build_C/`). Same state, flags and nice as above. A then C, started
23:52:48 UTC, one unit `i1124-ntt-run`; load 4.3 at the start, 8.1 to 9.6 during both runs (Corona's jobs and a rustc), 20 GB
available.

| | A (rerun) | C (scratch NTT) | C / A | N (earlier session) | N / A (earlier) |
|---|---|---|---|---|---|
| residual wall s | 2016.2 | 1741.2 | 0.864 | 1610.1 | 0.843 |
| user CPU s | 5727 | 4743 | 0.828 | 4151 | 0.777 |
| cores used (CPU / wall) | 2.84 | 2.72 | | 2.58 | |
| max RSS MiB | 7881 | 8328 | 1.057 | 10171 | 1.29 |

Memory bar (C at most 1.05 times the tiled build's 7876 MiB, 8270 MiB): 8328 MiB, 1.057 times (1.057 against the rerun's 7881);
missed by 58 MiB. C holds 447 MiB more than A and N holds 2295 MiB more. A took 5.6% longer than in the earlier session
(2016 s against 1909 s), so the wall and CPU columns of A and C are the comparable pair; N's 1610 s scales to about 1700 s.
Speed: C 1741 s against A 2016 s in the same session, N / A earlier 0.843. User CPU is 6.5% above N's scaled (digits formed twice,
one prime at a time).

Bits: `compare_CN.log`. C's residual hash is `007317e9e32deed1...` and N's `N_ks100600.npz` hash is the same: 577 entries, 0 differ. A's
rerun has the hash of the earlier A (`5be9aa58b161162c...`), 0 differ. A against C differs in 93 entries by at most 1.236e-123, as A
against N did (`compare.log`).

## Projection to ks 190000 (not measured)

From the two profiles: the share outside `mullow` stays near 47%; the share of A's CPU that the NTT takes over rises with ks
(22%, then 39%) and the NTT cuts those levels by more (1.8, then 2.35 times). Taking 50 to 60% of A's CPU in those levels at ks
190000 and a cut of 2.35 to 2.8 gives a CPU ratio of 0.61 to 0.71, and by wall (N uses 0.92 of A's cores) 0.66 to 0.77: about
the 0.70 bar, not clearly under it. Extrapolating the ratios linearly in ln ks gives 0.66 (CPU) and 0.72 (wall) from the
last two measured points, 0.66 and 0.74 from a fit through all three. Memory scales with ks: about 14.5 GiB for A and 18.8 GiB for N.

## Not shown

- Any run at ks above 100600; ks 190000 is the projection above.
- The cause of the gap to #1119's times (above).
- A bit-identical forced-inline build of N.
