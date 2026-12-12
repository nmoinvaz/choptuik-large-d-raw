# I1276-mac: the hp_bits references after the Cauchy-sum change of PR #1276, on multidouble 8.0.0

Machine: the coordinator's Mac (macOS 27.0.1, Apple M5, NEON build), 2026-12-12. Issue: https://github.com/nmoinvaz/choptuik-large-d/pull/1276

The build is a native release build of hp's main at 36d53150e, with multidouble 8.0.0, multisolver 0.7.0 and
multishoot 8.0.0. It was made with `hp/build.sh` and the low-memory recipe
(`CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16`), which gives the same bits as fat LTO
(#600, #604). multidouble's Python package is at 40c4a553, the commit `hp/pyproject.toml` names.

The commands, run from `hp/`:

- `highm_check.py ref --save=ref/ref_md800.json --Ms=8,16,32,48,64,80,96,128`
- `highm_check.py scaled --save=scaled/scaled_md800.json`
- `highm_check.py jets --compare=I1169-dh170/jets_md680/jets_md680.json --save=jets/jets_md800.json`. This runs on
  that file's plans and inputs, so `jets_md800_inputs.npz` holds the same arrays as `jets_md680_inputs.npz`, bit for
  bit.
- `highm_check.py lu --inputs=I1169-dh170/jets_md680/jets_md680.json --save=lu/lu_md800.json`. The inputs are the
  ones every lu reference has used.

Against the earlier references, `ref` differs in 148 of 192 outputs, `jets` in 24 of 28 and `lu` in 24 of 31. The
changed outputs are residuals, Jacobians, jets, Newton steps and LU outputs. The inputs, plans and pivots are
unchanged. All of the change comes from #1276's series. The version bump alone passed all four checks against the
earlier references (hp_bits runs 48961672625 and 48999647996).

Cross-check: hp_bits run 49000828364 (PR #1277) printed 753 hashes for ref, jets and lu on Ubuntu, Windows and
macOS, and all 753 equal these files. Against the earlier files, the control, 588 of the 753 differ.

`jets_md800.json` records M 32's input as 45a39070, the sha of the input that the npz holds and every platform runs
on. `jets_md680.json` records a0c329b2 there, which is not that input's sha, so its jets check printed `DIFFERENT` for
M 32's input on every run, the passing ones included.

`scaled`: `T81/scaled_main.json` came from a build without the power-of-two scaling, so it showed that the scaled
series gives the unscaled bits. This file comes from a scaled build. `model.rs` documents the scaled recursion as
equal to the unscaled one bit for bit wherever neither overflows, so the file holds what an unscaled build with the
new sums would give. From here on, though, the check guards the scaled build against regressions rather than proving
the two equal.
