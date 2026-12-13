# I1279-mac: form S's centre and horizon series in fewer Cauchy sums, checked against main and mpmath, and timed

Machine: the coordinator's Mac (macOS 27.0.1, Apple M5, NEON build), 2026-12-12. Issue: https://github.com/nmoinvaz/choptuik-large-d/pull/1279

`criteria.md` holds the pass criteria, written before the first run, and the results as they came in. Its part A
(stored weights for the u series' wpu and zmu sums) was set aside on its premise: the horizon block is 4-5.5% of the
f64-lane Jacobians in `logs/wsum_jac_main1.log`.

Builds, both native release builds made with `hp/build.sh` and the low-memory recipe
(`CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16`):

- main: 36d53150e. Its `hp/src/form_s.rs` is the branch base's (5053faa48); the commits between them add mode-matrix
  and tilted-chart code and multishoot 8.1.0's `mode_staircase`, none of it on the residual's path (the residuals'
  step and phase rows are bit-identical).
- branch: `perf/form-s-fewer-sums`. The `br` files are its first form, whose u-series horizon also merged x q, r and
  rest (37adc28a9, 901c03929, c5ec8396a); the `br2` files are the final form (0f7b60b40; 99185a588 adds the kc guard
  and gives the same bits), whose u-series horizon changes only its squares. `mpx_<n>` are the first form with
  `src/uvar_switch.patch` applied, `HP_FS_UVAR=<n>` undoing its u-series changes one by one (bit 1 x q, 2 the squares,
  4 r and rest, 8 r and rest as three sums).

States: `I1098-dh610/budget300_src/D300_full_base.npz` (D 300, the u series at ks 306) and
`I1088-dh610/L2000/lastnode_D2000.0000_step.npz` (D 2000, the Moebius series at ks 2618).

Files:

- `src/mob_identity.py`, `src/fs_identity.py` and `logs/*_identity.log`: the old and new loops in exact fractions,
  equal to order 12-15, with a flipped sign as the control.
- `logs/mp_main.log`, `mp_br.log`, `mp_br2.log`, `mpx_*.log`: `HP_EXACT_RECIP=1 HP_HORIZON_RELAXED=1
  OPENBLAS_NUM_THREADS=1 python -u horizon_mp_check.py D300_full_base.npz --ks_mob 600 --u_scan 306,406 --ctl_mutate
  57` (`--u_scan 306` for `mpx`).
- `logs/relaxed_br.log`, `relaxed_br2.log`: `OPENBLAS_NUM_THREADS=2 python -u relaxed_build_check.py
  lastnode_D2000.0000_step.npz`.
- `residuals/*.npz` and `logs/fs_*.log`: `src/fs_compare.py save` (`HP_EXACT_RECIP=1`, 4 threads), form S's residual
  in its eight parts per horizon form; `fs_compare.py diff A B` gives the largest |F_A - F_B| per block. `main_D300_a`
  and `_b` are main run twice, the control (577 of 577 rows bit-identical).
- `logs/fs_tests.log`, `fs_tests2.log`: `RUSTFLAGS="-C target-cpu=native" cargo test --profile release-dev --lib`,
  63 passed, 0 failed, 10 ignored, as main's binary lists.
- `timing/*.npz` and `logs/fs_time.log`: `src/fs_time.sh`, three rounds of main and the final branch alternating, the
  residual's seconds per form in each file's `<form>_s`.
- `src/fs_kc.py`, `logs/fs_kc.log`, `residuals/kc_*.npz`: the centre series cut to kc 0, 1 and 2 (a review found the
  first form's order-2 squares written past the buffer at kc 0). Main, and the final branch (99185a588) with the guard,
  give the same rows bit for bit; the unguarded branch panics at kc 0. `fs_br3_D300` is the guarded branch at the
  state's own kc, bit-identical to `fs_br2_D300`.

Paths in the logs and scripts have the run's scratch directory as `<scratch>`.
