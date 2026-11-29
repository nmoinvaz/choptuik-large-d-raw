# I1121-win2: `cargo test --release` of the NTT branches on a Core Ultra 7 265K, SSE2, AVX2 and portable (#1121)

Machine: win2 (Windows 11 Pro, Core Ultra 7 265K, 20 cores, 96 GB).

win2 (Windows 11 Pro, Intel Core Ultra 7 265K, 20 cores, 96 GB, no AVX-512), rustc 1.96.0. Each run is `cargo test --release -j1` with
`CARGO_PROFILE_RELEASE_LTO=off`, a target directory per backend, and the backend set by `RUSTFLAGS` or a feature: SSE2 (the default
build), AVX2 (`-C target-feature=+avx2,+fma`), portable (`--features portable`). The CPU has no AVX-512, so that backend is not run
here (the laptop's Tiger Lake and the Mac's NEON cover the others: `I1121-laptop`, `I1121-mac`). The last line of each log is `exit <code>`.

Code: nmoinvaz/multidouble `wip/i1121-ntt-series` (release/5.1 plus the NTT commits, PR #212) and `wip/i1121-ntt-series-main` (the same
commits on main, PR #213).

| log | commit under test | backend | exit | `test result: ok` lines | lines with a nonzero `failed` |
|---|---|---|---|---|---|
| `final-sse2.log` | 818a29e (#212's branch before the test-only fix 51c752a) | SSE2 | 0 | 27 | 0 |
| `final-avx2.log` | 818a29e | AVX2 + FMA | 0 | 27 | 0 |
| `final-portable.log` | 818a29e | portable | 0 | 27 | 0 |
| `main-sse2.log` | 8917d64 (#213's tip) | SSE2 | 0 | 30 | 0 |
| `main-avx2.log` | 8917d64 | AVX2 + FMA | 0 | 30 | 0 |
| `main-portable.log` | 8917d64 | portable | 0 | 30 | 0 |
| `final-*-17bd785.log` | 17bd785, the tree before the 8x/16x block limits | the same three | 0 | 27 | 0 |

51c752a (#212's tip) differs from 818a29e by a change to the NTT exactness test only. 8917d64 is the same change on main. The tests that
cover it ran on `I1121-laptop` (`test-ntt-51c752a-native.log`) and `I1121-mac` (`mac-ntt-51c752a.log`).

| file | what |
|---|---|
| `final.bat`, `final1.bat`, `final2.bat`, `chain.bat` | the release/5.1 runs: fetch the branch, then `final1.bat <rustflags> <name> <cargo args>` per backend |
| `main.bat`, `main1.bat` | the same on the main branch |
