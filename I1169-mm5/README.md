# I1169-mm5: the Mac run of #1169's finding 1 (per-pivot libm in the mode determinant)

Machine: macmini-m5-pro (M5 Pro, macOS, arm64); hpkernel of venv-i1157 (main's hp, built 2026-12-04 for #1157). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1169. Run by t5 with `I1169-dh170/clu_item3/mac_run.sh` (comment 7414950587).

- `mac/`: libm probe, plan comparison (equal to dh170's in all 33 ends) and det M at two stored points with bfe5fd54's module
  (libm hypot, ln, atan2) and the libm-free V1. The old module reproduces #473's stored macOS values at both points; V1 gives
  dh170's Linux values. `i1169-mac.log` is the first run, which stopped at a missing state in the sparse checkout;
  `i1169-mac-run.log` is the rerun of the run stage.
