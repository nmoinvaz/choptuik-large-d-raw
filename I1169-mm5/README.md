# I1169-mm5: the Mac run of #1169's finding 1 (per-pivot libm in the mode determinant)

Machine: macmini-m5-pro (M5 Pro, macOS, arm64); hpkernel of venv-i1157 (main's hp, built 2026-12-04 for #1157). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1169. Run by t5 with `I1169-dh170/clu_item3/mac_run.sh` (comment 7414950587).

- `mac/`: libm probe, plan comparison (equal to dh170's in all 33 ends) and det M at two stored points with bfe5fd54's module
  (libm hypot, ln, atan2) and the libm-free V1. The old module reproduces #473's stored macOS values at both points; V1 gives
  dh170's Linux values. `i1169-mac.log` is the first run, which stopped at a missing state in the sparse checkout;
  `i1169-mac-run.log` is the rerun of the run stage.
- `md680/`: PR #1173 (154aa4ea, multidouble 6.8.0) built natively on mm5 (`venv-md680`, multidouble package 6462310b) and run with dh170's
  commands (comment 7419309192): `ref` T81 72 of 72, `scaled`, `jets` against `I1169-dh170/jets_md680` 28 of 28, `la_dd_bits` equal to dh170's
  6.8.0 lines, `modecount_check --quick` with the new check-5 cache exit 0; every control fails as it should (`md680-checks.log`).
- `lu/`: PR #1174 (6ead98ad) on the 6.8.0 build (`venv-md680`): `highm_check.py lu` against `I1169-dh170/lu/lu_md680.json` 31 of 31,
  control `--mutate=norefine --Ms=32` 16 of 20 differ (exit 1).
- `resample/`: PR #1179, first on b91daef1 (driver 1fa735394478): `resample_check.py` PASS with dh170's five sha256 lines, `ref` at
  M 8-128 against `I1169-dh170/resample/ref_resample_exact.json` 192 of 192, `--resample=numpy` 120 of 192 differ; then on the head
  63dbe887 (driver 0f21c336852e): `resample_check.py` the same five lines, `ref --Ms=8,16,32` 72 of 72 (`rz-head.log`). Run in a copy
  of the 6.8.0 venv (`venv-rz`) with the branch's driver.py over the installed one.
- `md690/`: wip/i1169-stage (8834de82, multidouble 6.9.0; merged into main as 9a8f86fc) built natively on mm5 (`hp/build.sh`, 16 min, 15.4 GB peak,
  `checks/build2.log`), run by t5 as background jobs (`i1169_arm2.sh`, `i1169_arm3.sh`). `ref` against `I1169-dh370/ref_md690/ref_md690.json` at M 8-128
  192 of 192, `scaled` against `T81/scaled_main.json` PASS. The second pass ran `lu` and `jets` without the stored inputs file beside the jets reference
  (`lu` stopped on FileNotFoundError; `jets` built its own M 32 input, the exact resample, which differs from the stored numpy one by design: 12 of 28
  differed, all at M 32). The third pass, with `I1169-dh170/jets_md680/jets_md680_inputs.npz` (blob 6e804f1c) in place: `lu` 31 of 31, control
  `--mutate=norefine --Ms=32` 16 of 20 differ (exit 1); `jets` 28 of 28, control `--mutate=kappa` 28 of 28 differ (exit 1). `checks/*.3.log` are the third pass.
