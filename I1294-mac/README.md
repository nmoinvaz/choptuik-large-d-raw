# I1294-mac: D's FFT form (HP_FFT_DMAT=1) against the dense products in hp's f64 Jacobian, speed and error checks on the coordinator's Mac

Machine: MacBook Air, Apple M5, 10 cores, 32 GB, macOS 27, fanless; the coordinator's interactive machine, shared with
other sessions' jobs (load average 144 at 2026-12-16 01:23 UTC), so its timings are not clean.
Issue: https://github.com/nmoinvaz/choptuik-large-d/pull/1294 (the quiet runs on macm3 are in `I1294-macm3/fft/`).

## Build

The kernel of `~/Source/venv-fft`: hpkernel built from `~/Source/choptuik-fft` on multidouble 10.2.0 (the release with
`DMat::use_fft`), multishoot 10.1.1, multisolver 0.9.1, `_hpkernel.cpython-314-darwin.so` sha256
8e4808695e5d289de73823fc110676eca1d930afb4693ff3b92e43bc3b499aae (build log `fft/early/build_fft.log`). The script
`hp/fft_dmat_check.py` ran from `~/Source/choptuik-fft-bench/hp` at 05fba4a5e (the chain) and from
`~/Source/choptuik-fft/hp` at 16dcda6c0 (`rate_m320.log`): the script's blob is main's at 55e8acb2 (347fe1fc) in the
chain and main's at eeedd73e (1765f056, before `speed` and `--strict`) in `rate_m320.log`.

## Files (`fft/`)

- `fft_verify.sh`, `fft_verify.log`: the chain of six runs, smallest M first; the six `*_m*.log` files are its runs,
  split at each `===` line (their concatenation is `fft_verify.log`, byte for byte).
- `rate_m320.log`: `rate` on mm5's walk state W31 (`I1153-mm5/frontier/h22/W31/nh3099375h22w_D3.009937_M320.npz`),
  `--tilt --match out --plan stored --threads 8`, run beside the chain.
- `early/`: the runs before the chain (`fft_jac_m96.log`, `fft_rate_m128.log`, `fft_rate_plumb.log`) and the build log.

States: `lift1231_D3.7200_M128.npz` is `I1231-macm3/states/`, `I1153-mm5_states_small_D3.0140_M192.npz` is
`I1153-mm5/states/small_D3.0140_M192.npz`, `lowDhm_D3.2500_M96.npz` is main's `hp/data/lowD_states/`.

| file | check | M | threads | result | status |
|---|---|---|---|---|---|
| speed_m128.log | speed, 5 pairs | 128 | 4 | median call dense 42.6 s, FFT 31.5 s (-26.2%); FFT faster in 5 of 5 | pass; loaded machine |
| rate_m128_strict.log | rate --strict | 128 | 4 | rho dense 3.345e-7, FFT 2.450e-7, control 1.092e-6 | pass, control fails both bounds |
| jac_m96_strict.log | jac --strict | 96 | 4 | max e dense 3.708e-12, FFT 1.825e-12, control 8.9e-8; in the classes j%4 = 1-3 FFT 1.03-1.05e-12 against dense 4.8-5.2e-13, median 1.0e-15 against 6.3e-16 | pass on the max; FFT larger in 3 of 4 classes |
| jac_m128_strict.log | jac --strict | 128 | 4 | max e dense 1.448e-7, FFT 6.234e-8, control 5.275e-8 | inconclusive: the control does not fail (both forms carry about 1e-7 in the last columns, j 6950-7018) |
| speed_m192.log | speed --tilt, 3 pairs | 192 | 4 | pair 1 dense 1849.9 s, FFT 1990.3 s (+7.6%); pair 2 dense 2489.1 s, FFT 2272.9 s (-8.7%) | timed out at 10800 s after 2 pairs |
| rate_m192_strict.log | rate --tilt --strict | 192 | 4 | none | stopped at 2026-12-16 01:59 UTC: macm3 ran the same check quietly |
| rate_m320.log | rate --tilt | 320 | 8 | rho dense 3.145e-11, FFT 2.293e-11; Jacobian dense 12420.6 s, FFT 7426.0 s | stopped before the control at 2026-12-16 01:59 UTC; the times ran beside the chain |

Reading: FFT's rate rho is the lower at M 128 and 320, here and on macm3 (M 128, 192). The speed numbers here are not
comparisons of the two forms alone: two jobs shared the cores and the machine's own load moved by more than D's share of
the Jacobian (about 6-11% at M 192 by a profile). FFT stays off (`HP_FFT_DMAT` unset); dense stays the default.
