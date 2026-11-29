# I1120-mac: exact long convolutions for the relaxed products, float FFT vs 32-bit NTT+CRT vs 64-bit NTT (#1120)

Apple M5 (10 cores, 32 GiB, macOS 27.0.1, NEON), one thread at `nice -n 19` on a shared Mac. `bench/fft-variants` of
nmoinvaz/multidouble, `cargo bench --bench fft_variants`, fat LTO (`[profile.bench]`), rustc 1.94.0, default target
(NEON, no extra `RUSTFLAGS`). `ns_cpu` is thread CPU time; `ns_wall` is wall time (larger, the process runs at nice 19).
The columns are the same as in `I1120-win2/README.md`, which also says what each stage column and check means.

The Mac was busy the whole time: `load1` (one-minute load average from `uptime`) runs from 10 to 152 on 10 cores, median
about 40. The median of a row moves by about 20% from one pass to the next (the largest move is 63%), while the CV
inside one pass stays near 3%. A single pass is therefore not a reliable level; the graph and the tables use, per row,
the pass with the lowest median (`merge.py --by ns`), as the best estimate of the undisturbed cost. Rows above 3% CV
are starred in the tables.

| file | runs | operands | reps | binary |
|---|---|---|---|---|
| `f1-random.csv`, `f2-random.csv`, `f3-random.csv` (+ `.env`) | matrix, lg 13..17 | synthetic random, spread 32 | 15 | sources of 236f8c0 |
| `f4-random.csv`, `f5-random.csv` | the same again | synthetic random, spread 32 | 11 | 811e08d |
| `g1-random.csv` | the same again (a spread 128 run that did not get its flag: spread 32) | synthetic random, spread 32 | 7 | sources of 236f8c0 |
| `b12345-random.csv` | g1, f1..f5 merged by lowest `ns_cpu` per row | | | graph and tables |
| `c12345-random.csv` | f1..f5 merged by lowest `cv_cpu` per row | | | |
| `w1-worst.csv` | lg 13..17 | every digit at full magnitude, same sign | 3 | sources of 236f8c0 |
| `r0-random.csv`, `r1-random.csv` (+ `.err`) | lg 13, 14 | real D 50000 pairs 0 and 1 | 15 | 811e08d |
| `s128-random.csv` | lg 13..17 | synthetic random, spread 128 | 7 | 811e08d |

236f8c0 and 811e08d differ only in the `T_MAX` assert (96 to 160) and in the real-operand arm of `sweep`; the timed code
is the same, and so are the Rust sources of the current branch head. Each `.env` records the start and end time (UTC),
`uptime`, and the command.

`graph-input.csv` here and in `I1120-win2/` are the inputs of the graph (`# machine`, `# build`, `# load` lines, then the
merged rows). `fft_variants.svg` is the graph and `fft_variants_table.csv` the numbers it draws, from
`python3 benches/fft_variants/graph.py fft_variants.svg win2=I1120-win2/graph-input.csv Mac=I1120-mac/graph-input.csv`.

Real operands are the ones of `I1120-win2/README.md` (`I1119-dh610/ops_ks27918/`, blocks of 5792 and 5879 terms, so lg
<= 14 only).

The hashes in the binary column (a27ca13, 811e08d, 236f8c0) name builds from before the history of `bench/fft-variants` was tidied. Their timed code (`fft.rs`, `ntt32.rs`, `ntt64.rs`) is that of 60041ac; only `T_MAX` and the real-operand arm of `sweep` differ. The write-up is `benches/fft_variants/RESULTS.md` on that branch of nmoinvaz/multidouble.
