# I1121-laptop: `cargo test --release` of the NTT branch on a Tiger Lake laptop, AVX-512 and AVX2 (#1121)

Machine: laptop (Surface Laptop 4, Core i7-1185G7, Windows).

Microsoft Surface Laptop 4 (Core i7-1185G7, 4 cores, AVX-512, Windows), `cargo test --release -j2` at BelowNormal priority beside other
sessions, rustc as installed, `CARGO_PROFILE_RELEASE_LTO=off`. Code: nmoinvaz/multidouble `wip/i1121-ntt-series` (release/5.1 at
0d9c688f plus the NTT commits, PR #212). Each log starts with the date, the commit and the CPU load percentage, and ends with `exit <code>`.

| log | RUSTFLAGS | commit | result |
|---|---|---|---|
| `test-native.log` | `-C target-cpu=native` (AVX-512 forms) | 818a29e | `exit 0` |
| `test-avx2.log` | `-C target-feature=+avx2,+fma` | 818a29e | `exit 0` |
| `test-native-17bd785.log`, `test-avx2-17bd785.log` | the same | 17bd785 (differs from 818a29e in test code only) | `exit 0` each |
| `test-ntt-51c752a-native.log` | `-C target-cpu=native` | 51c752a | `cargo test --release --lib ntt`: 7 passed, 1 ignored, `exit 0` |

`51c752a` is the CodeRabbit fix: the NTT exactness test keeps only the sampled output rows (a test change, no library change), so only
the `ntt` tests were rerun on it. The scripts are `run.bat`, `one.bat` (one backend), `run2.bat` (a rerun after another run) and
`ntt51.bat`.
