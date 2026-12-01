# #1119 hp PR (`wip/i1119-cuts`, `0592044d`): bit rows and long-pair rows on dh370

dh370: Fedora, i7-8700 (12 threads), 31 GB, rustc 1.99.1. Build: `maturin build --profile release-dev --features python --locked`,
`RUSTFLAGS=-C target-cpu=native` (AVX2), multidouble `=5.3.0` from crates.io with no `[patch]`, 2 jobs, nice 10, 27 min,
rustc peak 4.5 GB (`build/`). Wheel sha256 `480951a0b29c9a033726e8a18b3b818f3830ae93323c16bcad9b3372b80c8a74`.
Every run below is one process at a time, nice 10, on a machine that other jobs share (load 8 to 12), so times are not comparable.

## Bit rows (`bits/`, scripts `scripts/bits_pr_370*.sh`)

| row | result |
|---|---|
| `highm_check.py ref --compare=ref_main.json --Ms=48,64,80` | PASS: 72 outputs bit-identical |
| `highm_check.py scaled --compare=scaled_main.json` | PASS; the control (scale wrong at order 7) fires |
| `highm_check.py jets --compare=jets_inputs.json` (`jets2/`) | PASS: 28 outputs bit-identical |
| the same with `--mutate=kappa` (`jets2/`) | 28 of 28 differ: the control fires (exit 1 is the expected result) |
| `cols_in_flight_check.py S13.npz 300 4`, 2 and 4 parts | every C (1, 2, 4, 8, 33, 34) PASS; controls (mutate 58) differ: PASS |
| the same, 8 parts, C = 1 | PASS |
| `cols_in_flight_check.py` again, whole (`cols2/`, 02:34 to 06:05 UTC) | PASS (exit 0), 23 PASS lines, 0 FAIL: 2, 4 and 8 parts, every C, controls, refusals |
| `tangents_check.py S13.npz 120 4`, `PARTS=2,4` | PASS (exit 0) |
| `tangents_check.py S13.npz 30 4`, `PARTS=8` | PASS (exit 0): n = 2 bitwise, control differs, 2 columns in flight, 3 tangents refused |

- The first pass of the jets rows (`highm_jets_inputs.log`, `highm_jets_inputs_kappa.log`) ran without the reference's inputs file
  `jets_inputs_inputs.npz`, so M = 32's resampled input differed from the reference's (sha `a0c329b2dbe896e9` against
  `710ec9904d60d5ac`) and 12 of 28 outputs differed. M = 48 and 64 were bit-identical. The second pass (`jets2/`) has the file beside
  the reference, as the check expects, and passes 28 of 28.
- `cols_in_flight_check` was stopped by hand after its first 8-part line (`stopped_by_hand.txt`, exit 143 in `exits.txt`): at this
  machine's load each 8-part run takes about 25 min. The whole check was rerun after the rows above (`cols2/`) and passes.

## Long-pair rows (`long/`, `d50k/`, scripts `scripts/long_row.sh`, `probe_row.sh`, `d50k_row.sh`)

The relaxed residual of octo-double at 8 parts, 4 threads, `HP_HORIZON_RELAXED=1`, by `ks_resid.py` and `compare.py` (t56's, #1121).

| row | pair | entries differing | max difference | of `max\|F\|` |
|---|---|---|---|---|
| D 20000 `release_ls_h23_D20000.0000.npz`, ks 20600 (`long/`) | 5.2.0 (fastmul7 site) against this build | 0 of 865 | 0 | 0 |
| D 50000 `start_kc260.npz`, ks 27918 (`d50k/`) | this build against #1121's NTT build | 0 of 577 | 0 | 0 |
| | this build against #1121's tiled build | 93 of 577 | 1.090e-123 | 2.740e-119 |
| | control: #1121's tiled against its NTT build | 93 of 577 | 1.090e-123 | 2.740e-119 |

`max|F|` is 4.437e-58 at D 20000 and 3.979e-05 at D 50000; the field `max|zh|` is 1.644 at D 50000. #1121's stored pair is
`I1121-dh370/runs/{A,N}_ks27918.npz` in this repo.

The D 20000 row never reaches the NTT (`long/probe/`): this build resampled every 15 s with eu-stack (41 samples), and
`counts.txt` has 0 frames of `series::ntt`, 108 of `series::mullow`, 7 of `fft_dif`. #1121's D 50000 run at ks 51000 has 21 `ntt` frames
in 83 samples under the same grep. The row compares the old and the new build where they use the same kernel, so it could not fail on the
kernel switch. The D 50000 row can, and its control fires.

The header of `compare.py`'s output reads `old (tiled) vs new (NTT)` whatever the pair is; it is fixed text, and it is not evidence that the NTT ran.

Residual 633.0 s and `maxrss` 2841 MB at D 20000 with 5.2.0, 632.1 s and 2388 MB with this build. At D 50000: 367.4 s and 2053 MB
(#1121's N: 337.5 s and 2838 MB; A: 300.0 s and 2410 MB; the machine was at load 7 from other jobs here).
