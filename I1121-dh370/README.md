# I1121-dh370: D 50000's relaxed residual by the NTT kernel against the tiled float kernel, hp checks, profile, x86 micro-benches (#1121)

dh370 (Fedora, 12 CPUs, AVX2, `-C target-cpu=native`). Corona's radstart jobs ran beside every run (load 5 to 8 on 12
CPUs, sampled each minute in `runs/load.log`, `runs_rep/load.log`, `prof/load.log`), so timings carry that load.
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
| `ks_runs.sh`, `ks_rep.sh`, `prof_run.sh`, `build_n.sh`, `build_p.sh`, `bench_large.sh`, `tools/` | the scripts |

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

## Not shown

- The residual of N and A at ks above 51000. The micro-benches say the gap widens with the side; the whole-run effect at D 100000
  and D 190000 is a projection from them, not a measurement.
- What takes the 45% of the CPU outside `mullow`.
- A bit-identical forced-inline build of N.
