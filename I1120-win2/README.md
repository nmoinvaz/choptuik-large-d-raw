# I1120-win2: exact long convolutions for the relaxed products, float FFT vs 32-bit NTT+CRT vs 64-bit NTT (#1120)

Core Ultra 7 265K (win2, desktop-pc), AVX2 + FMA, Windows 10.0.26300, one thread pinned with `ProcessorAffinity`
to the quietest P-core (lp 0, 1, 6, 7, 8, 9, 18 or 19, chosen per run from a 4 s `Get-Counter` sample), Normal
priority. `bench/fft-variants` of nmoinvaz/multidouble, `cargo bench --bench fft_variants`, fat LTO
(`[profile.bench]`), rustc 1.96.0, `RUSTFLAGS="-C target-feature=+avx2,+fma"`. CPU time is wall time here (Windows has
no fine thread clock), so `ns_cpu` = `ns_wall`.

Each row is the median of `reps` timed runs of one long product (two blocks of 2^(lg-1) terms, transform length 2^lg,
8 lanes = 8 independent series), in ns per output term. `ns_digits`, `ns_fwd`, `ns_pointwise`, `ns_inv`, `ns_post`,
`ns_recover` split it by stage. `cv_cpu` is the spread of the runs (a fraction; rows above 0.03 are flagged in the
results). `max_frac` is the largest distance of a float result from an integer. `mismatches` counts bit differences
against an exact reference on `checked_terms` sampled output terms. `carry_ok` is 1 when no carry is left past the digits
after the carry pass. `load1` is the busy logical processors (sum of `% Processor Time` over 24 logical processors / 100).

| file | runs | operands | reps | binary |
|---|---|---|---|---|
| `f1-random-{dd,qd,od}.csv`, `f1.log` | matrix, lg 13..17 | synthetic random, spread 32 | 15 | sources of a27ca13 |
| `f2-random-{dd,qd,od}.csv`, `f2.log` | the same again | synthetic random, spread 32 | 15 | sources of a27ca13 |
| `m12-random.csv` | f1 and f2 merged by lowest `cv_cpu` per row (`merge.py`) | | | |
| `r0-random-*.csv`, `r0.log`, `r0.err` | lg 13, 14 | real D 50000 pair 0 (blocks of 5792 terms) | 15 | 811e08d |
| `r1-random-*.csv`, `r1.log`, `r1.err` | lg 13, 14 | real D 50000 pair 1 (blocks of 5879 terms) | 15 | 811e08d |
| `w1-worst-*.csv`, `w1.log` | lg 13..17 | every digit at full magnitude, same sign | 3 | 811e08d |
| `s128-random-*.csv`, `s128.log` | lg 13..17 | synthetic random, spread 128 | 7 | 811e08d |

Each `*.log` lists, per precision, the start and end time (UTC), the core and its load, and the busy logical processors
while the run started. a27ca13 and 811e08d differ only in the `T_MAX` assert (96 to 160) and in the real-operand arm of
`sweep`; the timed code is the same. During f1 and f2 the #1098 build (one rustc at Normal priority) was running on
other cores.

Real operands: `I1119-dh610/ops_ks27918/pair0.npz` and `pair1.npz` (D 50000 horizon series, ks 27918, spread 128,
precision 424, 8 octo-double parts, 8 lanes), converted by `benches/fft_variants/ops_to_flat.py` to `pair0.bin` and
`pair1.bin`:

```
6e7be48ada0410f1bf17726134a756c471adf9c00ee8f8929a34b627976bcaf0  pair0.bin  (from pair0.npz 34ecb80b...)
31bc4c76bfefb4633789e7e7002275dd62ef2bba4ffdc07a4199c7b1011580b3  pair1.bin  (from pair1.npz 3384a3f8...)
```

The blocks hold 5792 and 5879 terms, so only lg <= 14 can be run on real data (lg 14 uses the whole blocks; lg 13 the
first 4096 terms of each).

| file | runs | operands | reps | binary |
|---|---|---|---|---|
| `x3-random-{dd,od}.csv`, `x3.log` | ntt32x3 (three 32-bit primes) next to ntt32x2, lg 13, 15, 17 | synthetic random, spread 32 | 11 | 811e08d |

`ntt32x3` gets the same digit width, `t` and `nq` as `ntt32x2` (the width is capped by the i64 weights, not by the modulus),
so it only adds a third transform set: 1.6 to 1.8 times slower. It is not in the matrix.

The graph of both machines (`fft_variants.svg`, its numbers, and its inputs) is in `I1120-mac/`; `graph-input.csv` here is the win2 half.

The hashes in the binary column (a27ca13, 811e08d, 236f8c0) name builds from before the history of `bench/fft-variants` was tidied. Their timed code (`fft.rs`, `ntt32.rs`, `ntt64.rs`) is that of 60041ac; only `T_MAX` and the real-operand arm of `sweep` differ. The write-up is `benches/fft_variants/RESULTS.md` on that branch of nmoinvaz/multidouble.
