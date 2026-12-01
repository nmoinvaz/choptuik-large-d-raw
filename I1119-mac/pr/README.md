# #1119 hp PR (`wip/i1119-cuts`, `0592044d`): bit rows on the Mac

MacBook Air M5 (aarch64, Darwin 27, 32 GiB), rustc 1.94.0, Python 3.13. Build: `maturin build --profile release-dev --features python`,
`RUSTFLAGS=-C target-cpu=native`, multidouble `=5.3.0` from crates.io with no `[patch]`, 2 jobs, nice 19, behind the shared cargo lock
(`build/`, `scripts/build_pr_mac.sh`). Rows run one at a time, nice 10, by `scripts/bits_pr_mac.sh`; each row's log is `<name>.log`, its
exit is in `exits.txt`. Memory pressure stayed at 1 to 2.

| row | result |
|---|---|
| `highm_check.py ref --compare=ref_main.json --Ms=48,64,80` | PASS: 72 outputs bit-identical |
| `highm_check.py scaled --compare=scaled_main.json` | PASS; the control (scale wrong at order 7) fires |
| `highm_check.py jets --compare=jets_inputs.json` | PASS: 28 outputs bit-identical |
| the same with `--mutate=kappa` | 28 of 28 differ: the control fires (exit 1 is the expected result) |
| `cols_in_flight_check.py S13.npz 300 4` | PASS (exit 0): 2, 4 and 8 parts, C = 1, 2, 4, 8, 33, 34, controls (mutate 58) differ, 2 tangents with columns in flight refused |
| `tangents_check.py S13.npz 120 4`, `PARTS=2,4` | PASS (exit 0) |
| `tangents_check.py S13.npz 30 4`, `PARTS=8` | PASS (exit 0, 03:04 UTC): 2 tangents bitwise (1014.0 s against 1454.8 s), control (mutate 25) differs, 2 columns in flight with 2 tangents refused, 3 tangents refused |
